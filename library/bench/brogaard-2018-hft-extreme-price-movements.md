---
id: brogaard-2018-hft-extreme-price-movements
type: source-note
title: "High frequency trading and extreme price movements"
authors: ["Brogaard, Jonathan", "Carrion, Allen", "Moyaert, Thibaut", "Riordan, Ryan", "Shkilko, Andriy", "Sokolov, Konstantin"]
year: 2018
venue: "Journal of Financial Economics, 128(2), 253-265"
doi_or_url: 10.1016/j.jfineco.2018.02.002
verified: true
verified_via: https://api.crossref.org/works?rows=4&query.bibliographic=Brogaard%20Carrion%20Moyaert%20Riordan%20Shkilko%20Sokolov%20High%20frequency%20trading%20and%20extreme%20price%20movements
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: bench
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
---
## Thesis
Liquidity providers with no obligation to stay in the market are often blamed for sudden price moves. For high-frequency traders the evidence mostly points the other way, with one important exception.

## Method
The authors examine the trading of high-frequency traders around extreme price movements in stocks and compare the liquidity they supply with the liquidity they take. The journal record was confirmed at Crossref. The abstract was read on the Crossref record of the working-paper version (DOI 10.2139/ssrn.2531122), so details may differ from the published text. Sample size and dates are not stated there.

## Key findings
- On average, high-frequency traders provide liquidity during extreme moves. They absorb the imbalance created by other traders.
- This holds for extreme moves in single stocks only.
- When several stocks have extreme moves at the same time, high-frequency traders take more liquidity than they supply.
- There is little evidence that they cause the extreme moves.
- No effect sizes appear in the abstract.

## Replication and critique
- No retraction notice on the Crossref or OpenAlex records.
- The result is counter-evidence to the simple claim that fast, voluntary liquidity always disappears in stress.
- The exception is the part that matters for cascades. Liquidity supply fails when stress is correlated across stocks, which is the commonality predicted by [[brunnermeier-2009-market-funding-liquidity]].
- [[kirilenko-2017-flash-crash]] covers a market-wide futures event and finds fast traders did not change their pattern.

## What it changes in the map
It sets a boundary condition. Isolated price shocks are usually absorbed. Simultaneous shocks are not. A liquidity cascade card should treat breadth of stress, not speed of trading, as the warning sign.

## Cards that depend on it
Liquidity cascades; positioning and crowded trades.
