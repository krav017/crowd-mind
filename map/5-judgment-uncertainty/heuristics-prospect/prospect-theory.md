---
id: prospect-theory
type: model-card
title: "Prospect theory"
branch: 5
grade: solid
sources: [kahneman-1979-prospect-theory, ruggeri-2020-prospect-theory-replication, wulff-2018-description-experience-meta, hertwig-2004-decisions-from-experience, brown-2024-loss-aversion-meta-analysis, walasek-2024-loss-aversion-meta, card-2011-family-violence-football, ivandic-2024-football-alcohol-domestic-abuse, gal-2018-loss-of-loss-aversion, yechiam-2019-acceptable-losses]
related: [loss-aversion-model, heuristics-and-biases, affect-heuristic, dual-process-thinking, framing-effects, noise-traders, retail-herding, forced-selling, collective-fear, sport-crowds, forecasting-and-calibration]
status: verified
author_agent: theorist
reviewer_agent: skeptic
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 against the notes: ivandic-2024 (eight years of police calls, no effect of surprise results), gal-2018 and yechiam-2019 (reviews without new data), the 2025 territorial preprint (Crossref re-opened: a preprint with no journal version), Kirby 2013 (abstract re-opened). Solid re-counted, for the described choice patterns only: kahneman-1979 and ruggeri-2020 are two independent units with no shared author or group, and the second is a typed replication (n = 4,098); brown-2024, walasek-2024 and the wulff-2018 and hertwig-2004 pair add no count. Step 3 stays outside the grade; ledger claim loss-aversion and card loss-aversion-model are contested today. The balanced tests in zeif-2022 are on the linked loss card. Sources all verified and cited; wording check clean. Fixed in place, Real example: the World Cup study found a larger rise after losses, which the sentence had left out.", verdict: minor}
skeptic_recheck_p8: {date: 2026-12-26, checked: "git diff ebc3b01: one body passage changed (Evidence, grade paragraph): the ledger claim loss-aversion and the card loss-aversion-model are now both labelled contested, with the date of the claim's downgrade. Both files read today: grade contested in each; grade_history entry of 2026-12-20 in the claim. Grade rule for this card re-applied: solid is scoped to the choice patterns under description and rests on kahneman-1979 (primary study) and ruggeri-2020 (typed replication, no shared independence group), two independent units, one a replication; the loss-weighting step is excluded in the text. No buy or sell instruction under How to use it. wording_check --offline --cross: 0 prose hits.", verdict: pass}
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "grade solid confirmed for the described choice patterns only: kahneman-1979 plus the independent replication ruggeri-2020 (n = 4,098, 19 countries); no ledger claim is out-graded"
    - "re-fetched abstracts of ruggeri-2020 (PubMed PMID 32424259) and card-2011 (OpenAlex); 94%, 12 of 13, four points and 10% match; wulff, hertwig, brown and walasek numbers match their abstracts"
    - "counter-evidence is fair: the description-experience gap, the hypothetical items and the Manchester non-replication of the football result are stated"
    - "fix: the solid grade is now said not to cover the loss-weighting step, because the loss-aversion-model card was downgraded to contested in this review"
    - "fix: 'the mechanism behind' lottery and insurance demand softened to what the 1979 abstract says, one suggested reason"
    - "fix: two unsourced comparative sentences softened (framing on behaviour; loss framing and experts)"
    - "fix: added the 2025 preprint that did not replicate the reflection effect, already recorded in the Kahneman note"
    - "caution: card-2011-family-violence-football is verified: true but its note is still status: draft"
last_checked: 2026-12-27
carryback_p8: {date: 2026-12-27, added: [ivandic-2024-football-alcohol-domestic-abuse, gal-2018-loss-of-loss-aversion, yechiam-2019-acceptable-losses], thin_lines_changed: 1}
theorist_fix_p8:
  date: '2026-12-26'
  agent: theorist
  triage:
  - 'work/fix-skeptic-ledger-handoffs.md, For the theorist: loss-aversion claim downgraded solid to contested on 2026-12-20'
  opened:
  - 'ledger/claims/loss-aversion.md read as it stands (grade contested, grade_history entry of 2026-12-20, status draft). Card loss-aversion-model read (contested).'
  changes:
  - 'Evidence, grade paragraph: the ledger claim loss-aversion is no longer called solid for direction. Claim and card are both contested. The grade of this card is unchanged: it never covered the loss-weighting step.'
  status_change: 'verified to draft, reviewer_agent cleared; needs the skeptic recheck.'
glossary:
  reference point: "The level, often the status quo or an expectation, from which outcomes are counted as gains or losses."
  decision weight: "The weight a person gives an outcome in choice, which differs from its stated probability."
  certainty effect: "A sure outcome counts for more than a merely likely outcome of similar expected size."
  description-experience gap: "The difference between choices made from stated odds and choices made from personally sampled outcomes."
---
## Claim
When risks are described with stated odds, people choose by gains and losses from a reference point and by distorted probability weights, and these choice patterns replicate across countries.

