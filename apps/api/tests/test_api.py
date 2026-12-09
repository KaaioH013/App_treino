import pytest
from pydantic import ValidationError
from fastapi.testclient import TestClient

from app.main import SyncPush, app


def test_health_reports_database_state_without_leaking_configuration():
    with TestClient(app) as client:
        response = client.get("/healthz")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"
    assert response.json()["database"] in {"connected", "not_configured"}


def test_sync_schema_rejects_client_supplied_owner():
    with pytest.raises(ValidationError):
        SyncPush.model_validate({"operations": [], "owner_id": "forged"})
