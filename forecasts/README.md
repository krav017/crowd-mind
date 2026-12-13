# forecasts: the scoreboard

## Purpose

`log.csv` holds every forecast: `id, date, statement, probability, resolve_by, outcome, brier`. `outcome` is 1, 0 or empty. `brier` is `(probability - outcome)^2`. `calibration.md` reports calibration over resolved forecasts. No forecast is edited after logging, except to fill `outcome` and `brier`.

## File template

One CSV row per forecast. Statements must be binary, dated and checkable from public records.

Current count: 3
