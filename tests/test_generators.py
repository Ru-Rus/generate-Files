"""Smoke tests verifying all 4 daily batch CSV generators run and emit valid UTF-16BE CSVs."""

import csv
import subprocess
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent

GENERATORS = [
    ("CDMS_Daily/CDMS_Daily.py", "CDMS_RAW_MMDDYY.csv", ","),
    ("PAL2_Daily/PAL2_Daily.py", "PAL2_Daily.csv", ","),
    ("PEPP_Trans_daily/PEPP_Trans.py", "PEPP_TRANX_MMDDYY.csv", ","),
    ("PPAY_Customer_Daily/PPAY_Customer_Daily.py", "PPAY_Customer_Daily.csv", ","),
]


@pytest.mark.parametrize("script_rel,output_name,expected_delim", GENERATORS)
def test_generator_creates_utf16be_csv(tmp_path: Path, script_rel: str, output_name: str, expected_delim: str) -> None:
    script = REPO_ROOT / script_rel
    assert script.exists(), f"Missing generator script: {script}"

    row_count = 5
    result = subprocess.run(
        [sys.executable, str(script)],
        input=f"{row_count}\n",
        text=True,
        capture_output=True,
        cwd=tmp_path,
        check=True,
        timeout=30,
    )
    assert result.returncode == 0

    output_file = tmp_path / output_name
    assert output_file.exists(), f"Expected output file not created: {output_file}"

    with output_file.open("r", encoding="utf-16be", newline="") as f:
        rows = list(csv.reader(f, delimiter=expected_delim))

    # 1 header row + requested number of generated data rows
    assert len(rows) == row_count + 1
    assert len(rows[0]) >= 5
