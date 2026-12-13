---
id: hypothesis-blind-first-forecast-gain
type: note
title: "Hypothesis: blind first forecasts improve the consensus outside earnings"
status: draft
author_agent: theorist
reviewer_agent:
last_checked: 2026-12-13
---

Part of [[frontier-collective-intelligence-and-forecasting]].

## Hypothesis

On an open forecasting platform with questions outside corporate earnings, hiding other users' forecasts until a user has entered a first forecast lowers the error of the consensus, compared with showing the running consensus from the start.

## Why it is plausible

- On an earnings platform, users who viewed more public forecasts leaned less on private information. Randomly withheld forecasts gave a more accurate consensus ([[da-2020-harnessing-wisdom-crowds]]). One domain, one skilled crowd.
- In sequential two-option tasks, visible earlier choices made majorities wrong more often, while each single vote became more accurate ([[frey-2021-sequential-wisdom]]). An unrelated team with a different method.
- A running crowd answer shown before the own answer sometimes produced herding across 1,000 questions ([[simoiu-2019-wisdom-at-scale]]).
- Card logic: [[informational-cascades]] (contested) says early public answers displace private signals. [[wisdom-of-crowds]] (contested) says pooling works only on errors that differ. [[analyst-herding]] (contested) adds a reputational pull toward the visible number.

## What would count against it

- No difference in consensus error between blind and open questions, with enough questions to detect one.
- Lower consensus error on open questions. That would fit the gains from exchange in [[becker-2019-wisdom-partisan-crowds]].
- A gain that appears only on earnings-like numeric questions.

## Proposed test

- **Design:** preregistered field experiment on a public forecasting platform. Each new question is randomly assigned to blind-first or open display.
- **Data:** probability forecasts on binary questions that resolve within 6 months, in at least three domains such as politics, economics and science.
- **Sample:** at least 300 questions, 150 per arm, each with at least 20 forecasters.
- **Measure:** Brier score of the median first forecast per question. Secondary: mean individual Brier score, and the spread of first forecasts.
- **Confirms:** lower consensus Brier score in the blind arm, with wider spread, and individual scores equal or better in the open arm. That is the Da and Huang pattern in a new domain.
- **Refutes:** equal or higher consensus Brier score in the blind arm.
- **Feasibility:** needs one platform partner. Questions with short horizons allow a result within a year.

## Rival explanations

- **Independent people responding to the same signal.** Forecasts cluster in the open arm because users read the same news, not because they copy. The blind arm controls for this: news is the same in both arms, so a gap in spread points to copying.
- **Selection, not influence.** Blind display may deter casual users. The blind consensus is then built from a more committed set of people. Compare forecaster counts and past records across arms.
- **Effort.** Users who cannot see a consensus may research more. The gain would come from effort, not from independence. Time spent per forecast separates the two.

## Current grade

`hypothesis`. The ledger grades the parent [[crowd-wisdom-needs-independence]] as contested and notes that the harm side rests on two studies, neither a replication. The benefit side, [[exchange-after-first-estimates-helps]], is solid and does not cover exposure before the first answer.
