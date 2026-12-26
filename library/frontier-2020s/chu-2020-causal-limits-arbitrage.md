---
id: chu-2020-causal-limits-arbitrage
type: source-note
title: "The Causal Effect of Limits to Arbitrage on Asset Pricing Anomalies"
authors: ["Chu, Yongqiang", "Hirshleifer, David", "Ma, Liang"]
year: 2020
venue: "The Journal of Finance, 75(5), 2631-2672"
doi_or_url: 10.1111/jofi.12947
verified: true
verified_via: https://api.openalex.org/works/doi:10.1111/jofi.12947
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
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
    - "added the result of the full-text check of heath-2023 (working-paper version)"
  notes:
    - "record and abstract re-fetched at OpenAlex; 11 anomalies and 72 basis points are in the abstract"
librarian_wording_p8: {date: 2026-12-20, runs: 2, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. Wording-only change.", verdict: pass}
---
## Thesis
Loosen one limit to arbitrage and mispricing shrinks. A regulatory pilot that made short selling easier for a near-random set of stocks weakened return anomalies in those stocks.

## Method
Natural experiment. Under Regulation SHO's pilot program, a set of US stocks chosen quasi-randomly had their short-sale constraints relaxed. The authors compare 11 well-known anomalies in portfolios built from pilot stocks and from other stocks, during the pilot period. Record and abstract opened at OpenAlex; record also at Crossref. The design is quasi-random assignment by a regulator, not a preregistered study.

## Key findings
- The anomalies became weaker in pilot-stock portfolios during the pilot.
- The combined anomaly long-short return fell by 72 basis points per month.
- Adjusting with standard factor models leaves the difference in place.
- Within the anomaly portfolios, only the short legs produce the effect.

## Replication and critique
No retraction (OpenAlex, Crossref). This is the only causal test of a limit to arbitrage in the library. [[muravyev-2025-anomalies-short-sale-costs]], an independent team with a different method, agrees that anomaly returns sit in the short leg and are tied to shorting costs. [[battalio-2006-options-bubble]] argues that shorting was not constrained for internet stocks in one episode; that concerns one period and one sector and does not contradict this result. The Regulation SHO pilot has been reused by many papers. [[heath-2023-reusing-natural-experiments]] shows that many results from this pilot fail once tests are corrected for that reuse. Its abstract does not say whether this paper's result is among those that fail. The 2022 working-paper version of that critique, opened by the skeptic, does not name this paper; it reports that about one in ten of the significant pilot results survive the correction. So this result is unconfirmed, not refuted. No direct replication of this paper was found.

## What it changes in the map
Turns the cost half of the limits-to-arbitrage claim from correlation into cause, for one constraint: when shorting gets easier, overpricing is corrected faster. It does not test noise-trader risk or capital limits, and it does not show what creates the mispricing.

## Cards that depend on it
Limits to arbitrage. Short-sale constraints. Overpricing.
