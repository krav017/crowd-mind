---
id: schelling-1971-dynamic-models-segregation
type: source-note
title: "Dynamic models of segregation"
authors: ["Schelling, Thomas C."]
year: 1971
venue: "Journal of Mathematical Sociology, 1(2), 143-186"
doi_or_url: 10.1080/0022250X.1971.9989794
verified: true
verified_via: https://api.openalex.org/works/doi:10.1080/0022250X.1971.9989794
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: bench
evidence_type: theory
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'absence-triage-T1 X0065 (L-A); Appendix A'
  opened:
  - 'https://api.openalex.org/works/doi:10.1086/507856 (200): Bruch and Mare, abstract read; the abstract speaks of high levels of segregation.'
  changed:
  - 'Replication and critique: the name-and-DOI citation became a link to the note; the stale no-note clause was cut; "segregation" narrowed to "high segregation", as the abstract has it. The correction sentence that follows is unchanged.'
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. Links that replace name-and-DOI citations: each target note exists, is verified: true and carries the same DOI; the kept sentence agrees with that note. Narrowing to high segregation checked against the Bruch and Mare abstract re-fetched at OpenAlex (doi 10.1086/507856): high levels of segregation need a threshold function; vignettes show continuous response.", verdict: pass}
redteam_fix_r1: {date: 2026-12-26, changed: "Replication and critique: the Bruch and Mare simulation result is now recorded as corrected by its authors in their 2009 reply (PMC4214614, opened today); deps line lists citing files"}
skeptic_redteam_fix_r1: {date: 2026-12-27, checked: "git diff 81371a7 read line by line. Full text of the reply opened today (PMC4214614, eutils efetch XML): the authors report a code error, call their continuous-function findings wrong, accept that realistic preferences can give high segregation, and keep the claim that functional form shapes the dynamics. All four new statements agree. OpenAlex record of doi 10.1086/597599 and the arXiv abstract of the comment (0801.0719v1) opened: the sentences on the comment agree. For the librarian: the reply also calls the comment's result on linear functions an effect of too few time steps; the sentence here is scoped to the commenters' own runs, so it stands. Deps line checked by grep.", verdict: pass}
---
## Thesis
Strong segregation can emerge from many individual location choices, even when no single person wants it. The pattern at the top does not mirror the motives at the bottom.

## Method
Abstract theory, no field data. The paper has three parts. First, a simulation: members of two visible groups move across a space, each judging a neighbourhood centred on their own position. Second, an analytic model of a bounded area that people enter or leave. Third, an application of that analysis to neighbourhood tipping. Record confirmed via Crossref and OpenAlex; abstract read on OpenAlex. Grid sizes and tolerance values were not on an opened page.

## Key findings
- Movement dynamics produce more separation than individual preferences ask for.
- Collective results do not map simply onto individual incentives.
- Motives cannot usually be inferred from the aggregate pattern. A segregated map does not prove strong prejudice.
- The models generate side effects such as density and vacancy patterns.
- The author says a general theory of tipping "begins to emerge" from the bounded-area analysis.

## Replication and critique
No retraction (OpenAlex). The model has been reproduced in simulation many times; that confirms the logic, not the real-world fit. Field tests disagree. [[card-2008-tipping-segregation]] finds tipping-like jumps in white population flows in United States census tracts. [[easterly-2009-racial-tipping-point]] uses similar data and reports that the model's predictions mostly fail. [[bruch-2006-neighborhood-choice]] reported in 2006 that high segregation in such models needs threshold-shaped preferences, and that survey vignettes show smooth preferences instead. The simulation half of that result was withdrawn by its authors. A published comment by van de Rijt, Siegel and Macy (2009, American Journal of Sociology, doi 10.1086/588795; preprint abstract opened at https://arxiv.org/abs/0801.0719v1) reports that a rebuild of the model found the published results for linear and empirical preferences to be incorrect. In their runs, strong ethnic preferences gave more segregation with linear functions than with thresholds. In their reply (2009, doi 10.1086/597599, author manuscript open as PMC4214614, full text opened 2026-12-26) Bruch and Mare report an error in their simulation code. They state that their 2006 results for continuous preference functions were wrong, and they accept that realistic preferences can produce high segregation. They keep the narrower claim that the shape of the preference function affects how segregation develops. Do not cite Bruch and Mare 2006 as evidence against Schelling; see [[schelling-1978-micromotives]]. (Critique added by the skeptic on 2026-12-13.)

## What it changes in the map
Founding source for Schelling tipping. The same ideas appear in book form in [[schelling-1978-micromotives]]. Treat it as a proof of possibility: mild preferences can yield sharp sorting. Whether real neighbourhoods tip at a point is an empirical question with mixed answers.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[agent-based-models]]`, `[[schelling-tipping]]`; methods: `[[simulation]]`; other notes: `[[bruch-2006-neighborhood-choice]]`, `[[card-2008-tipping-segregation]]`, `[[easterly-2009-racial-tipping-point]]`, `[[windrum-2007-empirical-validation-abm]]`.
