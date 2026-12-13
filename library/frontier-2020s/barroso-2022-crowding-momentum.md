---
id: barroso-2022-crowding-momentum
type: source-note
title: "Crowding and Tail Risk in Momentum Returns"
authors: ["Barroso, Pedro", "Edelen, Roger M.", "Karehnke, Paul"]
year: 2022
venue: "Journal of Financial and Quantitative Analysis, 57(4), 1313-1342"
doi_or_url: 10.1017/s0022109021000624
verified: true
verified_via: https://api.openalex.org/works/doi:10.1017/s0022109021000624
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-13
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched at OpenAlex or Crossref; metadata, findings and wording compared with the opened abstract; no retraction flag"
    - "evidence_type changed from critique to primary-study: the paper is a model plus an empirical test"
---
## Thesis
Several theories say that crowding by arbitrageurs pushes prices past fair value and sets up crashes. For momentum, the best-known crash-prone strategy, the data do not show it. Crowding on its own is a doubtful source of tail risk.

## Method
The authors build a model of crowding in momentum with two cases: arbitrageurs who ignore the feedback of their own demand on prices, and arbitrageurs who allow for it. They then test the predictions with crowding proxies built from institutional holdings. Only the abstract was read. It does not state the sample period.

## Key findings
- The model produces tail risk only when arbitrageurs ignore feedback effects.
- When they condition on feedback, crowding does not generate tail risk.
- Empirically, the relation between crowding proxies and expected crash risk is generally negative.
- The abstract gives no coefficients.

## Replication and critique
- No retraction (OpenAlex record).
- This is the strongest counter-evidence to the crowding half of [[stein-2009-sophisticated-investors]].
- It conflicts in part with [[brown-2022-crowded-trades]], which finds larger drawdowns for hedge funds exposed to crowded stocks in distressed periods. The proxies differ: all institutions here, hedge funds there.
- Lou and Polk (Review of Financial Studies, 2022, DOI 10.1093/rfs/hhab117; abstract opened at Crossref, no note yet) infer crowding from return correlations and find that momentum returns strongly revert when their measure is high. So the answer depends on how crowding is measured.

## What it changes in the map
It blocks the easy step from "many hold it" to "it will crash". A card on crowding should require a second condition, such as leverage or a common funding shock, before predicting a disorderly exit.

## Cards that depend on it
Positioning and crowded trades; liquidity cascades.
