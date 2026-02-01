from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_create_product():
    payload = {
        "name": "Test Shirt",
        "description": "Comfortable cotton",
        "price": 29.99,
        "in_stock": 100,
        "sizes": "S,M,L,XL",
        "colors": "red,blue,green"
    }

    response = client.post("/products/", json=payload)
    assert response.status_code == 200

    data = response.json()
    assert data["name"] == payload["name"]
    assert data["id"]
    assert "created_at" in data

    # Save ID for other tests
    global product_id
    product_id = data["id"]

def test_get_product():
    response = client.get(f"/products/{product_id}")
    assert response.status_code == 200
    assert response.json()["id"] == product_id

def test_update_product():
    update = {
        "name": "Updated Shirt",
        "description": "Now with more comfort",
        "price": 34.99,
        "in_stock": 80
    }

    response = client.put(f"/products/{product_id}", json=update)
    assert response.status_code == 200
    assert response.json()["name"] == "Updated Shirt"

def test_delete_product():
    response = client.delete(f"/products/{product_id}")
    assert response.status_code == 200
    assert response.json() == {"ok": True}

    # Confirm deletion
    response = client.get(f"/products/{product_id}")
    assert response.status_code == 404
