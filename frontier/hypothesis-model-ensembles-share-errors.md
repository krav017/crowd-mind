---
id: hypothesis-model-ensembles-share-errors
type: note
title: "Hypothesis: language-model forecasters err together, so pooling them gains less"
status: draft
author_agent: theorist
reviewer_agent:
last_checked: 2026-12-13
---

Part of [[frontier-collective-intelligence-and-forecasting]].

## Hypothesis

On the same set of forecasting questions, the errors of different language models are more strongly correlated with each other than the errors of an equal number of human forecasters, so pooling the models improves on their typical member by a smaller margin than pooling the humans does.

## Why it is plausible

- [[wisdom-of-crowds]] (contested): pooling cancels errors that point in different directions. A bias that all members share passes into the aggregate.
- Populations of language-model agents showed a group lean toward some options that single agents did not show ([[ashery-2025-llm-conventions]]). One study, a coordination game, no forecasts.
- A pool of 802 lay people matched expert teams on societal trends ([[grossmann-2023-societal-change-forecasts]]). Human pooling is a real benchmark to beat.
- No source note in the library scores a language model on resolved forecasting questions. This file rests on card logic, not on a direct result.

## What would count against it

- Error correlations among models equal to or lower than those among humans.
- A pooled model forecast that improves on its typical member by as much as the human pool does.
- A pattern that holds only for models from one developer.

## Proposed test

- **Design:** preregistered forecasting comparison.
- **Data:** 300 binary questions that open after the latest training cut-off of every model and resolve within 6 months. Topics: politics, economics, science, sport.
- **Sample:** 12 models from at least 6 developers, each asked once per question with the same prompt and no web search. Humans: a pool of at least 300 paid forecasters answering alone, from which random sets of 12 are drawn 1,000 times.
- **Measure:** mean pairwise correlation of signed errors across questions. Pooling gain: Brier score of the median forecast divided by the mean Brier score of members.
- **Confirms:** higher error correlation among models than among human sets, and a pooling gain closer to 1 for models.
- **Refutes:** equal or lower correlation among models, or an equal or larger pooling gain.
- **Feasibility:** fits within a year; no platform partner needed.

## Rival explanations

- **Independent members responding to the same signal.** Models and people both draw on the same public record. Correlated model errors may reflect shared sources, not shared design. Compare models with different training data cut-offs.
- **Selection, not influence.** Paid volunteers are a selected, varied group. The 12 models are picked from a market that copies successful designs. Vary the model set and the human recruitment channel.
- **Hedging.** Models that answer near 50% have small, similar errors. Correlation then reflects caution. Check calibration and the spread of stated probabilities, as in [[forecasting-and-calibration]] (contested).
- **Skill gap.** Room for pooling gain depends on how good single members are. Compare at matched individual Brier scores.

## Current grade

`hypothesis`. No ledger claim grades it. The neighbouring card [[synthetic-consensus]] is a hypothesis about faked majorities, not about forecast accuracy.
