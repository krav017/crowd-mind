---
id: schelling-1978-micromotives
type: source-note
title: "Micromotives and Macrobehavior"
authors: ["Schelling, Thomas C."]
year: 1978
venue: "W. W. Norton"
doi_or_url: https://openlibrary.org/works/OL2259853W
verified: true
verified_via: https://openlibrary.org/works/OL2259853W.json
verified_on: 2026-12-13
unverified_reason:
access: book
tier: D
evidence_type: book
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'absence-triage-T1 L-A twin of X0065; Appendix A'
  opened:
  - 'https://api.openalex.org/works/doi:10.1086/507856 (200): Bruch and Mare, abstract read.'
  changed:
  - 'Replication and critique: the name-and-DOI citation of the 2006 neighbourhood-choice paper became a link to its note. No fact changed.'
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. Links that replace name-and-DOI citations: each target note exists, is verified: true and carries the same DOI; the kept sentence agrees with that note.", verdict: pass}
redteam_fix_r1: {date: 2026-12-26, changed: "Replication and critique: the Bruch and Mare reply is now summarised from the opened PMC full text (code error, 2006 simulation result withdrawn); deps line lists citing files"}
skeptic_redteam_fix_r1: {date: 2026-12-27, checked: "git diff 81371a7 read. Reply opened in full at PMC4214614 (eutils efetch, 200): error in the computer code; the 2006 findings for continuous functions were wrong; realistic preferences can give high segregation; the form of the preference function still affects the dynamics; the commenters' finding of more segregation under continuous rules is put down to too few time steps. The new sentences match and do not overstate: the authors withdraw the simulation result, not the article. Comment's preprint abstract opened at arXiv 0801.0719v1: unchanged sentences match. No run of 7 or more words shared, names apart. Fixed in place: the deps line left out simulations/threshold/README.md, which lists the note as a source.", verdict: minor}
---
## Thesis
The book argues that individual choices that each depend on what others choose add up to group patterns that nobody intended and that often nobody wants. The aggregate cannot be read back as a picture of individual motives. Schelling shows this with a small set of simple models: sorting and mixing, critical mass, tipping, and binary choices with externalities.

## Method
A book of essays built on thought experiments and very simple models, some worked by hand on a grid of coins. The best known is the neighbourhood sorting model: agents of two types move when too few neighbours are like them. The record was confirmed in Open Library (W. W. Norton, 1978), whose description says the book examines how individual decisions combine into unexpected aggregate results. The book itself was not opened. Later Norton editions exist.

## Key findings
- These are the book's model results as commonly reported. They are demonstrations of what is possible, not measurements.
- Mild individual preferences for similar neighbours can generate strong segregation at the level of the whole area.
- Many collective processes have a critical mass: below it they die out, above it they sustain themselves.
- Tipping describes a mix that unravels once it passes a certain ratio.
- Equilibria reached by uncoordinated choice can be worse for everyone than available alternatives.
- No numbers recorded; none were read on an opened page.

## Replication and critique
No retraction; this is theory, not data. The segregation model has been tested against survey data with mixed results. Clark (1991, Demography, doi 10.2307/2061333; abstract opened via OpenAlex search) found that measured preference schedules had a different shape from the one Schelling assumed, yet still pointed to mixed neighbourhoods being hard to sustain. [[bruch-2006-neighborhood-choice]] argued that high segregation in such models needs threshold-shaped preferences. With continuous responses to racial mix, which their vignette data showed, preferences alone did not produce it. The simulation half of that result was later withdrawn by its authors. A published comment by van de Rijt, Siegel and Macy (2009, American Journal of Sociology, doi 10.1086/588795; preprint abstract opened at https://arxiv.org/abs/0801.0719v1) reports that they rebuilt the model and found the published results for linear and empirical preferences to be incorrect. In their runs, continuous preferences gave integration only when ethnic preference was weak relative to chance; with strong preferences, linear functions produced more segregation than thresholds, the reverse of the original claim. Bruch and Mare published a reply in the same issue (doi 10.1086/597599; author manuscript open as PMC4214614, full text opened 2026-12-26). They report an error in their simulation code, state that their 2006 results for continuous preference functions were wrong, and accept that realistic preferences can produce high segregation. They keep the narrower claim that the shape of the preference function affects how segregation develops, and they dispute the commenters' report that continuous rules end more segregated than thresholds. Do not cite Bruch and Mare 2006 as evidence against Schelling. The general lesson is that the model proves sufficiency, not that preferences are the actual cause of observed segregation; discrimination, prices and policy are rivals.

## What it changes in the map
It supplies the core micro-to-macro warning for every branch: do not infer what individuals want from what the crowd does. It also gives the vocabulary of critical mass and tipping used across markets, movements and adoption.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[agent-based-models]]`, `[[schelling-tipping]]`; other notes: `[[schelling-1971-dynamic-models-segregation]]`, `simulations/threshold/README.md`.

Companion to [[granovetter-1978-threshold]].
