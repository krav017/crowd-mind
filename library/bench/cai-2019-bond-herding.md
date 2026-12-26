---
id: cai-2019-bond-herding
type: source-note
title: "Institutional herding and its price impact: Evidence from the corporate bond market"
authors: ["Cai, Fang", "Han, Song", "Li, Dan", "Li, Yi"]
year: 2019
venue: "Journal of Financial Economics, 131(1), 139-167"
doi_or_url: 10.1016/j.jfineco.2018.07.012
verified: true
verified_via: https://econpapers.repec.org/article/eeejfinec/v_3a131_3ay_3a2019_3ai_3a1_3ap_3a139-167.htm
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
    - "Record and abstract re-fetched by the skeptic on 2026-12-13; title, authors, venue, volume and pages match. No retraction flag in OpenAlex; no update notice in Crossref. Journal abstract read on EconPapers; working paper abstract read on Crossref (10.17016/feds.2016.091). Each finding is in one of the two abstracts and the note says which."
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. Wording-only change.", verdict: pass}
---
## Thesis
Institutions herd far more in United States corporate bonds than in stocks. Herds of sellers are stronger than herds of buyers and distort prices for a time.

## Method
The authors measure how strongly institutional investors trade the same corporate bonds in the same direction, within a quarter and across adjacent quarters. They then track bond prices after buy herds and sell herds. The published abstract and the abstract of the 2016 Federal Reserve working paper (doi 10.17016/feds.2016.091) were read. Sample size and years were not read on an opened page.

## Key findings
- Corporate bonds show substantially more herding than the levels reported for equities.
- Sell herding is stronger and lasts longer than buy herding.
- Buy herds are followed by lasting price changes, which fits price discovery.
- Sell herds are followed by large price drops that later reverse.
- The distortion is worst in speculative-grade, small and illiquid bonds, and during the financial crisis.
- Working paper: mutual funds grew more prone to sell herding over time; insurers and pension funds did not. Trade persistence across quarters comes mostly from funds following other funds.

## Replication and critique
- No retraction (Crossref and OpenAlex records).
- It applies the measures of [[lakonishok-1992-institutional-trading]] and [[sias-2004-institutional-herding]] to a new asset class. It extends them; it is not a replication of the equity results.
- Shared responses to rating changes or fund outflows can look like herding.
- The same-quarter measure carries the bias described in [[frey-2014-measuring-fund-herding]].

## What it changes in the map
"Institutional herding is modest" is a statement about liquid stocks. In illiquid credit markets, and on the sell side, herding is large and prices overshoot.

## Cards that depend on it
Institutional herding; fire sales and liquidity spirals; herding measurement.
