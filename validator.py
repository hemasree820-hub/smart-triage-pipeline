# validator.py
# Validates and cleans incoming records before processing.

from config import ALLOWED_PRIORITIES, MAX_SCORE, MIN_SCORE


def validate_record(record: dict) -> tuple[bool, dict | None, str | None]:
    """Validate and normalize a single record dictionary.

    Returns:
        (is_valid, cleaned_record_or_None, rejection_reason_or_None)
    """
    if not isinstance(record, dict):
        return False, None, "Record is not a dictionary"

    record_id = str(record.get("id", "")).strip()
    customer_name = str(record.get("name", "")).strip()
    priority = str(record.get("priority", "")).strip().lower()
    raw_score = record.get("score")

    if not record_id:
        return False, None, "Missing or empty 'id'"

    if not customer_name:
        return False, None, "Missing or empty 'name'"

    if priority not in ALLOWED_PRIORITIES:
        return False, None, f"Invalid priority '{priority}'"

    # Convert score safely so bad strings/None values don't crash the program
    try:
        score = float(raw_score)
    except (TypeError, ValueError):
        return False, None, f"Invalid numeric score '{raw_score}'"

    if score < MIN_SCORE or score > MAX_SCORE:
        return False, None, f"Score {score} outside allowed range [{MIN_SCORE}, {MAX_SCORE}]"

    cleaned_record = {
        "id": record_id,
        "name": customer_name.title(),
        "priority": priority,
        "score": round(score, 2),
    }
    return True, cleaned_record, None


def validate_batch(records: list[dict]) -> tuple[list[dict], list[dict]]:
    """Validate a list of records and separate valid vs. rejected items."""
    valid_records: list[dict] = []
    rejected_records: list[dict] = []

    for index, record in enumerate(records):
        is_valid, cleaned, reason = validate_record(record)
        if is_valid and cleaned is not None:
            valid_records.append(cleaned)
        else:
            rejected_records.append({
                "row_index": index,
                "raw_record": record,
                "reason": reason or "Unknown validation error",
            })

    return valid_records, rejected_records