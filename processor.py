# processor.py
# Applies business rules and thresholds to turn validated records into triage actions.

from config import ALLOWED_PRIORITIES, HIGH_URGENCY_THRESHOLD


def classify_record(record: dict) -> dict:
    """Assign a triage tier and next action to a single validated record."""
    priority = record["priority"]
    score = record["score"]

    if priority == "urgent" or score >= HIGH_URGENCY_THRESHOLD:
        tier = "escalate"
        action = "Immediate review and fast-track response"
    elif priority == "high" or score >= 50:
        tier = "priority_queue"
        action = "Process in same-day priority batch"
    else:
        tier = "standard_queue"
        action = "Process in normal routine queue"

    return {
        **record,
        "tier": tier,
        "action": action,
    }


def process_records(valid_records: list[dict]) -> list[dict]:
    """Run triage classification across all valid records."""
    processed: list[dict] = []
    for record in valid_records:
        if record.get("priority") not in ALLOWED_PRIORITIES:
            raise ValueError(f"Unexpected priority in validated record: {record.get('priority')}")
        processed.append(classify_record(record))
    return processed