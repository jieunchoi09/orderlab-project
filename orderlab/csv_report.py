"""CSV revenue aggregation for OrderLab."""

import csv
from pathlib import Path


def revenue_from_csv(path: str | Path) -> int:
    """Sum price * quantity for every order in a CSV file."""
    total = 0
    with Path(path).open(encoding="utf-8", newline="") as csv_file:
        reader = csv.DictReader(csv_file)
        if reader.fieldnames is None or not {"price", "quantity"} <= set(
            reader.fieldnames
        ):
            raise ValueError("CSV must contain price and quantity columns")

        for row in reader:
            try:
                price = int(row["price"])
                quantity = int(row["quantity"])
            except (TypeError, ValueError) as exc:
                raise ValueError("CSV price and quantity must be integers") from exc

            if price < 0 or quantity < 0:
                raise ValueError("CSV price and quantity cannot be negative")
            total += price * quantity

    return total
