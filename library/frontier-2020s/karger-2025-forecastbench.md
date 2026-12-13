---
id: karger-2025-forecastbench
type: source-note
title: "ForecastBench: A Dynamic Benchmark of AI Forecasting Capabilities"
authors: ["Karger, Ezra", "Bastani, Houtan", "Chen, Yueh-Han", "Jacobs, Zachary", "Halawi, Danny", "Zhang, Fred", "Tetlock, Philip E."]
year: 2025
venue: "International Conference on Learning Representations 2025 (per OpenAlex); arXiv 2409.19839"
doi_or_url: https://arxiv.org/abs/2409.19839
verified: true
verified_via: http://export.arxiv.org/api/query?id_list=2409.19839
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: dataset
independence_group: tetlock-forecasting
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-13
review:
  verdict: pass
  date: 2026-12-13
  signoff:
    - verdict: pass
      date: 2026-12-13
      scope: "library sign-off, phase 5"
      checks:
        - "arXiv API re-fetched (HTTPS): seven authors, first posted 30 September 2024, version dated 28 February 2025. OpenAlex lists ICLR 2025. 1,000 questions, the N = 200 subset, expert, public and model forecasts, p < 0.001 and the leaderboard all match the abstract."
        - "independence_group tetlock-forecasting confirmed: Tetlock is on the arXiv author list."
---
## Thesis
To judge machine forecasters fairly, ask only about events that have not yet happened. On such questions, skilled human forecasters still beat the best language model.

## Method
A benchmark of 1,000 forecasting questions, generated automatically and refreshed regularly. Every question concerns a future event with no known answer at submission time, which rules out leakage from training data. On a random subset of 200 questions the authors collected forecasts from expert human forecasters, from the general public and from language models, and posted scores on a public leaderboard (forecastbench.org). Abstract read on the arXiv API record. First posted 30 September 2024; the arXiv record shows a later version dated 28 February 2025. OpenAlex lists the work under ICLR 2025 (DOI 10.48550/arxiv.2409.19839). The author list on arXiv gives "Chen Yueh-Han"; it is written here as surname, given name on the assumption that Chen is the surname.

## Key findings
From the abstract.
- Expert forecasters outperformed the top-scoring language model on the 200-question subset (p < 0.001).
- The authors contrast this with super-human model scores on many static benchmarks.

## Replication and critique
- No retraction or comment found. The leaderboard is live, so the human-model gap in the paper is a snapshot and may have changed since.
- Shares the author Tetlock with [[schoenegger-2024-silicon-crowd]], which found a model ensemble matched a human crowd on 31 questions. The two are not in conflict: ForecastBench compares models with expert forecasters, Schoenegger with a general tournament crowd.
- [[douven-2026-llm-crowds]] independently stresses the same leakage problem: scores on questions that resolved before a model's training cutoff are inflated.

## What it changes in the map
Sets the standard design for testing machine forecasters: future-only questions, a human expert baseline, and a public, dated leaderboard.

## Cards that depend on it
Forecasting and calibration. Superforecasters. Frontier file hypothesis-model-ensembles-share-errors.
