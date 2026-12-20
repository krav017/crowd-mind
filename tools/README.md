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

Phase 8 tools (each has tests in `tools/tests/`; run `python3 -m pytest tools simulations -q`):

```
python3 tools/wording_check.py --report work/wording-report   # runs of 7+ words a source note shares with its abstract or open full text
python3 tools/wording_check.py --offline --notes <slug> ...   # re-check notes from the cache
python3 tools/twins.py --slug <source-slug>                   # every statement in the repo tied to one source: run before any fix
python3 tools/twins.py --figure 13.3 | --like "sentence" | --sweep --report work/twins-report
python3 tools/absence_check.py --report work/absence-report   # every "untested / unknown / no study" line paired with studies the repo records
python3 tools/redteam_sample.py --seed N --frac 0.2 --out work/redteam-sample
```

`wording_check.py` caches fetched abstracts and full texts under `${CROWD_MIND_CACHE:-~/.cache/crowd-mind}/`, never in the repo. `validate.py` also flags duplicate YAML keys, warns when a verified file links a file below verified, and counts independent units through `independence_group` and `shares_authors_with`.

Requires Python 3.10+ and PyYAML. `score_forecasts.py` uses the standard library only. Its tests are in `simulations/forecast_scoring/`.

## File template

Python scripts. Shared helpers live in `validate.py`.

Current count: 12
