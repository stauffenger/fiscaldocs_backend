from fastapi.testclient import TestClient

from app.main import app

def test_token_password_success(seed_test_user):
    with TestClient(app) as client:
        response = client.post("/auth/password", json=seed_test_user)
        assert response.status_code == 200
        data = response.json()

        assert "access_token" in data
        assert data["token_type"] == "bearer"
        assert data["expires_in"] == 600
