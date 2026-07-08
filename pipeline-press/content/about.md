# About this demo

A minimal editorial site built by `build_site.py` from markdown pages and CSV data runs. The interesting parts are in the pipeline: **schema-validated inputs**, a **leak check** before every publish, and a **scheduled push with a human veto window**.

## Why static

Static output keeps the attack surface near zero, hosting free, and the publish step reviewable — the entire site is a git diff.
