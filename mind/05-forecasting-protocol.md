---
id: 05-forecasting-protocol
type: note
title: "Forecasting protocol"
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-26
skeptic_mind_final_p8: {date: 2026-12-26, checked: "git diff 6cdd6ba: the threshold bullet, the forced-flow sentences, the stable-features sentence with its pointer, and the Scoring paragraph. Tipping: grep of all 40 case files for threshold found no threshold measured before an event (leipzig-monday-demonstrations-1989, tahrir-square-2011, london-riots-2011 and silicon-valley-bank-run-2023 name the card and say none was measured or infer it afterwards); the sentence matches unified-model sections 6 and 9 as fixed in a2c3bc2 and says forecastable in principle only. Structure replaces conditions in the stable-features list. Scoring paragraph against forecasts/log.csv (12 rows, all dated 2026-12-13, outcome and brier empty) and forecasts/calibration.md (0 resolved, no score): right, and no track record is implied anywhere in the file. Pointer to unified-model section 6: right. Forced-flow sentences against the cards forced-selling and short-squeezes, the notes wardlaw-2020-flow-pressure, allen-2021-volkswagen-short-squeeze, schultz-2024-short-squeezes and sec-2021-gamestop-staff-report, and the case gamestop-2021: the count of measured cases does not hold. validate.py: no label warning. wording_check: 0 prose hits.", verdict: fail, reasons: ["Why crowds are hard to forecast, markets paragraph: the price effect of forced flows is said to be very small in the one measured case, fund outflows. The library holds measured forced buying as well: allen-2021-volkswagen-short-squeeze (one squeeze, hand-collected data, market efficiency significantly worse), schultz-2024-short-squeezes (forced closures and their cost) and, through the case gamestop-2021, short covering as a small part of buy volume that likely added to the price in discrete periods (sec-2021-gamestop-staff-report, pp. 25-26). The synthesis itself tests forced flows on that short covering (link 7, case test). One measured case is true of forced selling on the forced-selling card, not of forced flows. Class W48.", "Same sentence: the library holds no test of that case is wider than the card, which says the library has no data study of leveraged holders facing margin calls.", "The exact correction is in work/recheck-mind-A-fails.md. The tipping sentence, the stable-features sentence, the pointer and the Scoring paragraph pass and need no change."]}
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "All grades beside links match the linked card or claim files. No number beyond the Brier arithmetic and the card's calibration example. No buy or sell instruction."
    - "Fixed: the persistence claim now says geopolitical questions, as the ledger claim does."
    - "Fixed: analyst-herding was cited for convergence without its limit; the card says earnings forecasts lean away from the consensus."
    - "Fixed: the concentration claim is now stated with its United States scope, and structural-virality with what its card says."
    - "2026-12-13 theorist update: the label beside exchange-after-first-estimates-helps changed from `solid` to `contested` after the ledger downgrade; the Step 10 sentence now leans only on the averaged-peer-estimate route and says the discussion route rests on one study. Status reset to draft for skeptic re-sign."
  recheck:
    - "Re-review of the 2026-12-13 label fix. Ledger claim exchange-after-first-estimates-helps opened: grade contested; its Why this grade says the averaged-peer-information route meets the solid rule (Becker 2019 preregistered with internal replication, Jayles 2017 independent) and small-group discussion rests on Navajas 2018 alone. The Step 10 reason now leans only on the averaged-peer-estimate route and states why the claim is contested. Other labels in the passage (wisdom-of-crowds, analyst-herding, crowd-wisdom-needs-independence contested) match. Validator: no label warning for this file; every other grade label checked by the validator matches its target."
