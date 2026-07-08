# pipeline-press

A small, production-shaped static-site publishing pipeline: **build → leak-check → human approval → push**. Distilled from a live weekly publishing system I run for a personal editorial site.

## What it does

```
content/*.md + data/runs/*.csv
        │
   build_site.py          (Python: markdown → HTML, CSV → cards, inline CSS)
        │
     site/                (fully static output)
        │
   publish.sh             (leak check → sync into git clone → commit → push)
        │
   launchd agent          (daily scheduled run, via a compiled AppleScript app)
```

Design choices that matter:

- **Human-veto publish gate.** The scheduled agent runs once daily at a fixed time; anything staged before then can be reviewed or reverted. Double-clicking the app is "approve and ship now."
- **Zero stored credentials.** `git push` rides the OS credential helper (GitHub Desktop's keychain entry). No tokens on disk, nothing to leak, nothing to rotate.
- **Leak check before every publish.** `tools/leak_check.py` scans the built site for key-shaped strings, emails, and private-path fragments; a hit aborts the push.
- **Idempotent publishes.** If the built site produces no git diff, the pipeline exits clean without an empty commit.

## The debugging story (why the launchd setup looks like this)

Getting macOS to run a scheduled git push reliably took three designs:

1. `launchd` calling `/bin/bash publish.sh` directly → **failed**: TCC denies the bare interpreter access to user folders ("Operation not permitted").
2. Copying `bash` to a custom-named binary to get a grantable identity → **failed**: macOS SIGKILLs relocated platform binaries (code-signing/platform-binary protection).
3. Compiling a tiny AppleScript wrapper into a real `.app` (`osacompile`), granting *it* disk access, and pointing launchd at the app → **works**. The app is a stable, signable identity that TCC can authorize.

## Run it

```bash
python3 build_site.py        # builds ./site
python3 tools/leak_check.py site/   # standalone scan
./publish.sh                 # build + check + push (needs a git clone configured)
```

`tools/autopublish/` contains the launchd plist and AppleScript wrapper with setup notes.
