"""Deterministic tests for tools/score_forecasts.py.

Run: python3 -m pytest simulations/forecast_scoring -q
Every test builds its own CSV in a temporary folder. The real log is never touched.
"""
import csv
import datetime as dt
import os
import sys

import pytest

TOOLS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools")
sys.path.insert(0, os.path.abspath(TOOLS))

import score_forecasts as sf  # noqa: E402

HEADER = "id,date,statement,probability,resolve_by,outcome,brier"
TODAY = "2027-07-01"


def write_log(tmp_path, lines, header=HEADER):
    path = tmp_path / "log.csv"
    path.write_text("\n".join([header, *lines]) + "\n", encoding="utf-8")
    return path


def run(tmp_path, lines, *extra, header=HEADER):
    """Run the script on a temporary log. Returns (exit code, log path, report path)."""
    log = write_log(tmp_path, lines, header)
    report = tmp_path / "calibration.md"
    code = sf.main(["--log", str(log), "--report", str(report), "--today", TODAY, *extra])
    return code, log, report


def read_rows(path):
    with open(path, newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def table_row(report_text, first_cell):
    """Cells of the markdown table row whose first cell is `first_cell`."""
    for line in report_text.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if cells and cells[0] == first_cell:
            return cells
    raise AssertionError(f"no table row starts with {first_cell!r}")


# ---- Brier maths ------------------------------------------------------------

@pytest.mark.parametrize("p, outcome, expected", [
    (0.7, 1, 0.09),
    (0.7, 0, 0.49),
    (0.5, 1, 0.25),
    (0.5, 0, 0.25),
    (0.01, 1, 0.9801),
    (0.99, 1, 0.0001),
    (0.333, 1, 0.4449),   # 0.444889 rounds to 4 places
])
def test_brier_of_one_forecast(p, outcome, expected):
    assert sf.brier(p, outcome) == pytest.approx(expected, abs=1e-12)


def test_always_saying_half_scores_the_baseline():
    pairs = [(0.5, 1), (0.5, 0), (0.5, 0), (0.5, 1), (0.5, 1)]
    assert sf.mean_brier(pairs) == pytest.approx(sf.BASELINE)
    assert sf.BASELINE == 0.25


def test_script_fills_brier_and_leaves_open_rows_empty(tmp_path):
    code, log, _ = run(tmp_path, [
        'F-001,2026-12-13,"A statement, with a comma",0.70,2027-06-30,1,',
        "F-002,2026-12-13,Second statement,0.20,2027-06-30,0,",
        "F-003,2026-12-13,Third statement,0.60,2027-12-31,,",
    ])
    assert code == 0
    rows = read_rows(log)
    assert [r["brier"] for r in rows] == ["0.0900", "0.0400", ""]
    assert rows[0]["statement"] == "A statement, with a comma"   # quoting survives the rewrite
    assert [r["probability"] for r in rows] == ["0.70", "0.20", "0.60"]  # logged numbers untouched
    assert log.read_text(encoding="utf-8").splitlines()[0] == HEADER


def test_wrong_stored_brier_is_overwritten_and_rerun_is_stable(tmp_path):
    code, log, report = run(tmp_path, ["F-001,2026-12-13,S,0.90,2027-01-31,0,0.5"])
    assert code == 0
    assert read_rows(log)[0]["brier"] == "0.8100"
    first_log, first_report = log.read_text(), report.read_text()
    assert sf.main(["--log", str(log), "--report", str(report), "--today", TODAY]) == 0
    assert (log.read_text(), report.read_text()) == (first_log, first_report)


# ---- report: counts, mean, bins --------------------------------------------

def test_report_counts_mean_and_overdue(tmp_path):
    code, _, report = run(tmp_path, [
        "F-001,2026-12-13,S1,0.70,2027-03-31,1,",     # resolved, brier 0.09
        "F-002,2026-12-13,S2,0.20,2027-03-31,1,",     # resolved, brier 0.64
        "F-003,2026-12-13,S3,0.60,2027-06-30,,",      # open and overdue on 2027-07-01
        "F-004,2026-12-13,S4,0.60,2027-07-01,,",      # due today: open, not overdue
        "F-005,2026-12-13,S5,0.60,2027-12-31,,",      # open
    ])
    assert code == 0
    text = report.read_text(encoding="utf-8")
    assert table_row(text, "logged")[1] == "5"
    assert table_row(text, "open")[1] == "3"
    assert table_row(text, "resolved")[1] == "2"
    assert table_row(text, "overdue (resolve_by before the report date, no outcome)")[1] == "1"
    assert "Overdue ids: `F-003`" in text
    assert table_row(text, "mean Brier score over 2 resolved forecasts")[1] == "0.3650"
    assert table_row(text, "baseline: always say 0.5")[1] == "0.2500"
    assert "worse than the baseline" in text
    assert "Not shown. It needs at least 10 resolved forecasts" in text


def test_bin_edges():
    assert sf.bin_index(0.01) == 0
    assert sf.bin_index(0.0999) == 0
    assert sf.bin_index(0.10) == 1      # a bin holds its lower edge
    assert sf.bin_index(0.30) == 3      # 0.3 * 10 is 2.9999... in floating point
    assert sf.bin_index(0.70) == 7
    assert sf.bin_index(0.90) == 9
    assert sf.bin_index(0.99) == 9
    assert [sf.bin_label(i) for i in (0, 5, 9)] == ["0-10%", "50-60%", "90-100%"]


def test_calibration_table_by_bin(tmp_path):
    code, _, report = run(tmp_path, [
        "F-001,2026-12-13,S1,0.72,2027-03-31,1,",
        "F-002,2026-12-13,S2,0.78,2027-03-31,0,",
        "F-003,2026-12-13,S3,0.75,2027-03-31,1,",
        "F-004,2026-12-13,S4,0.05,2027-03-31,0,",
        "F-005,2026-12-13,S5,0.75,2027-12-31,,",      # open rows stay out of the table
    ])
    assert code == 0
    text = report.read_text(encoding="utf-8")
    assert table_row(text, "70-80%") == ["70-80%", "3", "0.750", "0.667"]
    assert table_row(text, "0-10%") == ["0-10%", "1", "0.050", "0.000"]
    assert table_row(text, "50-60%") == ["50-60%", "0", "", ""]
    labels = [sf.bin_label(i) for i in range(10)]
    assert [b["label"] for b in sf.calibration_bins([])] == labels
    assert sum(int(table_row(text, lab)[1]) for lab in labels) == 4


def test_murphy_decomposition_exact_case(tmp_path):
    # Ten forecasts, two distinct values, so the within-bin term is zero and the identity is exact.
    # 0.80 x5 -> 4 came true (observed 0.8). 0.20 x5 -> 2 came true (observed 0.4). Base rate 0.6.
    outcomes_80 = [1, 1, 1, 1, 0]
    outcomes_20 = [1, 1, 0, 0, 0]
    lines = [f"A-{i},2026-12-13,S,0.80,2027-03-31,{o}," for i, o in enumerate(outcomes_80)]
    lines += [f"B-{i},2026-12-13,S,0.20,2027-03-31,{o}," for i, o in enumerate(outcomes_20)]
    pairs = [(0.8, o) for o in outcomes_80] + [(0.2, o) for o in outcomes_20]

    m = sf.murphy(pairs)
    assert m["reliability"] == pytest.approx(0.02)    # (5*0 + 5*(0.2-0.4)^2) / 10
    assert m["resolution"] == pytest.approx(0.04)     # (5*(0.8-0.6)^2 + 5*(0.4-0.6)^2) / 10
    assert m["uncertainty"] == pytest.approx(0.24)    # 0.6 * 0.4
    assert m["within_bin"] == pytest.approx(0.0, abs=1e-12)
    assert sf.mean_brier(pairs) == pytest.approx(0.22)
    assert sf.mean_brier(pairs) == pytest.approx(m["reliability"] - m["resolution"] + m["uncertainty"])

    code, _, report = run(tmp_path, lines)
    assert code == 0
    text = report.read_text(encoding="utf-8")
    assert table_row(text, "reliability")[1] == "0.0200"
    assert table_row(text, "resolution")[1] == "0.0400"
    assert table_row(text, "uncertainty")[1] == "0.2400"
    assert "better than the baseline" in text


def test_murphy_identity_holds_with_spread_inside_bins():
    pairs = [(0.61, 1), (0.69, 0), (0.65, 1), (0.12, 0), (0.18, 1), (0.95, 1),
             (0.91, 1), (0.33, 0), (0.37, 0), (0.55, 1), (0.52, 0), (0.07, 0)]
    m = sf.murphy(pairs)
    rebuilt = m["reliability"] - m["resolution"] + m["uncertainty"] + m["within_bin"]
    assert rebuilt == pytest.approx(sf.mean_brier(pairs))
    assert m["within_bin"] != pytest.approx(0.0, abs=1e-6)


# ---- the empty case ---------------------------------------------------------

def test_header_only_log_says_nothing_is_resolved(tmp_path):
    code, log, report = run(tmp_path, [])
    assert code == 0
    text = report.read_text(encoding="utf-8")
    assert "No resolved forecasts yet." in text
    assert table_row(text, "logged")[1] == "0"
    assert "0.25" in text
    assert "## Calibration table" not in text
    assert log.read_text(encoding="utf-8") == HEADER + "\n"


def test_open_forecasts_only_says_nothing_is_resolved(tmp_path):
    code, log, report = run(tmp_path, ["F-001,2026-12-13,S1,0.40,2027-12-31,,"])
    assert code == 0
    text = report.read_text(encoding="utf-8")
    assert "No resolved forecasts yet." in text
    assert table_row(text, "open")[1] == "1"
    assert table_row(text, "overdue (resolve_by before the report date, no outcome)")[1] == "0"
    assert read_rows(log)[0]["brier"] == ""
    assert sf.mean_brier([]) is None and sf.murphy([]) is None


# ---- validation -------------------------------------------------------------

GOOD = "F-001,2026-12-13,S1,0.40,2027-12-31,,"


@pytest.mark.parametrize("lines, fragment", [
    ([GOOD, "F-001,2026-12-13,S2,0.40,2027-12-31,,"], "duplicate id"),
    (["F-002,13/12/2026,S,0.40,2027-12-31,,"], "is not an ISO date"),
    (["F-002,2026-12-13,S,0.40,2027-02-30,,"], "is not an ISO date"),
    (["F-002,2026-12-13,S,0,2027-12-31,,"], "strictly between 0 and 1"),
    (["F-002,2026-12-13,S,1,2027-12-31,,"], "strictly between 0 and 1"),
    (["F-002,2026-12-13,S,1.2,2027-12-31,,"], "strictly between 0 and 1"),
    (["F-002,2026-12-13,S,70%,2027-12-31,,"], "is not a number"),
    (["F-002,2026-12-13,S,nan,2027-12-31,,"], "strictly between 0 and 1"),
    (["F-002,2026-12-13,S,0.40,2026-12-12,,"], "is before date"),
    (["F-002,2026-12-13,S,0.40,2027-12-31,yes,"], "must be empty, 0 or 1"),
    (["F-002,2026-12-13,S,0.40,2027-12-31,0.5,"], "must be empty, 0 or 1"),
    (["F-002,2026-12-13,S,0.40,2027-12-31,,0.16"], "brier is filled but outcome is empty"),
    (["F-002,2026-12-13,A statement, with a bare comma,0.40,2027-12-31,,"], "expected 7 fields"),
    ([",2026-12-13,S,0.40,2027-12-31,,"], "empty id"),
])
def test_validation_errors_stop_the_run(tmp_path, capsys, lines, fragment):
    log = write_log(tmp_path, lines)
    before = log.read_text(encoding="utf-8")
    report = tmp_path / "calibration.md"
    code = sf.main(["--log", str(log), "--report", str(report), "--today", TODAY])
    assert code == 1
    assert fragment in capsys.readouterr().err
    assert log.read_text(encoding="utf-8") == before   # a bad log is never rewritten
    assert not report.exists()


def test_wrong_header_is_an_error(tmp_path, capsys):
    code, _, report = run(tmp_path, [GOOD], header="id,date,statement,prob,resolve_by,outcome,brier")
    assert code == 1
    assert "header must be exactly" in capsys.readouterr().err
    assert not report.exists()


def test_same_day_resolve_by_is_allowed(tmp_path):
    code, _, _ = run(tmp_path, ["F-001,2026-12-13,S,0.40,2026-12-13,,"])
    assert code == 0


def test_check_mode_validates_and_writes_nothing(tmp_path, capsys):
    log = write_log(tmp_path, ["F-001,2026-12-13,S,0.70,2027-03-31,1,", GOOD.replace("F-001", "F-002")])
    before = log.read_text(encoding="utf-8")
    report = tmp_path / "calibration.md"
    assert sf.main(["--log", str(log), "--report", str(report), "--today", TODAY, "--check"]) == 0
    assert "0 errors" in capsys.readouterr().out
    assert log.read_text(encoding="utf-8") == before
    assert not report.exists()


def test_check_mode_exits_1_on_bad_row_and_on_wrong_stored_score(tmp_path):
    bad = write_log(tmp_path, ["F-001,2026-12-13,S,1.5,2027-03-31,,"])
    assert sf.main(["--log", str(bad), "--today", TODAY, "--check"]) == 1
    wrong = write_log(tmp_path, ["F-001,2026-12-13,S,0.70,2027-03-31,1,0.5000"])
    assert sf.main(["--log", str(wrong), "--today", TODAY, "--check"]) == 1
    right = write_log(tmp_path, ["F-001,2026-12-13,S,0.70,2027-03-31,1,0.0900"])
    assert sf.main(["--log", str(right), "--today", TODAY, "--check"]) == 0


def test_bad_today_argument_is_an_error(tmp_path):
    log = write_log(tmp_path, [GOOD])
    assert sf.main(["--log", str(log), "--report", str(tmp_path / "c.md"), "--today", "tomorrow"]) == 1


def test_overdue_depends_on_today():
    rows = [{"id": "F-1", "date": "2026-12-13", "statement": "S", "probability": "0.4",
             "resolve_by": "2027-06-30", "outcome": "", "brier": "", "line": 2}]
    assert sf.summarize(rows, dt.date(2027, 6, 30))["overdue"] == 0
    assert sf.summarize(rows, dt.date(2027, 7, 1))["overdue"] == 1
