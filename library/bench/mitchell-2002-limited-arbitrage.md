---
id: mitchell-2002-limited-arbitrage
type: source-note
title: "Limited Arbitrage in Equity Markets"
authors: ["Mitchell, Mark", "Pulvino, Todd", "Stafford, Erik"]
year: 2002
venue: "The Journal of Finance, 57(2), 551-584"
doi_or_url: 10.1111/1540-6261.00434
verified: true
verified_via: https://api.openalex.org/works/doi:10.1111/1540-6261.00434
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: bench
evidence_type: primary-study
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-20
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched at OpenAlex (and EconPapers or the author copy where OpenAlex has no abstract); metadata, numbers and wording compared with the opened abstract"
    - "82 cases, 30 percent and 50 percent confirmed in the OpenAlex abstract"
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits", verdict: pass}
---
## Thesis
When a company trades for less than its stake in a listed subsidiary, an arbitrage seems to exist. In practice the trade is risky and often fails to pay off, which is why such gaps are not closed at once.

## Method
The authors examine 82 situations in which the market value of a parent company was below the value of its holding in a subsidiary. They follow each case to see whether and how the gap closed, and what a specialised arbitrageur would have earned along the way. Only the abstract was read.

## Key findings
- In 30 percent of the cases the link between parent and subsidiary was cut before the gap corrected.
- A specialised arbitrageur's returns would have been 50 percent larger had prices converged along a smooth path.
- Arbitrage is limited by two uncertainties: how returns are distributed and what the risks are like.

## Replication and critique
- No retraction (OpenAlex record).
- It widens the handful of cases in [[lamont-2003-carve-outs]] to a larger sample and shows the trade can lose.
- [[dejong-2009-dual-listed-arbitrage]] finds the same kind of risk in a different setting, dual-listed companies, with a different team.
- The paper explains persistence through risk and frictions. It does not show that the original gap came from noise traders. That part of the claim rests on [[delong-1990-noise-trader-risk]] and on sentiment evidence.
- [[battalio-2006-options-bubble]] argues the short-sale friction was small for internet stocks.

## What it changes in the map
It puts numbers on why arbitrage is limited: a three-in-ten chance that the trade never converges, and a bumpy path that eats returns. It is core empirical support for persistent mispricing.

## Cards that depend on it
Limits to arbitrage; negative stub values; convergence risk; persistence of mispricing.
