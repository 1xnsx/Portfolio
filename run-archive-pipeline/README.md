# run-archive-pipeline

A pattern for **repeatable research/data runs** with validated inputs and a single-source-of-truth schema. Distilled from a weekly production pipeline that feeds a live website and other output surfaces from one dataset.

## The problem it solves

Recurring research runs (weekly digs, market scans, monitoring sweeps) tend to rot: inconsistent columns, undated files, results you can't trust six weeks later. This layout enforces:

- **One schema** (`schema/dispatch.schema.json`) that every downstream surface renders from — site, feeds, reports. Change the schema once, everything follows.
- **Validated CSVs** — `validate_run.py` rejects runs with missing required fields, malformed dates, or duplicate entries *before* they enter the archive.
- **Dated, immutable run archives** — `archive/YYYY-MM-DD/` holds the run's CSV plus method notes (what was searched, what was rejected and why). Zero-result runs are recorded, never padded.

## Layout

```
archive/
  2026-07-01/
    run.csv           # validated entries
    notes.md          # method + rejections (kept honest)
schema/
  dispatch.schema.json
validate_run.py
```

## Usage

```bash
python3 validate_run.py archive/2026-07-01/run.csv
python3 validate_run.py --all          # validate every archived run
```

## Principles carried over from production

- Fresh results each run — no re-serving previous finds as new.
- Zero good results with a note beats filler.
- Raw source exports stay out of the archive; only derived, reviewed rows enter.
