---
id: dodds-2003-global-social-search
type: source-note
title: "An Experimental Study of Search in Global Social Networks"
authors: ["Dodds, Peter Sheridan", "Muhamad, Roby", "Watts, Duncan J."]
year: 2003
venue: "Science, 301(5634), 827-829"
doi_or_url: 10.1126/science.1081058
verified: true
verified_via: https://api.openalex.org/works/doi:10.1126/science.1081058
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: bench
evidence_type: replication
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
skeptic_twin_r5: {date: 2026-12-27, checked: "git diff HEAD: deps line only; the three citing files equal a fresh grep of the nine folders. Body read; no absence line to try. wording_check offline: 0 prose hits.", verdict: pass}
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched by the skeptic at https://api.openalex.org/works/doi:10.1126/science.1081058; title, authors, year, venue, pages and every number compared with the opened abstract; no retraction flag; wording is not close to the abstract"
    - "evidence_type replication kept: it is a conceptual replication, as the note says, and it shares an author with watts-1998-small-world-networks, so those two count as one team"
    - "red-team 2026-12-13 (second pass): first Key findings bullet repeated a 9-word run from the abstract; reworded. Numbers 60,000, 18, 13 and 5 to 7 re-confirmed in the abstract."
librarian_twin_r5: {date: 2026-12-27, changed: "deps line lists the citing files; body unchanged"}
---
## Thesis
A modern, global repeat of the small-world experiment. It asks whether ordinary people can route a message to a distant stranger, and which ties they use.

## Method
Field experiment by e-mail. The abstract reports more than 60,000 participants trying to reach one of 18 targets in 13 countries by forwarding a message to an acquaintance. The authors model the dropout of chains to estimate what path lengths would be without attrition. Record and abstract opened on OpenAlex. This is a conceptual replication of [[travers-1969-small-world-experiment]] in a new medium and at larger scale.

## Key findings
- After correcting for attrition, the estimated median chain is 5 to 7 steps long. The figure varies with how far apart source and target are.
- Successful chains ran mainly through ties of intermediate to weak strength.
- Success did not depend on highly connected hubs.
- Successful chains leaned on professional ties more than failed ones did.
- Small changes in chain length or in willingness to forward produce large changes in whether a target is reached.

## Replication and critique
No retraction flag on OpenAlex. The abstract gives no completion count; the authors stress that actual success depends strongly on incentives, which signals heavy attrition. So the study confirms short paths in principle and questions reachability in practice. The no-hubs result contradicts the funnelling reported in the 1969 study. The weak-tie result fits [[granovetter-1973-weak-ties]]. Full-graph data in [[backstrom-2011-four-degrees]] measure distance without relying on human search.

## What it changes in the map
Separate two claims: short paths exist (supported) and people reliably find them (weak without motivation). Hubs are not required for search.

## Cards that depend on it
As of 2026-12-27 these files cite the note (grep of `map`, `ledger`, `cases`, `frontier`, `mind`, `synthesis`, `exams`, `methods`, `applications`): cards [[clustering-and-weak-ties]], [[small-world-networks]]; claims [[weak-ties-carry-novel-opportunities]].
