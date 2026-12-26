---
id: backstrom-2011-four-degrees
type: source-note
title: "Four Degrees of Separation"
authors: ["Backstrom, Lars", "Boldi, Paolo", "Rosa, Marco", "Ugander, Johan", "Vigna, Sebastiano"]
year: 2011
venue: "arXiv preprint arXiv:1111.4570"
doi_or_url: 10.48550/arXiv.1111.4570
verified: true
verified_via: https://api.openalex.org/works?search=Four%20degrees%20of%20separation%20Backstrom&per-page=2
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
    - "record re-fetched by the skeptic at https://export.arxiv.org/api/query?id_list=1111.4570,1205.5509 and https://api.openalex.org/works/doi:10.48550/arXiv.1111.4570; title, authors, year, venue, pages and every number compared with the opened abstract; no retraction flag; wording is not close to the abstract"
    - "follow-up note arXiv:1205.5509 by Boldi and Vigna confirmed on arXiv"
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits.", verdict: pass}
---
## Thesis
Chain experiments sample a few paths. This paper measures distance across an entire global friendship graph and finds the world is smaller than six degrees.

## Method
Computational measurement on the full Facebook graph of active users. The abstract reports about 721 million users and about 69 billion friendship links. Distances are estimated with probabilistic algorithms, and the authors report accuracy statistics for them. They also examine regional subgraphs and change over time. Record and abstract opened on OpenAlex, which lists the arXiv version dated November 2011. I did not confirm a later journal or conference version, so the preprint is cited.

## Key findings
- Average distance between two users: 4.74 links, which equals 3.74 intermediaries.
- The abstract summarises the 1969 postcard result as 4.4 to 5.7 intermediaries, depending on the sample.
- Compared with earlier work, the networks analysed are larger by nearly two orders of magnitude.

## Replication and critique
No retraction flag on OpenAlex. This is not a replication of the experiments: it measures shortest paths that exist, not paths that people can find. [[dodds-2003-global-social-search]] shows that finding them is the hard part. Other limits: a Facebook friendship is a low bar for a tie, and non-users are outside the graph. A follow-up note by two of the authors (arXiv:1205.5509, record seen on the same OpenAlex page) answers public criticism of the method and meaning of average distance; I read only its abstract. The graph is proprietary, so outsiders cannot re-run the measurement.

## What it changes in the map
Short path length in human networks is as close to settled as network facts get. The open issues are tie quality and navigability, not distance.

## Cards that depend on it
Small-world networks. Supports [[watts-1998-small-world-networks]] and [[travers-1969-small-world-experiment]].
