---
id: levy-2021-social-media-news-polarization
type: source-note
title: "Social Media, News Consumption, and Polarization: Evidence from a Field Experiment"
authors: ["Levy, Ro'ee"]
year: 2021
venue: "American Economic Review, 111(3), 831-870"
doi_or_url: 10.1257/aer.20191777
verified: true
verified_via: https://api.crossref.org/works/10.1257/aer.20191777
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-19
redteam_r6:
  date: 2026-12-19
  verdict: pass
  auditor: skeptic
  opened:
    - "Crossref record for 10.1257/aer.20191777 and OpenAlex W3134323617 re-fetched: title, single author, American Economic Review 111(3), pages 831-870, March 2021; no update or retraction relation on Crossref; is_retracted false."
    - "Abstract re-read at OpenAlex. Each of the four Key findings is in it; the note records no number, and the abstract gives no sample size, as the note says."
    - "Later replies and critiques: titles of the 815 OpenAlex citing works screened for comment, reply, replication, reanalysis, correction, erratum and retraction. None is aimed at this paper."
    - "evidence_type primary-study and an empty independence_group fit a single-author field experiment outside the Meta 2020 group. Access open matches the OpenAlex open-access flag."
    - "Own words: no 7-word run shared with the abstract (script check). No quote."
    - "Citing files checked: frontier/frontier-feeds-and-polarization.md (Suspected, cross-cutting exposure) and frontier/review.md section 2 say counter-attitudinal news lowered hostility; ledger/claims/algorithms-drive-polarization.md adds that the ranking supplied less of that news. All three match Key findings and none adds a number."
  fixes: []
review:
  verdict: pass
  date: 2026-12-13
---
## Thesis
What the feed shows changes which news people read and how they feel about the other party. Facebook's ranking shows less counter-attitudinal news than users signed up for.

## Method
A large field experiment by an outside researcher. Participants were randomly offered subscriptions to conservative or to liberal news outlets on Facebook. The study tracked each step: subscriptions, exposure in the feed, visits to news sites, sharing, and changes in opinions and attitudes. Record and abstract read at Crossref and OpenAlex. Sample size is not in the abstract: not verified.

## Key findings
- Random exposure to news in the feed substantially shifted the slant of the news sites people visited.
- Exposure to counter-attitudinal news lowered negative attitudes toward the opposing party.
- The slant of the outlets did not change political opinions.
- Given a subscription, the algorithm was less likely to show posts from counter-attitudinal outlets.

## Replication and critique
No retraction on the OpenAlex record. The author's conclusion is cautious: algorithms may limit cross-cutting exposure and so raise polarization. The link from ranking to attitudes is inferred from two separate findings, not tested in one step. Direct tests of ranking changes found little attitude change: [[guess-2023-feed-algorithms]] and [[nyhan-2023-like-minded-sources]]. A later independent reranking experiment did move feelings toward the other party: [[piccardi-2025-feed-reranking]]. The result on counter-attitudinal exposure runs against the backfire finding in [[bail-2018-opposing-views-polarization]].

## What it changes in the map
It is independent supporting evidence for one mechanism: ranking filters out the other side's news, and that news would have reduced hostility. It supports an effect on affective polarization, not on issue positions.

## Cards that depend on it
Algorithmic amplification; echo chambers and polarization; filter bubbles; affective polarization.
