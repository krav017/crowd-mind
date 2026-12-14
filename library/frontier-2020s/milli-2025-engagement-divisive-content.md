---
id: milli-2025-engagement-divisive-content
type: source-note
title: "Engagement, user satisfaction, and the amplification of divisive content on social media"
authors: ["Milli, Smitha", "Carroll, Micah", "Wang, Yike", "Pandey, Sashrika", "Zhao, Sebastian", "Dragan, Anca D."]
year: 2025
venue: "PNAS Nexus"
doi_or_url: 10.1093/pnasnexus/pgaf062
verified: true
verified_via: https://api.openalex.org/works/doi:10.1093/pnasnexus/pgaf062
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-14
redteam_round2:
  date: 2026-12-14
  verdict: minor
  auditor: skeptic
  scope: "gate 5 red-team round 2, part B, from scratch"
  checked:
    - "Crossref (PNAS Nexus 4(3), pgaf062, 27 February 2025, six authors; no update-to or updated-by) and OpenAlex (verified_via; is_retracted false; arXiv 2305.16941) re-opened. Every claim checked against the abstract: preregistered audit against a reverse-chronological baseline; emotional, out-group-hostile content amplified; users say it makes them feel worse about the out-group; users do not prefer the political tweets chosen; stated-preference ranking cuts angry, partisan and hostile content but may reinforce pro-attitudinal content. All supported."
    - "Full text opened (PMC11894805 through NCBI efetch): n = 806, 11 to 27 February 2023, CloudResearch Connect, Chrome extension, 10 plus 10 tweets; stated-preference ranking exploratory; sample younger and more Democratic than 2020 ANES Twitter users. evidence_type primary-study is right (one-time audit of 806 people)."
    - "Critique search: OpenAlex citing works with comment, critique, reply and replication in the title (one theory essay, no critique of this paper); Crossref title search (no comment or correction). Linked notes piccardi-2025, guess-2023 and rathje-2021 say what the note claims. No 7-word run with the abstract or full text."
  fixes:
    - "Thesis said the ranking pushed up hostile posts 'that users themselves did not prefer'; the abstract's preference result is about the political tweets the algorithm chose. Separated the two findings."
    - "Method: replaced 'number of participants not verified' with the sample, dates and design read in the full text; labelled the stated-preference ranking exploratory in Key findings; added the sample limits from the Discussion."
---
## Thesis
Ranking by engagement follows what users click and share, not what they say they want. The authors show that on Twitter this ranking pushed up emotional, out-group-hostile posts, and that users did not prefer the political posts it chose.

## Method
A preregistered audit in volume 4, issue 3, article pgaf062. Each participant's engagement-ranked timeline was compared with a reverse-chronological baseline. Participants rated the tweets. The authors also simulated a ranking built on stated preferences. Abstract read on OpenAlex. Full text opened by the skeptic on 2026-12-14 through NCBI efetch (https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11894805, PMC11894805). From its Results: 806 US Twitter users, recruited on CloudResearch Connect from 11 to 27 February 2023, installed a Chrome extension that collected the first 10 tweets of their engagement-ranked timeline and the 10 latest tweets from accounts they follow. The stated-preference ranking is an exploratory re-ranking of the roughly 20 tweets each user rated, not a live feed (Results, Ranking by stated preferences). A one-time audit of 806 people is filed as a primary study.

## Key findings
- The engagement algorithm amplified emotionally charged content hostile to the out-group.
- Users said that content made them feel worse about the other political side.
- Users did not prefer the political tweets that the algorithm chose.
- In the exploratory re-ranking, ranking by stated preference cut angry, partisan and hostile content, but may raise content that agrees with the user.

## Replication and critique
- No retraction on the OpenAlex record.
- The brief dated this work 2023; the journal record is 2025.
- A different team and method reached a compatible result for X: [[piccardi-2025-feed-reranking]].
- The Meta 2020 experiments found that removing algorithmic ranking did not change attitudes over three months: [[guess-2023-feed-algorithms]]. Amplified exposure and changed attitudes are different outcomes.
- The audit covers one platform at one period: a snapshot of 20 tweets per person in February 2023.
- Sample (Discussion): Chrome users on a crowd-work site; younger and more Democratic than Twitter users in the 2020 ANES (53% against 33% aged 18 to 34; 56% against 43% Democrat).

## What it changes in the map
It links ranking to group identity directly: what engagement ranking selects for is out-group hostility, the content that [[rathje-2021-outgroup-animosity]] found most shared. It supports the first half of the identity-first claim, that feeds select on identity signals. It does not show that users end up sorted into groups.

## Cards that depend on it
Algorithmic amplification; out-group animosity; engagement ranking; identity-first sorting.
