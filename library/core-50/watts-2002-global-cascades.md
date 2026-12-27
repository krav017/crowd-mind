---
id: watts-2002-global-cascades
type: source-note
title: "A simple model of global cascades on random networks"
authors: ["Watts, Duncan J."]
year: 2002
venue: "Proceedings of the National Academy of Sciences, 99(9), 5766-5771"
doi_or_url: 10.1073/pnas.082090499
verified: true
verified_via: https://api.crossref.org/works/10.1073/pnas.082090499
verified_on: 2026-12-13
unverified_reason:
access: open
tier: D
evidence_type: theory
independence_group:
shares_authors_with: [watts-2007-influentials]
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the abstract of another library source; no fact changed"}
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'absence-triage-T1 Appendix A'
  opened:
  - 'library notes watts-2007-influentials (DOIs match the ones named here; statements compared with each note).'
  changed:
  - 'Studies named by DOI or record address are now links to their notes: watts-2007-influentials. No fact changed.'
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. Links that replace name-and-DOI citations: each target note exists, is verified: true and carries the same DOI; the kept sentence agrees with that note. Reworded sentence checked against the Watts and Dodds abstract re-fetched at OpenAlex (doi 10.1086/518527).", verdict: pass}
librarian_twin_r8: {date: 2026-12-27, changed: "author rule of 2026-12-27 (DECISIONS.md): link set to watts-2007 and stated in the text; author lists and author IDs opened today at OpenAlex; deps line lists the citing files"}
skeptic_twin_r8: {date: 2026-12-27, checked: "OpenAlex author lists opened for this note and the notes it is joined to: same first author, link right under the author rule; joined unit recomputed with the validator's functions, no solid grade touched, and no citing card or claim states a count that turns false. Dependents list checked. wording_check offline: 0 prose hits", verdict: pass}
---
## Thesis
Very large cascades can start from a tiny shock, and they are rare. Watts explains both facts with one model. People sit on a sparse random network. Each person switches when a large enough share of their own neighbours has switched. Whether a small seed goes global depends on the structure of the network around it.

## Method
A formal model with analysis and simulation. It puts the threshold rule of [[granovetter-1978-threshold]] onto a random graph, so each agent sees only its neighbours. The abstract was read at https://api.openalex.org/works/doi:10.1073/pnas.082090499. There is no empirical data.

## Key findings
- Global cascades are possible only in a window of network connectivity.
- At the sparse edge, spread is limited by missing links. Cascade sizes follow a power law, as in percolation.
- At the dense edge, spread is limited by the stability of each node, because one active neighbour is too small a share to tip anyone. Cascade sizes become bimodal: almost nothing, or almost everything. This regime is harder to foresee.
- Highly connected nodes are much better triggers than average nodes in the sparse regime, when the number of neighbours is very unequal. They lose that advantage in the dense regime.
- More varied thresholds make the system more fragile. A more varied degree distribution makes it more robust.

## Replication and critique
OpenAlex flags no retraction. The model is a theory result, so the test is whether it survives changed assumptions. Gleeson and Cahalane (2007, Physical Review E, doi 10.1103/physreve.75.056103; abstract opened via OpenAlex search) solved the average cascade size analytically and showed that the conditions for global cascades depend sensitively on seed size. Watts and Dodds (2007, [[watts-2007-influentials]]) used the same family of simulations and found that what mostly drives large cascades is a critical mass of people who are easily influenced, not a few influentials. Watts is first author of both, and of [[watts-1998-small-world-networks]]; the three notes are linked and count as one independent unit. The main limits are the random-graph assumption, which removes clustering, and fixed thresholds that nobody observes directly. [[centola-2018-how-behavior-spreads]] argues that clustering matters a great deal for threshold spread.

## What it changes in the map
It moves tipping from a well-mixed crowd to a network. It gives a mechanism for "same shock, different outcome". It warns that in dense systems a cascade is close to all-or-nothing and that hindsight stories about the trigger are weak.

## Cards that depend on it
As of 2026-12-27 these files cite the note (grep of `map`, `ledger`, `cases`, `frontier`, `mind`, `synthesis`, `exams`, `methods`, `applications`): card [[threshold-models]].
