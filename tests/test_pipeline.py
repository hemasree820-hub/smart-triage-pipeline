# tests/test_pipeline.py
# Automated unit tests covering validation edge cases, triage rules, and CSV loading.

from pathlib import Path
import tempfile
import unittest

from data_loader import load_records_from_csv
from processor import classify_record, process_records
from validator import validate_batch, validate_record


class TestSmartTriagePipeline(unittest.TestCase):
    def test_valid_record_normalization(self) -> None:
        raw = {"id": " REQ-201 ", "name": "  priya sharma ", "priority": " HIGH ", "score": "68.556"}
        is_valid, cleaned, reason = validate_record(raw)

        self.assertTrue(is_valid)
        self.assertIsNone(reason)
        self.assertEqual(
            cleaned,
            {
                "id": "REQ-201",
                "name": "Priya Sharma",
                "priority": "high",
                "score": 68.56,
            },
        )

    def test_rejects_bad_inputs_cleanly(self) -> None:
        bad_rows = [
            {"id": "", "name": "No ID", "priority": "low", "score": 20},
            {"id": "REQ-202", "name": "", "priority": "low", "score": 20},
            {"id": "REQ-203", "name": "Bad Priority", "priority": "asap", "score": 20},
            {"id": "REQ-204", "name": "Bad Score", "priority": "low", "score": "abc"},
            {"id": "REQ-205", "name": "Negative Score", "priority": "low", "score": -5},
            {"id": "REQ-206", "name": "High Score", "priority": "low", "score": 105},
        ]
        valid, rejected = validate_batch(bad_rows)

        self.assertEqual(len(valid), 0)
        self.assertEqual(len(rejected), 6)

    def test_triage_routing_tiers(self) -> None:
        urgent_low_score = classify_record({"id": "1", "name": "A", "priority": "urgent", "score": 10})
        high_score = classify_record({"id": "2", "name": "B", "priority": "low", "score": 80})
        mid_score = classify_record({"id": "3", "name": "C", "priority": "medium", "score": 54.5})
        routine = classify_record({"id": "4", "name": "D", "priority": "low", "score": 20})

        self.assertEqual(urgent_low_score["tier"], "escalate")
        self.assertEqual(high_score["tier"], "escalate")
        self.assertEqual(mid_score["tier"], "priority_queue")
        self.assertEqual(routine["tier"], "standard_queue")

    def test_csv_loader_handles_utf8_bom(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            csv_path = Path(tmp_dir) / "bom_test.csv"
            # Write with utf-8-sig to simulate an Excel CSV export with BOM
            csv_path.write_text("id,name,priority,score\nREQ-301,Kiran,urgent,90\n", encoding="utf-8-sig")

            rows = load_records_from_csv(csv_path)
            valid, rejected = validate_batch(rows)
            triaged = process_records(valid)

            self.assertEqual(len(rejected), 0)
            self.assertEqual(len(triaged), 1)
            self.assertEqual(triaged[0]["tier"], "escalate")


if __name__ == "__main__":
    unittest.main()