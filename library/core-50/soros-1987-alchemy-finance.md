---
id: soros-1987-alchemy-finance
type: source-note
title: "The Alchemy of Finance: Reading the Mind of the Market"
authors: ["Soros, George"]
year: 1987
venue: "Simon and Schuster, New York"
doi_or_url: https://openlibrary.org/books/OL2376425M
verified: true
verified_via: https://openlibrary.org/books/OL2376425M.json
verified_on: 2026-12-13
unverified_reason:
access: book
tier: F
evidence_type: book
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'absence-triage-T1 Appendix A'
  opened:
  - 'library notes notturno-2013-soros-popper (DOIs match the ones named here; statements compared with each note).'
  changed:
  - 'Studies named by DOI or record address are now links to their notes: notturno-2013-soros-popper. No fact changed.'
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. Links that replace name-and-DOI citations: each target note exists, is verified: true and carries the same DOI; the kept sentence agrees with that note.", verdict: pass}
redteam_fix_r1: {date: 2026-12-26, changed: "Two held papers from the 2013 special issue and one held review of a narrower price feedback are carried into Replication and critique from their notes, with what each keeps and drops of the theory; dependents line regenerated."}
skeptic_redteam_fix_r1: {date: 2026-12-27, checked: "git diff 81371a7 read line by line. The new sentences on Cross, Hommes, Bond and Notturno compared with the held notes and their abstracts; the Hommes working paper (papers.tinbergen.nl/13206.pdf) opened for the laboratory markets: trend-following rules, prices away from the rational benchmark. That paper's footnote 2 names a similar result from another team (Asparouhova et al. 2013), which is not among the experiments it reports, so 'in one laboratory' stands for those. Open Library edition record, Bronk abstract at OpenAlex and the Wikipedia page re-opened. Dependents line compared with grep. No run of 7 or more words shared with the opened texts.", verdict: pass}
---
## Thesis
Market participants act on flawed views, and their actions change the very facts those views are about. Soros calls this two-way loop reflexivity. Prices do not only reflect fundamentals; they also alter them, for example through the credit that rising collateral values unlock. The loop can reinforce itself for a long time, then reverse. Markets therefore tend toward boom and bust, not toward a resting point.

## Method
A practitioner's book. It sets out the theory in words, applies it to historical cases and records the author's own trading decisions as a running test. There is no formal model and no statistical test. The Open Library record shows a 1987 Simon and Schuster edition of 351 pages, Library of Congress number 87004745. Open Library also lists Wiley editions dated 1994 and 2003. The book was not opened. Content was oriented from https://en.wikipedia.org/wiki/Reflexivity_(social_theory) and from Soros's own 2013 restatement.

## Key findings
- Beliefs and fundamentals feed each other. Rising prices can improve the fundamentals that are used to justify them.
- Lending is the standard example. Banks relax standards when property prices rise and tighten them when prices fall, which amplifies both phases.
- Self-reinforcing runs end when sentiment turns, and the same loop then works downward.
- These are qualitative claims. The book offers no measured effect sizes.

## Replication and critique
The theory is a framework, not a tested model. The Wikipedia page above says mainstream economics showed little interest for decades and more after the 2008 crash; that is a secondary report, not a measured fact. In 2013 the Journal of Economic Methodology ran a special issue on it, with Soros's restatement (doi 10.1080/1350178x.2013.859415) and replies, found at https://api.openalex.org/works?search=Soros+reflexivity+fallibility+human+uncertainty+principle. Notturno ([[notturno-2013-soros-popper]]) accepts that fallibility and reflexivity matter but disputes Soros's account of scientific method. Two more papers from that issue are in the library. [[cross-2013-reflections-soros]], a friendly critique, rejects reflexivity as a clean line between economics and the physical sciences and keeps the dynamic claim, which it restates as learning by agents with limited information and backs with simulations, not field data. [[hommes-2013-reflexivity-expectations-feedback]] restates reflexivity as expectations feedback and reports laboratory markets where participants settle on trend-following forecasts and prices stay far from the rational benchmark; that is evidence from small-stakes experiments in one laboratory. Outside the issue, [[bond-2012-real-effects-financial-markets]] reviews a narrower feedback in mainstream finance, where decision makers learn rationally from prices; it does not need the biased beliefs that drive Soros's loop. Bronk (2018, doi 10.4324/9781315471617-23, opening text read at OpenAlex) says Soros worked the ideas out mostly alone and that they are bold but unrefined. He adds that uncertainty was already central for Knight, Keynes, Hayek and Shackle. The trading diary is a single self-reported track record. It cannot separate skill from luck. The theory does not say when a loop will reverse, so it is hard to falsify.

## What it changes in the map
It gives the map the idea that crowd beliefs can make themselves true for a while through credit and prices. Use it as a lens for feedback, with the grade of a plausible but weakly tested theory.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[market-reflexivity]]`, `[[reflexivity]]`; other notes: `[[bond-2012-real-effects-financial-markets]]`, `[[cross-2013-reflections-soros]]`, `[[hommes-2013-reflexivity-expectations-feedback]]`, `[[notturno-2013-soros-popper]]`.
