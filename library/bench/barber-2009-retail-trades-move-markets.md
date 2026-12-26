---
id: barber-2009-retail-trades-move-markets
type: source-note
title: "Do Retail Trades Move Markets?"
authors: ["Barber, Brad M.", "Odean, Terrance", "Zhu, Ning"]
year: 2009
venue: "The Review of Financial Studies, 22(1), 151-186"
doi_or_url: 10.1093/rfs/hhn035
verified: true
verified_via: https://api.openalex.org/works/doi:10.1093/rfs/hhn035
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: primary-study
independence_group: barber-odean-lab
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-26
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'wording-flags-1 (W44)'
  opened:
  - 'https://api.openalex.org/works/doi:10.1093/rfs/hhn035 (200): abstract read; the 4.4-point result is stated for small-trade order imbalance.'
  changed:
  - 'Key findings: the 4.4-point result is now stated for small-trade order imbalance, the proxy the abstract uses, with the proxy step named.'
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. Fix checked against the abstract of doi 10.1093/rfs/hhn035 re-fetched at OpenAlex today: the 4.4-point annual result is stated for small-trade order imbalance, which the abstract says correlates well with retail-broker order imbalance.", verdict: pass}
---
## Thesis
Individual investors herd, and their combined buying and selling predicts returns. The direction depends on the horizon: up over the next week, down over the next year.

## Method
Empirical study of transaction data in which each trade is classed as initiated by the buyer or the seller. Small trades serve as a proxy for retail trades, checked against data from retail brokers. The authors relate the buy-sell imbalance of small trades to later stock returns at weekly and annual horizons. Record and abstract opened via OpenAlex; Crossref gives online publication in April 2008 and print in January 2009. Sample period and size are not in the abstract.

## Key findings
- Small-trade order imbalance tracks the imbalance measured from retail broker data.
- Individual investors herd.
- Measured annually, stocks heavily bought in small trades did worse over the following year than stocks heavily sold in small trades; the gap was 4.4 percentage points. Small-trade order imbalance is the paper's stand-in for the trading of individuals.
- Measured weekly, the sign flips: stocks heavily bought earned strong returns the next week and stocks heavily sold earned poor returns.

## Replication and critique
No retraction (OpenAlex). The paper holds both sides of the claim in one dataset. Later work with other data found positive short-horizon prediction and no reversal: [[kelley-2013-how-wise-are-crowds]] at monthly horizons and [[boehmer-2021-tracking-retail]] at one week. [[barber-2024-resolving-paradox]] reconciles the two by showing losses concentrate in attention-grabbing stocks. Same research team as [[barber-2008-all-that-glitters]] and [[barber-2022-attention-induced-trading]], so not an independent confirmation of them.

## What it changes in the map
The claim needs a horizon. Retail herds are followed by price pressure in the same direction for about a week and by underperformance over about a year. Describes a statistical pattern, not a trading rule.

## Cards that depend on it
Retail herding. Price pressure and reversal. Horizon dependence. Noise trading.
