---
id: da-2011-in-search-of-attention
type: source-note
title: "In Search of Attention"
authors: ["Da, Zhi", "Engelberg, Joseph", "Gao, Pengjie"]
year: 2011
venue: "The Journal of Finance, 66(5), 1461-1499"
doi_or_url: 10.1111/j.1540-6261.2011.01679.x
verified: true
verified_via: https://api.openalex.org/works/doi:10.1111/j.1540-6261.2011.01679.x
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
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. Wording-only change.", verdict: pass}
---
## Thesis
Google search volume for a stock is a direct measure of retail investor attention. A jump in searches is followed by a short price rise and then a reversal.

## Method
Empirical study covering 2004 to 2008; the sample is the stocks in the Russell 3000. The authors use Google's Search Volume Index for each stock, compare it with older attention proxies, and relate changes in it to later returns and to the returns of initial public offerings. Record and abstract opened via OpenAlex.

## Key findings
- Search volume is correlated with existing attention proxies but is distinct from them, and it registers attention sooner.
- It likely captures the attention of retail investors.
- A rise in search volume predicts higher prices over the next 2 weeks and a price reversal within the year.
- High search volume also contributes to large first-day returns and long-run underperformance of initial public offerings.

## Replication and critique
No retraction (OpenAlex). This is the main support for the claim from a team with no overlap with Barber and Odean, using a different attention measure and a different sample. The pattern matches [[barber-2009-retail-trades-move-markets]] and [[barber-2022-attention-induced-trading]]: a brief rise, then a fall. The sample ends in 2008, and the study measures attention, not actual retail purchases. Studies of actual retail order flow, [[kelley-2013-how-wise-are-crowds]] and [[boehmer-2021-tracking-retail]], find positive short-term prediction without the later reversal.

## What it changes in the map
Gives the claim its independent second leg: attention spikes, measured without brokerage data, precede temporary price pressure and later reversal. Probabilistic pattern only; not advice.

## Cards that depend on it
Attention-driven buying. Search data as a crowd signal. Price pressure and reversal. IPO first-day returns.
