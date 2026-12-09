export type SetLog = {
  id: string;
  setNumber: number;
  loadKg: number;
  reps: number;
  rir: number | null;
  completedAt: string;
};

export type TrainingSession = {
  id: string;
  exerciseId: string;
  startedAt: string;
  completedAt: string | null;
  status: "active" | "completed";
  sets: SetLog[];
};

export type PendingOperation = {
  id: string;
  kind: "session.started" | "set.completed" | "session.completed";
  entityId: string;
  createdAt: string;
  status: "pending";
  payload: Record<string, unknown>;
};

const DB_NAME = "csa-treino";
const DB_VERSION = 1;
const SESSIONS = "sessions";
const OUTBOX = "outbox";

function openDatabase(): Promise<IDBDatabase> {
  return new Promise((resolve, reject) => {
    const request = indexedDB.open(DB_NAME, DB_VERSION);
    request.onupgradeneeded = () => {
      const db = request.result;
      if (!db.objectStoreNames.contains(SESSIONS)) {
        const sessions = db.createObjectStore(SESSIONS, { keyPath: "id" });
        sessions.createIndex("by-status", "status");
      }
      if (!db.objectStoreNames.contains(OUTBOX)) {
        const outbox = db.createObjectStore(OUTBOX, { keyPath: "id" });
        outbox.createIndex("by-status", "status");
      }
    };
    request.onsuccess = () => resolve(request.result);
    request.onerror = () => reject(request.error ?? new Error("Falha ao abrir o banco local."));
  });
}

function transactionDone(transaction: IDBTransaction): Promise<void> {
  return new Promise((resolve, reject) => {
    transaction.oncomplete = () => resolve();
    transaction.onerror = () => reject(transaction.error ?? new Error("Falha ao salvar os dados."));
    transaction.onabort = () => reject(transaction.error ?? new Error("A gravação local foi cancelada."));
  });
}

function requestResult<T>(request: IDBRequest<T>): Promise<T> {
  return new Promise((resolve, reject) => {
    request.onsuccess = () => resolve(request.result);
    request.onerror = () => reject(request.error ?? new Error("Falha ao ler os dados locais."));
  });
}

function operation(kind: PendingOperation["kind"], entityId: string, payload: Record<string, unknown>): PendingOperation {
  return { id: crypto.randomUUID(), kind, entityId, createdAt: new Date().toISOString(), status: "pending", payload };
}

export async function getSessions(): Promise<TrainingSession[]> {
  const db = await openDatabase();
  const tx = db.transaction(SESSIONS, "readonly");
  const result = await requestResult(tx.objectStore(SESSIONS).getAll()) as TrainingSession[];
  await transactionDone(tx);
  db.close();
  return result.sort((a, b) => b.startedAt.localeCompare(a.startedAt));
}

export async function startSession(exerciseId: string): Promise<TrainingSession> {
  const db = await openDatabase();
  const tx = db.transaction([SESSIONS, OUTBOX], "readwrite", { durability: "strict" });
  const session: TrainingSession = {
    id: crypto.randomUUID(), exerciseId, startedAt: new Date().toISOString(), completedAt: null, status: "active", sets: [],
  };
  tx.objectStore(SESSIONS).put(session);
  tx.objectStore(OUTBOX).put(operation("session.started", session.id, { exerciseId, startedAt: session.startedAt }));
  await transactionDone(tx);
  db.close();
  return session;
}

export async function recordSet(sessionId: string, input: Omit<SetLog, "id" | "setNumber" | "completedAt">): Promise<TrainingSession> {
  const db = await openDatabase();
  const tx = db.transaction([SESSIONS, OUTBOX], "readwrite", { durability: "strict" });
  const done = transactionDone(tx);
  const sessions = tx.objectStore(SESSIONS);
  const session = await requestResult(sessions.get(sessionId)) as TrainingSession | undefined;
  if (!session || session.status !== "active") {
    await done;
    db.close();
    throw new Error("Não há uma sessão ativa para registrar a série.");
  }
  const set: SetLog = { ...input, id: crypto.randomUUID(), setNumber: session.sets.length + 1, completedAt: new Date().toISOString() };
  session.sets.push(set);
  sessions.put(session);
  tx.objectStore(OUTBOX).put(operation("set.completed", set.id, { sessionId, exerciseId: session.exerciseId, ...set }));
  await done;
  db.close();
  return session;
}

export async function finishSession(sessionId: string): Promise<TrainingSession> {
  const db = await openDatabase();
  const tx = db.transaction([SESSIONS, OUTBOX], "readwrite", { durability: "strict" });
  const done = transactionDone(tx);
  const sessions = tx.objectStore(SESSIONS);
  const session = await requestResult(sessions.get(sessionId)) as TrainingSession | undefined;
  if (!session) {
    await done;
    db.close();
    throw new Error("Sessão não encontrada neste aparelho.");
  }
  session.status = "completed";
  session.completedAt = new Date().toISOString();
  sessions.put(session);
  tx.objectStore(OUTBOX).put(operation("session.completed", sessionId, { completedAt: session.completedAt }));
  await done;
  db.close();
  return session;
}

export async function countPendingOperations(): Promise<number> {
  const db = await openDatabase();
  const tx = db.transaction(OUTBOX, "readonly");
  const count = await requestResult(tx.objectStore(OUTBOX).count());
  await transactionDone(tx);
  db.close();
  return count;
}
