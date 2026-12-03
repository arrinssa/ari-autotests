import pytest
from fastapi.testclient import TestClient
from app import app, items


@pytest.fixture()
def client():
    items.clear()
    with TestClient(app) as test_client:
        yield test_client


def test_health(client: TestClient) -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_create_and_get_item(client: TestClient) -> None:
    created = client.post("/items", json={"name": "Carrot", "price": 12.5})
    assert created.status_code == 201
    body = created.json()
    assert body["name"] == "Carrot"
    assert body["price"] == 12.5
    assert "id" in body

    fetched = client.get(f"/items/{body['id']}")
    assert fetched.status_code == 200
    assert fetched.json() == body


def test_list_items(client: TestClient) -> None:
    client.post("/items", json={"name": "Hay", "price": 5})
    client.post("/items", json={"name": "Apple", "price": 8})

    response = client.get("/items")
    assert response.status_code == 200
    names = [item["name"] for item in response.json()]
    assert names == ["Hay", "Apple"]


def test_get_missing_item(client: TestClient) -> None:
    response = client.get("/items/999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Item not found"
 
    
# def test_delete_item(client: TestClient):
#     created = client.post("/items", json={"name": "Carrot", "price": 12.5})
#     item_id = created.json()["id"]
#     response = client.delete(f"/items/{item_id}")
#     assert response.status_code == 200
#     assert response.json() == {"message": "item deleted"}
#     missing = client.get(f"/items/{item_id}")
#     assert missing.status_code == 404
    
    


@pytest.mark.parametrize(
    "payload",
    [
        {"name": "", "price": 10},
        {"name": "Carrot", "price": 0},
        {"name": "Carrot", "price": -1},
        {"price": 10},
    ],
)
def test_create_item_validation(client: TestClient, payload: dict) -> None:
    response = client.post("/items", json=payload)
    assert response.status_code == 422
