from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_health() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_audits_endpoint() -> None:
    response = client.get("/api/audits")
    assert response.status_code == 200
    body = response.json()
    assert len(body) >= 1
    assert {"id", "service", "severity", "finding", "remediated", "timestamp"}.issubset(body[0].keys())


def test_compliance_status() -> None:
    response = client.get("/api/compliance/status")
    assert response.status_code == 200
    body = response.json()
    assert body["framework"] == "SOC2"
    assert len(body["controls"]) >= 1
