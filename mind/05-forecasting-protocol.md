---
id: 05-forecasting-protocol
type: note
title: "Forecasting protocol"
status: draft
author_agent: theorist
reviewer_agent:
last_checked: 2026-12-13
---
# Forecasting protocol

Version 2. Every mechanism is a link to its model card. Every grade in backticks was read from the card or ledger claim on the date above.

An explanation that cannot be turned into a forecast has not been tested. This file fixes how the expert turns a view about a crowd into a number, a date and a score. It follows [[01-reasoning-protocol]] and feeds the playbook [[write-a-forecast]]. The method rests on [[forecasting-and-calibration]] (`contested`).

## What the evidence says about forecasting itself

- Some people forecast more accurately than others, and the difference carries over to later questions: [[forecasting-accuracy-differences-persist]] (`solid`).
- Whether the skill can be trained is less sure: [[forecasting-skill-is-real-and-trainable]] (`contested`). Treat this protocol as a discipline that makes errors visible. It is not a proven route to skill.
- Credentials alone do not predict who scores well, per the card. Fame in a field is no reason to move a number.

## Why crowds are hard to forecast

Three findings set the ceiling. None is `solid`, so hold each loosely.

- Visible popularity makes outcomes more unequal and less predictable: [[social-influence-makes-hits-unpredictable]] (`contested`), card [[cumulative-advantage]] (`contested`). "Which one wins" is harder than "how unequal the outcome will be". The card adds that leads have diminishing returns and often fade when quality differences are clear.
- Herds can form on thin information: [[informational-cascades]] (`contested`). The fragility of such herds is split evidence: [[rational-herding-and-fragile-cascades]] (`contested`). Do not forecast a reversal because cascades are "fragile". In the laboratory, cascades form but subjects follow less than would pay: [[lab-cascades-form-but-subjects-under-follow]] (`solid`).
- Outcomes that depend on who joins after whom turn on the spread of thresholds, not on average attitude: [[threshold-models]] (`contested`). The card warns that [[preference-falsification]] (`contested`) explains surprise after the fact. It does not say when.

In markets the same caution holds. [[bubbles-are-identifiable-in-advance]] is `contested`. [[minsky-kindleberger-anatomy]] (`contested`) warns that a stage is not a clock. [[sentiment-measures]] (`contested`) can stay high.

Forecast the features that are more stable: shape, inequality, conditions and base rates. Be modest about the winner and the day.

## The sequence

Do the steps in this order. Do not skip step 4 to reach step 6.

1. **Write the question as a binary statement.** It is true or false on a date. A stranger with public records can check it. Bad: "the protest movement will fade". Good: "Fewer than three marches above the organisers' own stated threshold take place in the capital between 1 March and 31 May, as counted by the named monitor."
2. **Name the resolution source and the resolve date.** One source, named in advance. One date. If the source may vanish, name a backup.
3. **Pick the reference class.** Ask: what is this a case of? List at least two candidate classes, one narrow and one broad. Include the quiet cases: the crowds that went home and the posts that went nowhere.
4. **Find the base rate.** How often did the outcome occur in each class? Use counted records from a verified source. If no count exists, write "base rate not verified" and widen your uncertainty. Never invent a rate.
5. **Set the starting probability from the base rate.** When the classes disagree, start between them and note the spread. The spread measures how little you know.
6. **Adjust for case specifics.** Run [[03-mechanism-selector]] and list which cards are plausibly live. Move the probability in small steps. Each step needs a one-line reason, a card link and the grade read from that card. Most cards are `contested`, so most steps are small. A step resting on a `hypothesis` card, such as [[synthetic-consensus]] or [[collective-euphoria]], is smaller still. A step resting on a `dead` claim moves the number not at all.
7. **Argue the other side.** Write the best case that the forecast is wrong. Run the rivals in [[04-rival-explanations]]: independent people responding to one signal, and selection rather than influence. Use [[tell-herding-from-common-information]]. If the counter-case is strong, move toward the base rate.
8. **State a number.** A probability between 1% and 99%. Not "likely". Avoid 0% and 100%. The card names the opposite fault too: hedging toward 50% protects a score and tells the reader nothing.
9. **Write the update triggers.** List two or three observable events that would move the number, and in which direction.
10. **Log it** before the outcome can be known. Write your number before reading anyone else's.

