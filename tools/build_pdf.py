#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = ["markdown>=3.5", "weasyprint>=62"]
# ///
"""Build one PDF per language from the Markdown sources.

    uv run tools/build_pdf.py            # every language -> dist/
    uv run tools/build_pdf.py en de pl   # selected languages

English is read from the repository root, other languages from translations/<code>/.
"""
import html
import json
import sys
from pathlib import Path

import markdown
from weasyprint import HTML

ROOT = Path(__file__).resolve().parents[1]
EDITION = "0.2.1"
PARTS = ["GP-FCC-01.md", "GP-FCC-02.md", "ADOPTION.md", "NATIONAL_ANNEX_TEMPLATE.md", "SITE_PROFILE_CHECKLIST.md"]

CSS = """
@page { size: A4; margin: 22mm 19mm 20mm 19mm;
  @bottom-left { content: string(foot); font: 7.5pt 'Noto Sans', 'DejaVu Sans', sans-serif; color: #5b6b82; }
  @bottom-right { content: counter(page) ' / ' counter(pages); font: 7.5pt 'Noto Sans', 'DejaVu Sans', sans-serif; color: #5b6b82; } }
@page :first { margin-top: 34mm; }
html { font: 9.4pt/1.5 'Noto Sans', 'DejaVu Sans', sans-serif; color: #1c2b40; }
.foot { string-set: foot content(); font-size: 0; line-height: 0; height: 0; color: transparent; }
.cover { page-break-after: always; }
.eyebrow { font-size: 8pt; font-weight: 700; letter-spacing: .16em; text-transform: uppercase; color: #1f4f8a; margin-bottom: 26mm; }
.cover h1 { font-size: 30pt; line-height: 1.12; margin: 0 0 7mm; color: #12233a; border: 0; page-break-before: avoid; }
.cover .sub { font-size: 13pt; line-height: 1.4; color: #33465f; max-width: 140mm; }
.cover .rule { width: 34mm; border-top: 2.2pt solid #12233a; margin: 9mm 0; }
.cover .status, .notice { background: #eef2f7; border-left: 3pt solid #1f4f8a; padding: 4mm 5mm; margin: 6mm 0; font-size: 8.6pt; }
.cover .small { font-size: 8pt; color: #5b6b82; margin-top: 8mm; }
h1 { font-size: 18pt; line-height: 1.2; color: #12233a; page-break-before: always; margin: 0 0 4mm; }
h2 { font-size: 12.5pt; color: #12233a; margin: 7mm 0 2mm; page-break-after: avoid; }
h3 { font-size: 10.5pt; color: #12233a; margin: 5mm 0 1.5mm; page-break-after: avoid; }
p { margin: 0 0 2.6mm; text-align: left; hyphens: auto; }
table { border-collapse: collapse; width: 100%; margin: 3mm 0 4mm; font-size: 8.3pt; }
th, td { border: .5pt solid #c3cddb; padding: 1.6mm 2mm; vertical-align: top; text-align: left; }
th { background: #eef2f7; }
code { font: 8.2pt 'DejaVu Sans Mono', monospace; background: #f1f4f8; padding: 0 .8mm; overflow-wrap: anywhere; }
pre { background: #f1f4f8; padding: 3mm; font-size: 8pt; white-space: pre-wrap; }
pre code { background: none; padding: 0; }
a { color: #1f4f8a; text-decoration: none; overflow-wrap: anywhere; }
li { margin-bottom: 1mm; }
"""


def render(lang: str) -> Path:
    src = ROOT if lang == "en" else ROOT / "translations" / lang
    strings = json.loads((src / "strings.json").read_text(encoding="utf-8"))
    e = lambda key: html.escape(strings[key])
    body = [
        f'<div class="foot">GP-FCC {EDITION} · {e("language_name")}</div>',
        '<section class="cover">',
        f'<div class="eyebrow">{e("eyebrow")}</div>',
        "<h1>Flexible<br>Connection Control</h1>",
        f'<div class="sub">{e("subtitle")}</div><div class="rule"></div>',
        f'<p><b>GP-FCC 01 + GP-FCC 02</b><br>{e("edition_line")}</p>',
        f'<div class="status"><b>{e("status_title")}</b><br>{e("status_text")}</div>',
    ]
    if lang != "en":
        body.append(f'<div class="status"><b>{e("translation_title")}</b><br>{e("translation_notice")}</div>')
    body.append('<p class="small">© 2026 GridPass contributors · CC BY 4.0<br>gridpass.co/standards · github.com/gridpass/standards</p></section>')
    md = markdown.Markdown(extensions=["tables", "fenced_code", "sane_lists"])
    for part in PARTS:
        body.append(md.reset().convert((src / part).read_text(encoding="utf-8")))
    doc = f'<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><title>GP-FCC {EDITION} ({lang})</title><style>{CSS}</style></head><body>{"".join(body)}</body></html>'
    out = ROOT / "dist" / f"GP-FCC-v{EDITION}-{lang}.pdf"
    out.parent.mkdir(exist_ok=True)
    HTML(string=doc, base_url=str(src)).write_pdf(out)
    return out


if __name__ == "__main__":
    langs = sys.argv[1:] or ["en"] + sorted(p.name for p in (ROOT / "translations").iterdir() if p.is_dir())
    for lang in langs:
        print(render(lang).relative_to(ROOT))
