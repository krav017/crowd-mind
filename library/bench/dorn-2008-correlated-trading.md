---
id: dorn-2008-correlated-trading
type: source-note
title: "Correlated Trading and Returns"
authors: ["Dorn, Daniel", "Huberman, Gur", "Sengmueller, Paul"]
year: 2008
venue: "The Journal of Finance, 63(2), 885-920"
doi_or_url: 10.1111/j.1540-6261.2008.01334.x
verified: true
verified_via: https://api.openalex.org/works/doi:10.1111/j.1540-6261.2008.01334.x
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
    - "Record and abstract re-fetched by the skeptic on 2026-12-13; title, authors, venue, volume and pages match. No retraction flag in OpenAlex; no update notice in Crossref. Abstract read on OpenAlex and Crossref. Horizons, order-type split and both return results match. No numbers to trace."
librarian_wording_p8: {date: 2026-12-20, runs: 2, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. Wording-only change.", verdict: pass}
---
## Thesis
Retail clients of one German broker make similar speculative bets. In any one stock they end up buying together or selling together, and this shared pressure shows in later returns.

## Method
The authors study the trades of a German broker's clients. They measure how often clients are net buyers or net sellers of the same stock over a day, a week, a month and a quarter. They separate market orders from limit orders. Only the abstract was read; sample size and years were not read on an opened page.

## Key findings
- Clients cluster on one side of a stock at every horizon tested, from one day to one quarter.
- Liquidity effects, short-sale limits and limit orders being hit by the same price move do not fully explain the clustering.
- Correlated market orders are followed by returns in the same direction. The authors read this as speculative pressure on prices that lasts.
- Limit orders that are correlated predict returns too, in line with payment for supplying liquidity.
- No effect sizes were read. Not verified.

## Replication and critique
- No retraction (OpenAlex and Crossref records).
- It confirms, with another country and team, the clustering in [[kumar-2006-retail-sentiment-comovement]] and [[barber-2009-retail-trades-move-markets]]. It was not designed as a replication.
- The return result has two readings: price pressure from a herd, or information in retail orders as in [[kelley-2013-how-wise-are-crowds]].
- Splitting by order type matters. [[barber-2024-resolving-paradox]] later shows that how retail flow is measured changes the sign of the return.

## What it changes in the map
Retail clustering is not a quirk of one United States data set. Order type must be stated before any claim about what retail herds do to prices.

## Cards that depend on it
Retail herding; attention-driven trading; price pressure and liquidity provision.
