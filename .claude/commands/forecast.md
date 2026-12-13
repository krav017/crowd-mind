---
description: Log a calibrated, dated, checkable forecast
---

Produce and log a forecast about: $ARGUMENTS

1. Follow `mind/05-forecasting-protocol.md` and `mind/playbooks/write-a-forecast.md`: base rate first, then case specifics, then a probability.
2. Write a binary statement that a stranger could resolve from public records, with a `resolve_by` date.
3. Append one row to `forecasts/log.csv`: `id,date,statement,probability,resolve_by,outcome,brier`. Leave `outcome` and `brier` empty. Never edit an old row except to resolve it.
4. Show the reasoning: reference class, base rate, adjustments, and what evidence would move the number.
5. No buy or sell instructions.
