---
id: cftc-sec-2010-flash-crash-findings
type: source-note
title: "Findings Regarding the Market Events of May 6, 2010: Report of the Staffs of the CFTC and SEC to the Joint Advisory Committee on Emerging Regulatory Issues"
authors: ["U.S. Commodity Futures Trading Commission Staff", "U.S. Securities and Exchange Commission Staff"]
year: 2010
venue: "CFTC and SEC joint staff report, 30 September 2010"
doi_or_url: https://www.sec.gov/news/studies/2010/marketevents-report.pdf
verified: true
verified_via: https://www.sec.gov/news/studies/2010/marketevents-report.pdf
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: report
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-13
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "Replaced 'in 14 seconds' with the clock times 2:45:13 to 2:45:27 p.m. as printed in the report. All other figures re-read in the executive summary of the PDF."
---
## Thesis
On 6 May 2010 one large automated sell program in E-mini S&P 500 futures met a market already short of buyers. Two liquidity crises followed, first in the futures contract and then in individual stocks.

## Method
Staff of both agencies used order and trade data, order book reconstructions and interviews with trading firms. The Commissions expressed no view on the findings. All figures below were read in the executive summary of the PDF. Times are US Eastern.

## Key findings
- By 2:30 p.m. the Dow was down about 2.5% and buy-side depth in the E-mini had fallen 55% since morning.
- At 2:32 p.m. a mutual fund complex began selling 75,000 E-mini contracts, about $4.1 billion, through an algorithm targeting 9% of the prior minute's volume, ignoring price and time.
- From 2:41 to 2:45:27 p.m. the E-mini fell more than 5% and SPY more than 6%.
- High-frequency traders passed contracts among themselves: over 27,000 contracts between 2:45:13 and 2:45:27 p.m., with about 200 bought net.
- At 2:45:28 p.m. a five-second exchange pause stopped the fall.
- Between 2:40 and 3:00 p.m. over 20,000 trades in more than 300 securities printed 60% or more away from their 2:40 prices. They were cancelled.
- Indices closed about 3% down.

## Replication and critique
[[kirilenko-2017-flash-crash]] supports the account with audit-trail data. [[menkveld-2019-flash-crash-fragmented]] stresses a break in cross-market arbitrage. [[cftc-2015-sarao-spoofing-complaint]] later alleged that spoofing added to the order imbalance, which this report does not mention.

## What it changes in the map
It is the base timeline. Its lesson: high volume is not liquidity.

## Cards that depend on it
Liquidity cascades; forced selling; circuit breakers. Case: Flash Crash 2010.
