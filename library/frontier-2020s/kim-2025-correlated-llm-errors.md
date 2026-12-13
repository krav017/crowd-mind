---
id: kim-2025-correlated-llm-errors
type: source-note
title: "Correlated Errors in Large Language Models"
authors: ["Kim, Elliot", "Garg, Avi", "Peng, Kenny", "Garg, Nikhil"]
year: 2025
venue: "arXiv 2506.07962; accepted to ICML 2025 (arXiv comment)"
doi_or_url: https://arxiv.org/abs/2506.07962
verified: true
verified_via: http://export.arxiv.org/api/query?id_list=2506.07962
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group:
status: draft
author_agent: librarian
reviewer_agent:
last_checked: 2026-12-13
---
## Thesis
Language models from different makers are less different than assumed. When two models are wrong, they are often wrong in the same way, and the most accurate models share errors most.

## Method
Large-scale comparison of more than 350 language models, using two public leaderboards and a resume-screening task. The authors measured how often pairs of models agree when both err, and what predicts that agreement (shared architecture, shared provider, accuracy). They then traced the effect on two uses: models judging other models, and hiring. Abstract read on the arXiv API record above, first posted 9 June 2025. OpenAlex lists it under ICML 2025 (DOI 10.48550/arxiv.2506.07962).

## Key findings
From the abstract.
- On one leaderboard dataset, two models that both erred gave the same wrong answer 60% of the time.
- Shared architecture and shared provider raise error correlation.
- Larger, more accurate models have highly correlated errors even across different architectures and providers.
- In hiring, this produces the uniform outcomes predicted by theory on algorithmic monoculture.

## Replication and critique
- No comment or retraction found. Published as a conference paper; no independent replication found in this session.
- The tasks are multiple-choice benchmarks and resume screening, not forecasts of future events. Whether the same correlation holds for forecasting is what [[khiani-2026-correlated-minds-prereg]] sets out to measure.
- Pulls against the hopeful reading of [[schoenegger-2024-silicon-crowd]]: if errors are shared, averaging many models buys less than averaging as many independent people.

## What it changes in the map
Direct evidence for the premise that model ensembles are not independent crowds. The diversity condition of the wisdom of crowds cannot be assumed for machines.

## Cards that depend on it
Wisdom of crowds (diversity and independence condition). Frontier file hypothesis-model-ensembles-share-errors.
