---
id: douven-2026-llm-crowds
type: source-note
title: "Wisdom of LLM Crowds: Aggregation and Contamination in Language Model Ensembles"
authors: ["Douven, Igor"]
year: 2026
venue: "ACM Transactions on Social Computing, 9(3), 1-18"
doi_or_url: 10.1145/3839337
verified: true
verified_via: https://api.crossref.org/works/10.1145/3839337
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-13
review:
  verdict: minor
  date: 2026-12-13
  signoff:
    - verdict: minor
      date: 2026-12-13
      scope: "library sign-off, phase 5"
      checks:
        - "Crossref and OpenAlex re-fetched: single author, ACM Transactions on Social Computing 9(3) 1-18, issued 7 September 2026, CC BY 4.0, abstract on both. 15 models, 254 questions, MLP and logistic aggregators, symbolic regression, 35.8% to 8.9%, moderate rank stability and the market comparison all match the abstract."
      fixes:
        - "Thesis said contamination explains 'much of the apparent skill of the largest models'. The abstract reports that the gap between large and small models shrank on clean questions, not that their skill came from contamination. Reworded."
---
## Thesis
A crowd of language models can be wiser than any single model, but much of the apparent edge of the largest models over small ones disappears on questions that resolved after training, which points to answers seen in training. On clean questions, models still trail the prediction market.

## Method
Fifteen language models gave probabilities on 254 binary questions taken from prediction markets. The author compared simple aggregation rules (such as averaging) with learned aggregators (a small neural network and a logistic regression) using Brier scores. He then split out a clean subset of questions that resolved after every model's training cutoff, and compared models with the market price at each model's cutoff. Abstract read on Crossref and on OpenAlex (https://api.openalex.org/works/doi:10.1145/3839337). Crossref issue date September 2026.

## Key findings
From the abstract.
- Learned aggregators beat every single model and every simple aggregation rule.
- Logistic regression did about as well as the neural network, so the gain comes from a weighted linear mix of diverse models.
- A symbolic regression of the network's mapping recovered a signal based on disagreement between models.
- Contamination was pervasive: the gap between large cloud models and small local models shrank from 35.8% to 8.9% on the clean subset.
- Model rankings were only moderately stable.
- Even with the market read at each model's own cutoff, models were substantially less accurate than the market.

## Replication and critique
- Single author, one question set. No comment, reply or retraction found on OpenAlex (2026-12-13).
- Learned aggregators need resolved questions to train on, so their edge depends on how the train and test questions were split; the abstract does not give the split.
- Agrees with [[karger-2025-forecastbench]] (different team) that leakage must be removed before models are scored. Qualifies [[schoenegger-2024-silicon-crowd]].

## What it changes in the map
Model crowds show a real aggregation gain, but published model-versus-human comparisons on past questions should be discounted. Prediction markets stay the stronger aggregator.

## Cards that depend on it
Wisdom of crowds. Prediction markets. Forecasting and calibration. Frontier file hypothesis-model-ensembles-share-errors.
