# Portfolio Public — staging

Created: 2026-07-07

Two repo-ready, sanitized projects distilled from real working systems (No Service publishing pipeline + weekly data runs). Genericized on purpose: no music branding, no private operational notes, no secrets, no agent/scout names — consistent with the no-machinery editorial rule. The code is a clean distillation, not a copy of production files.

## Contents

- `pipeline-press/` — **Static-site publish pipeline with a human-veto gate.** Python site builder, git publish script, secret-leak check, scheduled macOS agent (launchd + AppleScript app), README with the real debugging story (TCC, code signing, credential-helper auth).
- `run-archive-pipeline/` — **Validated data-run archive.** CSV schema validator, dated run archives, JSON "dispatch" schema as single source of truth, sample data.

## How to publish (Mac-side, ~10 min)

1. Create two GitHub repos (public): `pipeline-press` and `run-archive-pipeline`.
2. Copy each folder out of the vault, `git init`, commit, push (GitHub Desktop works).
3. Add the repo URLs to the resume header line and to [[Master Resume Source]] under "Public portfolio URL".
4. Optional: pin both repos on the GitHub profile; add the Tech Vault case-study write-up as a profile README later.

## Sanitization rules applied

- No secrets, tokens, emails, or personal paths (leak_check patterns run clean).
- No No Service branding, agent names, or editorial machinery.
- Sample data is invented; schemas and structure are real.
