---
id: write-a-forecast
type: playbook
title: "Write a forecast"
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-27
r6_p8: {date: 2026-12-27, changed: "Step 7: the private-first rule is kept as a working rule with its plain reason, and its evidence now follows the frontier review and the blind-first hypothesis file: the exchange experiment had no arm that exchanged first, and the two randomized blind-against-open contrasts on real forecasts point opposite ways (earnings platform for blind, first-year geopolitical tournament for sight, the second with no note of its own and no test printed); the convergence line now rests on the earnings platform note; When to use: one sentence from the card that no held source isolates the base-rate-first advice"}
skeptic_r6_p8: {date: 2026-12-27, checked: "git diff e38ced7, two changed places. Step 7 against the claim exchange-after-first-estimates-helps, the becker-2019 note (control groups did not exchange; no arm exchanged first), frontier/hypothesis-blind-first-forecast-gain, the da-2020 note (blind consensus more accurate in 62 of 103 releases, p. 12; blind users still saw the Wall Street consensus; abstract re-opened at OpenAlex) and the mellers-2014 note's record of the first-year report (assignment by chance, sight of the spread helped, no test printed, no note, no weight). When to use against the forecasting-and-calibration card, Mechanism step 5; 'no held source isolates the advice' tried by grep of library for reference class, outside view and base rate, and against the chang-2016 note (which part of the training worked was not isolated). Whole file: 12 grade labels equal today's grades (forecasting-accuracy-differences-persist solid); the worked example compared again with row F-0004 and its reasoning block (5, 8, 14, 13, 10; 3 of 5; 3 of 8; 0.38 to 0.60; 0.45; 6 and 3; 0.70 and 0.25). No track record implied; no buy or sell line. Agrees with synthesis section 6 and with mind/05-forecasting-protocol. wording_check offline cross: 0 prose hits.", verdict: pass}
r6t_p8: {date: 2026-12-27, changed: "Step 7: the held large-room discussion test by a second team is named beside the one small-group study, with its split result and the claim's verdict that it is not support; the randomized running-median display in the online question experiment is added as a third test, with its overall loss in crowd rank and the figure readings on chance-of-event questions that lean against blind entry (one data set, a reanalysis in a preprint, no test); the two earlier contrasts are now called contrasts in forecasting settings"}
skeptic_r6t_p8: {date: 2026-12-27, checked: "git diff HEAD read: step 7 only. Pages opened 2026-12-28 UTC. PubMed abstract PMID 34620497 (large groups, factual problems: aggregate improved or unchanged); the split by question is from the verified note and the claim exchange-after-first-estimates-helps (Elevators down in all six groups, World Cup not; cited as context, not support), HAL manuscript returned 503 and was not opened. AAAI full text of Simoiu 2019: random assignment to four arms on Mechanical Turk, paid; consensus arm shows the running median on numeric questions; Table 3 consensus 63, 57, 81, 80 against control 66, 60, 86, 87. arXiv HTML 2612.17048v1: Table 1 domains 1, 4 and 5 are the Oscar, business and political likelihood questions; Figure 7 image viewed, the three difference markers sit above zero by eye, no interval or test for single domains; appendix A.5 overall loss p = 3.6e-3. The count of two contrasts in forecasting settings plus a third test outside a platform equals frontier/hypothesis-blind-first-forecast-gain (What is already tested); leans against blind entry equals that file's lean toward Refutes; no arm showed the median only after a first answer: right. The da-2020 and tournament sentences are unchanged and match their notes. Leads: the pair of contrasts already done; the large-room test and the running-median display applied, conclusion still open. Neighbours: 12 grade labels unchanged, validator no label warning; worked example untouched. Advisory, no change asked: the experiment had two more display arms (last three answers, three most confident), neither different from control; mind/05 and methods/forecasting.md still say two randomized contrasts on real forecasts. wording_check offline cross: 0 prose hits; own 7-word run test against the three full texts: 0. No buy or sell line.", verdict: pass}
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "All 12 grades beside links opened and matched (forecasting-accuracy-differences-persist and exchange-after-first-estimates-helps solid, the rest contested)."
    - "Every figure in the worked example was read in reasoning-2026-12 and row F-0004 of forecasts/log.csv: counts 5, 8, 14, 13, 10; 3 of 5; 3 of 8; 0.38 to 0.60; 0.45; update thresholds 6 and 3 with 0.70 and 0.25; dates. Log columns match the file header."
    - "Fixed: the persistence claim now says geopolitical questions, and the exchange claim now carries its numeric-question scope, as the ledger claims do. Fixed: the worked example set the probability under step 8; it is step 7."
    - "Market forecasts are described as probabilities, never instructions to buy or sell. Six sections present with content; steps are concrete and ordered. No buy or sell instruction."
    - "2026-12-13 theorist update: step 7 label for exchange-after-first-estimates-helps changed from `solid` to `contested` after the ledger downgrade, and the sentence now leans only on the averaged-peer-estimate route. The 2026-12-13 pass note above that lists this claim as solid is superseded. Status reset to draft for skeptic re-sign."
  recheck:
    - "Re-review of the 2026-12-13 label fix. Ledger claim exchange-after-first-estimates-helps opened: grade contested; its Why this grade says the averaged-peer-information route meets the solid rule (Becker 2019 preregistered with internal replication, Jayles 2017 independent) and small-group discussion rests on Navajas 2018 alone. Step 7 now labels the claim contested and leans only on the averaged-peer-estimate route; the extension to probability forecasts is marked as not graded. The earlier pass note that lists the claim as solid is superseded, as the theorist note says; forecasting-accuracy-differences-persist is still solid. Validator: no label warning for this file; every other grade label checked by the validator matches its target."
