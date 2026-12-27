---
id: han-2013-speculative-retail-trading
type: source-note
title: "Speculative Retail Trading and Asset Prices"
authors: ["Han, Bing", "Kumar, Alok"]
year: 2013
venue: "Journal of Financial and Quantitative Analysis, 48(2), 377-404"
doi_or_url: 10.1017/s0022109013000100
verified: true
verified_via: https://api.openalex.org/works/doi:10.1017/s0022109013000100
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
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "record and abstract re-fetched at OpenAlex; the -0.60% monthly gap is in the abstract"
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read by the skeptic; rewording only: every changed sentence and record line compared with the old one; numbers, units, names, dates, direction, comparison group and hedges unchanged; numbers also compared by script", verdict: pass, signature: "signature written 2026-12-27 by the orchestrator on the owner's approval, from the skeptic's verdict recorded in commit 4dd8e51; note unchanged since"}
---
## Thesis
Stocks whose trading is dominated by speculative retail investors are priced too high and earn low returns afterwards.

## Method
Observational study of US stocks. The authors measure the retail trading proportion of each stock, sort stocks into five groups on it, and compare later risk-adjusted returns. They also relate the measure to lottery-like stock features and to regional proxies for a taste for gambling. Record and abstract opened at OpenAlex and Crossref. The abstract gives no sample period.

## Key findings
- Stocks with a high retail trading proportion have strong lottery features and draw investors with a strong taste for gambling.
- Their alpha is negative, and significantly so.
- The average monthly return gap between the top and bottom retail-trading quintiles is -0.60%.
- The gap is wider for lottery-like stocks and for firms located where gambling propensity is higher.

## Replication and critique
No retraction (OpenAlex, Crossref). Independent of the Barber and Odean team. The measure is the retail share of trading, not net buying and not an attention spike, so it supports a neighbouring claim: heavy retail presence goes with later low returns. A rival reading is that these are lottery stocks that are overpriced for any holder; the paper ties the two together and does not separate them in the abstract. It is consistent with the heavy-retail-trading split in [[barber-2024-resolving-paradox]] and with [[hvidkjaer-2008-small-trades]]. No direct replication was found.

## What it changes in the map
Adds a third independent US team for the statement that concentrated retail activity precedes poor returns. Points to lottery preference, not only attention, as the driver. It describes a pattern, not a trading rule.

## Cards that depend on it
Retail herding. Lottery preference. Noise trading.
