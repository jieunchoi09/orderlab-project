"""FastAPI application factory for order creation and lookup."""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from orderlab.pricing import subtotal


class OrderIn(BaseModel):
    """Validated order input."""

    price: int = Field(ge=0)
    quantity: int = Field(gt=0)


def create_app() -> FastAPI:
    """Create an isolated API application with its own in-memory order store."""
    app = FastAPI(title="OrderLab API")
    store: dict[int, int] = {}

    @app.post("/orders", status_code=201)
    def create_order(data: OrderIn) -> dict[str, int]:
        order_id = len(store) + 1
        store[order_id] = subtotal(data.price, data.quantity)
        return {"id": order_id, "subtotal": store[order_id]}

    @app.get("/orders/{order_id}")
    def get_order(order_id: int) -> dict[str, int]:
        if order_id not in store:
            raise HTTPException(status_code=404, detail="Not found")
        return {"id": order_id, "subtotal": store[order_id]}

    return app
