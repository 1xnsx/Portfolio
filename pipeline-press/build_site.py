#!/usr/bin/env python3
"""Minimal static-site builder: markdown pages + CSV data runs -> ./site.

Distilled from a production pipeline. Stdlib only, no dependencies.
"""
import csv
import html
import re
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CONTENT = ROOT / "content"
RUNS = ROOT / "data" / "runs"
SITE = ROOT / "site"

CSS = """
:root { --bg:#161519; --ink:#f2f0ea; --accent:#e8863a; --dim:#9a968c; }
body { background:var(--bg); color:var(--ink); font:17px/1.6 Georgia, serif;
       max-width:840px; margin:0 auto; padding:2rem 1rem; }
a { color:var(--accent); }
h1,h2 { font-family:Helvetica,Arial,sans-serif; letter-spacing:.02em; }
.card { border:1px solid #2c2a30; border-radius:10px; padding:1rem;
        margin:.8rem 0; transition:border-color .15s; }
.card:hover { border-color:var(--accent); }
.meta { color:var(--dim); font-size:.85em; }
"""

REQUIRED_COLS = ("title", "source", "date", "note")


def md_to_html(text: str) -> str:
    """Tiny markdown subset: headings, bold, italics, links, paragraphs."""
    out = []
    for block in re.split(r"\n\s*\n", text.strip()):
        b = html.escape(block.strip())
        b = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', b)
        b = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", b)
        b = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", b)
        if b.startswith("## "):
            out.append(f"<h2>{b[3:]}</h2>")
        elif b.startswith("# "):
            out.append(f"<h1>{b[2:]}</h1>")
        else:
            out.append(f"<p>{b}</p>")
    return "\n".join(out)


def read_run(path: Path) -> list[dict]:
    """Read one run CSV, enforcing the schema. Bad rows fail loudly."""
    with path.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    for i, row in enumerate(rows, 2):
        missing = [c for c in REQUIRED_COLS if not (row.get(c) or "").strip()]
        if missing:
            raise SystemExit(f"{path.name}:{i}: missing {missing}")
    return rows


def card(row: dict) -> str:
    t, s = html.escape(row["title"]), html.escape(row["source"])
    return (f'<div class="card"><strong>{t}</strong>'
            f'<div class="meta">{s} · {html.escape(row["date"])}</div>'
            f"<p>{html.escape(row['note'])}</p></div>")


def page(title: str, body: str) -> str:
    return (f"<!doctype html><html lang=\"en\"><head><meta charset=\"utf-8\">"
            f"<meta name=\"viewport\" content=\"width=device-width,initial-scale=1\">"
            f"<title>{html.escape(title)}</title><style>{CSS}</style></head>"
            f"<body><nav><a href=\"index.html\">home</a></nav>{body}"
            f"<footer class=\"meta\"><p>built {date.today()}</p></footer></body></html>")


def main() -> None:
    SITE.mkdir(exist_ok=True)
    index_links = []

    for md in sorted(CONTENT.glob("*.md")):
        body = md_to_html(md.read_text(encoding="utf-8"))
        out = SITE / f"{md.stem}.html"
        out.write_text(page(md.stem.replace("-", " "), body), encoding="utf-8")
        index_links.append(f'<li><a href="{out.name}">{md.stem}</a></li>')

    run_sections = []
    for run_csv in sorted(RUNS.glob("*.csv"), reverse=True):
        rows = read_run(run_csv)
        cards = "\n".join(card(r) for r in rows)
        run_sections.append(f"<h2>Run {run_csv.stem}</h2>\n{cards}")

    index = (f"<h1>pipeline-press demo</h1><ul>{''.join(index_links)}</ul>"
             + "\n".join(run_sections))
    (SITE / "index.html").write_text(page("pipeline-press", index), encoding="utf-8")
    print(f"built {len(index_links)} pages, {len(run_sections)} runs -> {SITE}")


if __name__ == "__main__":
    main()