Step 10 has a reason. Exchange after a private first answer usually helps on numeric questions: [[exchange-after-first-estimates-helps]] (`solid`). Forecasters who see each other's numbers first converge, per [[forecasting-and-calibration]], [[analyst-herding]] (`contested`) and [[wisdom-of-crowds]] (`contested`). A tight cluster of forecasts is not evidence by itself. Whether independence is strictly needed is open: [[crowd-wisdom-needs-independence]] (`contested`).

## Scoring

Each resolved forecast gets a Brier score:

`brier = (probability - outcome)^2`

`probability` is a decimal from 0 to 1. `outcome` is 1 if the statement came true and 0 if it did not. Lower is better. A perfect forecast scores 0. A confident wrong forecast scores close to 1. Saying 0.5 every time scores 0.25, so 0.25 is the line a forecaster must beat.

The record over N forecasts is the mean:

`mean brier = (1/N) * sum of (probability_i - outcome_i)^2`

Also check calibration. Group resolved forecasts by stated probability. Of the statements given about 70%, about seven in ten should have come true. If fewer did, you are overconfident. Shrink future numbers toward the base rate. `forecasts/calibration.md` holds this report.

One score means little. Luck dominates a single outcome. Judge the method on the whole log. The card adds two limits: easy questions inflate scores, and a good record in one domain is no licence in another.

## Update rules

- Update on evidence, not on mood or on the volume of commentary. Volume can come from few accounts: [[untrustworthy-source-volume-is-concentrated]] (`solid`), [[structural-virality]] (`contested`).
- Update in small steps for ordinary news. Update in large steps only for evidence that would be unlikely if your current view were true.
- Do not update on the same fact twice because two outlets repeated it. Correlated reports are one report.
- A trigger you wrote in advance counts for more than a reason you found afterwards.
- If nothing happens, time passing is itself evidence. For "X occurs by date D" statements, the probability should drift down as D approaches with no sign of X.
- Never edit an old row. An update is a new row.

## How to log

The file is `forecasts/log.csv`. One row per forecast. Columns:

`id, date, statement, probability, resolve_by, outcome, brier`

- `id`: the next free identifier, following the pattern already in the file.
- `date`: the day the forecast is made, as YYYY-MM-DD.
- `statement`: the binary statement, with the resolution source named inside it. Quote the field if it contains commas.
- `probability`: decimal, 0.01 to 0.99.
- `resolve_by`: the resolve date, as YYYY-MM-DD.
- `outcome`: empty at logging. Filled with 1 or 0 on resolution.
- `brier`: empty at logging. Filled on resolution.

Rules for the log:

- A logged row is never changed, except to fill `outcome` and `brier`.
- An update is a new row with a new `id`, a new `date`, the same statement and the same `resolve_by`. Every row is scored.
- If the resolution source and the backup both fail, mark the forecast void in `forecasts/calibration.md` and exclude it from the mean. Do not resolve by guess.
- Keep the reasoning (reference classes, base rate and its source, cards and grades used, update triggers) in a short note beside the log, so a later reader can audit the number.

## Limits on forecasts in this repository

- Market forecasts describe mechanisms and probabilities of outcomes. They never tell a reader to buy or sell. See [[08-ethics-line]].
- No forecasts about named private individuals.
- A forecast is a test of the map. When a forecast fails, ask which card it leaned on and whether that grade should drop. See [[07-failure-modes]] for the errors that most often sit behind a bad number.
