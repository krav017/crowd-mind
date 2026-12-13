---
id: wu-2007-novelty-collective-attention
type: source-note
title: "Novelty and collective attention"
authors: ["Wu, Fang", "Huberman, Bernardo A."]
year: 2007
venue: "Proceedings of the National Academy of Sciences"
doi_or_url: 10.1073/pnas.0704916104
verified: true
verified_via: https://api.openalex.org/works/doi:10.1073/pnas.0704916104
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
---
## Thesis
Attention to a new item in a large group grows by imitation and then fades as the item stops being new. The authors show that one number, a novelty factor that shrinks with time, describes the whole curve.

## Method
Analysis of story popularity on the news-sharing site digg.com, in volume 104, issue 45, pages 17599 to 17601. The data cover about 1 million users and thousands of news stories. A growth model is fitted in which each story's rate of new votes is scaled by a decaying novelty term. Abstract read on OpenAlex.

## Key findings
- Novelty decays as a stretched exponential.
- This implies a natural time scale over which collective attention to a story fades.
- The abstract does not state the time scale in hours. Not verified.

## Replication and critique
- No retraction on the OpenAlex record.
- The data come from one site that no longer exists in that form. Its front-page mechanics shaped the curve.
- A later study of songs, films, papers and patents fitted a different decay form, a biexponential: [[candia-2019-decay-collective-memory]]. The two agree that decay is regular, and disagree on its shape.
- It measures decay at one moment in history. It cannot say whether decay has sped up.

## What it changes in the map
It gives the 2007 baseline for how fast an online news item loses attention. The shorter-half-life hypothesis is a claim that this time scale has shrunk. Testing it needs the same fit on a comparable present-day platform. The direct over-time comparison is in [[lorenz-spreen-2019-accelerating-attention]].

## Cards that depend on it
Collective attention; novelty decay; news cycle speed; virality timing.
