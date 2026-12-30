---
id: da-silva-2023-significance-quest-meta
type: source-note
title: "Significance Quest: A Meta-Analysis on the Association Between the Variables of the 3N Model and Violent Extremism"
authors: ["Da Silva, Caroline", "Trottier, Dominique", "Amadio, Nicolas", "Domingo, Bruno", "Sarg, Rachel", "Benbouriche, Massil"]
year: 2023
venue: "Trauma, Violence, & Abuse, 25(2), 1184-1200 (online 2023, issue dated April 2024)"
doi_or_url: 10.1177/15248380231176056
verified: true
verified_via: https://api.openalex.org/works/doi:10.1177/15248380231176056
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
redteam_round5:
  date: 2026-12-14
  verdict: minor
  auditor: skeptic
  checked:
    - "Gate 5 red-team round 5, part B (seed 20261221), from scratch. Crossref (https://api.crossref.org/works/10.1177/15248380231176056): title, six authors, TVA 25(2) 1184-1200, online 2023-06-05, print April 2024, no update-to, updated-by or relation. OpenAlex (verified_via): same record, is_retracted false; locations list the OSF preprint and a HAL copy (submitted versions), no later revision. HAL metadata gives affiliations at Lille, Outaouais, Strasbourg, Toulouse and Lorraine, none in Kruglanski's lab, so 'outside the theory's home lab' holds."
    - "Abstract re-read: every Thesis, Method and Key findings line matches. OSF preprint re-opened (https://osf.io/6muyd/download, 20 pages): 33 cross-sectional and 9 experimental; r = .15, .34, .24, .26; I-squared about 84, 94, 87 and 76; publication bias only for need among published studies (t = 3.93). All match. evidence_type meta-analysis is right."
    - "Critique search: OpenAlex cites:W4379375938 (26 works listed, all titles read): no comment, reply, correction or reanalysis. PubMed 37272343: no comment or erratum linked. No 7-word run shared with the abstract or the preprint text."
    - "Citing files checked: kruglanski-2022 note, frontier-movements-and-mobilization (r = .34, high heterogeneity), frontier/review.md, map significance-quest card. All match the note."
  fixes:
    - "Replication and critique said outcomes were 'mostly' stated intentions; the preprint (PDF p. 13) says all 42 studies measured intentions. Narrowed to all, with the locator."
redteam_round2:
  date: 2026-12-14
  verdict: pass
  auditor: skeptic
  notes:
    - "Gate 5 red-team round 2, part A (seed 20261217), from scratch. Crossref (https://api.crossref.org/works/10.1177/15248380231176056): title, six authors, TVA 25(2) 1184-1200, online 2023-06-05, print April 2024, no update-to. OpenAlex (verified_via): same record, is_retracted false. Abstract re-read: 17 reports, 42 studies, PRISMA, random effects, strong for quest, moderate for narrative and network, low for need, measurement but not sampling moderates. All match."
    - "OSF preprint re-opened (https://osf.io/6muyd/download, 20 pages): 33 cross-sectional and 9 experimental; r = .15 need, .34 quest, .24 narrative, .26 network; I-squared 84, 94, 87 and 76; publication bias detected only for need among published studies; every included study measured intentions, not behaviour (Measures and Limitations). All match the note. Included reports are dominated by Belanger, Kruglanski, Jasko, Webber and Moyano, which supports the independence caveat."
    - "evidence_type meta-analysis is right. Critique search: all 26 OpenAlex citing works scanned for comment, reply, critique, replication, reanalysis, correction or retraction; one 2024 review revisiting radicalization theories, no comment on this paper. No 7-word run shared with the abstract; no quote. No change."
---
## Thesis
The three elements of significance-quest theory, need, narrative and network, each go with violent extremism, but not equally. The pooled evidence supports the model in outline and shows that measurement choices drive what studies find.

## Method
A PRISMA-reported meta-analysis by a team outside the theory's home lab. Searches covered databases, a call for unpublished data and backward citation tracking. Seventeen reports with 42 studies met the criteria: quantitative primary data linking at least one of the three elements, or the quest itself, to violent extremism. Random-effects models pooled each link. Subgroup tests examined sampling and measurement. Abstract read on OpenAlex. The skeptic also opened the authors' open preprint of the full text on 2026-12-13 (https://osf.io/6muyd/download); the coefficients and design counts below come from it. Of the 42 studies, 33 were cross-sectional and 9 experimental.

## Key findings
- All pooled associations were statistically significant.
- The quest for significance: strong association.
- Narrative and network: moderate associations.
- Need for significance: low association.
- Results depended on how variables were measured or manipulated, not on how samples were drawn.
- Pooled correlations, read in the preprint full text: need r = .15, quest r = .34, narrative r = .24, network r = .26. Heterogeneity was high for all four.
- Publication bias was detected for the need link among published studies, and not for the other three.

## Replication and critique
No retraction (OpenAlex). This is the main independent quantitative check on [[kruglanski-2014-significance-quest]] and [[kruglanski-2022-significance-quest-theory]]. Limits: 17 reports is a thin base, and many of the primary studies come from the theory's own authors, so the pool is less independent than the meta-analysts are. Outcomes are stated intentions, not acts: the preprint says every one of the 42 studies measured violent extremism as an intention (OSF preprint, PDF p. 13); the authors name this as a limit. The designs are mostly cross-sectional, which leaves direction of cause open. The weak result for the need itself cuts against the theory's first link. The broader review [[wolfowicz-2021-radicalization-risk-factors]] finds such attitudinal factors small next to criminogenic ones.

## What it changes in the map
It lets the quest-for-significance card cite a meta-analysis. It also tells the card what to hold back: the motive alone predicts little, and the narrative and the network carry much of the weight.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[arendt-mass-atomization]]`, `[[hoffer-true-believer]]`, `[[need-to-belong]]`, `[[significance-quest]]`; frontier: `[[frontier-movements-and-mobilization]]`, `[[review]]`; other notes: `[[kruglanski-2014-significance-quest]]`, `[[kruglanski-2022-significance-quest-theory]]`.

Quest for significance. Exclusion and radical groups, see [[pfundmair-2022-exclusion-radicalism]].
