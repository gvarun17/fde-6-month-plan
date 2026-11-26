from fastapi.testclient import TestClient
from app.main import app, API_KEY

client = TestClient(app)
H = {"X-API-Key": API_KEY}

def test_health():
    assert client.get("/health").json() == {"status": "ok"}

def test_order_requires_key():
    assert client.get("/orders/42").status_code == 401

def test_get_order():
    r = client.get("/orders/42", headers=H)
    assert r.status_code == 200
    assert r.json()["customer_id"] == 496
    assert r.json()["total"] == 85.2

def test_missing_order():
    assert client.get("/orders/999999", headers=H).status_code == 404

def test_ticket_validation():
    r = client.post("/tickets", headers=H, json={"order_id": 42, "subject": "Hi", "priority": "P9"})
    assert r.status_code == 422

def test_customer_orders():
    r = client.get("/customers/572/orders", headers=H, params={"limit": 100})
    assert r.json()["count"] == 13
