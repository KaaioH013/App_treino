from __future__ import annotations

import json
import os
from contextlib import asynccontextmanager
from datetime import datetime, timezone
from pathlib import Path
from typing import Annotated, Literal
from uuid import UUID

from fastapi import Depends, FastAPI, Header, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, ConfigDict, Field
from psycopg_pool import ConnectionPool

ROOT = Path(__file__).resolve().parents[1]
MIGRATION = ROOT / "migrations" / "001_initial.sql"
DATABASE_URL = os.getenv("DATABASE_URL")
APP_ENV = os.getenv("APP_ENV", "development")
DEV_USER_ID = UUID(os.getenv("DEV_USER_ID", "00000000-0000-4000-8000-000000000001"))


@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.pool = None
    if DATABASE_URL:
        pool = ConnectionPool(conninfo=DATABASE_URL, min_size=1, max_size=8, open=True)
        with pool.connection() as conn:
            conn.execute(MIGRATION.read_text(encoding="utf-8"))
        app.state.pool = pool
    try:
        yield
    finally:
        if app.state.pool:
            app.state.pool.close()


app = FastAPI(title="CSA Treino API", version="0.1.0", lifespan=lifespan)
app.add_middleware(
    CORSMiddleware,
    allow_origins=os.getenv("CORS_ORIGINS", "http://localhost:3000,http://127.0.0.1:3000").split(","),
    allow_credentials=True,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["Content-Type", "X-Development-User"],
)


class SyncOperation(BaseModel):
    model_config = ConfigDict(extra="forbid")
    operation_id: UUID
    kind: Literal["session.started", "set.completed", "session.completed"]
    entity_id: UUID
    payload: dict
    created_at: datetime


class SyncPush(BaseModel):
    model_config = ConfigDict(extra="forbid")
    operations: list[SyncOperation] = Field(max_length=100)


def get_pool() -> ConnectionPool:
    pool = getattr(app.state, "pool", None)
    if pool is None:
        raise HTTPException(status_code=503, detail="PostgreSQL não está configurado.")
    return pool


def get_owner(x_development_user: Annotated[str | None, Header()] = None) -> UUID:
    if APP_ENV != "development":
        raise HTTPException(status_code=503, detail="Autenticação ainda não foi configurada para este ambiente.")
    if x_development_user:
        try:
            return UUID(x_development_user)
        except ValueError as exc:
            raise HTTPException(status_code=400, detail="Identificador de desenvolvimento inválido.") from exc
    return DEV_USER_ID


def apply_operation(conn, owner_id: UUID, op: SyncOperation) -> str:
    payload = op.payload
    if op.kind == "session.started":
        conn.execute(
            """INSERT INTO training_sessions (id, owner_id, exercise_id, started_at)
               VALUES (%s, %s, %s, %s) ON CONFLICT (id) DO NOTHING""",
            (op.entity_id, owner_id, payload["exerciseId"], payload["startedAt"]),
        )
    elif op.kind == "set.completed":
        session_id = UUID(payload["sessionId"])
        session = conn.execute(
            "SELECT id FROM training_sessions WHERE id=%s AND owner_id=%s FOR UPDATE",
            (session_id, owner_id),
        ).fetchone()
        if not session:
            raise HTTPException(status_code=409, detail="A sessão precisa ser sincronizada antes das séries.")
        conn.execute(
            """INSERT INTO set_logs (id, session_id, owner_id, set_number, load_kg, reps, rir, completed_at)
               VALUES (%s, %s, %s, %s, %s, %s, %s, %s) ON CONFLICT (id) DO NOTHING""",
            (op.entity_id, session_id, owner_id, payload["setNumber"], payload["loadKg"], payload["reps"], payload.get("rir"), payload["completedAt"]),
        )
    else:
        conn.execute(
            """UPDATE training_sessions SET completed_at=%s, version=version+1, updated_at=now()
               WHERE id=%s AND owner_id=%s""",
            (payload["completedAt"], op.entity_id, owner_id),
        )
    conn.execute(
        """INSERT INTO sync_operations (operation_id, owner_id, kind, entity_id, payload, received_at)
           VALUES (%s, %s, %s, %s, %s::jsonb, %s) ON CONFLICT (operation_id) DO NOTHING""",
        (op.operation_id, owner_id, op.kind, op.entity_id, json.dumps(payload), op.created_at),
    )
    return "accepted"


@app.get("/healthz")
def health():
    pool = getattr(app.state, "pool", None)
    return {"status": "ok", "database": "connected" if pool else "not_configured", "environment": APP_ENV}


@app.get("/api/v1/exercises")
def list_exercises(pool: Annotated[ConnectionPool, Depends(get_pool)], q: Annotated[str | None, Query(max_length=80)] = None):
    with pool.connection() as conn:
        rows = conn.execute(
            """SELECT id, name, equipment, primary_muscles, secondary_muscles, media_url, source_url, review_status
               FROM exercises WHERE (%s IS NULL OR name ILIKE %s) ORDER BY name""",
            (q, f"%{q}%" if q else None),
        ).fetchall()
    return [{"id": r[0], "name": r[1], "equipment": r[2], "primaryMuscles": r[3], "secondaryMuscles": r[4], "mediaUrl": r[5], "sourceUrl": r[6], "reviewStatus": r[7]} for r in rows]


@app.post("/api/v1/sync/push")
def push_sync(batch: SyncPush, pool: Annotated[ConnectionPool, Depends(get_pool)], owner_id: Annotated[UUID, Depends(get_owner)]):
    results = []
    with pool.connection() as conn:
        with conn.transaction():
            for op in batch.operations:
                existing = conn.execute("SELECT 1 FROM sync_operations WHERE operation_id=%s", (op.operation_id,)).fetchone()
                if existing:
                    results.append({"operationId": str(op.operation_id), "status": "duplicate"})
                    continue
                status = apply_operation(conn, owner_id, op)
                results.append({"operationId": str(op.operation_id), "status": status})
    return {"results": results, "serverTime": datetime.now(timezone.utc).isoformat()}


@app.get("/api/v1/sync/pull")
def pull_sync(pool: Annotated[ConnectionPool, Depends(get_pool)], owner_id: Annotated[UUID, Depends(get_owner)], cursor: Annotated[datetime | None, Query()] = None, limit: Annotated[int, Query(ge=1, le=500)] = 100):
    with pool.connection() as conn:
        rows = conn.execute(
            """SELECT operation_id, kind, entity_id, payload, received_at FROM sync_operations
               WHERE owner_id=%s AND (%s IS NULL OR received_at>%s)
               ORDER BY received_at, operation_id LIMIT %s""",
            (owner_id, cursor, cursor, limit),
        ).fetchall()
    items = [{"operationId": str(r[0]), "kind": r[1], "entityId": str(r[2]), "payload": r[3], "receivedAt": r[4].isoformat()} for r in rows]
    next_cursor = items[-1]["receivedAt"] if items else (cursor.isoformat() if cursor else None)
    return {"items": items, "nextCursor": next_cursor}
