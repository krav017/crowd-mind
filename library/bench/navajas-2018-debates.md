---
id: navajas-2018-debates
type: source-note
title: "Aggregated knowledge from a small number of debates outperforms the wisdom of large crowds"
authors: ["Navajas, Joaquin", "Niella, Tamara", "Garbulsky, Gerry", "Bahrami, Bahador", "Sigman, Mariano"]
year: 2018
venue: "Nature Human Behaviour, 2(2), 126-132"
doi_or_url: 10.1038/s41562-017-0273-4
verified: true
verified_via: https://www.nature.com/articles/s41562-017-0273-4
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: primary-study
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-20
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "wording moved further from the abstract: second key finding"
    - "added a later independent study of discussion and crowd accuracy (Mercier and Claidiere 2021), abstract opened on PubMed"
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the abstract of another library source; no fact changed"}
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'absence-triage-T1 X0060 (L-A); wording-flags-4 (stale line); Appendix A'
  opened:
  - 'https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=34620497&rettype=abstract&retmode=text (200): Mercier and Claidiere, abstract read; N = 1958, groups of 22 to 212.'
  - 'library note mercier-2022-discussion-crowds-wiser, Key findings (per-question result from its full-text reading; the manuscript was not re-opened today).'
  changed:
  - 'Replication and critique: the name-and-DOI citation became a link; the stale no-note clause was cut; "points the same way" narrowed to "partly", with the per-question result from the note.'
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits Links that replace a DOI or record address: doi_or_url of each linked note matches the DOI removed; the sentences about those studies are otherwise unchanged. Checked: 10.1016/j.cognition.2021.104912. Narrowing to 'partly' checked against the cached Europe PMC abstract (N 1,958, groups of 22 to 212, factual problems) and the Key findings of mercier-2022-discussion-crowds-wiser (Elevators all six groups; World Cup two better, two worse).", verdict: pass}
---
## Thesis
Deliberation inside small groups, followed by averaging across groups that stay independent of each other, beats averaging the independent guesses of a much larger crowd.

## Method
Experiment with a live audience of N = 5,180. People answered general-knowledge estimation questions alone, then discussed in groups of five and agreed a consensus answer, then gave revised individual answers. The authors compared the accuracy of averaged consensus answers with averaged initial individual answers. Record confirmed in Crossref and OpenAlex; abstract read on the publisher page.

## Key findings
- Averaging group consensus answers was substantially more accurate than averaging the initial independent answers.
- The average of only four group answers beat the average of the thousands of first individual answers.
- The benefit arose with social influence inside groups and independence between groups.

## Replication and critique
No retraction (OpenAlex). The result opposes the simple claim that any social influence costs accuracy, and agrees with [[becker-2017-network-dynamics-wisdom]] and [[jayles-2017-social-information]]. It does not abolish the independence condition; it moves it up one level, from individuals to groups. The study used one event and one audience, and questions with known numeric answers. No direct replication was found in this search. A later study by a different team points partly the same way: [[mercier-2022-discussion-crowds-wiser]] (online 2021, issue 2022) had N = 1,958 people discuss in large groups of 22 to 212. On factual problems, individual answers got better after discussion, and the abstract says the aggregated answer either got better too or stayed the same. That note's full-text reading is more specific: the error of the group mean fell on one of the two factual questions (Elevators, all six groups) and not on the other (World Cup, two groups better and two worse). Compare [[sunstein-2009-going-to-extremes]], where discussion among like-minded people pushes groups to extremes on matters of opinion; the difference between factual estimation and attitudes may explain the gap.

## What it changes in the map
Design rule for crowds: let small groups argue, keep the groups apart, then average. Independence is needed between units of aggregation, not necessarily between every pair of people.

## Cards that depend on it
Wisdom of crowds. Deliberation. Modular crowd design. Forecasting team structure.
