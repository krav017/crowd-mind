---
id: phillips-2011-explosive-behavior
type: source-note
title: "Explosive Behavior in the 1990s Nasdaq: When Did Exuberance Escalate Asset Values?"
authors: ["Phillips, Peter C. B.", "Wu, Yangru", "Yu, Jun"]
year: 2011
venue: "International Economic Review, 52(1), 201-226"
doi_or_url: 10.1111/j.1468-2354.2010.00625.x
verified: true
verified_via: https://api.openalex.org/works/doi:10.1111/j.1468-2354.2010.00625.x
verified_on: 2026-12-13
unverified_reason:
access: paywalled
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
  fixes:
    - "record re-fetched at OpenAlex (and EconPapers or the author copy where OpenAlex has no abstract); metadata, numbers and wording compared with the opened abstract"
    - "removed an untraceable figure (about five years of rising prices)"
    - "added to Replication and critique: Harvey and colleagues 2016 on false positives under shifting volatility (abstract opened)"
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits", verdict: pass}
---
## Thesis
A price series in a bubble grows explosively, and that can be tested. A recursive test can detect the explosive phase and put dates on when it began and when it collapsed.

## Method
The authors propose running a right-sided unit root test recursively over an expanding sample, with a supremum version of the statistic, backed by limit theory, newly developed, for processes that are mildly explosive. They apply it to the Nasdaq stock index in the 1990s. Only the abstract was read.

## Key findings
- The procedure can detect bubbles that collapse periodically, a case where earlier unit root tests were weak.
- It gives confidence intervals for the explosive growth rate.
- For the Nasdaq it confirms explosive behaviour and dates its start to mid-1995.
- That is before the well-known warning about exuberance by the Federal Reserve chairman in December 1996.

## Replication and critique
- No retraction (OpenAlex record).
- The dating was done years after the event, on one index. The abstract does not show that the test would have flagged the episode in real time, or how often it raises false alarms.
- Explosive prices can also come from explosive fundamentals or changing discount rates. That is the joint hypothesis point in [[fama-2014-two-pillars]].
- Detecting that a bubble has started is not the same as dating its end. The abstract's start date falls before the December 1996 warning. It gives no date for the collapse.
- It is an econometric alternative to the log-periodic method of [[sornette-2003-stock-markets-crash]].
- Skeptic addition: Harvey, Leybourne, Sollis and Taylor (2016, Journal of Empirical Finance 38, 548-574, DOI 10.1016/j.jempfin.2015.09.002; abstract opened at https://econpapers.repec.org/article/eeeempfin/v_3a38_3ay_3a2016_3ai_3apb_3ap_3a548-574.htm) show that when volatility shifts permanently, the supremum test rejects too often and can signal explosive behaviour that is not there. A bootstrap version controls this. Applied to commodity prices, it gives much weaker evidence of bubbles.

## What it changes in the map
It supports a narrow form of the claim: the explosive phase of a price series can be detected statistically. It gives no support to the stronger form, that the bursting date can be called.

## Cards that depend on it
Bubble identification; explosive price tests; date-stamping; detection versus timing.
