---
id: henein-2008-crowds-made-of-people
type: source-note
title: "Crowds are made of people: human factors in microscopic crowd models"
authors: ["Henein, Colin Marc"]
year: 2008
venue: "Doctoral dissertation, Carleton University"
doi_or_url: 10.22215/etd/2008-06602
verified: true
verified_via: https://api.openalex.org/works/doi:10.22215/etd/2008-06602
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: primary-study
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-26
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "OpenAlex and Crossref records re-fetched: dissertation, Carleton University, 2008; the three findings match the abstract."
    - "Added one sentence: the abstract ties the Riverfront reconstruction to the third demonstration but reports no result specific to it."
librarian_wording_p8: {date: 2026-12-20, runs: 3, change: "reworded runs shared with the source text; no fact changed"}
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'wording-flags-2 (W44)'
  opened:
  - 'https://api.openalex.org/works/doi:10.22215/etd/2008-06602 (200): abstract read; it names the event by band and venue and gives no year.'
  changed:
  - 'Method: the year 1979 is cut; no opened page behind this note gives it.'
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read by the skeptic; OpenAlex abstract names the Who concert at Riverfront Coliseum, no year.", verdict: pass, signature: "signature written 2026-12-27 by the orchestrator on the owner's approval, from the skeptic's verdict recorded in commit 4dd8e51; note unchanged since"}
---
## Thesis
Crowd simulations that model only physics miss what people know, intend and tell each other. Putting simple human behaviours inside a microscopic movement model reproduces how crushes build.

## Method
A doctoral thesis in computer simulation. It extends an existing agent-based crowd model with three behaviours: voluntary pushing with a force and injury measure, spreading of spatial information, and communication from the front of a crowd to the back. The third demonstration includes a rebuilt version of the crush at a Who concert at Riverfront Coliseum. The abstract gives no year for that event. The abstract does not say what the reconstruction itself found. The abstract was read on OpenAlex; Crossref lists the work as a Carleton University dissertation. The full text was not read.

## Key findings
From the abstract; no numbers are given there.
- When only a few agents push from the rear, jamming and injuries can result close to the front.
- When agents hold different knowledge they work at cross-purposes, and in a strongly driven crowd this produces injuries. Communication resolves it.
- When people at the front can signal backwards, force in the crowd falls and injuries drop; the price is often slower movement.

## Replication and critique
OpenAlex flags no retraction. A thesis is examined but is not a journal article; a related conference chapter exists (Henein and White, 2009, DOI 10.1007/978-3-642-04504-2_28). A simulation shows that a mechanism is sufficient, not that it operated on the night. The model's rules were set by the author. Its picture matches the interviews in [[johnson-1987-who-concert]]: people at the back could not know what was happening at the doors. Compare the panic-driven model in [[helbing-2000-escape-panic]].

## What it changes in the map
It gives the Cincinnati case a mechanism other than panic: missing front-to-back information in a dense queue.

## Cards that depend on it
Crowd crush versus stampede. Crowd crushes from density. Information gaps in crowds.
