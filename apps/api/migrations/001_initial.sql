CREATE EXTENSION IF NOT EXISTS pgcrypto;

CREATE TABLE IF NOT EXISTS exercises (
    id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    equipment TEXT NOT NULL,
    primary_muscles JSONB NOT NULL DEFAULT '[]'::jsonb,
    secondary_muscles JSONB NOT NULL DEFAULT '[]'::jsonb,
    media_url TEXT,
    source_url TEXT NOT NULL,
    review_status TEXT NOT NULL DEFAULT 'unreviewed',
    created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE IF NOT EXISTS training_sessions (
    id UUID PRIMARY KEY,
    owner_id UUID NOT NULL,
    exercise_id TEXT NOT NULL REFERENCES exercises(id),
    started_at TIMESTAMPTZ NOT NULL,
    completed_at TIMESTAMPTZ,
    version INTEGER NOT NULL DEFAULT 1,
    updated_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
CREATE INDEX IF NOT EXISTS training_sessions_owner_updated_idx ON training_sessions(owner_id, updated_at DESC);

CREATE TABLE IF NOT EXISTS set_logs (
    id UUID PRIMARY KEY,
    session_id UUID NOT NULL REFERENCES training_sessions(id) ON DELETE CASCADE,
    owner_id UUID NOT NULL,
    set_number INTEGER NOT NULL CHECK (set_number > 0),
    load_kg NUMERIC(7,2) NOT NULL CHECK (load_kg >= 0),
    reps INTEGER NOT NULL CHECK (reps > 0),
    rir NUMERIC(3,1) CHECK (rir >= 0 AND rir <= 10),
    completed_at TIMESTAMPTZ NOT NULL,
    UNIQUE(session_id, set_number)
);

CREATE TABLE IF NOT EXISTS sync_operations (
    operation_id UUID PRIMARY KEY,
    owner_id UUID NOT NULL,
    kind TEXT NOT NULL,
    entity_id UUID NOT NULL,
    payload JSONB NOT NULL,
    received_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
CREATE INDEX IF NOT EXISTS sync_operations_owner_received_idx ON sync_operations(owner_id, received_at);

INSERT INTO exercises (id, name, equipment, primary_muscles, secondary_muscles, media_url, source_url, review_status)
VALUES (
  'bench-press-barbell',
  'Supino reto com barra',
  'Barra olímpica e banco reto',
  '["peitoral maior"]'::jsonb,
  '["tríceps braquial", "deltoide anterior"]'::jsonb,
  '/api/character/model',
  'https://mint.gg/free-3d-models/human-muscle-figure',
  'movement-review-pending'
)
ON CONFLICT (id) DO NOTHING;
