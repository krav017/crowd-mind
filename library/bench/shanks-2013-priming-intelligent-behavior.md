---
id: shanks-2013-priming-intelligent-behavior
type: source-note
title: "Priming Intelligent Behavior: An Elusive Phenomenon"
authors: ["Shanks, David R.", "Newell, Ben R.", "Lee, Eun Hee", "Balakrishnan, Divya", "Ekelund, Lisa", "Cenac, Zarus", "Kavvadia, Fragkiski", "Moore, Christopher"]
year: 2013
venue: "PLoS ONE, 8(4), e56515"
doi_or_url: 10.1371/journal.pone.0056515
verified: true
verified_via: https://api.openalex.org/works/doi:10.1371/journal.pone.0056515
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: replication
independence_group: 
shares_authors_with: [odonnell-2018-professor-priming-rrr]
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "none; record re-fetched and abstract compared with the note"
redteam_fix_r1: {date: 2026-12-26, changed: "Replication and critique: the registered report is no longer called an independent team, since Crossref lists Shanks and Newell among its authors; shares_authors_with set; deps line names the claim that cites the note"}
skeptic_redteam_fix_r1: {date: 2026-12-27, checked: "Crossref record 10.1177/1745691618755704 opened: 124 authors, Shanks and Newell among them; its abstract gives 23 labs and N = 4,493. Abstract and author list of this paper opened: 9 experiments, 475 participants, no author of the 1998 original. shares_authors_with is right, so the two notes are one unit. Deps line matches a grep.", verdict: pass}
---
## Thesis
Thinking about professors or soccer hooligans does not change how well people answer general knowledge questions. The intelligence-priming effect could not be produced.

## Method
Nine experiments with 475 participants in total, as stated in the abstract read via OpenAlex. The team used the procedures of the earlier intelligence-priming studies and several variants of them. They added a Bayesian analysis to weigh the null hypothesis against the priming hypothesis.

## Key findings
- None of the 9 experiments produced the priming effect.
- Financial incentives did raise test performance, so the test was sensitive to a real manipulation.
- The Bayesian analysis gave considerable support to the null hypothesis.
- The authors read this as fitting ordinary word priming, which generalises narrowly and fades fast.

## Replication and critique
A later 23-lab registered report with 4,493 participants reached the same result: [[odonnell-2018-professor-priming-rrr]]. That report replicates the same original finding by Dijksterhuis and van Knippenberg (1998). Its 124 authors include Shanks and Newell, the first two authors of this paper (Crossref record for DOI 10.1177/1745691618755704, opened 2026-12-26). So the two notes share authors and count as one independent unit, not two. The elderly-walking prime failed in [[doyen-2012-behavioral-priming]]. Against this, [[weingarten-2016-primed-concepts-action]] reports a small pooled effect across word-priming studies. OpenAlex does not flag a retraction.

## What it changes in the map
It shows that a second flagship social prime, beyond walking speed, fails under repeated testing by a lab independent of the original authors. It also models good practice: a positive control (incentives) inside a null result.

## Cards that depend on it
As of 2026-12-26 these files cite the note: claim [[behavioural-priming]]. No card cites it.
