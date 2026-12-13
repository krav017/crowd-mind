---
id: st-onge-2023-nonlinear-bias
type: source-note
title: "Nonlinear bias toward complex contagion in uncertain transmission settings"
authors: ["St-Onge, Guillaume", "Hebert-Dufresne, Laurent", "Allard, Antoine"]
year: 2023
venue: "Proceedings of the National Academy of Sciences, 121(1), e2312202121"
doi_or_url: 10.1073/pnas.2312202121
verified: true
verified_via: https://api.openalex.org/works/doi:10.1073/pnas.2312202121
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: critique
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-13
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Crossref and OpenAlex re-fetched: metadata and both dates match; no retraction flag. All findings are in the abstract; no numbers used."
---
## Thesis
A simple contagion can look complex in data. If settings differ in how easily things pass on and the analyst ignores that, the fitted adoption curve bends upward as if exposures reinforced each other.

## Method
An epidemic model on weighted hypergraphs, where each group has its own transmission rate. The authors work out analytically what happens when the differences are ignored, then build a Bayesian method to measure nonlinearity and apply it to simple contagions simulated on real weighted hypergraphs. No human experiment. Record and abstract opened via OpenAlex. Crossref (https://api.crossref.org/works/10.1073/pnas.2312202121) dates online publication 28 December 2023 and print 2 January 2024, in volume 121, number 1.

## Key findings
- Ignoring varied transmission rates produces a superlinear infection rate early in an outbreak, although the true mechanism is linear.
- Simple contagions on real weighted hypergraphs were systematically pushed toward the superlinear regime by the inference method.
- This raises the risk of wrongly classing a simple contagion as complex.
- No effect sizes are in the abstract.

## Replication and critique
No retraction in OpenAlex. No critique found. It is a modelling and inference paper, so it shows a possible bias, not how often the bias occurred in published studies. It adds a second confound for observational exposure curves, beside the homophily problem in [[shalizi-2011-homophily-contagion]]. It bears on [[romero-2011-hashtag-diffusion]] and [[state-2015-equal-sign]], which infer reinforcement from observed exposure counts. It does not touch randomized designs such as [[lee-2025-complex-contagion-field-experiment]].

## What it changes in the map
Observational evidence of reinforcement should be discounted further. Only randomized exposure counts as a clean test.

## Cards that depend on it
Complex contagion. Evidence literacy for network data.
