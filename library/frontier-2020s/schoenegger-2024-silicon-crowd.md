---
id: schoenegger-2024-silicon-crowd
type: source-note
title: "Wisdom of the silicon crowd: LLM ensemble prediction capabilities rival human crowd accuracy"
authors: ["Schoenegger, Philipp", "Tuminauskaite, Indre", "Park, Peter S.", "Bastos, Rafael Valdece Sousa", "Tetlock, Philip E."]
year: 2024
venue: "Science Advances, 10(45), eadp1528"
doi_or_url: 10.1126/sciadv.adp1528
verified: true
verified_via: https://api.crossref.org/works/10.1126/sciadv.adp1528
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: tetlock-forecasting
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
        - "Crossref and OpenAlex re-fetched: five authors, Science Advances 10(45) eadp1528, 8 November 2024, not retracted. 12 models, 31 questions, 925 humans, the no-information benchmark, acquiescence bias, GPT-4 and Claude 2 gaining 17 to 28%, and the human-model average all match the abstract."
        - "independence_group tetlock-forecasting confirmed: Tetlock is on the Crossref author list."
      fixes:
        - "Thesis said single models do worse; the abstract attributes that to past research, not to this study. Reworded."
        - "Map section called it the 'first' peer-reviewed evidence; no opened page supports priority. 'First' removed."
---
## Thesis
Averaging the probability forecasts of several language models gives a "crowd" that forecasts about as well as a large human crowd. Earlier work, as the abstract summarises it, found single models trail human crowds.

## Method
Study 1: an ensemble of 12 language models gave probabilities on 31 binary questions from a three-month forecasting tournament. Their aggregate was compared with the aggregate of 925 human forecasters on the same questions, and with a no-information benchmark. Study 2: two models (GPT-4 and Claude 2) forecast before and after seeing the median human forecast. Abstract read on Crossref and on OpenAlex (https://api.openalex.org/works/doi:10.1126/sciadv.adp1528). Published 8 November 2024.

## Key findings
All from the abstract.
- The model ensemble beat the no-information benchmark and was statistically indistinguishable from the human crowd.
- The models showed human-like biases, including acquiescence bias (a lean toward "yes").
- Seeing the human median improved the two models' accuracy by 17% to 28%.
- A plain average of human and model forecasts was more accurate still.

## Replication and critique
- No retraction flag on OpenAlex or Crossref. An OpenAlex search of citing works for comment, reply, replication, critique and failed (2026-12-13) found no direct critique.
- Small question set: 31 questions. "Indistinguishable" is a failure to find a difference, not proof of equality.
- Later work qualifies the result. [[karger-2025-forecastbench]] (shares the author Tetlock) found expert forecasters beat the best model on 200 questions. [[douven-2026-llm-crowds]] found training-cutoff contamination inflates model scores and that models still trail prediction markets. [[kim-2025-correlated-llm-errors]] found model errors strongly correlated, which limits what averaging can gain.
- Tetlock is also an author of the Good Judgment Project papers ([[mellers-2015-superforecasters]]).

## What it changes in the map
Peer-reviewed evidence that an ensemble of models can reach crowd-level accuracy on real tournament questions. It is also the main counter-case for the claim that model ensembles share errors so much that averaging is useless.

## Cards that depend on it
Wisdom of crowds. Forecasting and calibration. Frontier file hypothesis-model-ensembles-share-errors.
