#!/usr/bin/env python3
"""Print counts by type and status, for PROGRESS.md and README.md.

Usage: python3 tools/stats.py            # Markdown table
       python3 tools/stats.py --json     # machine-readable

Counting rules:
  - A note takes the status in its own frontmatter; no status counts as draft.
  - An exam question (`### Q<number>` heading) takes the status of the exam file
    that holds it. An application row takes the status of its manual.
  - An application row is one data row of a Markdown table in the body of a file
    under applications/: a table line after the header line and the `|---|` line.
    The "Out of scope: how to detect it" tables count too.
  - A simulation is a folder simulations/<name>/ that holds both `<name>.py` and
    `test_<name>.py`. Its status is the `status` field in the frontmatter of the
    folder README. `simulations/forecast_scoring/` holds only the tests of
    `tools/score_forecasts.py`, so it is not a simulation.
  - `synthesis` is `synthesis/unified-model.md`, with that file's status.
"""
from __future__ import annotations

import csv
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import validate as V  # noqa: E402
from validate import BRANCHES, FENCE_RE, Note, load_notes, parse  # noqa: E402

# Target "-" means the build brief sets no number for the type.
TARGETS = {
    "model-card": 80, "source-note (core-50 + bench)": 66, "source-note (frontier-2020s)": 60,
    "claim": 60, "case": 40, "mind file": 9, "playbook": 12, "frontier file": "-",
    "methods guide": 6, "application manual": 3, "application row": "-",
    "exam question": 100, "simulation": 3, "synthesis": 1,
}
# Free-form note types, by folder. Only files directly in the folder or below it; READMEs excluded.
FOLDER_TYPES = {"mind file": "mind/", "frontier file": "frontier/", "methods guide": "methods/",
                "application manual": "applications/"}

QUESTION_RE = re.compile(r"^###\s+(Q\d+)\b[ \t]*(.*)$", re.M)
TABLE_SEP_RE = re.compile(r"^\|?\s*:?-{3,}:?\s*(\|\s*:?-{3,}:?\s*)*\|?\s*$")


def status_of(n: Note) -> str:
    s = n.meta.get("status")
    return s if s in V.STATUSES else "draft"


def exam_questions(n: Note) -> list[dict]:
    """Every `### Q<number>` heading in an exam file, in file order."""
    return [{"id": m.group(1), "label": m.group(2).strip()}
            for m in QUESTION_RE.finditer(FENCE_RE.sub("", n.body))]


def application_rows(n: Note) -> list[dict]:
    """Every data row of every Markdown table in the body: `t<table>-r<row>`, numbered
    from 1 in file order. The header line and the `|---|` line are not rows."""
    rows: list[dict] = []
    section = ""
    lines = FENCE_RE.sub("", n.body).splitlines()
    table = 0
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        if line.startswith("## "):
            section = line[3:].strip()
        if line.startswith("|") and i + 1 < len(lines) and TABLE_SEP_RE.match(lines[i + 1].strip()):
            table += 1
            i += 2
            r = 0
            while i < len(lines) and lines[i].strip().startswith("|"):
                r += 1
                first = lines[i].strip().strip("|").split("|")[0].strip()
                rows.append({"id": f"t{table:02d}-r{r:02d}", "section": section, "label": first[:80]})
                i += 1
            continue
        i += 1
    return rows


def simulation_folders() -> list[Path]:
    """Folders simulations/<name>/ with a `<name>.py` entry point and `test_<name>.py`."""
    base = V.ROOT / "simulations"
    if not base.is_dir():
        return []
    return [d for d in sorted(base.iterdir())
            if d.is_dir() and (d / f"{d.name}.py").is_file() and (d / f"test_{d.name}.py").is_file()]


def simulation_status(folder: Path) -> str:
    readme = folder / "README.md"
    return status_of(parse(readme)) if readme.is_file() else "draft"


def collect() -> dict:
    root = V.ROOT
    notes = [n for n in load_notes() if n.path.name != "README.md" and not n.rel.startswith(".claude/")]
    by: dict[str, Counter] = defaultdict(Counter)

    def add(t: str, status: str, k: int = 1) -> None:
        by[t][status] += k
        by[t]["total"] += k

    for n in notes:
        t = n.expected_type
        if t == "source-note":
            t = "source-note (frontier-2020s)" if "/frontier-2020s/" in n.rel else "source-note (core-50 + bench)"
            if n.meta.get("verified") is True:
                by[t]["source_confirmed"] += 1
        if not t:
            t = next((name for name, prefix in FOLDER_TYPES.items() if n.rel.startswith(prefix)), None)
        if t:
            add(t, status_of(n))
        if n.rel.startswith("exams/"):
            k = len(exam_questions(n))
            if k:
                add("exam question", status_of(n), k)
                by["exam question"]["files"] += 1
        if n.rel.startswith("applications/"):
            k = len(application_rows(n))
            if k:
                add("application row", status_of(n), k)
    for d in simulation_folders():
        add("simulation", simulation_status(d))
    synth = root / "synthesis/unified-model.md"
    if synth.is_file():
        add("synthesis", status_of(parse(synth)))

    out = {t: dict(by.get(t, {"total": 0})) for t in TARGETS}
    out["cards_per_branch"] = {b: sum(1 for n in notes if n.rel.startswith(f"map/{b}/")) for b in BRANCHES}
    out["grades"] = dict(Counter(n.meta.get("grade") for n in notes if n.expected_type == "claim"))
    out["simulations"] = {d.name: simulation_status(d) for d in simulation_folders()}
    log = root / "forecasts/log.csv"
    rows = list(csv.DictReader(log.open(encoding="utf-8"))) if log.is_file() else []
    out["forecasts"] = {"total": len(rows), "resolved": sum(1 for r in rows if (r.get("outcome") or "").strip() != "")}
    return out


def render(s: dict) -> str:
    out = ["| type | total | draft | reviewed | verified | target |", "|---|---|---|---|---|---|"]
    for t, target in TARGETS.items():
        c = s.get(t, {})
        out.append(f"| {t} | {c.get('total', 0)} | {c.get('draft', 0)} | {c.get('reviewed', 0)} "
                   f"| {c.get('verified', 0)} | {target} |")
    for t in ("source-note (core-50 + bench)", "source-note (frontier-2020s)"):
        out.append(f"\n{t}: {s.get(t, {}).get('source_confirmed', 0)} with the source itself confirmed (`verified: true`).")
    out.append("\nExam questions and application rows take the status of the file that holds them "
               f"({s.get('exam question', {}).get('files', 0)} exam files, "
               f"{s.get('application manual', {}).get('total', 0)} manuals).")
    out.append("Simulations: " + (", ".join(f"{k}: {v}" for k, v in s["simulations"].items()) or "none")
               + " (status from each simulation README).")
    out.append("Cards per branch: " + ", ".join(f"{b.split('-')[0]}: {n}" for b, n in s["cards_per_branch"].items()))
    out.append("Claim grades: " + (", ".join(f"{g}: {n}" for g, n in sorted(s["grades"].items(), key=lambda x: str(x[0]))) or "none"))
    out.append(f"Forecasts: {s['forecasts']['total']} logged, {s['forecasts']['resolved']} resolved")
    return "\n".join(out)


def main() -> int:
    s = collect()
    if "--json" in sys.argv:
        print(json.dumps(s, indent=2, default=str))
        return 0
    print(render(s))
    return 0


if __name__ == "__main__":
    sys.exit(main())
