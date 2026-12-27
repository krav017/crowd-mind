---
id: kumar-2006-retail-sentiment-comovement
type: source-note
title: "Retail Investor Sentiment and Return Comovements"
authors: ["Kumar, Alok", "Lee, Charles M. C."]
year: 2006
venue: "The Journal of Finance, 61(5), 2451-2486"
doi_or_url: 10.1111/j.1540-6261.2006.01063.x
verified: true
verified_via: https://api.openalex.org/works/doi:10.1111/j.1540-6261.2006.01063.x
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
    - "Record and abstract re-fetched by the skeptic on 2026-12-13; title, authors, venue, volume and pages match. No retraction flag in OpenAlex; no update notice in Crossref. Abstract read on OpenAlex and Crossref; 1.85 million trades and 1991 to 1996 match."
    - "Fix: removed 'one United States brokerage' and 'one discount broker'. The abstract does not name the data source."
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read by the skeptic; rewording only: every changed sentence and record line compared with the old one; numbers, units, names, dates, direction, comparison group and hedges unchanged; numbers also compared by script", verdict: pass, signature: "signature written 2026-12-27 by the orchestrator on the owner's approval, from the skeptic's verdict recorded in commit 4dd8e51; note unchanged since"}
---
## Thesis
Individual investors do not trade at random. They buy together and sell together, and this shared buying and selling moves the prices of the stocks they dominate.

## Method
The data are retail investor trades, more than 1.85 million of them, from 1991 to 1996. The abstract does not name the data provider. The authors test whether trades across unrelated households line up in direction. They then test whether a retail buy-sell measure explains why some stocks move together, after allowing for macroeconomic news and analyst forecast revisions. Only the abstract was read.

## Key findings
- Retail trades are systematically correlated across investors.
- The shared retail trading explains return comovement in stocks with a high retail share: small, value, low-priced stocks with little institutional ownership.
- The effect is stronger where arbitrage is costly.
- Macroeconomic news and analyst revisions do not account for it.
- No coefficients were read on an opened page. Not verified.

## Replication and critique
- No retraction (OpenAlex and Crossref records).
- [[dorn-2008-correlated-trading]] finds the same clustering among clients of a German broker, a different team and country.
- [[barber-2009-retail-trades-move-markets]] reaches a matching result with a different data set.
- The data cover one six-year period, 1991 to 1996, and the abstract names no second sample. Correlated trades can come from shared news or shared habits, not imitation; the design cannot tell these apart.
- [[kelley-2013-how-wise-are-crowds]] shows retail order flow can carry information, which cuts against a pure noise reading.

## What it changes in the map
It is the early account-level proof that retail investors act as a loose herd. It ties that herd to prices only where retail investors dominate and arbitrage is hard.

## Cards that depend on it
Retail herding; investor sentiment; limits to arbitrage; attention-driven trading.
