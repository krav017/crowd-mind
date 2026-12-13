---
id: fernandez-gracia-2014-voter-model-voters
type: source-note
title: "Is the Voter Model a Model for Voters?"
authors: ["Fernández-Gracia, Juan", "Suchecki, Krzysztof", "Ramasco, José J.", "San Miguel, Maxi", "Eguíluz, Víctor M."]
year: 2014
venue: "Physical Review Letters, 112(15), 158701"
doi_or_url: 10.1103/PhysRevLett.112.158701
verified: true
verified_via: https://api.openalex.org/works/doi:10.1103/PhysRevLett.112.158701
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: primary-study
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-13
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Record and abstract re-fetched on OpenAlex; findings match. Braha and de Aguiar 2017 abstract opened and matches. evidence_type primary-study is honest: model fitted to aggregate data, not a replication."
---
## Thesis
The plain voter model had never been checked against real voting. A version with random noise and commuting between places reproduces several statistical regularities of United States presidential elections.

## Method
Model fitted to observational data. Agents copy the opinions of people they meet, with an added chance of deciding at random. Agents move back and forth between home and work locations, which stands in for social context. Real population and mobility data set the spatial structure. The output is compared with county-level election results. Abstract read on OpenAlex; the number of elections and counties was not on that page.

## Key findings
- The dynamics reduce to a noisy diffusion process on a network shaped by population and mobility.
- The model matches the stationary spread of vote shares across counties.
- It matches spatial correlations of vote shares that fall off logarithmically with distance.
- The match holds when the map is coarsened from counties to congressional districts to states.
- Mobility range and decision randomness matter for the fit.

## Replication and critique
No retraction (OpenAlex). No direct replication found. An independent group later fitted a related influence model to county vote shares over almost a century of the same elections and also reported close agreement (Braha and de Aguiar, 2017, PLoS ONE, doi 10.1371/journal.pone.0177970; abstract opened on OpenAlex, no note yet). Limits: the fit is to aggregate statistics, not to individual vote changes. Matching fluctuations and correlations does not show that copying is the cause; other processes could give the same patterns. The general worry is stated in [[sobkowicz-2009-opinion-physics-reality]].

## What it changes in the map
Best available empirical test for the voter model card. It supports a qualified claim: imitation plus noise plus real mobility is consistent with election geography. It does not support the bare model, and it predicts statistics, not winners.

## Cards that depend on it
Voter model. Agent-based models.
