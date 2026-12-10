"""Generate a static HTML revenue report for GitHub Pages."""

from html import escape
from pathlib import Path

from orderlab.csv_report import revenue_from_csv

revenue = revenue_from_csv("data/sample_orders.csv")
site = Path("site")
site.mkdir(exist_ok=True)
(site / "index.html").write_text(
    f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>OrderLab Report</title>
</head>
<body>
  <main>
    <h1>OrderLab Report</h1>
    <p>Total revenue: <strong>{escape(f"{revenue:,}")} KRW</strong></p>
  </main>
</body>
</html>
""",
    encoding="utf-8",
)
print(f"Report generated: {site / 'index.html'}")
