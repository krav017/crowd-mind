#!/usr/bin/env python3
"""Score the forecast log and regenerate the calibration report.

Reads forecasts/log.csv, checks every row, fills the Brier score of each
resolved row, writes the CSV back and rewrites forecasts/calibration.md.

    python3 tools/score_forecasts.py                    # score and report
    python3 tools/score_forecasts.py --today 2027-07-01 # fix "today" for the overdue count
    python3 tools/score_forecasts.py --check            # validate only, exit 1 on error

Brier score of one forecast: (probability - outcome)^2, rounded to 4 places.
Standard library only. No network calls.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import io
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_LOG = ROOT / "forecasts" / "log.csv"
DEFAULT_REPORT = ROOT / "forecasts" / "calibration.md"

HEADER = ["id", "date", "statement", "probability", "resolve_by", "outcome", "brier"]
BASELINE = 0.25          # Brier score of always saying 0.5
MIN_FOR_MURPHY = 10      # resolved forecasts needed before the decomposition is shown
N_BINS = 10
ISO_DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


# ---------------------------------------------------------------- maths

def brier(probability: float, outcome: int) -> float:
    """Brier score of one forecast, rounded to 4 places."""
    return round((probability - outcome) ** 2, 4)


def bin_index(probability: float) -> int:
    """Bin 0 is 0-10%, bin 9 is 90-100%. A bin holds its lower edge: 0.10 is in 10-20%."""
    return min(int(round(probability * 1_000_000)) // 100_000, N_BINS - 1)


def bin_label(i: int) -> str:
    return f"{i * 10}-{(i + 1) * 10}%"


def calibration_bins(pairs: list[tuple[float, int]]) -> list[dict]:
    """One dict per bin: label, n, mean forecast, observed frequency (None when empty)."""
    out = []
    for i in range(N_BINS):
        inside = [(p, o) for p, o in pairs if bin_index(p) == i]
        n = len(inside)
        out.append({
            "label": bin_label(i),
            "n": n,
            "mean_forecast": sum(p for p, _ in inside) / n if n else None,
            "observed": sum(o for _, o in inside) / n if n else None,
        })
    return out


def mean_brier(pairs: list[tuple[float, int]]) -> float | None:
    """Mean of the unrounded squared errors. None when nothing is resolved."""
    if not pairs:
        return None
    return sum((p - o) ** 2 for p, o in pairs) / len(pairs)


def murphy(pairs: list[tuple[float, int]]) -> dict | None:
    """Murphy (1973) decomposition over the ten probability bins.

    reliability = (1/N) * sum n_k * (mean forecast_k - observed_k)^2   lower is better
    resolution  = (1/N) * sum n_k * (observed_k - base rate)^2         higher is better
    uncertainty = base rate * (1 - base rate)                          set by the world
    Mean Brier = reliability - resolution + uncertainty + within-bin term.
    The within-bin term is zero when all forecasts in a bin share one value.
    """
    n = len(pairs)
    if n == 0:
        return None
    base = sum(o for _, o in pairs) / n
    rel = res = 0.0
    for b in calibration_bins(pairs):
        if b["n"]:
            rel += b["n"] * (b["mean_forecast"] - b["observed"]) ** 2
            res += b["n"] * (b["observed"] - base) ** 2
    rel /= n
    res /= n
    unc = base * (1 - base)
    return {
        "reliability": rel,
        "resolution": res,
        "uncertainty": unc,
        "base_rate": base,
        "within_bin": mean_brier(pairs) - (rel - res + unc),
    }


# ---------------------------------------------------------------- reading and checking

def parse_date(text: str) -> dt.date | None:
    if not ISO_DATE.match(text):
        return None
    try:
        return dt.date.fromisoformat(text)
    except ValueError:
        return None


def read_log(path: Path) -> tuple[list[dict], list[str]]:
    """Return (rows, errors). Rows are dicts of stripped strings plus a `line` number."""
    path = Path(path)
    if not path.is_file():
        return [], [f"{path}: file not found"]
    text = path.read_text(encoding="utf-8")
    reader = csv.reader(io.StringIO(text, newline=""))
    try:
        header = next(reader)
    except StopIteration:
        return [], [f"{path.name}: empty file, header must be `{','.join(HEADER)}`"]
    if [h.strip() for h in header] != HEADER:
        return [], [f"{path.name}: header must be exactly `{','.join(HEADER)}`"]
    rows, errors = [], []
    for cells in reader:
        line = reader.line_num
        if not any(c.strip() for c in cells):
            continue
        if len(cells) != len(HEADER):
            errors.append(f"line {line}: expected {len(HEADER)} fields, found {len(cells)} "
                          "(quote the statement if it contains a comma)")
            continue
        row = {k: v.strip() for k, v in zip(HEADER, cells)}
        row["line"] = line
        rows.append(row)
    return rows, errors


def validate_rows(rows: list[dict], strict_brier: bool = False) -> list[str]:
    """Check every row. With strict_brier, a stored score must equal the computed one."""
    errors: list[str] = []
    seen: dict[str, int] = {}
    for r in rows:
        where = f"line {r['line']} (id `{r['id']}`)"
        if not r["id"]:
            errors.append(f"line {r['line']}: empty id")
        elif r["id"] in seen:
            errors.append(f"{where}: duplicate id, first used on line {seen[r['id']]}")
        else:
            seen[r["id"]] = r["line"]
        if not r["statement"]:
            errors.append(f"{where}: empty statement")

        made = parse_date(r["date"])
        due = parse_date(r["resolve_by"])
        if made is None:
            errors.append(f"{where}: date `{r['date']}` is not an ISO date (YYYY-MM-DD)")
        if due is None:
            errors.append(f"{where}: resolve_by `{r['resolve_by']}` is not an ISO date (YYYY-MM-DD)")
        if made and due and due < made:
            errors.append(f"{where}: resolve_by {r['resolve_by']} is before date {r['date']}")

        p = None
        try:
            p = float(r["probability"])
        except ValueError:
            errors.append(f"{where}: probability `{r['probability']}` is not a number")
        if p is not None and not (0.0 < p < 1.0):   # also rejects nan
            errors.append(f"{where}: probability {r['probability']} must be strictly between 0 and 1")
            p = None

        if r["outcome"] not in ("", "0", "1"):
            errors.append(f"{where}: outcome `{r['outcome']}` must be empty, 0 or 1")
        elif r["outcome"] == "" and r["brier"] != "":
            errors.append(f"{where}: brier is filled but outcome is empty")
        elif r["brier"] != "":
            try:
                stored = float(r["brier"])
            except ValueError:
                errors.append(f"{where}: brier `{r['brier']}` is not a number")
            else:
                if strict_brier and p is not None and abs(stored - brier(p, int(r["outcome"]))) > 5e-5:
                    errors.append(f"{where}: brier {r['brier']} does not equal "
                                  f"(probability - outcome)^2 = {brier(p, int(r['outcome'])):.4f}")
    return errors


def fill_brier(rows: list[dict]) -> int:
    """Set brier on resolved rows, clear nothing else. Returns the number of cells changed."""
    changed = 0
    for r in rows:
        if r["outcome"] in ("0", "1"):
            value = f"{brier(float(r['probability']), int(r['outcome'])):.4f}"
            if r["brier"] != value:
                r["brier"] = value
                changed += 1
    return changed


def write_log(path: Path, rows: list[dict]) -> None:
    buf = io.StringIO(newline="")
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(HEADER)
    for r in rows:
        w.writerow([r[k] for k in HEADER])
    Path(path).write_text(buf.getvalue(), encoding="utf-8")


def resolved_pairs(rows: list[dict]) -> list[tuple[float, int]]:
    return [(float(r["probability"]), int(r["outcome"])) for r in rows if r["outcome"] in ("0", "1")]


def summarize(rows: list[dict], today: dt.date) -> dict:
    pairs = resolved_pairs(rows)
    open_rows = [r for r in rows if r["outcome"] == ""]
    overdue = [r for r in open_rows if dt.date.fromisoformat(r["resolve_by"]) < today]
    return {
        "logged": len(rows),
        "open": len(open_rows),
        "resolved": len(pairs),
        "overdue": len(overdue),
        "overdue_ids": [r["id"] for r in overdue],
        "mean_brier": mean_brier(pairs),
        "bins": calibration_bins(pairs),
        "murphy": murphy(pairs) if len(pairs) >= MIN_FOR_MURPHY else None,
    }


# ---------------------------------------------------------------- report

def _num(x: float | None, places: int = 4) -> str:
    return "" if x is None else f"{x:.{places}f}"


def render_report(rows: list[dict], today: dt.date) -> str:
    s = summarize(rows, today)
    L = [
        "---",
        "id: calibration",
        "type: note",
        'title: "Forecast calibration report"',
        "status: draft",
        "author_agent: modeler",
        "reviewer_agent:",
        f"last_checked: {today.isoformat()}",
        "---",
        "# Calibration",
        "",
        "Generated by `python3 tools/score_forecasts.py`. Do not edit by hand. "
        "The log is `forecasts/log.csv`. The method is in [[05-forecasting-protocol]].",
        "",
        f"Report date: {today.isoformat()}.",
        "",
        "## Counts",
        "",
        "| measure | count |",
        "|---|---|",
        f"| logged | {s['logged']} |",
        f"| open | {s['open']} |",
        f"| resolved | {s['resolved']} |",
        f"| overdue (resolve_by before the report date, no outcome) | {s['overdue']} |",
        "",
    ]
    if s["overdue_ids"]:
        L += ["Overdue ids: " + ", ".join(f"`{i}`" for i in s["overdue_ids"]) + ". Resolve them from the named source.", ""]

    L += ["## Brier score", ""]
    if s["resolved"] == 0:
        L += [
            "No resolved forecasts yet. There is no score and no calibration to report.",
            "",
            f"The line to beat is {BASELINE:.2f}. That is the Brier score of saying 0.5 every time.",
            "",
        ]
        return "\n".join(L).rstrip("\n") + "\n"

    mb = s["mean_brier"]
    verdict = "better than" if mb < BASELINE else ("equal to" if mb == BASELINE else "worse than")
    L += [
        "| measure | value |",
        "|---|---|",
        f"| mean Brier score over {s['resolved']} resolved forecasts | {mb:.4f} |",
        f"| baseline: always say 0.5 | {BASELINE:.4f} |",
        "",
        f"Lower is better. The record is {verdict} the baseline.",
        "",
    ]
    if s["resolved"] < MIN_FOR_MURPHY:
        L += [f"Only {s['resolved']} forecasts are resolved. Luck dominates a sample this small. Hold the score loosely.", ""]

    L += [
        "## Calibration table",
        "",
        "Resolved forecasts grouped by stated probability. A bin holds its lower edge: 0.10 is in 10-20%.",
        "In a calibrated record the observed frequency is close to the mean forecast in every bin.",
        "",
        "| bin | n | mean forecast | observed frequency |",
        "|---|---|---|---|",
    ]
    for b in s["bins"]:
        L.append(f"| {b['label']} | {b['n']} | {_num(b['mean_forecast'], 3)} | {_num(b['observed'], 3)} |")
    L.append("")

    L += ["## Murphy decomposition", ""]
    m = s["murphy"]
    if m is None:
        L += [f"Not shown. It needs at least {MIN_FOR_MURPHY} resolved forecasts; the log has {s['resolved']}.", ""]
    else:
        L += [
            "Computed over the ten bins above. Mean Brier = reliability - resolution + uncertainty + within-bin term.",
            "",
            "| term | value | reading |",
            "|---|---|---|",
            f"| reliability | {m['reliability']:.4f} | gap between stated and observed frequency; lower is better |",
            f"| resolution | {m['resolution']:.4f} | how far the bins separate events from non-events; higher is better |",
            f"| uncertainty | {m['uncertainty']:.4f} | base rate times one minus base rate; set by the questions |",
            f"| within-bin term | {m['within_bin']:.4f} | spread of forecasts inside a bin; zero when each bin holds one value |",
            "",
            f"Share of resolved statements that came true: {m['base_rate']:.3f}.",
            "",
        ]
    return "\n".join(L).rstrip("\n") + "\n"


# ---------------------------------------------------------------- entry point

def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Score forecasts/log.csv and regenerate forecasts/calibration.md.")
    ap.add_argument("--log", type=Path, default=DEFAULT_LOG, help="path to the forecast log (CSV)")
    ap.add_argument("--report", type=Path, default=DEFAULT_REPORT, help="path of the calibration report to write")
    ap.add_argument("--today", default=None, help="report date as YYYY-MM-DD (default: the system date)")
    ap.add_argument("--check", action="store_true", help="validate only; write nothing; exit 1 on error")
    args = ap.parse_args(argv)

    if args.today is None:
        today = dt.date.today()
    else:
        today = parse_date(args.today)
        if today is None:
            print(f"ERROR --today `{args.today}` is not an ISO date (YYYY-MM-DD)", file=sys.stderr)
            return 1

    rows, errors = read_log(args.log)
    if not errors:
        errors = validate_rows(rows, strict_brier=args.check)
    if errors:
        for e in errors:
            print(f"ERROR {e}", file=sys.stderr)
        print(f"score_forecasts: {len(errors)} error(s). Nothing written.", file=sys.stderr)
        return 1

    s = summarize(rows, today)
    if args.check:
        missing = sum(1 for r in rows if r["outcome"] in ("0", "1") and r["brier"] == "")
        print(f"score_forecasts --check: 0 errors. {s['logged']} logged, {s['open']} open, "
              f"{s['resolved']} resolved, {s['overdue']} overdue, {missing} resolved without a stored score.")
        return 0

    filled = fill_brier(rows)
    write_log(args.log, rows)
    args.report.write_text(render_report(rows, today), encoding="utf-8")
    mb = "none" if s["mean_brier"] is None else f"{s['mean_brier']:.4f}"
    print(f"score_forecasts: {s['logged']} logged, {s['open']} open, {s['resolved']} resolved, "
          f"{s['overdue']} overdue. Brier cells filled: {filled}. Mean Brier: {mb}. Report: {args.report}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
