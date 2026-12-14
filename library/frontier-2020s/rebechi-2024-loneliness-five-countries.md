---
id: rebechi-2024-loneliness-five-countries
type: source-note
title: "Loneliness during the COVID-19 pandemic: Evidence from five European countries"
authors: ["Rebechi, Alessio", "Lepinteur, Anthony", "Clark, Andrew E.", "Rohde, Nicholas", "Vögele, Claus", "D'Ambrosio, Conchita"]
year: 2024
venue: "Economics & Human Biology"
doi_or_url: 10.1016/j.ehb.2024.101427
verified: true
verified_via: https://api.openalex.org/works/doi:10.1016/j.ehb.2024.101427
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-14
redteam_round5:
  date: 2026-12-14
  verdict: pass
  auditor: skeptic
  checked:
    - "Gate 5 red-team round 5, part B (seed 20261221), from scratch. Crossref (https://api.crossref.org/works/10.1016/j.ehb.2024.101427): title, six authors, volume 55, article 101427, December 2024 issue, no update-to, updated-by or relation. OpenAlex (verified_via): online 2024-08-20, is_retracted false, earlier versions IZA DP 17223 and SSRN 4926541 (submitted versions; no later revision)."
    - "Abstract re-read: every Thesis and Key findings line matches. evidence_type primary-study is right."
    - "IZA DP 17223 opened (https://docs.iza.org/dp17223.pdf, 40 pages, submitted version, author order differs): COME-HERE started in April 2020, so 'no measurement from before the pandemic' holds; the age profile by wave is shown only in appendix figures, so the note's caution that the abstract does not say whether the age gap held in each year stands."
    - "Critique search: OpenAlex cites:W4401794226 (27 works listed, all titles read): no comment, reply, correction or replication. Europe PMC record for PMID 39167991: no comment or correction list. No 7-word run shared with the abstract or the IZA text."
    - "Citing files checked: frontier/review.md and frontier-pandemic-collective-behaviour (youngest loneliest, no pre-2020 baseline) and orben-2020 note match. Mismatch outside this unit, reported: ledger/claims/lasting-isolation-residue.md says the youngest were the loneliest 'through 2022', which this note says the abstract does not support."
redteam_round3:
  date: 2026-12-14
  verdict: minor
  auditor: skeptic
  scope: "gate 5 red-team round 3, part A (seed 20261219), from scratch"
  checked:
    - "OpenAlex (verified_via) re-opened: title, six authors, Economics and Human Biology 55, 101427, online 20 August 2024, is_retracted false, open access (hybrid), 28 citing works; earlier versions listed as IZA DP 17223 and SSRN 4926541. Crossref re-opened: same title and six authors, volume 55, article 101427, December 2024 issue, no update-to or updated-by."
    - "Every Thesis and Key findings claim checked against the abstract: April 2020 peak, U-shape in 2020, stable in 2021 and 2022; women lonelier; partner, education, income and work protective; age profile shifted to the youngest; containment raised and economic support lowered loneliness; recent deaths minor. All supported. evidence_type primary-study is right."
    - "Critique search: all 27 OpenAlex citing works (cites:W4401794226) listed by title; none is a comment, reply, critique or replication. PubMed 39167991 has no CommentsCorrections entry. Full text not reachable (IZA 403; EconStor and HAL served HTML), so sample size and countries stay unverified, as the note says."
  fixes:
    - "Method shared a 7-word run with the abstract (the opening phrase on the survey data); reworded."
    - "What it changes said young adults carried the largest burden through 2022. The abstract reports the shifted age profile for the panel as a whole, not by year; narrowed."
---
## Thesis
Loneliness during the pandemic followed policy. It rose when governments tightened containment and fell when they gave economic support. The pandemic also changed who is loneliest.

## Method
COME-HERE, a survey that re-interviewed the same people every quarter in five European countries, from 2020 to 2022. Published in volume 55, article 101427. The authors chart prevalence over time, model individual predictors of loneliness, and relate loneliness to containment rules, economic support and recent deaths. Abstract read on OpenAlex. Sample size and country names are not in the abstract. Not verified.

## Key findings
- Loneliness peaked in April 2020.
- It followed a U-shape through the rest of 2020, then stayed fairly stable through 2021 and 2022.
- Women were lonelier. A partner, education, income and work were protective, as before the pandemic.
- The age profile shifted: the youngest became the loneliest group.
- Containment policy raised loneliness. Government economic support lowered it.
- The number of recent deaths had only a minor effect.

## Replication and critique
- No retraction on the OpenAlex record. No replication found.
- The panel starts in 2020, so it has no measurement from before the pandemic. The claim that the age profile shifted rests on comparison with earlier literature.
- The data stop in 2022. Lasting effects after that are not covered.
- Pooled before-and-after evidence shows a small average rise: [[ernst-2022-loneliness-meta-analysis]].

## What it changes in the map
It supports the cohort part of the residue claim: in this 2020 to 2022 panel the youngest were the loneliest age group, a shift from the age profile in work before the pandemic. The abstract does not say whether the age gap held in each year to 2022. It ties the effect to policy stringency, which gives the hypothesis a dose-response test across countries. The mechanism for an age effect is argued in [[orben-2020-social-deprivation-adolescence]].

## Cards that depend on it
Isolation residue; loneliness; cohort effects; policy effects on social behaviour.
