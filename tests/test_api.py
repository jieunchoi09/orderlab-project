"""Tests for the FastAPI order endpoints."""

import pytest
from fastapi.testclient import TestClient

from orderlab.api import create_app


@pytest.fixture
def client() -> TestClient:
    return TestClient(create_app())


def test_create_order_returns_201(client: TestClient) -> None:
    response = client.post("/orders", json={"price": 100, "quantity": 2})
    assert response.status_code == 201
    assert response.json() == {"id": 1, "subtotal": 200}


def test_get_order_returns_200(client: TestClient) -> None:
    created = client.post("/orders", json={"price": 100, "quantity": 2})
    order_id = created.json()["id"]

    response = client.get(f"/orders/{order_id}")
    assert response.status_code == 200
    assert response.json() == {"id": 1, "subtotal": 200}


def test_invalid_quantity_returns_422(client: TestClient) -> None:
    response = client.post("/orders", json={"price": 100, "quantity": 0})
    assert response.status_code == 422


def test_invalid_price_returns_422(client: TestClient) -> None:
    response = client.post("/orders", json={"price": -1, "quantity": 1})
    assert response.status_code == 422


def test_not_found_returns_404(client: TestClient) -> None:
    response = client.get("/orders/999")
    assert response.status_code == 404
    assert response.json() == {"detail": "Not found"}


def test_each_app_has_independent_store() -> None:
    first_client = TestClient(create_app())
    second_client = TestClient(create_app())

    first_client.post("/orders", json={"price": 100, "quantity": 1})
    response = second_client.get("/orders/1")

    assert response.status_code == 404
