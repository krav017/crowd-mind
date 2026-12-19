---
id: ruck-2019-ira-twitter-polls
type: source-note
title: "Internet Research Agency Twitter activity predicted 2016 U.S. election polls"
authors: ["Ruck, Damian J.", "Rice, Natalie M.", "Borycz, Joshua", "Bentley, R. Alexander"]
year: 2019
venue: "First Monday"
doi_or_url: 10.5210/fm.v24i7.10107
verified: true
verified_via: https://api.openalex.org/works/doi:10.5210/fm.v24i7.10107
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: primary-study
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-19
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched at Crossref, OpenAlex, PubMed or arXiv; metadata, numbers and wording compared with the opened abstract"
librarian_wording_r6:
  date: 2026-12-19
  agent: librarian
  changed:
    - before: "- About every 25,000 extra IRA re-tweets predicted a one percent rise"
      after: "- A one percent rise in that candidate's polls was predicted by"
review_wording_r6:
  date: 2026-12-19
  agent: skeptic
  verdict: pass
  checked: "Rewording only; meaning, numbers and links unchanged against the diff."
  run_check: "OpenAlex abstract re-fetched by DOI; no run of 7 or more tokens in the body is shared with it."
---
## Thesis
Week-to-week success of Russian troll tweets came before matching moves in one candidate's poll numbers in 2016, which the authors take as a sign of possible influence.

## Method
A time-series study. Vector autoregression compared 2016 election opinion polls with the weekly volume of re-tweets and likes received by Internet Research Agency (IRA) tweets. The test asks whether one series helps predict the other at various lags. The record was confirmed at Crossref and the abstract read at OpenAlex. Crossref lists no volume or issue.

## Key findings
- Changes in one candidate's poll numbers were preceded by changes in IRA re-tweet volume, best at a lag of one week.
- Poll numbers did not predict later re-tweets or likes.
- A one percent rise in that candidate's polls was predicted by about every 25,000 extra IRA re-tweets.
- The authors conclude influence is plausible, noting the tweets were one part of a wider campaign.

## Replication and critique
No correction found. This is the main quantitative support for the popular claim, and it is weak support. Prediction in a time series is not causation: campaign events can drive both troll engagement and polls, and the authors note the tweets tracked major political events. The data are aggregate, so nothing shows that the people who saw the tweets were the people who changed. Individual-level studies with linked feeds, [[eady-2023-ira-exposure-2016]] and [[bail-2020-ira-twitter-attitudes]], found no effect.

## What it changes in the map
It shows what supportive evidence for troll influence looks like: aggregate and correlational. Hold it against the individual-level nulls.

## Cards that depend on it
Troll farms and opinion change. Correlation versus causation in time series.
