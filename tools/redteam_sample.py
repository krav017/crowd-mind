#!/usr/bin/env python3
"""Draw the full-repo red-team sample.

Usage: python3 tools/redteam_sample.py --seed N [--frac 0.2] [--out PATH] [--date YYYY-MM-DD]

Units:
  - one file is one unit for: model-card, claim, source-note, case, frontier
    (frontier/*.md), mind (mind/00-08), playbook, methods and synthesis;
  - application-row: one data row of a Markdown table in the body of a file under
    applications/ (a table line after the header line and the `|---|` line; the
    "Out of scope" tables count). Row id `t<table>-r<row>`, numbered from 1 in file order;
  - exam-question: one `### Q<number>` heading in a file under exams/. Id `Q<number>`.
  READMEs and generated files hold no units.

Draw: for each type, the units are sorted by (path, position in the file) and
`ceil(frac * n)` of them are taken with `random.Random(seed).sample`. A fresh
generator is made for each type, so adding a unit to one type never changes the
draw of another. `frontier/review.md` and `synthesis/unified-model.md` are always
included: they are taken out of their type's list before the draw and added on top.
The same seed, fraction and repository state always give the same sample.

Output: Markdown to stdout, or with `--out PATH` the files PATH.md and PATH.json
(a `.md` or `.json` suffix on PATH is dropped). Both start with date, command
line and counts.
"""
from __future__ import annotations

import argparse
import datetime
import json
import math
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import validate as V  # noqa: E402
from validate import load_notes  # noqa: E402
from stats import application_rows, exam_questions  # noqa: E402

TYPES = ["model-card", "claim", "source-note", "case", "frontier", "mind", "playbook",
         "methods", "synthesis", "application-row", "exam-question"]
ALWAYS = ["frontier/review.md", "synthesis/unified-model.md"]
FOLDER_TYPES = {"frontier/": "frontier", "mind/": "mind", "methods/": "methods", "synthesis/": "synthesis"}


def all_units() -> dict[str, list[dict]]:
    """Every unit in the repository, by type, each list sorted by (path, position)."""
    units: dict[str, list[dict]] = {t: [] for t in TYPES}
    for n in sorted(load_notes(), key=lambda x: x.rel):
        rel = n.rel
        if n.path.name == "README.md" or rel.startswith(".claude/"):
            continue
        t = n.expected_type or next((name for prefix, name in FOLDER_TYPES.items() if rel.startswith(prefix)), None)
        if t:
            units[t].append({"type": t, "path": rel, "id": None})
        elif rel.startswith("applications/"):
            for r in application_rows(n):
                units["application-row"].append({"type": "application-row", "path": rel, "id": r["id"],
                                                 "section": r["section"], "label": r["label"]})
        elif rel.startswith("exams/"):
            for q in exam_questions(n):
                units["exam-question"].append({"type": "exam-question", "path": rel, "id": q["id"]})
    return units


def draw(seed: int, frac: float, always: list[str] | None = None) -> dict:
    """The sample for a seed and fraction: {"counts": {type: {...}}, "sample": [unit, ...]}."""
    if not 0 < frac <= 1:
        raise ValueError("frac must be above 0 and at most 1")
    always = ALWAYS if always is None else always
    units = all_units()
    counts: dict[str, dict] = {}
    sample: list[dict] = []
    for t in TYPES:
        pool = [u for u in units[t] if not (u["id"] is None and u["path"] in always)]
        forced = [u for u in units[t] if u["id"] is None and u["path"] in always]
        k = math.ceil(frac * len(pool) - 1e-9)
        picked = random.Random(seed).sample(pool, k)
        order = {id(u): i for i, u in enumerate(pool)}
        picked.sort(key=lambda u: order[id(u)])
        for u in forced:
            sample.append({**u, "forced": True})
        for u in picked:
            sample.append({**u, "forced": False})
        counts[t] = {"units": len(units[t]), "drawn": k, "forced": len(forced), "sampled": k + len(forced)}
    present = {u["path"] for us in units.values() for u in us if u["id"] is None}
    missing = [p for p in always if p not in present]
    return {"counts": counts, "sample": sample, "always_missing": missing}


def render_md(result: dict, header: dict) -> str:
    c = result["counts"]
    total_units = sum(v["units"] for v in c.values())
    total = len(result["sample"])
    out = ["# Red-team sample", "",
           f"Date: {header['date']}", f"Command: `{header['command']}`",
           f"Seed: {header['seed']}. Fraction: {header['frac']}. "
           f"Units in the repository: {total_units}. Units sampled: {total}.", ""]
    if result["always_missing"]:
        out += ["Always-included files that do not exist yet: "
                + ", ".join(f"`{p}`" for p in result["always_missing"]) + ".", ""]
    out += ["| type | units | drawn | always included | sampled |", "|---|---|---|---|---|"]
    for t in TYPES:
        v = c[t]
        out.append(f"| {t} | {v['units']} | {v['drawn']} | {v['forced']} | {v['sampled']} |")
    out.append(f"| total | {total_units} | {sum(v['drawn'] for v in c.values())} "
               f"| {sum(v['forced'] for v in c.values())} | {total} |")
    for t in TYPES:
        rows = [u for u in result["sample"] if u["type"] == t]
        if not rows:
            continue
        out += ["", f"## {t} ({len(rows)})", ""]
        for u in rows:
            line = f"- `{u['path']}`"
            if u["id"]:
                line += f" {u['id']}"
            if u.get("label"):
                line += f": {u['label']}"
            if u["forced"]:
                line += " (always included)"
            out.append(line)
    return "\n".join(out) + "\n"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Draw the full-repo red-team sample.")
    ap.add_argument("--seed", type=int, required=True)
    ap.add_argument("--frac", type=float, default=0.2)
    ap.add_argument("--out", help="base path; writes PATH.md and PATH.json")
    ap.add_argument("--date", default=datetime.date.today().isoformat(), help="report date (default: today)")
    args = ap.parse_args(argv)

    result = draw(args.seed, args.frac)
    argv_shown = sys.argv[1:] if argv is None else argv
    header = {"date": args.date, "command": "python3 tools/redteam_sample.py " + " ".join(argv_shown),
              "seed": args.seed, "frac": args.frac}
    md = render_md(result, header)
    if not args.out:
        sys.stdout.write(md)
        return 0
    base = Path(args.out)
    if base.suffix in (".md", ".json"):
        base = base.with_suffix("")
    base.parent.mkdir(parents=True, exist_ok=True)
    base.with_name(base.name + ".md").write_text(md, encoding="utf-8")
    base.with_name(base.name + ".json").write_text(
        json.dumps({**header, **result}, indent=2) + "\n", encoding="utf-8")
    total = len(result["sample"])
    print(f"redteam_sample: {total} units sampled of {sum(v['units'] for v in result['counts'].values())}; "
          f"wrote {base.name}.md and {base.name}.json in {base.parent}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
