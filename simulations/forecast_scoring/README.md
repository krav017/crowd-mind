# forecast_scoring: tests for the forecast scoring script

## Purpose

This folder holds the tests for `tools/score_forecasts.py`. It is not a simulation. It lives here so that `python3 -m pytest simulations -q` covers the forecast machinery too. Owned by the modeler.

The script scores `forecasts/log.csv` and regenerates `forecasts/calibration.md`. The method is in [[05-forecasting-protocol]] and [[write-a-forecast]].

## How to run

```
python3 -m pytest simulations/forecast_scoring -q     # the tests
python3 tools/score_forecasts.py --check              # validate the real log, write nothing
python3 tools/score_forecasts.py                      # score the real log, rewrite the report
python3 tools/score_forecasts.py --today 2027-07-01   # fix the report date
```

Every test builds its own CSV file in a temporary folder. No test reads or writes the real log. There is no randomness, so no seed is needed.

## What the tests fix

| area | checks |
|---|---|
| Brier maths | `(probability - outcome)^2` rounded to 4 places; always saying 0.5 scores 0.25 |
| writing the log | scores filled only on resolved rows; quoted statements and logged probabilities survive; a second run changes nothing |
| counts | logged, open, resolved, overdue; a forecast due on the report date is not overdue |
| bins | ten bins from 0-10% to 90-100%; a bin holds its lower edge, so 0.10 is in 10-20% |
| Murphy decomposition | exact values on a hand-worked case; shown only with 10 or more resolved forecasts |
| empty case | a header-only log and a log with only open forecasts both report "No resolved forecasts yet." |
| validation | duplicate id, bad dates, probability at or outside 0 and 1, resolve_by before date, bad outcome, score without outcome, unquoted comma, wrong header |
| `--check` | exit code 0 on a clean log, 1 on any error or on a stored score that does not match; nothing is written |

## One result worth knowing

The mean Brier score splits into three parts: reliability minus resolution plus uncertainty. The hand-worked test uses ten forecasts: five at 0.80 (four came true) and five at 0.20 (two came true). Mean Brier is 0.22, which beats the 0.25 baseline. Yet the 0.20 bin is badly calibrated: its events happened 40% of the time. A forecaster can beat the baseline and still be miscalibrated. Read the calibration table, not only the mean.

Reproduce: `python3 -m pytest simulations/forecast_scoring -q -k exact_case`

## Limits

- These are tests of arithmetic, not a simulation and not evidence about crowds. A passing suite shows the script computes the score correctly. It says nothing about whether any forecast is good.
- The decomposition uses ten bins. When forecasts inside one bin differ, the three terms do not sum to the mean Brier score exactly. The report prints the leftover as a within-bin term.
- The script has no "void" outcome. The protocol says to mark a void forecast by hand in the report; the script would overwrite that note. Until a void column exists, record voids in the reasoning note for that batch.

## File template

`test_score_forecasts.py`: pytest functions, one behaviour each, temporary files only.

Current count: 1
