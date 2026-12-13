---
id: hou-2020-replicating-anomalies
type: source-note
title: "Replicating Anomalies"
authors: ["Hou, Kewei", "Xue, Chen", "Zhang, Lu"]
year: 2020
venue: "The Review of Financial Studies, 33(5), 2019-2133"
doi_or_url: 10.1093/rfs/hhy131
verified: true
verified_via: https://api.openalex.org/works/doi:10.1093/rfs/hhy131
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: replication
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-13
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "record and abstract re-fetched at OpenAlex; 452, 65%, 96%, 1.96, 2.78 and 82% are in the abstract; OpenAlex gives online date 2018-12-10 and volume 33(5)"
    - "mechanical fix: the Jensen, Kelly and Pedersen rebuttal is now cited in its published Journal of Finance version"
    - "Chen and Zimmermann abstract re-opened: 98% of 161 confirmed"
---
## Thesis
Most published stock-market anomalies do not survive a careful re-test. Many depended on very small stocks. Markets are more efficient than the anomaly literature suggests.

## Method
A large-scale replication. The authors rebuild 452 anomalies from the published literature in one data library. They limit the weight of microcaps by using New York Stock Exchange size breakpoints and value-weighted returns. They test each anomaly against the usual single-test threshold and against a stricter threshold that allows for multiple testing. Only the abstract was read.

## Key findings
- 65% of the 452 anomalies fail the single-test hurdle of an absolute t-value of 1.96.
- In the trading-frictions category, 96% fail.
- With the multiple-test hurdle of 2.78, the failure rate rises to 82%.
- Anomalies that do replicate are much smaller than first reported.

## Replication and critique
- No retraction (OpenAlex record). Crossref gives online publication in December 2018 and print in May 2020.
- Counter-evidence: Chen and Zimmermann, Critical Finance Review 11(2), DOI 10.1561/104.00000112, abstract opened at https://api.openalex.org/works/doi:10.1561/104.00000112. Using the original papers' methods, 98% of 161 clearly significant predictors reproduce with t-values above 1.96. No note yet.
- Jensen, Kelly and Pedersen, "Is There a Replication Crisis in Finance?", Journal of Finance 78(5), 2465-2518, 2023, DOI 10.1111/jofi.13249 (abstract opened at https://api.openalex.org/works/doi:10.1111/jofi.13249; earlier NBER Working Paper 28432) also conclude that most factors replicate, including out of sample in data from 93 countries. No note yet.
- The dispute is mostly about method. Down-weighting microcaps removes the stocks where arbitrage is hardest. So the failures fit two readings: data mining, or mispricing confined to hard-to-trade stocks.
- [[mclean-2016-academic-research-predictability]] finds decay but not disappearance.

## What it changes in the map
It is the strongest counter-evidence to the claim that mispricing is widespread and persistent. It also marks the boundary: where anomalies survive, they sit in small, illiquid stocks.

## Cards that depend on it
Limits to arbitrage; noise traders; sentiment and anomalies ([[stambaugh-2012-short-of-it]]).
