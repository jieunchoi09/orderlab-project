"""Tests for the static report generation script."""

import subprocess
import sys
from pathlib import Path


def test_report_script_generates_html(tmp_path: Path) -> None:
    project_root = Path(__file__).resolve().parents[1]
    result = subprocess.run(
        [sys.executable, str(project_root / "generate_report.py")],
        cwd=tmp_path,
        check=False,
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0
    report = tmp_path / "site" / "index.html"
    assert report.exists()
    assert "OrderLab Report" in report.read_text(encoding="utf-8")
    assert "KRW" in report.read_text(encoding="utf-8")