---
# Write a forecast

## When to use

Use this whenever you make a claim about what a crowd will do. An explanation that cannot produce a forecast has not been tested.

The general method is in [[05-forecasting-protocol]]. The card is [[forecasting-and-calibration]], graded `contested`. Its parts differ. The ledger claim [[forecasting-accuracy-differences-persist]] is `solid`: on geopolitical questions, people who score better on earlier questions tend to score better on later ones, with moderate stability. The wider claim [[forecasting-skill-is-real-and-trainable]] is `contested`, because the training half is disputed. The steps below are common advice. Per the card, no held source isolates the advice to start from a base rate and adjust; the nearest test is the tournament training, whose effect is the disputed half.

Market forecasts describe probabilities of events. They are never instructions to buy or sell.

## Inputs needed

- A question about a future, observable event.
- A reference class: past cases of the same kind, with outcomes.
- A named resolution source that both sides of a dispute would accept.
- The forecast log, `forecasts/log.csv`, with columns id, date, statement, probability, resolve_by, outcome, brier.

## Steps

1. **Write the statement so a stranger could resolve it.** It needs a subject, a measurable event, a threshold and a date.
2. **Name the resolution source and the edge cases.** Decide now what happens if the source disappears or the count is revised.
3. **Start outside.** Pick a reference class and count its base rate. If you have no counted base rate, say so and use a wide prior. Do not invent one.
4. **Try a second reference class.** If two classes disagree, start between them with wide uncertainty.
5. **Adjust inside.** Name the mechanism you believe is operating, link its card and read its grade from the file. Most cards are `contested`. A `contested` mechanism earns a small adjustment. A `hypothesis` earns almost none.
6. **Argue the other side.** Write the strongest reasons the forecast fails. Include the two standard rivals from [[04-rival-explanations]]: independent people responding to the same signal, and selection instead of influence.
7. **Set the probability alone, then compare.** Write your number before you see anyone else's. The plain reason: the log scores your own number, and a private number can still be pooled or compared afterwards. Hold the rule loosely, because the evidence on the order is mixed. The ledger claim [[exchange-after-first-estimates-helps]] is `contested` for numeric questions with a true answer. Its strong part: seeing averaged peer estimates after a private first answer usually lowers the error of the average. The main experiment behind it had no arm that exchanged first. Its weak part: small-group discussion rests on one study. A second team tested free discussion in large rooms: the error of the group mean fell on one numeric question and not on the other, and the claim does not count it as support ([[mercier-2022-discussion-crowds-wiser]]). Whether a blind first forecast gives a better pooled forecast is open: [[hypothesis-blind-first-forecast-gain]]. Two randomized contrasts in forecasting settings point opposite ways. On a platform for company earnings forecasts, the blind consensus was the more accurate one in 62 of 103 releases, and forecasts made after looking at others varied less; blind users could still see the Wall Street consensus ([[da-2020-harnessing-wisdom-crowds]]). In the first year of a geopolitical tournament, forecasters shown the spread of others' forecasts did better than forecasters kept blind. That report has no note of its own, prints no test and does not say whether the spread was seen before the first forecast; it is recorded in the [[mellers-2014-forecasting-tournament]] note and carries no weight. A third randomized test is held, outside any forecasting platform. Paid online workers answered questions either blind or with a running summary of earlier answers in view, the median on numeric questions. Overall that display lowered the crowd's rank ([[simoiu-2019-wisdom-at-scale]]). On the three sets of questions that asked for the chance of a future event, the crowd that saw the median scored slightly above the blind one. Those three readings are taken by eye from a figure in a reanalysis, a preprint, with no interval and no test ([[kontalexi-2026-mean-vs-median]]). They lean against blind entry and settle nothing: it is one data set, and no arm hid the median until a first answer and then showed it. See [[informational-cascades]] and [[wisdom-of-crowds]], both `contested`.
8. **Avoid empty hedging.** Per the card, drifting toward the middle protects a score and tells the reader nothing.
9. **Write the update rule.** List the observable events that would move the number, and in which direction.
10. **Log it.** Add one row to the log before the outcome can be known. Never edit a logged probability. Add a new dated row.
11. **Resolve it.** On the date, open the resolution source, record the outcome and compute the Brier score: the squared gap between the probability and the outcome coded as one or zero. Lower is better.
12. **Review.** After each batch of resolved forecasts, check calibration: of the events you gave a certain probability, did about that share occur?

