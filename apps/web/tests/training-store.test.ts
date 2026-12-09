import "fake-indexeddb/auto";
import { afterEach, describe, it } from "node:test";
import assert from "node:assert/strict";
import { countPendingOperations, finishSession, getSessions, recordSet, startSession } from "../src/lib/training-store";

async function clearDatabase() {
  await new Promise<void>((resolve, reject) => {
    const request = indexedDB.deleteDatabase("csa-treino");
    request.onsuccess = () => resolve();
    request.onerror = () => reject(request.error);
    request.onblocked = () => reject(new Error("O banco de teste permaneceu bloqueado."));
  });
}

afterEach(clearDatabase);

describe("registro local de treino", () => {
  it("persiste sessão, séries e fila de sincronização", async () => {
    const session = await startSession("bench-press-barbell");
    const withSet = await recordSet(session.id, { loadKg: 42.5, reps: 8, rir: 2 });
    assert.equal(withSet.sets.length, 1);
    assert.equal(withSet.sets[0].setNumber, 1);
    assert.equal(withSet.sets[0].loadKg, 42.5);

    const completed = await finishSession(session.id);
    assert.equal(completed.status, "completed");
    assert.ok(completed.completedAt);
    assert.equal(await countPendingOperations(), 3);
    assert.equal((await getSessions())[0].status, "completed");
  });

  it("impede adicionar série depois de concluir a sessão", async () => {
    const session = await startSession("bench-press-barbell");
    await finishSession(session.id);
    await assert.rejects(
      recordSet(session.id, { loadKg: 20, reps: 10, rir: null }),
      /sessão ativa/,
    );
    assert.equal(await countPendingOperations(), 2);
  });
});
