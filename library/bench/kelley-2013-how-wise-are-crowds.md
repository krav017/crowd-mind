---
id: kelley-2013-how-wise-are-crowds
type: source-note
title: "How Wise Are Crowds? Insights from Retail Orders and Stock Returns"
authors: ["Kelley, Eric K.", "Tetlock, Paul C."]
year: 2013
venue: "The Journal of Finance, 68(3), 1229-1265"
doi_or_url: 10.1111/jofi.12028
verified: true
verified_via: https://api.openalex.org/works/doi:10.1111/jofi.12028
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
  fixes:
    - "wording moved further from the abstract: first two key findings"
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read by the skeptic; rewording only: every changed sentence and record line compared with the old one; numbers, units, names, dates, direction, comparison group and hedges unchanged; numbers also compared by script", verdict: pass, signature: "signature written 2026-12-27 by the orchestrator on the owner's approval, from the skeptic's verdict recorded in commit 4dd8e51; note unchanged since"}
---
## Thesis
Retail investors' net buying predicts higher stock returns over the following month, with no sign of reversal. Some retail orders carry real information, and others supply liquidity.

## Method
Empirical study of a large database of retail orders that separates aggressive market orders from passive limit orders and, per the abstract, allows selection bias to be addressed. The authors relate net retail buying of each type to monthly returns and to later firm news. Record and abstract opened via OpenAlex. Sample period and size are not in the abstract.

## Key findings
- Net retail buying through market orders and through limit orders each went with higher returns in the following month.
- Those gains did not reverse afterwards.
- Firm news, earnings surprises included, is predicted by aggressive orders alone, which suggests these orders carry new information about cash flows.
- Negative returns are followed by net buying through passive orders only; this fits retail traders providing liquidity and gaining as temporary price moves reverse.
- The authors conclude that these actions add to market efficiency.

## Replication and critique
No retraction (OpenAlex). This directly opposes a blanket version of the claim and conflicts with the annual underperformance in [[barber-2009-retail-trades-move-markets]]. [[boehmer-2021-tracking-retail]] later found the same positive sign with public data. [[barber-2024-resolving-paradox]] offers a reconciliation: the positive prediction comes from stocks without heavy retail concentration. The study measures all retail order flow, not attention-driven herding episodes, so it does not test the narrow claim.

## What it changes in the map
Retail order flow in general is not a contrarian signal. Any card on retail herds must restrict the poor-return pattern to attention-driven, concentrated buying. Describes evidence; not advice.

## Cards that depend on it
Retail herding. Informed versus liquidity-providing retail orders. Wisdom of crowds in markets.
