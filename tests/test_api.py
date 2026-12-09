import pytest
from itsdangerous import URLSafeTimedSerializer

from app import config
from app.main import app


@pytest.fixture
def client(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "DATABASE_PATH", str(tmp_path / "test.db"))
    app.config["TESTING"] = True
    serializer = URLSafeTimedSerializer(app.secret_key, salt="wtf-csrf-token")
    raw_token = "test-csrf-token"
    with app.test_client() as c:
        with c.session_transaction() as sess:
            sess["csrf_token"] = raw_token
        c.csrf_token = serializer.dumps(raw_token)
        yield c


def test_create_and_list_products(client):
    resp = client.post(
        "/products",
        json={"name": "Notebook", "category": "Stationery", "supplier": "Acme", "price": 50, "quantity": 3},
        headers={"X-CSRFToken": client.csrf_token},
    )
    assert resp.status_code == 201

    resp = client.get("/products")
    assert resp.status_code == 200
    assert resp.get_json()[0]["name"] == "Notebook"


def test_missing_product_returns_404(client):
    assert client.get("/products/999").status_code == 404
