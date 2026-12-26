---
id: bollen-2011-twitter-mood
type: source-note
title: "Twitter mood predicts the stock market"
authors: ["Bollen, Johan", "Mao, Huina", "Zeng, Xiao-Jun"]
year: 2011
venue: "Journal of Computational Science, 2(1), 1-8"
doi_or_url: 10.1016/j.jocs.2010.12.007
verified: true
verified_via: https://arxiv.org/abs/1010.3003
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
librarian_wording_p8: {date: 2026-12-20, runs: 3, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits.", verdict: pass}
---
## Thesis
A society has measurable mood states, and they carry information about markets. Mood extracted from public Twitter posts is claimed to forecast daily moves in the Dow Jones Industrial Average.

## Method
Daily Twitter text was scored with two tools. OpinionFinder gives positive against negative mood. A second tool scores mood on six dimensions (happy, kind, vital, sure, alert and calm). The mood series were checked against the 2008 presidential election and Thanksgiving. Whether mood predicts index changes was then tested two ways: with Granger causality tests and with a fuzzy neural network of the self-organizing kind. Abstract read on arXiv (1010.3003); journal record confirmed on Crossref.

## Key findings
- Some mood dimensions improved predictions of the index, and others did not.
- The abstract reports 87.6% accuracy in predicting daily up or down moves of the closing value.
- It reports a reduction of more than 6% in mean average percentage error.

## Replication and critique
No retraction on the record. Lachanski and Pav (2017, Econ Journal Watch 14(3), abstract read on OpenAlex) tried to reproduce the result. They could not reproduce the pattern of p-values. They found a mood effect inside the original window but not when the sample was extended back to 2007, which they call consistent with data snooping. They found no out-of-sample predictive value, and note that a hedge fund built on the strategy closed in early 2012. That critique has no source note yet. The headline accuracy should be treated as unreplicated. Skeptic check: the abstract was re-opened on arXiv and the journal record on Crossref on 2026-12-13; an unverified page link for the critique was removed.

## What it changes in the map
It is the founding claim that online collective mood forecasts prices, and a cautionary case. The critique reports that the dimension that mattered was calm, not happiness. Compare the survey-based evidence in [[gric-2023-sentiment-meta-analysis]].

## Cards that depend on it
Collective euphoria. Investor sentiment. Forecasting from social media.
