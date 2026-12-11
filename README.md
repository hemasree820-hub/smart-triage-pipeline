# Smart Operations & Triage Pipeline

A modular Python data validation, triage routing, and audit-logging pipeline designed to ingest messy CSV request records, isolate malformed rows without crashing, classify valid items into operational priority tiers, and persist structured JSON outputs.

## Problem & Why It Matters
Operational teams frequently receive CSV exports containing missing IDs, inconsistent casing, out-of-range scores, or Excel UTF-8 BOM artifacts. Processing raw rows directly causes silent misrouting or runtime crashes. This pipeline enforces strict schema and range validation upfront, logs every rejected row with a clear reason, and outputs clean, auditable JSON files.

## Project Structure
```text
smart_triage_pipeline/
├── config.py               # Central rules, thresholds, and file paths
├── data_loader.py          # BOM-safe CSV ingestion
├── validator.py            # Row-level normalization and validation
├── processor.py            # Priority & score-based triage routing
├── storage.py              # JSON persistence and UTC run audit summary
├── main.py                 # End-to-end pipeline entry point
├── data/
│   └── sample_requests.csv # Sample dataset with clean and malformed rows
├── tests/
│   └── test_pipeline.py    # Automated unit tests for edge cases
└── outputs/                # Generated JSON artifacts (ignored in Git)