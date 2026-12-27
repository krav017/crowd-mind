---
id: shleifer-1997-limits-of-arbitrage
type: source-note
title: "The Limits of Arbitrage"
authors: ["Shleifer, Andrei", "Vishny, Robert W."]
year: 1997
venue: "The Journal of Finance, 52(1), 35-55"
doi_or_url: 10.1111/j.1540-6261.1997.tb03807.x
verified: true
verified_via: https://api.openalex.org/works/doi:10.1111/j.1540-6261.1997.tb03807.x
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: bench
evidence_type: theory
independence_group: shleifer-vishny
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched at OpenAlex (and EconPapers or the author copy where OpenAlex has no abstract); metadata, numbers and wording compared with the opened abstract"
    - "reworded phrases that ran close to the abstract; meaning unchanged"
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits.", verdict: pass}
librarian_twin_r8: {date: 2026-12-27, changed: "author rule of 2026-12-27 (DECISIONS.md): independence_group set to the label of shleifer-1992 (same two authors) and stated in the text; author lists and author IDs opened today at OpenAlex; deps line lists the citing files"}
skeptic_twin_r8: {date: 2026-12-27, checked: "OpenAlex author lists opened for this note and the notes it is joined to: same first author, link right under the author rule; joined unit recomputed with the validator's functions, no solid grade touched, and no citing card or claim states a count that turns false. Dependents list checked. wording_check offline: 0 prose hits", verdict: pass}
---
## Thesis
Textbook arbitrage needs no capital and carries no risk. Real arbitrage needs capital, is risky, and is run by a few specialists with other people's money. So arbitrage can fail exactly when prices are furthest from value.

## Method
A theoretical model with no new data. The abstract says arbitrageurs work with other people's capital. The step usually credited to this paper, that outside investors withdraw money after losses, was not read on an opened page. Only the abstract was read.

## Key findings
- Nearly every real arbitrage trade ties up capital and carries risk.
- Professional arbitrage is done by a small number of specialised investors using outside capital.
- When prices move furthest from fundamental value, arbitrage can stop working.
- The model indicates where market anomalies are likely to show up and gives the reason arbitrage does not remove them.
- It is a model. The paper reports no effect sizes.

## Replication and critique
- No retraction (OpenAlex record).
- It adds an agency channel to the noise-trader risk of [[delong-1990-noise-trader-risk]]. One author is common to both papers.
- Shleifer and Vishny also wrote [[shleifer-1992-liquidation-values]]; the two notes carry one group label and count as one independent unit.
- Empirical tests: [[mitchell-2002-limited-arbitrage]] and [[dejong-2009-dual-listed-arbitrage]] find arbitrage positions that are risky and slow to converge. [[brunnermeier-2004-hedge-funds-bubble]] finds skilled funds riding a bubble.
- [[gromb-2010-limits-of-arbitrage]] surveys the theory that followed.
- [[battalio-2006-options-bubble]] disputes one flagship example, short-sale limits in internet stocks.

## What it changes in the map
It explains why smart money does not quickly correct a crowd-driven price. The arbitrageur's capital is limited and belongs to others, so the trade is weakest when the gap is widest. Mispricing can therefore persist.

## Cards that depend on it
As of 2026-12-27 these files cite the note (grep of `map`, `ledger`, `cases`, `frontier`, `mind`, `synthesis`, `exams`, `methods`, `applications`): cards [[forced-selling]], [[limits-to-arbitrage]], [[short-squeezes]]; claim [[limits-to-arbitrage-let-mispricing-persist]]; case [[dot-com-bubble-2000]].
