---
id: bakshy-2011-everyones-influencer
type: source-note
title: "Everyone's an Influencer: Quantifying Influence on Twitter"
authors: ["Bakshy, Eytan", "Hofman, Jake M.", "Mason, Winter A.", "Watts, Duncan J."]
year: 2011
venue: "Proceedings of the Fourth ACM International Conference on Web Search and Data Mining (WSDM '11), 65-74"
doi_or_url: 10.1145/1935826.1935845
verified: true
verified_via: https://api.crossref.org/works/10.1145/1935826.1935845
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: bench
evidence_type: primary-study
independence_group: watts-diffusion-group
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-26
review:
  verdict: pass
  date: 2026-12-13
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits.", verdict: pass}
---
## Thesis
Past influence and follower count predict cascade size on average, but not for any single user or link. Paying many ordinary users can beat paying a few stars.

## Method
Observational study of Twitter. The abstract reports 1.6 million users and 74 million diffusion events on the follower graph over two months in 2009. The authors tracked how shared URLs spread, had Mechanical Turk workers rate content, and modelled cascade size from user and content features. They then compared hypothetical marketing strategies under different costs. Crossref gives only the short title; the subtitle is taken from the OpenAlex record.

## Key findings
- The largest cascades tended to come from users with many followers and a record of past influence.
- Content rated more interesting or more positive spread more.
- It was not possible to predict reliably which specific URL or user would produce a large cascade.
- Reliable word-of-mouth therefore needs many seeds, to capture average effects.
- Under a wide range of cost assumptions, ordinary users with average or below-average influence were the most cost-effective seeds.

## Replication and critique
No retraction listed. The data are observational and cover URL sharing on one platform in 2009, so retweet chains stand in for influence. It shares an author and a framework with [[watts-2007-influentials]] and [[goel-2016-structural-virality]], so the three are one line of evidence, not three. The paper partly supports the popular claim: big seeds do produce the biggest cascades. What it denies is that one can pick the winning seed in advance. Independent work agrees that reach is not influence ([[cha-2010-million-follower-fallacy]]) and that randomized tests are needed to measure influence ([[aral-2012-influential-susceptible]]).

## What it changes in the map
It splits the influencer claim into two statements. Average effect of large accounts: supported. Reliable prediction of a specific cascade from a specific account: not supported.

## Cards that depend on it
Influentials hypothesis. Seeding strategy in marketing. Unpredictability of cascades.
