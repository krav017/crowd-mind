---
id: mclean-2016-academic-research-predictability
type: source-note
title: "Does Academic Research Destroy Stock Return Predictability?"
authors: ["McLean, R. David", "Pontiff, Jeffrey"]
year: 2016
venue: "The Journal of Finance, 71(1), 5-32"
doi_or_url: 10.1111/jofi.12365
verified: true
verified_via: https://api.openalex.org/works/doi:10.1111/jofi.12365
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: replication
independence_group: pontiff-arbitrage-costs
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-20
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "record and abstract re-fetched at OpenAlex; 97, 26%, 58% and 32% are in the abstract"
    - "typing ruling: replication accepted. The design re-tests 97 published predictors on data after each original sample. It shares an author with pontiff-1996 and counts as one voice with it"
    - "gap for the librarian: no note yet for Hou, Xue and Zhang 2020 (doi 10.1093/rfs/hhy131) or Jensen, Kelly and Pedersen 2023 (doi 10.1111/jofi.13249), the two sides of the anomaly replication debate"
librarian_wording_p8: {date: 2026-12-20, runs: 3, change: "reworded runs shared with the source text; no fact changed"}
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'absence-triage-T1 X0191 (L-B)'
  opened:
  - 'https://api.openalex.org/works/doi:10.1093/rfs/hhy131 (200): Hou, Xue and Zhang, abstract read; 65% of 452, 82% at 2.78.'
  changed:
  - 'Replication and critique: sentences added for the large anomaly replication as the rival reading of post-publication decay.'
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits Figures 26%, 58%, 32% and 97 unchanged. Added sentences on hou-2020-replicating-anomalies checked against the cached OpenAlex abstract of doi 10.1093/rfs/hhy131: 65% of 452 at 1.96, 82% at 2.78, microcaps down-weighted. Advisory, not a defect: the hou note also records two papers on the other side (no notes yet); this note presents hou as one reading only.", verdict: pass}
---
## Thesis
Published return predictors mostly survive re-testing on new data, then weaken once investors can read about them. What remains sits in stocks that are costly to arbitrage.

## Method
Re-test of 97 published variables that predict the cross-section of stock returns. For each one the authors compare returns in the original sample, in the period after the sample ended but before publication, and after publication. Record and abstract opened at OpenAlex; record also at Crossref. Filed as a replication because the design is an out-of-sample re-test of earlier published findings.

## Key findings
- Out of sample, portfolio returns are lower by 26%; after publication they are lower by 58%.
- The authors treat the 26% as an upper bound on data mining and attribute the further 32% to trading by investors who learned of the predictor.
- Predictors whose in-sample returns were higher show larger declines.
- Returns are higher where a predictor portfolio is concentrated in stocks that have low liquidity and high idiosyncratic risk.
- After publication, a predictor portfolio becomes more correlated with other published predictor portfolios.

## Replication and critique
No retraction (OpenAlex, Crossref). [[jacobs-2020-anomalies-across-globe]], an independent team, repeated the design on 241 anomalies in 39 markets. It found a reliable post-publication decline only in the United States and reached the same reading: the predictors reflect mispricing, and barriers to arbitrage keep it alive. [[muravyev-2025-anomalies-short-sale-costs]] finds that stock borrow fees absorb the remaining anomaly returns. A competing reading is that the post-publication decline shows the original results were partly statistical artefacts; the authors bound that share at the out-of-sample decline. [[hou-2020-replicating-anomalies]] gives that reading its strongest support in the library: with microcaps given less weight, 65% of 452 anomalies fail a t-value hurdle of 1.96, and 82% fail at 2.78. On that reading many anomalies were weak or absent from the start, so their fading says less about arbitrage. Shares an author with [[pontiff-1996-costly-arbitrage]], so the two count as one voice.

## What it changes in the map
Supplies the pooled, many-setting evidence the limits-to-arbitrage claim lacked. Mispricing shrinks when arbitrageurs learn of it and shrinks least where trading against it is costly. It is about return predictors, not about gaps between linked securities, and it says nothing on who creates the mispricing. It describes a mechanism, not a trading rule.

## Cards that depend on it
Limits to arbitrage. Anomaly decay after publication. Crowded trades.