mind_final_p8:
  date: '2026-12-26'
  agent: theorist
  brief: work/brief-mind-final.md
  opened:
  - 'synthesis/unified-model.md section 6; card forced-selling; forecasts/log.csv (12 rows, all dated 2026-12-13, outcome and brier empty); forecasts/calibration.md (0 resolved).'
  - 'work/synthesis-signoff-fails.md (F4); synthesis/unified-model.md sections 1 (item 5), 6 and 9; cases/CASES.md count (40 cases).'
  changes:
  - 'synthesis: Why crowds are hard to forecast, the price effect of forced flows added to what the map cannot forecast, worded from the forced-selling card. No number added.'
  - 'synthesis: one pointer to unified-model section 6 added.'
  - 'forecasting: Scoring, one paragraph added on the state of the log on 2026-12-26: 12 forecasts logged on 2026-12-13, none resolved, no Brier score or calibration result. Figures re-read in forecasts/log.csv and forecasts/calibration.md.'
  - 'synthesis (sign-off F4): Why crowds are hard to forecast, threshold bullet: one sentence added that no threshold was measured before the event in any of the 40 cases, so nearness to tipping is forecastable in principle only.'
  - 'synthesis (sign-off F4): the list of more stable features now says structure where it said conditions, so it cannot be read as tipping conditions.'
  run_check: 'python3 tools/wording_check.py --offline --cross --paths mind after the edits: 23 files scanned, 0 prose hits, 0 long quotes.'
  status_change: 'verified to draft, reviewer_agent cleared; needs the skeptic recheck.'
forced_flow_fix_p8: {date: 2026-12-26, changed: "Why crowds are hard to forecast, markets paragraph (recheck fail F2): the count of one measured case and the unscoped no-test line are gone. Rewritten from the cards forced-selling and short-squeezes and their four source notes: the absence is scoped to leveraged holders facing margin calls, forced buying is stated with what its two studies measured, and the conclusion is narrowed to the size of the price effect. No number added. reviewer_agent stays empty; status draft."}
skeptic_forced_flow_p8: {date: 2026-12-26, checked: "git diff f7afa23: one paragraph changed (Why crowds are hard to forecast, markets paragraph); every sentence of it checked. Sources opened: cards forced-selling and short-squeezes; notes coval-2007-asset-fire-sales, wardlaw-2020-flow-pressure, allen-2021-volkswagen-short-squeeze, schultz-2024-short-squeezes, sec-2021-gamestop-staff-report, welch-2022-robinhood-crowd, house-financial-services-2022-game-stopped, brown-2022-crowded-trades, cai-2019-bond-herding, richardson-2013-stock-market-crash-1929 and kirilenko-2017-flash-crash; case gamestop-2021. Abstracts re-fetched today: Wardlaw and Schultz at OpenAlex, the Coval and Allen working papers at Crossref; none retracted. SEC staff report PDF re-opened at sec.gov and read at printed pp. 25-26: covering likely contributed in discrete periods; buying by short holders was a minor share of all buying. Forced selling: expected in theory for leveraged holders facing margin calls with no data study of that case, as the card words it; fund outflows, a very small fall and no reversal with the measure corrected, match Coval and Wardlaw. Forced buying: Allen measured market efficiency around one squeeze; Schultz measured recalls, forced closures and their cost, and gives a base rate without percentages; neither note gives a size for the price rise. The conclusion is limited to the size of the price effect. Absence lines run by grep of library, map and cases for margin call, fire sale, liquidation, deleveraging, forced sale, forced closure, short covering, squeeze, price pressure, price impact and leverage: no note, card or case holds a data study of margin calls forcing sales by leveraged holders, and none gives a size for the price rise from covering. One fix in place, wording only: The one data study on the card became The one data study of forced sales on the card, because the card also cites welch-2022-robinhood-crowd, a holdings study used as a negative case and not a study of forced sales. No fact, number, grade or link changed. Rest of the file unchanged since the fail record and not re-read. validate.py: 0 errors, no label warning. wording_check --offline --cross: 0 prose hits.", verdict: minor}
---
# Forecasting protocol

Version 2. Every mechanism is a link to its model card. Every grade in backticks was read from the card or ledger claim on the date above.

An explanation that cannot be turned into a forecast has not been tested. This file fixes how the expert turns a view about a crowd into a number, a date and a score. It follows [[01-reasoning-protocol]] and feeds the playbook [[write-a-forecast]]. The method rests on [[forecasting-and-calibration]] (`contested`).

## What the evidence says about forecasting itself