## Checks

- Two people reading the statement would agree on the outcome without talking to you.
- The statement has a date and a threshold.
- The reference class and its source are written down, or the absence of one is stated.
- The log row's date is earlier than any information about the outcome.
- On resolution, the outcome and Brier score are filled in, including for misses.

## Common errors

- **Vague verbs.** "Could", "may", "is at risk of" cannot be scored.
- **Inside view first.** Starting from the vivid story and skipping the base rate.
- **Forecasting which item will be the hit.** [[cumulative-advantage]] is `contested`, and so is the ledger claim [[social-influence-makes-hits-unpredictable]]. For such questions stay near the base rate.
- **Reading a threshold story as a timing tool.** [[threshold-models]] (`contested`) explains surprise after the fact. It does not say when.

## Worked example

This is row F-0004 in the log. Every figure below is in [[reasoning-2026-12]].

Step 1: statement: OpenAlex lists at least 10 articles with the phrase "crowd crush" in the title and publication year 2027. Step 2: resolution is the count returned by one fixed query on 2027-12-31.

Step 3: narrow reference class: the same query for 2022 to 2026. The counts were 5, 8, 14, 13 and 10. The threshold was met in 3 of 5 years. Step 4: broad class: 2019 to 2026. The threshold was met in 3 of 8 years. The counted base rate lies between 0.38 and 0.60.

Step 5: adjustments. Down: the series peaked in 2024 and has fallen for two years. The note labels the decay reading an estimate, not a counted pattern. Up a little: the phrase has partly replaced "stampede" in scientific writing, in line with [[crowd-crush]] and [[panic-myth]]. Both cards are `contested`, so the upward move is small.

Step 6: the other side. The 2026 count is exactly at the threshold and is not final. If late indexing lifts it, the decline is slower than it looks and the forecast is too low.

Step 7: probability 0.45. It sits inside the base-rate range.

Step 9: update rule. A count of 6 or more by 2027-06-30 moves the number above 0.70. A count of 3 or fewer by that date moves it below 0.25.

Step 10: the row was logged on 2026-12-13. Step 11: on 2027-12-31 the analyst runs the query, enters the outcome and computes the Brier score. On a miss, the note records which failure path occurred.
