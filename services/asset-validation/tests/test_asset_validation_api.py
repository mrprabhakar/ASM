from fastapi.testclient import TestClient

from asm_common.database import Base, engine
from asset_validation import models  # noqa: F401
from asset_validation.main import app


def setup_function() -> None:
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)


def test_register_and_search_asset() -> None:
    client = TestClient(app)

    create_response = client.post(
        "/v1/assets",
        json={
            "value": "app.example.com",
            "asset_type": "subdomain",
            "business_unit": "Platform",
            "environment": "prod",
        },
    )
    assert create_response.status_code == 201

    search_response = client.get("/v1/assets?q=app.example.com")
    assert search_response.status_code == 200
    assert search_response.json()["total"] == 1


def test_rejects_unapproved_assessment_job() -> None:
    client = TestClient(app)

    response = client.post(
        "/v1/security/assess",
        json={"target": "app.example.com", "requested_by": "tester"},
    )

    assert response.status_code == 200
    assert response.json()["status"] == "rejected"
    assert response.json()["safety_decision"] == "approval_required"

