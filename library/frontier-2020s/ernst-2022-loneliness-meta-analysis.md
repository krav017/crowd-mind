---
id: ernst-2022-loneliness-meta-analysis
type: source-note
title: "Loneliness before and during the COVID-19 pandemic: A systematic review with meta-analysis"
authors: ["Ernst, Mareike", "Niederer, Daniel", "Werner, Antonia M.", "Czaja, Sara J.", "Mikton, Christopher", "Ong, Anthony D.", "Rosen, Tony", "Brähler, Elmar", "Beutel, Manfred E."]
year: 2022
venue: "American Psychologist"
doi_or_url: 10.1037/amp0001005
verified: true
verified_via: https://api.openalex.org/works/doi:10.1037/amp0001005
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: meta-analysis
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-26
redteam_round5:
  date: 2026-12-14
  verdict: minor
  auditor: skeptic
  checked: "Crossref (American Psychologist 77(5), 660-677, July 2022, nine authors, no update-to or updated-by; has-preprint 10.31234/osf.io/wjx5v) and OpenAlex (W4229451984, is_retracted false, hybrid open access) re-opened. Every number checked against the OpenAlex abstract: PROSPERO registration, search to 5 December 2021, 6,850 records, 34 studies included (longitudinal 23, pseudo-longitudinal 9, both designs 2), 215,026 participants, ROBINS-I, random effects, 45,734 longitudinal, 19 studies SMD 0.27 (0.14 to 0.40), 8 studies logOR 0.33 (0.04 to 0.62), I-squared 98% and 96%, robustness to bias, design and baseline timing. evidence_type meta-analysis right. Critique search: OpenAlex works citing the DOI (713 records, titles scanned for comment, reply, correction, erratum, reanalysis) and Crossref updates filter: none. No 7-word run shared with the abstract. buecker-2021 and sun-2023 statements match those notes. Citing files grepped: all match the note, but see the twin flag in the round report (need-to-belong card)."
  fixes:
    - "Thesis said the pooled studies measured 'the same people or matched samples'. Pseudo-longitudinal studies compare separate samples; the abstract does not say they were matched. Reworded to 'comparable samples drawn at both times'."
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. Wording-only change.", verdict: pass}
---
## Thesis
Loneliness rose during the pandemic compared with before it, but only by a small amount on average. The authors base this on studies that measured loneliness before and during the pandemic, either in the same people or in comparable samples drawn at both times.

## Method
A systematic review with meta-analysis, registered at PROSPERO, in volume 77, issue 5, pages 660 to 677. The search ran to 5 December 2021 and returned 6,850 records. Thirty-four studies with 215,026 participants were included: 23 longitudinal, 9 pseudo-longitudinal and 2 with both designs. Risk of bias was rated with ROBINS-I. Random-effects models pooled the results. Abstract read on OpenAlex.

## Key findings
- Longitudinal studies only, 45,734 participants in total.
- Loneliness scores rose: 19 studies, standardized mean difference 0.27, 95% interval 0.14 to 0.40.
- Prevalence rose: 8 studies, log odds ratio 0.33, 95% interval 0.04 to 0.62.
- Heterogeneity was very high, with I-squared of 98% and 96%.
- Results held across bias ratings, designs and timing of the baseline.

## Replication and critique
- No retraction on the OpenAlex record.
- An earlier review found that rises showed up mainly when the baseline was months or years old: [[buecker-2021-loneliness-covid-review]].
- A meta-analysis of 134 cohorts found little or no change in general mental health: [[sun-2023-mental-health-134-cohorts]]. The outcome differs, but the size is similar: small.
- The search stops in 2021. The review cannot say whether the rise lasted.
- With heterogeneity this high, the average hides groups that moved in different directions.

## What it changes in the map
It establishes that an isolation effect existed and that it was small on average. The residue claim needs two further steps this paper cannot give: persistence after restrictions ended, and concentration in specific cohorts. The high heterogeneity leaves room for the second.

## Cards that depend on it
Isolation residue; loneliness; pandemic social effects; cohort effects.
