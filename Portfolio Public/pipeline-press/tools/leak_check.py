#!/usr/bin/env python3
"""Pre-publish leak check: abort if the built site contains secret-shaped
strings, emails, or private path fragments. Exit 0 = clean, 1 = leak found."""
import re
import sys
from pathlib import Path

PATTERNS = {
    "aws key": re.compile(r"AKIA[0-9A-Z]{16}"),
    "github token": re.compile(r"gh[pousr]_[A-Za-z0-9]{20,}"),
    "generic secret": re.compile(r"(?i)(api[_-]?key|secret|token|password)\s*[:=]\s*['\"][^'\"]{8,}"),
    "private key": re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    "email": re.compile(r"[\w.+-]+@[\w-]+\.[a-z]{2,}", re.I),
    "home path": re.compile(r"/Users/[A-Za-z0-9_]+/"),
}

ALLOW = set()  # add intentional public strings here, e.g. a contact email


def main(target: str) -> int:
    hits = 0
    for p in Path(target).rglob("*"):
        if not p.is_file() or p.suffix not in {".html", ".css", ".js", ".json", ".txt", ".xml"}:
            continue
        text = p.read_text(encoding="utf-8", errors="ignore")
        for name, rx in PATTERNS.items():
            for m in rx.finditer(text):
                if m.group(0) in ALLOW:
                    continue
                print(f"LEAK {name}: {p}: {m.group(0)[:60]}")
                hits += 1
    if hits:
        print(f"aborting: {hits} potential leak(s)")
        return 1
    print("leak check clean")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "site"))
