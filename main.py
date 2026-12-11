# main.py
# Entry point running CSV loading, validation, triage processing, and output persistence.

from config import INPUT_FILE
from data_loader import load_records_from_csv
from processor import process_records
from storage import save_pipeline_outputs
from validator import validate_batch


def main() -> None:
    raw_records = load_records_from_csv(INPUT_FILE)
    valid, rejected = validate_batch(raw_records)
    triaged = process_records(valid)
    summary = save_pipeline_outputs(
        total_input=len(raw_records),
        triaged_records=triaged,
        rejected_records=rejected,
    )

    print("Pipeline run complete! Summary:")
    for key, value in summary.items():
        print(f"  {key}: {value}")


if __name__ == "__main__":
    main()