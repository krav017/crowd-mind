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

Version 1. Rewritten at later gates when cards and cases exist.

An explanation that cannot be turned into a forecast has not been tested. This file fixes how the expert turns a view about a crowd into a number, a date and a score. It follows [[01-reasoning-protocol]] and feeds the playbook [[write-a-forecast]].

## Why crowds are hard to forecast

Two findings set the ceiling.

- Visible popularity makes winners partly random. The same items, shown to separate audiences, end with different hits (`solid`). So "which one wins" is less predictable than "how unequal the outcome will be".
- Cascades built on thin information are fragile. A small piece of public information can reverse them (`solid`). So timing is harder to forecast than direction.

Forecast the features that are stable: shape, inequality, conditions and base rates. Be modest about the winner and the day.

## The sequence

Do the steps in this order. Do not skip step 1 to reach step 3.

1. **Write the question as a binary statement.** It is true or false on a date. A stranger with public records can check it. Bad: "the protest movement will fade". Good: "Fewer than three marches above the organisers' own stated threshold take place in the capital between 1 March and 31 May, as counted by the named monitor."
2. **Name the resolution source and the resolve date.** One source, named in advance. One date. If the source may vanish, name a backup.
3. **Pick the reference class.** Ask: what is this a case of? List at least two candidate classes, one narrow and one broad. Example: "consumer boycotts of large brands" and "online outrage waves of any kind".
4. **Find the base rate.** How often did the outcome occur in each class? Use counted records from a verified source. If no count exists, say so, write "base rate not verified", and widen your uncertainty. Never invent a rate.
5. **Set the starting probability from the base rate.** When the classes disagree, start between them and note the spread. The spread is a measure of how little you know.
6. **Adjust for case specifics.** Now, and only now, use what is special about this case. Run [[03-mechanism-selector]] and list which mechanisms are plausibly live. Move the probability in small steps. Each step needs a reason you can write in one line and a grade for the claim behind it. An adjustment resting on a `contested` claim moves the number less than one resting on a `solid` claim. An adjustment resting on a `dead` claim moves it not at all.
7. **Argue the other side.** Write the best case that the forecast is wrong. Run the rivals in [[04-rival-explanations]]: are these independent people responding to one signal, or selection rather than influence? If the counter-case is strong, move toward 50%.
8. **State a number.** A probability between 1% and 99%. Not "likely". Not "a real risk". Avoid 0% and 100%: they claim knowledge nobody has about crowds.
9. **Write the update triggers.** List two or three observable events that would move the number, and in which direction.
10. **Log it** before the outcome can be known.

## Scoring

Each resolved forecast gets a Brier score:

`brier = (probability - outcome)^2`

`probability` is a decimal from 0 to 1. `outcome` is 1 if the statement came true and 0 if it did not. Lower is better. A perfect forecast scores 0. A confident wrong forecast scores close to 1. Saying 0.5 every time scores 0.25, so 0.25 is the line a forecaster must beat.

The record over N forecasts is the mean:

`mean brier = (1/N) * sum of (probability_i - outcome_i)^2`

Also check calibration. Group resolved forecasts by stated probability. Of the statements given about 70%, about seven in ten should have come true. If fewer did, you are overconfident. Shrink future numbers toward the base rate. `forecasts/calibration.md` holds this report.

One score means little. Luck dominates a single outcome. Judge the method on the whole log.

## Update rules

- Update on evidence, not on mood or on the volume of commentary.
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
- `brier`: empty at logging. Filled with `(probability - outcome)^2` on resolution.

Rules for the log:

- A logged row is never changed, except to fill `outcome` and `brier`.
- An update is a new row with a new `id`, a new `date`, the same statement and the same `resolve_by`. Every row is scored.
- If the resolution source fails and the backup fails, mark the forecast void in `forecasts/calibration.md` and exclude it from the mean. Do not resolve by guess.
- Keep the reasoning (reference classes, base rate and its source, adjustments, update triggers) in a short note beside the log, so a later reader can audit the number.

## Limits on forecasts in this repository

- Market forecasts describe mechanisms and probabilities of outcomes. They never tell a reader to buy or sell. See [[08-ethics-line]].
- No forecasts about named private individuals.
- A forecast is a test of the map. When a forecast fails, ask which claim it leaned on and whether the grade of that claim should drop. See [[07-failure-modes]] for the errors that most often sit behind a bad number.
