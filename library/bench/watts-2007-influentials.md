---
id: watts-2007-influentials
type: source-note
title: "Influentials, Networks, and Public Opinion Formation"
authors: ["Watts, Duncan J.", "Dodds, Peter Sheridan"]
year: 2007
venue: "Journal of Consumer Research, 34(4), 441-458"
doi_or_url: 10.1086/518527
verified: true
verified_via: https://api.crossref.org/works/10.1086/518527
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: bench
evidence_type: theory
independence_group: watts-diffusion-group
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-20
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "red-team 2026-12-13: reworded two phrases that tracked the abstract"
    - "added two field experiments the note missed (Hinz et al. 2011; Beaman et al. 2021), abstracts read on OpenAlex"
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the abstract of another library source; no fact changed"}
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'absence-triage-T1 Appendix A; wording-flags-4 (stale line)'
  opened:
  - 'library notes beaman-2021-network-targeting (DOIs match the ones named here; statements compared with each note).'
  changed:
  - 'Replication and critique: the Malawi field experiment named by DOI is now a link to its note; the sentence that both field tests lack notes now says only the 2011 seeding study has none (searched: library grep for 10.1509/jm.10.0088 and Hinz, no note).'
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. Links that replace name-and-DOI citations: each target note exists, is verified: true and carries the same DOI; the kept sentence agrees with that note. beaman-2021 note holds 200 villages and the targeting result. No note for the 2011 seeding study: library grep for Hinz and 10.1509/jm.10.0088 finds only this note.", verdict: pass}
---
## Thesis
Large cascades usually do not depend on a few highly connected influentials. They depend on whether enough easily influenced people are connected to each other.

## Method
Computer simulation, no field data. The authors define the influentials hypothesis as the idea that public opinion is shaped by a small set of people, each of whom sways unusually many others. They then run a series of interpersonal influence models on simulated networks and compare cascades started by influentials with cascades started by ordinary people. Related cascade models in the library: [[granovetter-1978-threshold]] and [[watts-2002-global-cascades]]. Abstract read on OpenAlex.

## Key findings
- Under most conditions tested, big cascades depended on having enough susceptible people, not on influentials starting them.
- The authors do not rule out that influentials matter in some settings.
- Their conclusion is that the hypothesis needs sharper specification and real testing.
- The abstract reports no numbers.

## Replication and critique
No retraction listed. The main limit is the method: a simulation shows what follows from its assumptions, not what happens in markets. Empirical follow-ups point both ways. [[bakshy-2011-everyones-influencer]] and [[goel-2016-structural-virality]], from the same research group, find that seeds with many followers do produce the largest events but that individual success is hard to predict. Independent teams find that who is seeded matters: [[aral-2012-influential-susceptible]] and [[banerjee-2013-diffusion-microfinance]]. [[cha-2010-million-follower-fallacy]] finds that audience size alone is a poor measure of influence. Two field tests cut against the simulation. Hinz, Skiera, Barrot and Becker (2011, Journal of Marketing, doi 10.1509/jm.10.0088; abstract read at https://api.openalex.org/works/doi:10.1509/jm.10.0088; no note in the library) compared seeding strategies in two small field experiments and one campaign with more than 200,000 customers. Seeding well-connected people worked best, because they took part more and reached more people, not because they persuaded better. [[beaman-2021-network-targeting]] ran a field experiment across 200 Malawian villages and found that targeting central farmers mattered for adoption.

## What it changes in the map
It is the standard theoretical case against the claim that a few special people start most cascades. It moves attention from the seed to the susceptibility of the network.

## Cards that depend on it
Influentials hypothesis. Critical mass and thresholds. Seeding strategy in marketing.
