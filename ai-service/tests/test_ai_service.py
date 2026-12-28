from fastapi.testclient import TestClient

from app.core.config import Settings
from app.main import create_app


def test_ai_service_health_reports_service_up():
    app = create_app(Settings(AI_DEVICE="cpu"))
    client = TestClient(app)
    response = client.get("/health")
    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "ok"
    assert body["service_state"] == "SERVICE_UP"


def test_ai_service_ready_returns_503_model_not_loaded():
    app = create_app(Settings(AI_DEVICE="cpu"))
    client = TestClient(app)
    response = client.get("/ready")
    assert response.status_code == 503
    body = response.json()
    assert body["service_state"] == "SERVICE_UP"
    assert body["model_status"] == "MODEL_NOT_LOADED"
    assert body["models_ready"] is False
    assert body["error"]["code"] == "MODEL_NOT_READY"


def test_models_status_explicitly_reports_not_loaded():
    app = create_app(Settings(AI_DEVICE="cpu"))
    client = TestClient(app)
    response = client.get("/api/v1/models/status")
    assert response.status_code == 200
    body = response.json()
    assert body["service_state"] == "SERVICE_UP"
    assert body["model_status"] == "MODEL_NOT_LOADED"
    assert body["models_ready"] is False
    assert body["device"] == "cpu"
    assert body["models"]["sentiment"]["status"] == "MODEL_NOT_LOADED"
    assert body["models"]["topic"]["status"] == "MODEL_NOT_LOADED"


def test_predict_returns_503_model_not_ready_and_never_fake_prediction():
    app = create_app(Settings(AI_DEVICE="cpu"))
    client = TestClient(app)
    response = client.post("/api/v1/predict", json={"text": "TEST ONLY sample review"})
    assert response.status_code == 503
    body = response.json()
    assert body["error"]["code"] == "MODEL_NOT_READY"
    assert "sentiment" not in body
    assert "confidence" not in body
