from fastapi.testclient import TestClient

from api_gateway.main import app


def test_liveness_endpoint() -> None:
    response = TestClient(app).get("/v1/health/live")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_service_info() -> None:
    response = TestClient(app).get("/v1/info")

    assert response.status_code == 200
    assert response.json()["name"] == "api-gateway"

