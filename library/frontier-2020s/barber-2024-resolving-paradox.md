---
id: barber-2024-resolving-paradox
type: source-note
title: "Resolving a Paradox: Retail Trades Positively Predict Returns but Are Not Profitable"
authors: ["Barber, Brad M.", "Lin, Shengle", "Odean, Terrance"]
year: 2024
venue: "Journal of Financial and Quantitative Analysis, 59(6), 2547-2581"
doi_or_url: 10.1017/s0022109023000601
verified: true
verified_via: https://api.openalex.org/works/doi:10.1017/s0022109023000601
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: barber-odean-lab
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-26
librarian_wording_r6:
  date: 2026-12-19
  agent: librarian
  changed:
    - before: "(old wording removed 2026-12-20; see git history)"
      after: "... strategies built on the extreme quintiles of that imbalance."
review_wording_r6:
  date: 2026-12-19
  agent: skeptic
  verdict: pass
  checked: "Rewording only; meaning, numbers and links unchanged against the diff."
  run_check: "OpenAlex abstract re-fetched by DOI; no run of 7 or more tokens in the body is shared with it."
librarian_wording_p8: {date: 2026-12-20, runs: 2, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. Abstract re-fetched at OpenAlex today: its last sentence gives both facts for the smaller trades, worse performance and heavier concentration in attention-grabbing stocks.", verdict: pass}
---
## Thesis
Two findings look contradictory: retail order imbalance predicts higher returns, yet retail investors lose money on their trades. Both are true, because retail buying is concentrated in attention-grabbing stocks that go on to underperform.

## Method
Empirical study of retail order imbalance and later returns. The authors split stocks by how heavily retail investors trade them and compare long-short strategies built on the extreme quintiles of that imbalance. Standard tests weight all stocks equally, while retail money is weighted toward a few salient names. Record and abstract opened via OpenAlex; Crossref gives online publication in May 2023 and print in September 2024. Sample period is not in the abstract.

## Key findings
- Among stocks with heavy retail trading, the long-short strategy earned an annualized return of -14.8%.
- Among other stocks it earned 6.6%.
- Smaller retail trades performed worse, and attention-grabbing stocks took a more concentrated share of them.

## Replication and critique
No retraction (OpenAlex). The paper explains why [[kelley-2013-how-wise-are-crowds]] and [[boehmer-2021-tracking-retail]] can find positive prediction while [[barber-2022-attention-induced-trading]] finds losses: the positive result lives in stocks with little retail herding, the losses in stocks with a lot. It comes from the Barber and Odean team, so it is not an independent test of their earlier claim. No independent replication of the split was found in this search.

## What it changes in the map
Sharpens the claim to its defensible form: it is the stocks with concentrated, attention-driven retail buying that do poorly afterwards, not retail-bought stocks in general. Describes mechanism and averages; not advice.

## Cards that depend on it
Attention-driven buying. Retail herding. Equal-weighted versus money-weighted results. Reconciling conflicting market studies.
