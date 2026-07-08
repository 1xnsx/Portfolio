# Portfolio

Working systems I built and operate, distilled into standalone, runnable projects. Python, git, shell, and process design — stdlib only, no dependencies.

## Projects

### [pipeline-press](./pipeline-press)

A production-shaped static-site publishing pipeline: **build → leak-check → human approval → push**. Python site builder, git publish script, secret scanning before every publish, and a scheduled macOS agent (launchd + compiled AppleScript app) with a human-veto window. Zero stored credentials. The README includes the real macOS debugging story (TCC permissions, code-signing SIGKILLs) behind the final design.

### [run-archive-pipeline](./run-archive-pipeline)

A pattern for repeatable research/data runs that don't rot: schema-validated CSVs, dated immutable run archives with method-and-rejection notes, and a single JSON schema every downstream surface renders from. Includes a validator that rejects malformed dates, missing fields, and duplicates before data enters the archive.

## Background

Both are genericized from live systems behind a weekly editorial publication I run — the production versions ship real content on an automated daily schedule.
