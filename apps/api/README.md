# CSA Treino API

API FastAPI com migração PostgreSQL, catálogo de exercícios e endpoints push/pull idempotentes para a outbox local. A autenticação ainda está pendente; por isso a API aceita identidade de desenvolvimento somente com `APP_ENV=development` e recusa sync em outros ambientes até integrar autenticação real. Não publicar esta configuração de desenvolvimento.

## Desenvolvimento local

```bash
python -m venv .venv
. .venv/bin/activate
pip install -r requirements-dev.txt
export APP_ENV=development
export DATABASE_URL='postgresql://postgres:postgres@localhost:5432/csa_treino'
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

`DATABASE_URL` precisa apontar a um PostgreSQL existente. A migration inicial é aplicada no startup. Se não houver conexão configurada, `/healthz` responde com estado `not_configured` e rotas que gravam/lêem banco retornam 503.

## Testes

Da pasta `apps/api`: `pytest -q`.
