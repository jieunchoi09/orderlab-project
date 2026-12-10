"""Pricing rules for OrderLab."""


def subtotal(unit_price: int, quantity: int) -> int:
    """Return price multiplied by quantity; reject negative inputs."""
    if unit_price < 0 or quantity < 0:
        raise ValueError("negative input")
    return unit_price * quantity


def final_total(price: int, qty: int, discount: int) -> int:
    """Apply a percentage discount and the OrderLab shipping rule."""
    if not 0 <= discount <= 100:
        raise ValueError("invalid discount")

    amount = subtotal(price, qty)
    amount -= amount * discount // 100
    shipping = 3_000 if 0 < amount < 50_000 else 0
    return amount + shipping
