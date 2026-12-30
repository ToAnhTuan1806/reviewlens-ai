from unittest.mock import patch

from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.common.schemas import AiServiceComponentStatus
from app.db.session import get_db
from app.main import create_app


def _make_sqlite_db_override():
    engine = create_engine("sqlite:///:memory:")
    SessionLocal = sessionmaker(bind=engine)

    def _override():
        db = SessionLocal()
        try:
            yield db
        finally:
            db.close()

    return _override


def _make_failing_db_override():
    class BrokenSession:
        def execute(self, *_args, **_kwargs):
            raise RuntimeError("Simulated DB failure")

    def _override():
        yield BrokenSession()

    return _override


def test_health_endpoint_returns_ok():
    app = create_app()
    client = TestClient(app)
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"
    assert response.json()["service"] == "backend"


def test_openapi_schema_is_generated():
    app = create_app()
    client = TestClient(app)
    response = client.get("/openapi.json")
    assert response.status_code == 200
    paths = response.json()["paths"]
    assert "/health" in paths
    assert "/ready" in paths
    assert "/api/v1/system/status" in paths


def test_ready_returns_200_when_database_select_1_succeeds():
    app = create_app()
    app.dependency_overrides[get_db] = _make_sqlite_db_override()
    client = TestClient(app)
    response = client.get("/ready")
    assert response.status_code == 200
    assert response.json()["database"] == "ready"


def test_ready_returns_503_with_consistent_error_when_database_unavailable():
    app = create_app()
    app.dependency_overrides[get_db] = _make_failing_db_override()
    client = TestClient(app)
    response = client.get("/ready")
    assert response.status_code == 503
    body = response.json()
    assert body["error"]["code"] == "DATABASE_UNAVAILABLE"


def test_system_status_reports_degraded_when_db_and_ai_unavailable():
    app = create_app()
    app.dependency_overrides[get_db] = _make_failing_db_override()
    client = TestClient(app)

    unavailable_ai = AiServiceComponentStatus(
        status="unavailable",
        service_state="SERVICE_UNAVAILABLE",
        model_status="UNKNOWN",
        device="unknown",
        detail="AI Service unreachable (ConnectError)",
    )
    with patch(
        "app.integrations.ai_client.AiServiceClient.get_model_status",
        return_value=unavailable_ai,
    ):
        response = client.get("/api/v1/system/status")

    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "degraded"
    assert body["components"]["database"]["status"] == "unavailable"
    assert body["components"]["ai_service"]["status"] == "unavailable"


def test_system_status_reports_ok_with_model_not_loaded_from_ai_service():
    app = create_app()
    app.dependency_overrides[get_db] = _make_sqlite_db_override()
    client = TestClient(app)

    ai_up_no_model = AiServiceComponentStatus(
        status="available",
        service_state="SERVICE_UP",
        model_status="MODEL_NOT_LOADED",
        device="cpu",
        detail="Service running; no trained models loaded",
    )
    with patch(
        "app.integrations.ai_client.AiServiceClient.get_model_status",
        return_value=ai_up_no_model,
    ):
        response = client.get("/api/v1/system/status")

    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "ok"
    assert body["components"]["database"]["status"] == "ready"
    assert body["components"]["ai_service"]["model_status"] == "MODEL_NOT_LOADED"
