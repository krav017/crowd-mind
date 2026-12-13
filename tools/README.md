# tools

## Purpose

`validate.py` checks the tree, frontmatter, links, required fields and grade rules. `build_index.py` regenerates INDEX, LEDGER, BIBLIOGRAPHY, CASES, GLOSSARY and README counts. `stats.py` prints counts for PROGRESS.md. `score_forecasts.py` checks `forecasts/log.csv`, fills the Brier score of resolved rows and regenerates `forecasts/calibration.md`.

```
python3 tools/build_index.py
python3 tools/validate.py
python3 tools/stats.py
python3 tools/score_forecasts.py                     # score the log, rewrite the calibration report
python3 tools/score_forecasts.py --check             # validate the log only, exit 1 on error
python3 tools/score_forecasts.py --today 2027-07-01  # fix the report date used for the overdue count
```

Requires Python 3.10+ and PyYAML. `score_forecasts.py` uses the standard library only. Its tests are in `simulations/forecast_scoring/`.

## File template

Python scripts. Shared helpers live in `validate.py`.

Current count: 4
