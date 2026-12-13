#!/usr/bin/env python3
"""Print counts by type and status, for PROGRESS.md and README.md.

Usage: python3 tools/stats.py            # Markdown table
       python3 tools/stats.py --json     # machine-readable
"""
from __future__ import annotations

import csv
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from validate import ROOT, BRANCHES, load_notes  # noqa: E402

TARGETS = {"model-card": 80, "source-note (core-50 + bench)": 66, "source-note (frontier-2020s)": 60,
           "claim": 60, "case": 40, "playbook": 12, "simulation": 3, "exam question": 100, "synthesis": 1}


def collect() -> dict:
    notes = [n for n in load_notes() if n.path.name != "README.md" and not n.rel.startswith(".claude/")]
    by: dict[str, Counter] = defaultdict(Counter)
    for n in notes:
        t = n.expected_type
        if not t:
            continue
        if t == "source-note":
            t = "source-note (frontier-2020s)" if "/frontier-2020s/" in n.rel else "source-note (core-50 + bench)"
        by[t][n.meta.get("status") or "draft"] += 1
        by[t]["total"] += 1
        if n.expected_type == "source-note" and n.meta.get("verified") is True:
            by[t]["source_confirmed"] += 1
    out = {k: dict(v) for k, v in by.items()}
    out["cards_per_branch"] = {b: sum(1 for n in notes if n.rel.startswith(f"map/{b}/")) for b in BRANCHES}
    out["grades"] = dict(Counter(n.meta.get("grade") for n in notes if n.expected_type == "claim"))
    out["simulation"] = {"total": sum(1 for d in (ROOT / "simulations").iterdir()
                                      if d.is_dir() and any(d.glob("test_*.py")) or (d.is_dir() and any(d.glob("tests/test_*.py"))))}
    q = 0
    for p in (ROOT / "exams").glob("*.md"):
        if p.name != "README.md":
            q += len(re.findall(r"^###\s+Q\d+", p.read_text(encoding="utf-8"), re.M))
    out["exam question"] = {"total": q}
    out["synthesis"] = {"total": int((ROOT / "synthesis/unified-model.md").is_file())}
    log = ROOT / "forecasts/log.csv"
    rows = list(csv.DictReader(log.open(encoding="utf-8"))) if log.is_file() else []
    out["forecasts"] = {"total": len(rows), "resolved": sum(1 for r in rows if (r.get("outcome") or "").strip() != "")}
    return out


def main() -> int:
    s = collect()
    if "--json" in sys.argv:
        print(json.dumps(s, indent=2, default=str))
        return 0
    print("| type | total | draft | reviewed | verified | target |")
    print("|---|---|---|---|---|---|")
    for t, target in TARGETS.items():
        c = s.get(t, {})
        print(f"| {t} | {c.get('total', 0)} | {c.get('draft', 0)} | {c.get('reviewed', 0)} | {c.get('verified', 0)} | {target} |")
    for t in ("source-note (core-50 + bench)", "source-note (frontier-2020s)"):
        print(f"\n{t}: {s.get(t, {}).get('source_confirmed', 0)} with the source itself confirmed (`verified: true`).")
    print("\nCards per branch: " + ", ".join(f"{b.split('-')[0]}: {n}" for b, n in s["cards_per_branch"].items()))
    print("Claim grades: " + (", ".join(f"{g}: {n}" for g, n in sorted(s["grades"].items(), key=lambda x: str(x[0]))) or "none"))
    print(f"Forecasts: {s['forecasts']['total']} logged, {s['forecasts']['resolved']} resolved")
    return 0


if __name__ == "__main__":
    sys.exit(main())
