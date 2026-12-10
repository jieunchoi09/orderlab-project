"""Tests for Level 1 and Level 2 pricing rules."""

import pytest

from orderlab.pricing import final_total, subtotal


def test_subtotal_normal() -> None:
    assert subtotal(10_000, 2) == 20_000


def test_subtotal_zero() -> None:
    assert subtotal(0, 3) == 0


def test_subtotal_negative() -> None:
    with pytest.raises(ValueError, match="negative input"):
        subtotal(-100, 2)


def test_subtotal_zero_quantity() -> None:
    assert subtotal(10_000, 0) == 0


@pytest.mark.parametrize(
    ("price", "qty", "discount", "expected"),
    [
        (10_000, 2, 0, 23_000),
        (10_000, 5, 0, 50_000),
        (10_000, 5, 10, 48_000),
        (10_000, 5, 100, 0),
        (0, 3, 10, 0),
    ],
)
def test_final_total(price: int, qty: int, discount: int, expected: int) -> None:
    assert final_total(price, qty, discount) == expected


@pytest.mark.parametrize("discount", [-1, 101])
def test_final_total_rejects_invalid_discount(discount: int) -> None:
    with pytest.raises(ValueError, match="invalid discount"):
        final_total(10_000, 2, discount)


def test_final_total_rejects_negative_price() -> None:
    with pytest.raises(ValueError, match="negative input"):
        final_total(-1, 2, 0)
