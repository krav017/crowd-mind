---
id: griffin-2011-tech-bubble
type: source-note
title: "Who Drove and Burst the Tech Bubble?"
authors: ["Griffin, John M.", "Harris, Jeffrey H.", "Shu, Tao", "Topaloglu, Selim"]
year: 2011
venue: "The Journal of Finance, 66(4), 1251-1290"
doi_or_url: 10.1111/j.1540-6261.2011.01663.x
verified: true
verified_via: https://api.openalex.org/works/doi:10.1111/j.1540-6261.2011.01663.x
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: primary-study
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-30
redteam_fix_r2: {date: 2026-12-30, changed: "Method: the two data sources and the number of hedge fund firms, from the data section of the manuscript; Replication and critique: agreement with the earlier hedge fund study described as a second team on the same kind of holdings record"}
skeptic_redteam_r2: {date: 2026-12-30, checked: "Method and the agreement bullet against Brunnermeier and Nagel, section I.B, opened today at the author's page (CDA/Spectrum database of Thomson Financial, 13F filings, 53 managers), and Griffin and colleagues, section I, saved copy of 2026-12-28 (Thomson Financial 13f database, 688 hedge fund firms; Nasdaq clearing records): match. Fixed in place: the clearing records were called the only added source, but section I also lists mutual fund holdings and flows, insider trades, news and lockup data", verdict: minor}
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "OpenAlex record and abstract re-opened: authors, journal, volume, pages match. Not retracted. Every finding, including the five-fold rise and March 2000, is in the abstract."
librarian_wording_p8: {date: 2026-12-20, runs: 2, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read by the skeptic; fixed in place: \"both net of flows\" became \"net of flows\". Source of the check: The OpenAlex abstract of doi 10.1111/j.1540-6261.2011.01663.x puts the qualifier in brackets after mutual funds. It does not say it covers both groups, and the old wording did not either.", verdict: minor, signature: "signature written 2026-12-27 by the orchestrator on the owner's approval, from the skeptic's verdict recorded in commit 4dd8e51; note unchanged since"}
---
## Thesis
Institutions, not small investors, were the main buyers of technology stocks on the way up. When prices turned in March 2000, institutions sold broadly and individuals bought more.

## Method
The authors classify trading in technology stocks by investor type: hedge funds, independent investment advisors, mutual funds and individuals, including clients of discount brokers. They follow each group's net buying through the rise and through the reversal. The findings below are from the abstract. The data sources are from section I of the accepted manuscript in an open repository (https://ndownloader.figshare.com/files/41888757, opened 2026-12-28; the link answered 403 on 2026-12-30, when the copy saved on the first date was read). Quarterly institutional holdings, hedge funds included, come from the Thomson Financial database of 13F filings, in which the authors identify 688 hedge fund firms. Daily trading by investor group, used around the March 2000 peak, comes from Nasdaq clearing records.

## Key findings
From the abstract:
- Between 1997 and March 2000, technology stocks gained more than five-fold.
- Over that rise, institutions bought more of the new supply of technology shares than individuals did.
- The most aggressive buyers were hedge funds. The most capital came from mutual funds and independent investment advisors, net of flows.
- The reversal in March 2000 came with a broad institutional sell-off.
- Individuals, especially discount brokerage clients, bought faster as prices fell.
- The authors read this as support for a model in which rational traders ride a bubble until they sell together.

## Replication and critique
- No retraction (OpenAlex record).
- The finding contests the popular account that naive day traders inflated the bubble.
- It agrees with [[brunnermeier-2004-hedge-funds-bubble]], a separate team. The data on hedge fund holdings are not separate: that study also reads 13F filings from a Thomson Financial database, for 53 managers (its section I.B, opened 2026-12-30 at https://www.princeton.edu/~markus/research/papers/hedgefunds_bubble.pdf). So this is a second team with a larger sample from one kind of record. The Nasdaq clearing records are a source the earlier study did not use.
- [[ofek-2003-dotcom-mania]] puts the trigger in lockup expirations and insider selling, a different seller.
- Who traded does not settle whether prices were wrong. See [[pastor-2006-nasdaq-bubble]].

## What it changes in the map
First movers in and first movers out were professionals. Retail buyers arrived late and absorbed the selling. This describes a past episode and is not a strategy.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[institutional-herding]]`, `[[limits-to-arbitrage]]`, `[[market-reflexivity]]`, `[[positioning-and-crowding]]`; claims: `[[bubbles-are-identifiable-in-advance]]`, `[[institutional-herding-is-modest]]`, `[[limits-to-arbitrage-let-mispricing-persist]]`; cases: `[[dot-com-bubble-2000]]`; mind: `[[detect-a-late-stage-mania]]`; other notes: `[[ofek-2003-dotcom-mania]]`, `[[sec-2003-global-research-settlement]]`.

Riding bubbles; coordinated exit; late-entry retail buying; limits to arbitrage; dot-com bubble case.
