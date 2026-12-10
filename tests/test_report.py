"""Tests for the static report generation script."""

import subprocess
import sys
from pathlib import Path


def test_report_script_generates_html() -> None:
    project_root = Path(__file__).resolve().parents[1]
    result = subprocess.run(
        [sys.executable, str(project_root / "generate_report.py")],
        cwd=project_root,
        check=False,
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0
    report = project_root / "site" / "index.html"
    assert report.exists()
    report_text = report.read_text(encoding="utf-8")
    assert "OrderLab Report" in report_text
    assert "KRW" in report_text
