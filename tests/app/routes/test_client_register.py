from fastapi.testclient import TestClient

from app.main import app

def test_register_user(db_session):
    payload = {
        "first_name": "Test",
        "last_name": "User",
        "email": "new@example.com",
        "password": "a"*64,
        "scopes": "user:write user:read product:read order:write order:read",
        "location": {
            "city": "Testville",
            "district": "Central",
            "state": "TS"
        }
    }

    with TestClient(app) as client:
        res = client.post("/client/register", json=payload)
        assert res.status_code == 200
        assert res.json()["email"] == payload["email"]
