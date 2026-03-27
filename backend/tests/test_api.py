"""API endpoint tests."""

from fastapi.testclient import TestClient

from backend.main import create_app


def test_generate_fs_endpoint():
    app = create_app()
    client = TestClient(app)
    payload = {"tenant_id": "t-1", "period": "2025-26", "trial_balance": []}
    response = client.post("/api/v1/generate-fs", json=payload)
    assert response.status_code == 200
    assert response.json()["statement"]["status"] == "stub"


def test_feedback_endpoint():
    app = create_app()
    client = TestClient(app)
    payload = {
        "tenant_id": "t-1",
        "ledger_name": "Travel Expense",
        "predicted_category": "Current Asset",
        "actual_category": "Expense",
        "notes": "manual correction",
    }
    response = client.post("/api/v1/feedback", json=payload)
    assert response.status_code == 200
    assert response.json()["status"] == "accepted"
