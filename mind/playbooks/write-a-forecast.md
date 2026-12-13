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

The general method is in [[05-forecasting-protocol]]. The card is [[forecasting-and-calibration]], graded `contested`. Its parts differ. The ledger claim [[forecasting-accuracy-differences-persist]] is `solid`: people who score better on earlier questions tend to score better on later ones, with moderate stability. The wider claim [[forecasting-skill-is-real-and-trainable]] is `contested`, because the training half is disputed. So keep score, and do not expect a short course to fix accuracy.

Market forecasts describe probabilities of events. They are never instructions to buy or sell.

## Inputs needed

- A question about a future, observable event.
- A reference class: past cases of the same kind, with outcomes.
- A named resolution source that both sides of a dispute would accept.
- The forecast log, `forecasts/log.csv`, with columns id, date, statement, probability, resolve_by, outcome, brier.

## Steps

1. **Write the statement so a stranger could resolve it.** It needs a subject, a measurable event, a threshold and a date. "Interest will fade" fails.
2. **Name the resolution source and the edge cases.** Decide now what happens if the source disappears or the count is revised.
3. **Start outside.** Pick a reference class and count its base rate. If you have no counted base rate, say so and use a wide prior. Do not invent one.
4. **Try a second reference class.** If two classes disagree, start between them with wide uncertainty.
5. **Adjust inside.** Name the mechanism you believe is operating, link its card and read its grade from the file. Most cards are `contested`. A `contested` mechanism earns a small adjustment. A `hypothesis` earns almost none. Move far from the base rate only for evidence that would be rare if you were wrong.
6. **Argue the other side.** Write the strongest reasons the forecast fails. Include the two standard rivals from [[04-rival-explanations]]: independent people responding to the same signal, and selection instead of influence.
7. **Set the probability alone, then compare.** Write your number before you see anyone else's. The ledger claim [[exchange-after-first-estimates-helps]] is `solid`: exchange after a private first answer usually lowers the error of the average. Without the private step, forecasters converge. See [[analyst-herding]] and [[informational-cascades]], both `contested`, and [[wisdom-of-crowds]] (`contested`).
8. **Avoid empty hedging.** Per the card, drifting toward the middle protects a score and tells the reader nothing. Avoid the extremes unless the event is near certain.
9. **Write the update rule.** List the observable events that would move the number, and in which direction.
10. **Log it.** Add one row to the log before the outcome can be known. Never edit a logged probability. Add a new dated row.
11. **Resolve it.** On the date, open the resolution source, record the outcome and compute the Brier score: the squared gap between the probability and the outcome coded as one or zero. Lower is better.
12. **Review.** After each batch of resolved forecasts, check calibration: of the events you gave a certain probability, did about that share occur? Scores from different question sets cannot be compared directly, per the card.

## Checks

- Two people reading the statement would agree on the outcome without talking to you.
- The statement has a date and a threshold.
- The reference class and its source are written down, or the absence of one is stated.
- Every mechanism in the reasoning is a linked card with its grade.
- The log row's date is earlier than any information about the outcome.
- On resolution, the outcome and Brier score are filled in, including for misses.

## Common errors

- **Vague verbs.** "Could", "may", "is at risk of" cannot be scored.
- **Inside view first.** Starting from the vivid story and skipping the base rate.
- **Treating a contested card as a law.** A named mechanism is a reason to nudge the number, not to jump.
- **Overreacting to news.** One dramatic item moves the number too far.
- **Moving the goalposts** after the fact.
- **Forecasting which item will be the hit.** [[cumulative-advantage]] is `contested`, and so is the ledger claim [[social-influence-makes-hits-unpredictable]]. Visible popularity raises inequality; the unpredictability half is less well replicated. For such questions stay near the base rate.
- **Reading a threshold story as a timing tool.** [[threshold-models]] (`contested`) explains surprise after the fact. It does not say when.
- **Carrying a record across domains.** The evidence covers geopolitical and societal questions over months to about a year.

## Worked example

This is row F-0004 in the log. Every figure below is in [[reasoning-2026-12]].

Step 1: statement: OpenAlex lists at least 10 articles with the phrase "crowd crush" in the title and publication year 2027. Step 2: resolution is the count returned by one fixed query on 2027-12-31.

Step 3: narrow reference class: the same query for 2022 to 2026. The counts were 5, 8, 14, 13 and 10. The threshold was met in 3 of 5 years. Step 4: broad class: 2019 to 2026. The threshold was met in 3 of 8 years. The counted base rate lies between 0.38 and 0.60.

Step 5: adjustments. Down: the series peaked in 2024 and has fallen for two years. Research that follows one disaster tends to decay, and the note labels that reading an estimate, not a counted pattern. Up a little: the phrase has partly replaced "stampede" in scientific writing, in line with [[crowd-crush]] and [[panic-myth]]. Both cards are `contested`, so the upward move is small.

Step 6: the other side. The 2026 count is exactly at the threshold and is not final. If late indexing lifts it, the decline is slower than it looks and the forecast is too low.

Step 8: probability 0.45. It sits inside the base-rate range and below its middle, which matches the net downward adjustment.

Step 9: update rule. A count of 6 or more by 2027-06-30 moves the number above 0.70. A count of 3 or fewer by that date moves it below 0.25.

Step 10: the row was logged on 2026-12-13. Step 11: on 2027-12-31 the analyst runs the query, enters the outcome and computes the Brier score. If the event occurs the score is 0.3025. If it does not, the score is 0.2025. On a miss, the note records which failure path occurred.
