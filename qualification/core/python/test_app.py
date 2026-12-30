from fastapi.testclient import TestClient

from app import app

client = TestClient(app)


def test_health_is_up() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "UP"}


def test_diagnostic_returns_typed_stub() -> None:
    response = client.post(
        "/api/v1/diagnostics", json={"summary": "synthetic telemetry is stable"}
    )
    assert response.status_code == 200
    assert response.json() == {
        "status": "stubbed",
        "summary": "synthetic telemetry is stable",
    }


def test_blank_diagnostic_is_rejected() -> None:
    response = client.post("/api/v1/diagnostics", json={"summary": " "})
    assert response.status_code == 422
