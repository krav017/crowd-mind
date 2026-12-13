---
id: write-a-forecast
type: playbook
title: "Write a forecast"
status: draft
author_agent: theorist
reviewer_agent:
last_checked: 2026-12-13
---
# Write a forecast

## When to use

Use this whenever you make a claim about what a crowd will do. An explanation that cannot produce a forecast has not been tested.

The general method is in [[05-forecasting-protocol]]. Market forecasts describe probabilities of events, never instructions to buy or sell.

## Inputs needed

- A question about a future, observable event.
- A reference class: past cases of the same kind, with outcomes.
- A named resolution source that both sides of a dispute would accept.
- The forecast log, `forecasts/log.csv`, with columns id, date, statement, probability, resolve_by, outcome, brier.

## Steps

1. **Write the statement so a stranger could resolve it.** It needs a subject, a measurable event, a threshold and a date. "Interest will fade" fails.
2. **Name the resolution source and the edge cases.** Decide now what happens if the source disappears or the count is revised.
3. **Start outside.** Pick a reference class and find its base rate. If you have no counted base rate, say so and use a wide prior. Do not invent one.
4. **Try a second reference class.** If two classes disagree, start between them with wide uncertainty.
5. **Adjust inside.** Name the mechanism you believe is operating, and its grade. Move far from the base rate only for evidence that would be rare if you were wrong. A `contested` mechanism earns a small adjustment.
6. **Argue the other side.** Write the two strongest reasons the forecast fails. Include the rivals from [[04-rival-explanations]].
7. **Set the probability.** One number, between the extremes. Avoid the ends unless the event is near certain.
8. **Write the update rule.** List the observable events that would move the number, and in which direction.
9. **Log it.** Add one row to the log before the outcome can be known. Never edit a logged probability; add a new dated row.
10. **Resolve it.** On the date, open the resolution source, record the outcome and compute the Brier score: the squared gap between the probability and the outcome coded as one or zero. Lower is better.
11. **Review.** After each batch of resolved forecasts, check calibration: of the events you gave a given probability, did about that share occur?

## Checks

- Two people reading the statement would agree on the outcome without talking to you.
- The statement has a date and a threshold.
- The reference class and its source are written down, or the absence of one is stated.
- The log row's date is earlier than any information about the outcome.
- On resolution, the outcome and Brier score are filled in, including for misses.

## Common errors

- **Vague verbs.** "Could", "may", "is at risk of" cannot be scored.
- **Inside view first.** Starting from the vivid story, skipping the base rate.
- **Overreacting to news.** One dramatic item moves the number too far.
- **Moving the goalposts** after the fact.
- **Forecasting the unforecastable.** The finding that social influence makes hits unpredictable is `solid`. For questions like "which item will be the hit", the honest probability stays near the base rate.

## Worked example

Illustrative case. Every figure below is invented, not data.

A neighbourhood group launched a petition against a road closure. Will it keep growing?

Step 1: statement: "Between day 22 and day 28 after launch, the petition gains fewer new signatures than it gained between day 1 and day 7, as shown by the daily totals on the petition page." Step 2: if the page is taken down, the forecast is logged as void.

Step 3: reference class: local online petitions. The analyst has no counted dataset, and writes that down. Judgment says early weeks usually outrun later weeks, so the prior is set at 80 percent (illustrative). Step 4: a second class, petitions tied to a pending council vote, suggests late surges are more common. The vote here falls inside the window. The starting point drops.

Step 5: mechanism. Visible signature counts can feed further signing, but this rests on `contested` social-proof evidence, so the adjustment is small. The council vote is a common signal that could bring many independent signers at once. That is a larger, downward adjustment.

Step 6: ways to fail: a local news story lands in week four; the vote is moved earlier, pulling the surge out of the window.

Step 7: probability set at 65 percent (illustrative). Step 8: update rule: if the vote is postponed beyond day 28, move up; if regional media cover the closure, move down.

Step 9: the row is logged the same day, resolve-by day 29. Step 10: on day 29 the analyst opens the petition page, compares the two weekly gains, and enters the outcome and Brier score. On a miss, the note records which failure path occurred.