- On geopolitical questions, some people forecast more accurately than others, and the difference carries over to later questions: [[forecasting-accuracy-differences-persist]] (`solid`).
- Whether the skill can be trained is less sure: [[forecasting-skill-is-real-and-trainable]] (`contested`). Treat this protocol as a discipline that makes errors visible. It is not a proven route to skill.
- Credentials alone do not predict who scores well, per the card. Fame in a field is no reason to move a number.

## Why crowds are hard to forecast

Three findings set the ceiling. None is `solid`, so hold each loosely.

- Visible popularity makes outcomes more unequal and less predictable: [[social-influence-makes-hits-unpredictable]] (`contested`), card [[cumulative-advantage]] (`contested`). "Which one wins" is harder than "how unequal the outcome will be". The card adds that leads have diminishing returns and often fade when quality differences are clear.
- Herds can form on thin information: [[informational-cascades]] (`contested`). The fragility of such herds is split evidence: [[rational-herding-and-fragile-cascades]] (`contested`). Do not forecast a reversal because cascades are "fragile". In the laboratory, cascades form but subjects follow less than would pay: [[lab-cascades-form-but-subjects-under-follow]] (`solid`).
- Outcomes that depend on who joins after whom turn on the spread of thresholds, not on average attitude: [[threshold-models]] (`contested`). The card warns that [[preference-falsification]] (`contested`) explains surprise after the fact. It does not say when. No threshold was measured before the event in any of the 40 cases in this repository, so how near a crowd is to tipping can be forecast in principle only.

In markets the same caution holds: [[bubbles-are-identifiable-in-advance]] is `contested`, and [[minsky-kindleberger-anatomy]] (`contested`) warns that a stage is not a clock. The size of the price effect of forced flows is not forecastable from this map either. For forced selling, [[forced-selling]] (`contested`) expects the effect in theory for leveraged holders facing margin calls, and the library holds no data study of that case. The one data study of forced sales on the card is of mutual funds facing outflows ([[coval-2007-asset-fire-sales]]); with the flow measure corrected, the fall after outflows was very small and no reversal followed ([[wardlaw-2020-flow-pressure]]). For forced buying, [[short-squeezes]] (`contested`) rests on one case study and one lending-market study. The first measured how well prices carried information during one squeeze ([[allen-2021-volkswagen-short-squeeze]]). The second measured how often lenders' recalls force short sellers out and what that costs them ([[schultz-2024-short-squeezes]]). Neither note gives a size for the price rise. The second gives a base rate, not a size: recall-driven squeezes are rare in most stocks.

Forecast the features that are more stable: shape, inequality, structure and base rates. Be modest about the winner and the day. The full list of what this map can and cannot forecast is in [[unified-model]], section 6.

## The sequence

Do the steps in this order. Do not skip step 4 to reach step 6.

1. **Write the question as a binary statement.** It is true or false on a date. A stranger with public records can check it. "The protest movement will fade" fails this test.
2. **Name the resolution source and the resolve date.** One source, named in advance. One date. If the source may vanish, name a backup.
3. **Pick the reference class.** Ask: what is this a case of? List at least two candidate classes, one narrow and one broad. Include the quiet cases: the crowds that went home and the posts that went nowhere.
4. **Find the base rate.** How often did the outcome occur in each class? Use counted records from a verified source. If no count exists, write "base rate not verified" and widen your uncertainty. Never invent a rate.
5. **Set the starting probability from the base rate.** When the classes disagree, start between them and note the spread. The spread measures how little you know.
6. **Adjust for case specifics.** Run [[03-mechanism-selector]] and list which cards are plausibly live. Move the probability in small steps. Each step needs a one-line reason, a card link and the grade read from that card. Most cards are `contested`, so most steps are small. A step resting on a `hypothesis` card, such as [[synthetic-consensus]] or [[collective-euphoria]], is smaller still. A step resting on a `dead` claim moves the number not at all.
7. **Argue the other side.** Write the best case that the forecast is wrong. Run the rivals in [[04-rival-explanations]]: independent people responding to one signal, and selection rather than influence. Use [[tell-herding-from-common-information]]. If the counter-case is strong, move toward the base rate.
8. **State a number.** A probability between 1% and 99%. Not "likely". Avoid 0% and 100%. The card names the opposite fault too: hedging toward 50% protects a score and tells the reader nothing.
9. **Write the update triggers.** List two or three observable events that would move the number, and in which direction.
10. **Log it** before the outcome can be known. Write your number before reading anyone else's.

