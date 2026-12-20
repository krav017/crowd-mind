---
id: leung-2014-systematic-trading-omxh
type: source-note
title: "Systematic Trading Behavior and the Cross-Section of Stock Returns on the OMXH"
authors: ["Leung, Henry", "Rose, Annica", "Westerholm, P. Joakim"]
year: 2014
venue: "Review of Finance, 18(6), 2325-2374"
doi_or_url: 10.1093/rof/rft045
verified: true
verified_via: https://api.openalex.org/works/doi:10.1093/rof/rft045
verified_on: 2026-12-13
unverified_reason:
access: open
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
  notes:
    - "record and abstract re-fetched at OpenAlex and Crossref"
    - "typing ruling: stays primary-study. The Crossref reference list shows it cites Hvidkjaer 2008, but the full text could not be opened (SSRN 403), so a rerun of that measure is not confirmed"
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits", verdict: pass}
---
## Thesis
Small trades in one direction are mostly uninformed pressure. When individuals do this, the stocks they pile into do well for a few months and badly after that.

## Method
Observational study of the Helsinki exchange (Nasdaq OMX Helsinki) using tick-by-tick trades in which the investor category is known. The authors build signed small-trade turnover for individuals, institutions and foreign nominee accounts, and relate it to returns at short (1 to 3 months), medium (4 to 6 months) and long (7 to 36 months) horizons. Record opened at OpenAlex and Crossref; abstract read at OpenAlex. Crossref gives online publication in November 2013 and print in October 2014. The abstract gives no sample years or effect sizes.

## Key findings
- With investor identity known, signed small-trade turnover works as a proxy for uninformed trading.
- Over 1 to 3 months, stocks with a high share of signed small trades outperformed.
- Over 4 to 6 months and 7 to 36 months, small-trade pressure from individuals was negatively related to returns.
- The same measure for institutions and foreign nominees was unrelated to returns.
- Large trades did better at medium and long horizons, whether individuals or institutions made them.

## Replication and critique
No retraction (OpenAlex, Crossref). The paper tests the small-trade pattern of [[hvidkjaer-2008-small-trades]] in another country, with a different team and with data that identify who traded. It finds the same long-horizon sign. That makes it an out-of-sample test in substance. The abstract does not call itself a replication, so it is filed as a primary study; a reviewer who reads the full text may reclassify it. It has few citations (5 on OpenAlex) and covers one small market. Its short-horizon result agrees with the positive short-run findings in [[kelley-2013-how-wise-are-crowds]] and [[boehmer-2021-tracking-retail]].

## What it changes in the map
Takes the horizon split outside the United States: retail buying pressure is followed by gains for up to about three months and losses from month four onward. It also answers the worry that small trades are a poor stand-in for individuals, because here the trader type is observed.

## Cards that depend on it
Retail herding. Horizon dependence. Price pressure and reversal.
