---
id: pfander-2025-news-judgements-meta
type: source-note
title: "Spotting false news and doubting true news: a systematic review and meta-analysis of news judgements"
authors: ["Pfänder, Jan", "Altay, Sacha"]
year: 2025
venue: "Nature Human Behaviour, 9(4), 688-699"
doi_or_url: 10.1038/s41562-024-02086-1
verified: true
verified_via: https://api.openalex.org/works/doi:10.1038/s41562-024-02086-1
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: meta-analysis
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-20
librarian_wording_r6:
  date: 2026-12-19
  agent: librarian
  changed:
    - before: "(old wording removed 2026-12-20; see git history)"
      after: "It pooled 303 effect sizes, taken from 67 experimental articles in which"
    - before: "(old wording removed 2026-12-20; see git history)"
      after: "- Accuracy ratings were higher for true news than for false news,"
review_wording_r6:
  date: 2026-12-19
  agent: skeptic
  verdict: pass
  checked: "Rewording only; meaning, numbers and links unchanged against the diff."
  run_check: "OpenAlex abstract re-fetched by DOI; no run of 7 or more tokens in the body is shared with it."
librarian_wording_p8: {date: 2026-12-20, runs: 3, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits Two stored old wordings were replaced by pointers.", verdict: pass}
---
## Thesis
Ordinary readers can separate true news from false news that has been fact-checked. When they err, they err toward doubt, not toward belief.

## Method
A systematic literature review with a preregistered meta-analysis. It pooled 303 effect sizes, taken from 67 experimental articles in which participants rated the accuracy of true headlines and of false headlines that fact-checkers had flagged. The pooled sample is 194,438 participants from 40 countries on 6 continents.

## Key findings
- Accuracy ratings were higher for true news than for false news, with Cohen's d = 1.12, interval 1.01 to 1.22.
- People were better at rejecting false news than at accepting true news: d = 0.32, interval 0.24 to 0.39.
- Whether a story matched the reader's politics did not change discernment.
- Readers were more sceptical of stories that clashed with their politics: d = 0.78, interval 0.62 to 0.94.
- The authors conclude that the larger room for gain lies in raising acceptance of true news.

## Replication and critique
OpenAlex and Crossref list no retraction or correction. Limits follow from the design. The false items were all fact-checked, so they may be easier to spot than fresh falsehoods. Ratings were made in survey experiments, not while scrolling a feed. Accuracy ratings are not sharing behaviour. The opposing body of evidence is the repetition effect in [[dechene-2010-truth-effect-meta]]. The second author also wrote [[altay-2023-misinformation-on-misinformation]], so treat those two as one research group.

## What it changes in the map
It gives the vigilance thesis of [[sperber-2010-epistemic-vigilance]] a large quantitative test by authors outside the founding team. It also supports crowd-based fact-checking, as in [[drolsbach-2023-community-fact-checked]].

## Cards that depend on it
Epistemic vigilance. Wisdom of crowds and its conditions (crowd fact-checking).