Step 10 has a reason. On numeric questions, seeing averaged peer estimates after a private first answer usually lowers the error of the average. The ledger claim [[exchange-after-first-estimates-helps]] is `contested` because it also covers small-group discussion, which rests on one study. Forecasters who see each other's numbers first tend to converge, per [[forecasting-and-calibration]] and [[wisdom-of-crowds]] (`contested`). [[analyst-herding]] (`contested`) shows the limit: analysts pull stock recommendations toward the consensus, but in earnings forecasts the average analyst leans away from it. A tight cluster of forecasts is not evidence by itself. Whether independence is strictly needed is open: [[crowd-wisdom-needs-independence]] (`contested`).

## Scoring

Each resolved forecast gets a Brier score:

`brier = (probability - outcome)^2`

`probability` is a decimal from 0 to 1. `outcome` is 1 if the statement came true and 0 if it did not. Lower is better. A perfect forecast scores 0. Saying 0.5 every time scores 0.25, so 0.25 is the line a forecaster must beat.

The record over N forecasts is the mean:

`mean brier = (1/N) * sum of (probability_i - outcome_i)^2`

Also check calibration. Group resolved forecasts by stated probability. Of the statements given about 70%, about seven in ten should have come true. If fewer did, you are overconfident. Shrink future numbers toward the base rate. `forecasts/calibration.md` holds this report.

One score means little. Luck dominates a single outcome. Judge the method on the whole log. The card adds two limits: easy questions inflate scores, and a good record in one domain is no licence in another.

The state of the log on 2026-12-26: `forecasts/log.csv` holds 12 forecasts, all logged on 2026-12-13. None has resolved. There is no Brier score and no calibration result yet, so every probability produced by this protocol is still unscored.

## Update rules

- Update on evidence, not on mood or on the volume of commentary. Volume can come from few accounts. In United States data, a minority of users accounted for most exposure to untrustworthy sources: [[untrustworthy-source-volume-is-concentrated]] (`solid`). Large online events grow mostly through a few big broadcasts: [[structural-virality]] (`contested`).
- Update in small steps for ordinary news. Update in large steps only for evidence that would be unlikely if your current view were true.
- Do not update on the same fact twice because two outlets repeated it. Correlated reports are one report.
- If nothing happens, time passing is itself evidence. For "X occurs by date D" statements, the probability should drift down as D approaches with no sign of X.
- Never edit an old row. An update is a new row.

## How to log

The file is `forecasts/log.csv`. One row per forecast. Columns:

`id, date, statement, probability, resolve_by, outcome, brier`

- `id`: the next free identifier, in the pattern already in the file.
- `date` and `resolve_by`: YYYY-MM-DD.
- `statement`: the binary statement, with the resolution source named inside it.
- `probability`: decimal, 0.01 to 0.99.
- `outcome` and `brier`: empty at logging, filled on resolution.

Rules for the log:

- A logged row is never changed, except to fill `outcome` and `brier`.
- An update is a new row with a new `id`, a new `date`, the same statement and the same `resolve_by`. Every row is scored.
- If the resolution source and the backup both fail, mark the forecast void in `forecasts/calibration.md` and exclude it from the mean. Do not resolve by guess.
- Keep the reasoning (reference classes, base rate and its source, cards and grades used, update triggers) in a short note beside the log, so a later reader can audit the number.

## Limits on forecasts in this repository

- Market forecasts describe mechanisms and probabilities of outcomes. They never tell a reader to buy or sell. See [[08-ethics-line]].
- No forecasts about named private individuals.
- A forecast is a test of the map. When a forecast fails, ask which card it leaned on and whether that grade should drop. See [[07-failure-modes]] for the errors that most often sit behind a bad number.
