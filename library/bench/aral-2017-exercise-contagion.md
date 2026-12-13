---
id: aral-2017-exercise-contagion
type: source-note
title: "Exercise contagion in a global social network"
authors: ["Aral, Sinan", "Nicolaides, Christos"]
year: 2017
venue: "Nature Communications, 8, 14753"
doi_or_url: 10.1038/ncomms14753
verified: true
verified_via: https://api.openalex.org/works/doi:10.1038/ncomms14753
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: primary-study
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-13
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Crossref and OpenAlex re-fetched: metadata match; no retraction flag. About 1.1 million people, 350 million km and 5 years are in the abstract."
    - "Full text opened at Europe PMC (PMC5399289): the friend-count correlation disappearing and turning negative under control for structural diversity, the word mixed, and the generalisation caveat are all in the text."
---
## Thesis
Running is socially contagious, and the size of the effect depends on who influences whom. Network structure matters through embeddedness and structural diversity. The count of active friends, the complex contagion measure, does not hold up.

## Method
Natural experiment. Daily weather varies across places and pushes some people to run more or less. The authors used that variation as an instrument for a friend's running, with data on ties and daily runs of about 1.1 million people who logged over 350 million km across 5 years. Record and abstract opened via OpenAlex; full text opened at Europe PMC (PMC5399289).

## Key findings
- Exercise spread between friends.
- Less active runners influenced more active ones, not the reverse. Men were influenced by men and women; women only by women.
- The number of distinct running friends correlated with influence when analysed alone. The correlation disappeared and turned negative once structural diversity was controlled.
- Embeddedness and structural diversity both predicted influence. The abstract says complex contagion theory does not explain the effects; the main text calls its evidence mixed.

## Replication and critique
No retraction in OpenAlex. No direct replication found. The identification rests on the weather instrument being valid, and the sample is users of one fitness tracker. The authors say the estimates may not carry over to other health behaviours. The result matches [[ugander-2012-structural-diversity]], where separate friend clusters, not the raw count of contacts, predicted joining. It conflicts with the prediction in [[centola-2010-online-network-experiment]] that costly health behaviour should need more reinforcement.

## What it changes in the map
This is the best causal test of reinforcement for a costly, repeated behaviour, and the simple count of sources fails it. It caps how far the reinforcement finding can be stretched from cheap one-off acts to effortful habits.

## Cards that depend on it
Complex contagion. Structural diversity. Peer effects in health behaviour.
