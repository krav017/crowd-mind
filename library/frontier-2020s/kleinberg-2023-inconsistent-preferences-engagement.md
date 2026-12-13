---
id: kleinberg-2023-inconsistent-preferences-engagement
type: source-note
title: "The Challenge of Understanding What Users Want: Inconsistent Preferences and Engagement Optimization"
authors: ["Kleinberg, Jon", "Mullainathan, Sendhil", "Raghavan, Manish"]
year: 2023
venue: "Management Science (articles in advance, 7 November 2023)"
doi_or_url: 10.1287/mnsc.2022.03683
verified: true
verified_via: https://api.openalex.org/works/doi:10.1287/mnsc.2022.03683
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: theory
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-13
---
## Thesis
Platforms infer what users want from what users do. That inference fails when people's choices in the moment conflict with their own longer-run wishes. Then optimizing engagement can make users worse off, even on a platform that tries to help them.

## Method
A formal model, no data. Users have inconsistent preferences: an impulsive side and a reflective side. The platform wants to maximize user utility but sees only engagement. It searches over a space of content described by features. Abstract read on OpenAlex. Crossref gives online publication on 7 November 2023 and no volume (https://api.crossref.org/works/10.1287/mnsc.2022.03683).

## Key findings
- The model yields long sessions that give the user very little value.
- It yields platform changes that raise engagement step by step until users quit abruptly.
- Whether more engagement helps or harms depends on the direction of the content change. Some directions raise both. Others raise engagement and lower welfare.
- The authors characterize the content structures where engagement gains fail to raise utility.
- No empirical numbers are in the abstract.

## Replication and critique
- No retraction on the OpenAlex record.
- Theory only. Its predictions need field tests.
- One test fits: in a preregistered Twitter audit, users did not prefer the political posts that engagement ranking picked: [[milli-2025-engagement-divisive-content]].
- The opposite reading has support. Engineers moved from clicks to watch time because it tracked satisfaction better: [[covington-2016-youtube-recommendations]]. Removing ranked feeds cut time on platform without changing attitudes: [[guess-2023-feed-algorithms]].

## What it changes in the map
It gives the engagement-ranking card its core critique in exact form: engagement is a proxy, and the gap between proxy and welfare has a structure. It predicts where regret and sudden quitting should appear.

## Cards that depend on it
Engagement ranking; attention economy.
