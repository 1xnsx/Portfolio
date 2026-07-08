#!/usr/bin/env python3
"""Validate run CSVs against the dispatch schema. Stdlib only.

Usage:
  python3 validate_run.py archive/2026-07-01/run.csv
  python3 validate_run.py --all
"""
import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SCHEMA = json.loads((ROOT / "schema" / "dispatch.schema.json").read_text())
REQUIRED = [k for k, v in SCHEMA["properties"].items() if k in SCHEMA["required"]]
DATE_RX = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def validate(path: Path) -> list[str]:
    errors = []
    with path.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        cols = reader.fieldnames or []
        for col in REQUIRED:
            if col not in cols:
                errors.append(f"missing column: {col}")
        if errors:
            return errors
        seen = set()
        for i, row in enumerate(reader, 2):
            for col in REQUIRED:
                if not (row.get(col) or "").strip():
                    errors.append(f"line {i}: empty required field '{col}'")
            if row.get("date") and not DATE_RX.match(row["date"]):
                errors.append(f"line {i}: bad date '{row['date']}' (want YYYY-MM-DD)")
            key = (row.get("title", "").lower().strip(), row.get("source", "").lower().strip())
            if key in seen:
                errors.append(f"line {i}: duplicate entry {key}")
            seen.add(key)
    return errors


def main() -> int:
    if len(sys.argv) > 1 and sys.argv[1] == "--all":
        targets = sorted((ROOT / "archive").glob("*/run.csv"))
    else:
        targets = [Path(a) for a in sys.argv[1:]]
    if not targets:
        print(__doc__)
        return 2
    failed = 0
    for t in targets:
        errs = validate(t)
        if errs:
            failed += 1
            print(f"FAIL {t}")
            for e in errs:
                print(f"  - {e}")
        else:
            print(f"OK   {t}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
