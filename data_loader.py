# data_loader.py
# Loads incoming records from a CSV file into a list of dictionaries.

import csv
from pathlib import Path


def load_records_from_csv(file_path: Path) -> list[dict]:
    """Read rows from a CSV file and return them as a list of dictionaries."""
    if not file_path.exists():
        raise FileNotFoundError(f"Input CSV file not found: {file_path}")

    with file_path.open("r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        if not reader.fieldnames:
            raise ValueError(f"CSV file has no header row: {file_path}")
        return [dict(row) for row in reader]