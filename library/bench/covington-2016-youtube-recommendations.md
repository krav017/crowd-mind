---
id: covington-2016-youtube-recommendations
type: source-note
title: "Deep Neural Networks for YouTube Recommendations"
authors: ["Covington, Paul", "Adams, Jay", "Sargin, Mehmet Emre"]
year: 2016
venue: "Proceedings of the 10th ACM Conference on Recommender Systems (RecSys '16), 191-198"
doi_or_url: 10.1145/2959100.2959190
verified: true
verified_via: https://api.openalex.org/works/doi:10.1145/2959100.2959190
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: report
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
redteam_fix_r1: {date: 2026-12-26, changed: "Key findings bullet 1 reworded in own words from the full text (PDF re-opened today); no fact changed; deps line lists citing files"}
skeptic_redteam_fix_r1: {date: 2026-12-27, checked: "Full PDF at research.google.com/pubs/archive/45530.pdf opened: objective tuned on live experiment results, usually a function of expected watch time per impression, and the clickbait reason all match the reworded bullet 1; own n-gram check against the full text found no shared run of 6 or more words. Deps line matches a grep.", verdict: pass}
---
## Thesis
Three Google engineers describe how YouTube picked videos for each user in 2016. The system ranks by predicted watch time, not by clicks.

## Method
An industry system description. Abstract read on OpenAlex. Full text read at https://research.google.com/pubs/archive/45530.pdf. The system has two stages. A first neural network narrows the catalogue to a candidate set. A second network scores and orders the candidates. The paper reports design lessons and offline comparisons. It tests nothing about users' attitudes or wellbeing.

## Key findings
- The ranking objective is adjusted in the light of live experiments. In most cases it comes down to how long a shown video is expected to be watched.
- The authors chose watch time because ranking by click-through rate promoted "clickbait": videos people open and do not finish.
- Training examples are weighted by observed watch time.
- Success is judged on engagement metrics in live experiments.
- No numbers are recorded here beyond the page range.

## Replication and critique
- No retraction on the OpenAlex record.
- This is a company's account of its own system at one date. Outsiders cannot audit it, and the system has changed since.
- Engagement may not track what users want. A formal model shows when raising engagement lowers user welfare: [[kleinberg-2023-inconsistent-preferences-engagement]]. A Twitter audit found users did not prefer the political posts that engagement ranking chose: [[milli-2025-engagement-divisive-content]].
- Panel data found no systematic evidence that these recommendations cause far-right viewing: [[hosseinmardi-2021-radical-content-youtube]].

## What it changes in the map
It is a primary document for what "engagement ranking" means in practice: a model trained to predict a behavior and sort by it. It shows the metric is a design choice, changed once already from clicks to watch time.

## Cards that depend on it
As of 2026-12-26 these files cite the note: card [[engagement-ranking]].
