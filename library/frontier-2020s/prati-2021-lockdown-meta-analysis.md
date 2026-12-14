---
id: prati-2021-lockdown-meta-analysis
type: source-note
title: "The psychological impact of COVID-19 pandemic lockdowns: a review and meta-analysis of longitudinal studies and natural experiments"
authors: ["Prati, Gabriele", "Mancini, Anthony D."]
year: 2021
venue: "Psychological Medicine, 51(2), 201-211"
doi_or_url: 10.1017/S0033291721000015
verified: true
verified_via: https://api.crossref.org/works/10.1017/S0033291721000015
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: meta-analysis
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-14
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Record re-opened 2026-12-13 at Crossref (Psychological Medicine 51(2), 201-211) and OpenAlex abstract: 25 studies, 72,004 participants, 58 effect sizes; g = 0.17 (s.e. 0.05, CI 0.06-0.24); positive functioning g = -0.12 not significant; anxiety and depression small and significant, loneliness and others not; no significant moderator. All match."
redteam_round4:
  date: 2026-12-14
  verdict: minor
  auditor: skeptic
  scope: "gate 5 red-team round 4, part B (seed 20261220), from scratch"
  checked:
    - "Crossref and OpenAlex re-opened: title, two authors, Psychological Medicine 51(2) 201-211, online 13 January 2021; no update-to or updated-by; OpenAlex is_retracted false. Crossref links a PsyArXiv preprint (doi 10.31234/osf.io/pqct5), the earlier version of this paper, not a revision."
    - "Every number checked against the abstract: 25 studies, 72,004 participants, 58 effect sizes; g = 0.17 (s.e. 0.05, 95% CI 0.06-0.24, p = 0.001); positive functioning g = -0.12 (95% CI -0.33 to 0.09); anxiety and depression significant; the other five outcomes not; seven moderators, none significant. evidence_type meta-analysis is right."
    - "Critique search: OpenAlex titles of citing works (914) filtered for comment, reply, response, critique, reanalysis, corrigendum, erratum and lockdown; no comment, reply or reanalysis of this paper found."
  fixes:
    - "Three runs of 7 or more words shared with the abstract reworded: the design sentence (title phrase), the g = 0.17 statistics line (order changed, numbers unchanged) and the list of non-significant outcomes (order changed). Script check now finds no shared 7-word run."
---
## Thesis
Lockdowns had a small effect on mental health symptoms on average, with wide variation. Most people were resilient.

## Method
Rapid review with a random-effects meta-analysis. Only longitudinal designs and natural experiments were pooled; cross-sectional surveys were left out. 25 studies, 72,004 participants, 58 effect sizes. Meta-regression on age, gender, continent, death rate, lockdown length, publication status and design. Abstract read in the Crossref record and in OpenAlex (https://api.openalex.org/works/doi:10.1017/S0033291721000015). Full text not read.

## Key findings
All from the abstract.
- Symptoms of mental ill health: a small rise, g = 0.17 (95% CI 0.06-0.24; p = 0.001; s.e. 0.05).
- Positive psychological functioning: g = -0.12 (95% CI -0.33 to 0.09), not significant.
- Anxiety and depression showed significant but small effects. Loneliness, social support, negative affect, general distress and suicide risk did not.
- Heterogeneity was substantial, and none of the tested moderators explained it.

## Replication and critique
No retraction or correction in Crossref or OpenAlex (checked 2026-12-13). Early evidence: rapid review, short follow-up, many preprints. Broadly agrees with the larger later synthesis [[sun-2023-mental-health-134-cohorts]] that average change was small. [[salanti-2024-mental-health-dose-response]] adds that stricter measures went with more distress in the first two months. [[madigan-2023-youth-depression-anxiety-meta]] finds a clearer rise in youth depression. Loneliness may differ: [[ernst-2022-loneliness-meta-analysis]].

## What it changes in the map
It is an early independent meta-analysis against the mental-health-crisis narrative. It supports resilience as the modal response to collective shocks.

## Cards that depend on it
Resilience after shocks. Pandemic social effects. Mental health crisis narrative.
