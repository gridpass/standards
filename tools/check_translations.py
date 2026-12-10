#!/usr/bin/env python3
"""Check that every translation has the same structure as the English source.

A translation may change words. It may not change requirement IDs, numbers,
field names, machine tokens, links, headings or table rows. Exit 1 on any difference.

    python tools/check_translations.py [lang ...]
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FILES = ["README.md", "GP-FCC-01.md", "GP-FCC-02.md", "ADOPTION.md", "NATIONAL_ANNEX_TEMPLATE.md", "SITE_PROFILE_CHECKLIST.md"]
LANGS = "bg cs da de el es et fi fr ga hr hu it lt lv mt nl pl pt ro sk sl sv".split()
TOKENS = r"\b(?:PASS|FAIL|BLOCKED|UNVERIFIED|COMPLIANT|NON_COMPLIANT|ENFORCING|FALLBACK|INHIBITED|PROTECTIVE_REQUESTED|VERIFIED|OPEN|REJECTED|LAB|SITE|S1|L[0-3]|P0[1-7])\b"
CHECKS = {
    "requirement IDs": r"\b(?:FCC|NA)-\d+\b",
    "numbers": r"\d+",
    "code spans": r"`[^`\n]+`",
    "machine tokens": TOKENS,
    "links": r"\]\((?:https?://)[^)\s]+\)",
    "headings": r"(?m)^#{1,4} ",
    "table rows": r"(?m)^\|",
}


def diff(name: str, src: str, dst: str) -> list[str]:
    out = []
    for label, pattern in CHECKS.items():
        a, b = Counter(re.findall(pattern, src)), Counter(re.findall(pattern, dst))
        if a != b:
            missing, extra = dict(a - b), dict(b - a)
            out.append(f"{name}: {label}: missing {missing or '-'} extra {extra or '-'}")
    return out


def main() -> int:
    langs = sys.argv[1:] or LANGS
    problems = []
    en_strings = json.loads((ROOT / "strings.json").read_text(encoding="utf-8"))
    for lang in langs:
        base = ROOT / "translations" / lang
        for name in FILES:
            target = base / name
            if not target.exists():
                problems.append(f"{lang}/{name}: missing")
                continue
            # the translation notice at the top of each translated file is not in the source
            dst = re.sub(r"(?s)\A> .*?\n\n", "", target.read_text(encoding="utf-8"), count=1)
            problems += [f"{lang}/{p}" for p in diff(name, (ROOT / name).read_text(encoding="utf-8"), dst)]
        strings = base / "strings.json"
        if not strings.exists() or set(json.loads(strings.read_text(encoding="utf-8"))) != set(en_strings):
            problems.append(f"{lang}/strings.json: missing or keys differ from English")
    print("\n".join(problems) if problems else f"{len(langs)} translations match the English structure")
    return bool(problems)


if __name__ == "__main__":
    sys.exit(main())
