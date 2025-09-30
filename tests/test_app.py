import json
from src.onlineshop.app import app

def test_index():
    client = app.test_client()
    r = client.get("/")
    assert r.status_code == 200
    assert "Online Shop API" in r.get_data(as_text=True)

def test_products():
    client = app.test_client()
    r = client.get("/products")
    assert r.status_code == 200
    data = r.get_json()
    assert isinstance(data, list) and len(data) >= 1

def test_cart_flow():
    client = app.test_client()
    r = client.post("/cart/add", json={"product_id": 1})
    assert r.status_code == 200
    r = client.get("/cart")
    assert r.status_code == 200
    data = r.get_json()
    assert data["total"] >= 0