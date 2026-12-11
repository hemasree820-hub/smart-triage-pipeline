# config.py
# Central configuration for validation rules, triage thresholds, and file paths.

from pathlib import Path

ALLOWED_PRIORITIES = {"low", "medium", "high", "urgent"}
MIN_SCORE = 0
MAX_SCORE = 100
HIGH_URGENCY_THRESHOLD = 75

DATA_DIR = Path("data")
INPUT_FILE = DATA_DIR / "sample_requests.csv"

OUTPUT_DIR = Path("outputs")
TRIAGED_FILE = OUTPUT_DIR / "triaged_records.json"
REJECTED_FILE = OUTPUT_DIR / "rejected_records.json"
SUMMARY_FILE = OUTPUT_DIR / "run_summary.json"