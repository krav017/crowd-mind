---
id: muravyev-2025-anomalies-short-sale-costs
type: source-note
title: "Anomalies and Their Short-Sale Costs"
authors: ["Muravyev, Dmitriy", "Pearson, Neil D.", "Pollet, Joshua M."]
year: 2025
venue: "The Journal of Finance, 80(6), 3639-3694"
doi_or_url: 10.1111/jofi.13501
verified: true
verified_via: https://api.openalex.org/works/doi:10.1111/jofi.13501
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-20
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "record and abstract re-fetched at OpenAlex; 162, 0.14%, -0.01% and 12% are in the abstract"
librarian_wording_p8: {date: 2026-12-20, runs: 2, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits", verdict: pass}
---
## Thesis
Many return anomalies are real before costs but cannot be harvested. The fee for borrowing the stocks to short eats the whole return.

## Method
Observational study of 162 anomalies. The authors compute long-short portfolio returns before and after subtracting stock borrow fees, and again after dropping the stock-dates with high fees. Record and abstract opened at OpenAlex; record also at Crossref. The abstract gives no sample period.

## Key findings
- Before short-sale costs, the average long-short anomaly return is 0.14% per month, which is significant, and it comes from the short leg.
- After borrow fees the average is -0.01% per month.
- High-fee observations are 12% of stock-dates. Without them the anomalies make no profit, even before fees are counted.

## Replication and critique
No retraction (OpenAlex, Crossref). Published in 2025; no replication found yet. It agrees with [[chu-2020-causal-limits-arbitrage]] that the short leg carries the anomaly returns, using a different method and team. It cuts two ways for the persistence claim. It supports it: overpricing lasts because shorting it is expensive. It also narrows it: once the fee is counted there is no unexploited profit, so the persistence is concentrated in a small set of hard-to-borrow stocks. It conflicts in spirit with [[battalio-2006-options-bubble]], which found cheap synthetic shorting for internet stocks, though the samples and periods differ.

## What it changes in the map
Says where persistent overpricing lives: in the roughly one in eight stock-dates with high borrow fees. Limits to arbitrage here are a measurable price, not a vague friction. It describes a mechanism, not a trading rule.

## Cards that depend on it
Limits to arbitrage. Short-sale constraints. Overpricing.