## Mechanism
1. The person codes each outcome as a gain or a loss from a reference point, not as a level of final wealth.
2. Each extra unit of gain adds less value. Each extra unit of loss usually also hurts less.
3. A loss weighs more than a gain of the same size. See [[loss-aversion-model]].
4. Stated probabilities are turned into decision weights. Small chances get more weight than they deserve. Most other chances get less.
5. A sure outcome gets extra weight (the certainty effect).
6. Result: people tend to take a sure gain over a gamble and to gamble to avoid a sure loss. The same choice worded differently can get a different answer.
7. In a crowd, a common reference point (a purchase price, last year's wage, the expected match result) puts many people in the gain zone or the loss zone at the same moment.

## Boundary conditions
- The evidence is for described prospects: written outcomes and probabilities, mostly hypothetical stakes.
- In decisions from experience the rare-event pattern reverses. People who sample outcomes themselves act as if rare events are less likely than they are, mostly because small samples often never contain the rare event ([[hertwig-2004-decisions-from-experience]], [[wulff-2018-description-experience-meta]]).
- The theory does not say where the reference point comes from. That must be measured case by case.
- The size of the gain-loss asymmetry is not fixed. Pooled estimates run from 1.31 to 1.955, and one re-analysis puts balanced designs near 1.07. See [[loss-aversion-model]].

## Evidence
- [[kahneman-1979-prospect-theory]]: the original theory, backed by hypothetical choice problems. No sample sizes in the record.
- [[ruggeri-2020-prospect-theory-replication]]: direct replication by an independent team, n = 4,098 in 19 countries and 13 languages. 94% of items replicated, with some attenuation. 12 of 13 theoretical contrasts held.
- [[wulff-2018-description-experience-meta]]: meta-analysis of more than 70,000 choices by more than 6,000 participants. It confirms the description-experience gap and names small samples as the largest cause. It shares an author with Hertwig 2004; one voice.
- [[brown-2024-loss-aversion-meta-analysis]]: 607 estimates from 150 articles, mean loss aversion coefficient 1.955, interval 1.820 to 2.102.
- [[walasek-2024-loss-aversion-meta]]: pooled coefficient 1.31, interval 1.10 to 1.53, from refitted choice data.

The grade is solid for the choice patterns under description: an original study, an independent multinational replication, and meta-analyses. The solid grade does not cover step 3 of the mechanism, the extra weight on losses. The ledger claim [[loss-aversion]] and the card [[loss-aversion-model]] are both graded contested; the claim was lowered from solid on 2026-12-20.

## Best counter-evidence
- The description-experience gap. Many real crowds learn risks by living through outcomes, not by reading odds. For them the theory's overweighting of rare events is the wrong prediction until the rare event occurs.
- The replication used the same described, hypothetical items as the original. It confirms the answers, not their meaning in the field.
- Critics accept that the choices replicate and dispute that they show losses weighing more than gains. One review finds no general tendency for losses to outweigh gains ([[gal-2018-loss-of-loss-aversion]]). Another re-reads the early utility studies and finds extra weight on very large losses but often not on small ones ([[yechiam-2019-acceptable-losses]]). Neither has new data. See [[loss-aversion-model]].
- A 2025 preprint described in the Kahneman note replicated most effects with territorial stakes but not the reflection effect. It was not peer reviewed: its Crossref record showed no journal version on 2026-12-27.

## Rival explanations
- Expected utility with ordinary risk aversion explains caution in gains. It does not explain risk seeking in losses.
- Small-sample learning explains neglect of rare events without a weighting function.
- Independent people responding to the same signal. Many holders selling after one piece of bad news may each be updating on the news, not reacting to a shared reference point.
- Selection, not influence. People who end up holding lottery-type bets or insurance chose those products; their tastes may differ from the population's.

## Real example
Card and Dahl matched police reports to professional American football results ([[card-2011-family-violence-football]]). The betting spread measured what fans expected. A defeat when the home team was favoured by four or more points raised at-home violence by men against partners by about 10%. A loss in a game expected to be close had a small, non-significant effect. An upset win did little. The reaction to a loss depended on the reference point. Eight years of police calls from Greater Manchester showed no effect of surprise results; drinking and kick-off time did the work ([[ivandic-2024-football-alcohol-domestic-abuse]]). An English study of three World Cups, logged in the Card and Ivandić notes, found reports up after wins and draws as well as losses, and more so after losses. So the reading is disputed.

## How to use it
- First find the audience's reference point: the price they paid, the price they expected, what they had last year.
- Marketing and sales: the same true fact can be stated as a gain obtained or a loss avoided. Framing must not change the facts. Do not assume that a framing effect on stated attitudes carries over to behaviour; see [[framing-effects]].
- Small described chances draw attention beyond their size. The 1979 authors suggest this as one reason for demand for both lottery-type bets and insurance.
- Markets: holders below their purchase price sit in the loss zone, where the theory predicts more risk taking. This is a tendency in a population, not a forecast for any asset.

## How it fails or backfires
- Guessing the reference point wrong reverses the prediction.
- Applying described-risk results to experienced risk predicts fear where there is complacency.
- Loss framing may have less effect on knowledgeable audiences; see [[loss-aversion-model]].

## Diagnostic questions
1. What is this crowd's reference point, and is it shared?
2. Did people learn the odds from a description or from their own experience?
3. Are most members in the gain zone or the loss zone right now?
4. Is a small stated probability carrying the message?
5. Would the choice change if the same facts were worded the other way?
