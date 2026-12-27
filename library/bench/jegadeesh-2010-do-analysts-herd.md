---
id: jegadeesh-2010-do-analysts-herd
type: source-note
title: "Do Analysts Herd? An Analysis of Recommendations and Market Reactions"
authors: ["Jegadeesh, Narasimhan", "Kim, Woojin"]
year: 2010
venue: "Review of Financial Studies, 23(2), 901-937"
doi_or_url: 10.1093/rfs/hhp093
verified: true
verified_via: https://api.openalex.org/works/doi:10.1093/rfs/hhp093
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: bench
evidence_type: primary-study
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-26
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched at OpenAlex (and EconPapers or the author copy where OpenAlex has no abstract); metadata, numbers and wording compared with the opened abstract"
    - "reworded phrases that ran close to the abstract; meaning unchanged"
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read by the skeptic; rewording only: every changed sentence and record line compared with the old one; numbers, units, names, dates, direction, comparison group and hedges unchanged; numbers also compared by script", verdict: pass, signature: "signature written 2026-12-27 by the orchestrator on the owner's approval, from the skeptic's verdict recorded in commit 4dd8e51; note unchanged since"}
---
## Thesis
When sell-side analysts issue stock recommendations they cluster near the consensus, and the stock market knows it. Prices react more to a recommendation that moves away from the consensus.

## Method
The authors design a test that uses stock price reactions to recommendation revisions. If analysts shade toward the consensus, a revision that departs from it should carry more news and move the price more. They then ask which analysts herd most. Record note: Crossref dates online publication to November 2009; volume 23, issue 2 is the 2010 volume. Only the abstract was read.

## Key findings
- The results support the herding hypothesis for recommendations.
- Prices react more strongly to a new recommendation that departs from the consensus than to one that moves toward it.
- Herding is more likely among analysts at larger brokerages, on stocks where recommendations are less dispersed, and among analysts who revise less often.
- No sample size or reaction size was read on an opened page. Not verified.

## Replication and critique
- No retraction (OpenAlex record).
- It supports [[welch-2000-herding-security-analysts]] with a different method and a different team.
- It conflicts in sign with [[bernhardt-2006-who-herds]] and [[chen-2006-analysts-weighting]], which concern earnings forecasts, not recommendations.
- The finding that analysts at larger brokerages herd more sits badly with [[clement-2005-analyst-herding]], where brokerage size goes with boldness in forecasts. The career-concern story does not predict both.
- The test infers herding from market reactions. It does not observe motives.

## What it changes in the map
Herding in recommendations now has two independent supports. The evidence still says little about why. The career explanation is one candidate and the pattern by brokerage size does not clearly favour it.

## Cards that depend on it
Analyst herding; stock recommendations; market reaction tests; career concerns.
