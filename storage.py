# storage.py
# Handles saving triaged results, rejected rows, and run summaries to JSON files.

from datetime import datetime, timezone
import json
from pathlib import Path

from config import OUTPUT_DIR, REJECTED_FILE, SUMMARY_FILE, TRIAGED_FILE


def write_json(file_path: Path, payload: object) -> None:
    """Write Python data to a formatted JSON file, creating parent folders if needed."""
    file_path.parent.mkdir(parents=True, exist_ok=True)
    with file_path.open("w", encoding="utf-8") as file:
        json.dump(payload, file, indent=2, ensure_ascii=False)


def save_pipeline_outputs(
    total_input: int,
    triaged_records: list[dict],
    rejected_records: list[dict],
) -> dict:
    """Save triaged items, rejected items, and an audit summary for the run."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    summary = {
        "run_timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "total_input_records": total_input,
        "valid_triaged_count": len(triaged_records),
        "rejected_count": len(rejected_records),
        "tier_breakdown": {
            "escalate": sum(1 for r in triaged_records if r["tier"] == "escalate"),
            "priority_queue": sum(1 for r in triaged_records if r["tier"] == "priority_queue"),
            "standard_queue": sum(1 for r in triaged_records if r["tier"] == "standard_queue"),
        },
    }

    write_json(TRIAGED_FILE, triaged_records)
    write_json(REJECTED_FILE, rejected_records)
    write_json(SUMMARY_FILE, summary)

    return summary