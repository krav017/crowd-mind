---
id: fletcher-2024-understanding-mass-panic
type: source-note
title: "Understanding Mass Panic"
authors: ["Fletcher, Henry W.", "Aunger, Robert V."]
year: 2024
venue: "Journal of Applied Social Science, 18(2), 288-308"
doi_or_url: 10.1177/19367244241245702
verified: true
verified_via: https://api.openalex.org/works/doi:10.1177/19367244241245702
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: theory
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-20
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Record and abstract re-fetched on OpenAlex and Crossref: title, authors, year, 18(2), pages 288-308 match; no retraction flag; 5 citations."
    - "evidence_type theory is honest: the abstract describes a conceptual model built from case studies with no stated search or test."
  fixes:
    - "'quarantelli-1954-panic ... find panic rare' overstated that note, whose abstract gives no frequency; reworded."
redteam_r7:
  verdict: pass
  date: '2026-12-20'
  reviewer: skeptic
  opened:
  - 'https://api.openalex.org/works/doi:10.1177/19367244241245702 (200): title, Fletcher and Aunger, Journal of Applied Social Science 18(2) 288-308, 2024, is_retracted false, 6 citing works; abstract rebuilt.'
  - 'https://api.crossref.org/works/10.1177/19367244241245702 (200): same record; no update-to, updated-by or relation; updates filter empty.'
  - 'https://researchonline.lshtm.ac.uk/id/eprint/4681023/1/Fletcher-etal-2024-Understanding-mass-panic.pdf (200, 21 pages, CC BY; every page has a text layer): Introduction, definitions and Methods read.'
  - 'Titles of all 5 works citing it on OpenAlex: none is a reply, comment or critique.'
  checked:
  - 'Every Key findings bullet matches the abstract. The full text supports the Weak points: cases were found by a library and journal search on mass panic or mass hysteria and compared as case studies (Methods); nine cases are listed in Table 3; there is no quantitative test. The authors themselves set stampedes and physical disasters apart from mass panic, which fits the What it changes scope sentence.'
  - evidence_type theory and access open are right. No 7-word run shared with the abstract or full text.
  fixes: 'None. Optional for the librarian: Method could record the full-text search terms and the nine cases.'
---
## Thesis
Mass panic is real and can be modelled. It shows up as contagious behaviour such as avoiding social contact, bank withdrawals and panic buying, and it spreads because people copy each other when a crisis is uncertain.

## Method
A conceptual paper. The authors compare case studies of mass panic from several countries, look for what they share, and build a model from the common features. The abstract reports no systematic search, no case count and no quantitative test.

## Key findings
- Panics arise around pathogens, bank failures and fears about supplies.
- Each person processes outside signals through their own perceptions and biases until a threshold is crossed and panic behaviour starts.
- Imitation under uncertainty then spreads the behaviour from person to person.
- The model is offered to decision-makers as a way to keep public responses orderly.

## Replication and critique
OpenAlex flags no retraction and lists few citations so far. This note is held as the opposing view, not as support. Weak points: cases were picked because they were called panics, so the method cannot show how often panic occurs. Withdrawing deposits from a failing bank or stocking up before a shortage can be a sensible response to what others are doing, which is the definitional problem set out in [[haghani-2019-panic-irrationality-herding]]. The contagion premise is disputed by [[dezecache-2015-contagion-limits]]. The paper also covers slow economic and health behaviour, not flight from a physical threat, where [[fahy-2012-panic-fire]] reports panic to be very rare and [[quarantelli-1954-panic]] defines it narrowly.

## What it changes in the map
It shows the panic concept is alive in applied policy writing after 70 years of critique. The card should state the scope of the myth claim: it is strongest for physical emergencies and weaker for runs and hoarding, where threshold models fit.

## Cards that depend on it
The panic myth. Bank runs and panic buying. Threshold models of collective behaviour.
