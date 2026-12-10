"""Tests for CSV revenue aggregation."""

import pytest

from orderlab.csv_report import revenue_from_csv


def test_revenue_from_csv(sample_csv) -> None:
    assert revenue_from_csv(sample_csv) == 35_000


def test_empty_csv_returns_zero(tmp_path) -> None:
    path = tmp_path / "empty.csv"
    path.write_text("price,quantity\n", encoding="utf-8")
    assert revenue_from_csv(path) == 0


def test_missing_columns_raise_value_error(tmp_path) -> None:
    path = tmp_path / "wrong.csv"
    path.write_text("amount,count\n100,2\n", encoding="utf-8")
    with pytest.raises(ValueError, match="price and quantity"):
        revenue_from_csv(path)


def test_invalid_number_raises_value_error(tmp_path) -> None:
    path = tmp_path / "invalid.csv"
    path.write_text("price,quantity\nabc,2\n", encoding="utf-8")
    with pytest.raises(ValueError, match="must be integers"):
        revenue_from_csv(path)


def test_negative_value_raises_value_error(tmp_path) -> None:
    path = tmp_path / "negative.csv"
    path.write_text("price,quantity\n-100,2\n", encoding="utf-8")
    with pytest.raises(ValueError, match="cannot be negative"):
        revenue_from_csv(path)
