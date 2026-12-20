---
id: pontiff-1996-costly-arbitrage
type: source-note
title: "Costly Arbitrage: Evidence from Closed-End Funds"
authors: ["Pontiff, Jeffrey"]
year: 1996
venue: "The Quarterly Journal of Economics, 111(4), 1135-1151"
doi_or_url: 10.2307/2946710
verified: true
verified_via: https://api.openalex.org/works/doi:10.2307/2946710
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: primary-study
independence_group: pontiff-arbitrage-costs
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-20
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "record and abstract re-fetched at OpenAlex; the one-quarter figure is in the abstract"
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits", verdict: pass}
---
## Thesis
Where arbitrage costs more, prices sit further from value. Closed-end funds show it, because the value of what a fund holds is published.

## Method
Observational cross-section of closed-end funds. The gap between a fund's market price and the value of its assets is related to measures of how costly it is to arbitrage that gap. Record and abstract opened at OpenAlex; record also at Crossref. The abstract gives no fund count or sample years.

## Key findings
- The gap is larger for funds whose portfolios are hard to replicate.
- It is larger for funds that pay smaller dividends, for funds with lower market value, and in periods of high interest rates.
- These factors predict the size of the gap, not whether the fund trades at a discount or a premium.
- Together they explain about a quarter of the cross-sectional variation in mispricing.
- The author reads the result as fitting noise-trader models.

## Replication and critique
No retraction (OpenAlex, Crossref). The same logic, that mispricing is larger where arbitrage is costlier, was later tested across many return predictors in [[mclean-2016-academic-research-predictability]] (shared author) and causally in [[chu-2020-causal-limits-arbitrage]] (independent team). A rival reading of fund discounts is that they reflect fees and manager quality, not mispricing; this paper's point survives that, because arbitrage costs predict the absolute gap in both directions. No direct replication was found in this search.

## What it changes in the map
Moves the limits-to-arbitrage claim from case studies to a cross-sectional test with a measured fundamental value. It supports the cost half of the claim. Like the case studies, it does not show what opens the gap.

## Cards that depend on it
Limits to arbitrage. Noise-trader risk. Closed-end fund discounts.
