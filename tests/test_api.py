from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)
VALID_PAYLOAD = {
    "provider_id": "demo-provider",
    "account_reference": "SYNTHETIC-001",
    "currency": "KES",
    "balance": "1000.25",
    "as_of": "2026-11-30T12:00:00Z",
}


def test_health_check() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_submit_financial_record() -> None:
    response = client.post(
        "/v1/financial-records",
        json=VALID_PAYLOAD,
        headers={"X-API-Key": "local-demo-key"},
    )
    assert response.status_code == 201
    body = response.json()
    assert body["provider_id"] == "demo-provider"
    assert body["currency"] == "KES"
    assert body["status"] == "accepted"
    assert "record_id" in body


def test_reject_missing_api_key() -> None:
    response = client.post("/v1/financial-records", json=VALID_PAYLOAD)
    assert response.status_code == 401


def test_reject_invalid_currency() -> None:
    payload = {**VALID_PAYLOAD, "currency": "kenya-shillings"}
    response = client.post(
        "/v1/financial-records",
        json=payload,
        headers={"X-API-Key": "local-demo-key"},
    )
    assert response.status_code == 422


def test_reject_unknown_fields() -> None:
    payload = {**VALID_PAYLOAD, "unapproved_field": "unexpected"}
    response = client.post(
        "/v1/financial-records",
        json=payload,
        headers={"X-API-Key": "local-demo-key"},
    )
    assert response.status_code == 422
