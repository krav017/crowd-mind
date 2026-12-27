#!/usr/bin/env python3
"""Regenerate "## Cards that depend on it" for the 14 notes written 2026-12-27 from the links in the repo.
Navigation only (DECISIONS 2026-12-27): it says nothing about a source, so it needs no second key."""
import re, sys
from pathlib import Path
SLUGS = """dang-2025-revisiting-ego-depletion crabtree-2026-peaceful-resistance-evidence chenoweth-2026-evidence-surprisingly-strong
dworschak-2023-civil-resistance-streetlight eisenberg-2013-roommate-mental-health-contagion yakusheva-2011-freshman-15-peer-effects
frijters-2019-roommate-health-outcomes van-woerden-2020-roommate-bmi sun-2025-prebunking-ipd-network-meta den-elzen-2026-bad-news-youth
haroon-2023-youtube-audit horta-ribeiro-2020-youtube-radicalization goetzmann-2026-bubbles-booms-crashes tannenberg-2021-autocratic-bias""".split()
GROUPS = [("cards", "map"), ("claims", "ledger/claims"), ("cases", "cases"), ("frontier files", "frontier"),
          ("manuals", "applications"), ("reasoning files and playbooks", "mind"), ("methods guides", "methods"),
          ("exam files", "exams"), ("synthesis", "synthesis"), ("source notes", "library")]
SKIP = {"README.md", "BIBLIOGRAPHY.md", "LEDGER.md", "CASES.md", "INDEX.md", "changelog.md"}
date = sys.argv[1]
for slug in SLUGS:
    path = next(Path("library").glob(f"*/{slug}.md"))
    parts = []
    for label, folder in GROUPS:
        hits = sorted(p.stem for p in Path(folder).rglob("*.md")
                      if p.name not in SKIP and p.stem != slug and f"[[{slug}]]" in p.read_text(encoding="utf-8").split("\n---", 1)[-1])
        if hits:
            parts.append(f"{label} " + ", ".join(f"[[{h}]]" for h in hits))
    text = path.read_text(encoding="utf-8")
    head, _, _ = text.partition("## Cards that depend on it")
    body = (f"Cited, as of {date}, by: " + "; ".join(parts) + ".") if parts else f"None yet (checked {date})."
    path.write_text(head + "## Cards that depend on it\n" + body + "\n", encoding="utf-8")
    print(slug, len(parts))
