---
id: shleifer-1992-liquidation-values
type: source-note
title: "Liquidation Values and Debt Capacity: A Market Equilibrium Approach"
authors: ["Shleifer, Andrei", "Vishny, Robert W."]
year: 1992
venue: "The Journal of Finance, 47(4), 1343-1366"
doi_or_url: 10.1111/j.1540-6261.1992.tb04661.x
verified: true
verified_via: https://api.openalex.org/works?per-page=4&search=Liquidation%20Values%20and%20Debt%20Capacity%3A%20A%20Market%20Equilibrium%20Approach
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: theory
independence_group: shleifer-vishny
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
The price a distressed seller gets depends on who is able to buy. The natural buyers of a specialised asset are firms in the same industry. When one firm is in trouble, its peers usually are too. So the asset goes to an outsider who values it less, and the sale clears below the asset's value in its best use.

## Method
A theoretical equilibrium model of asset sales, focused on the buyer side. The authors then use the model to interpret differences in borrowing across industries and across the business cycle, and the rise in United States corporate leverage in the 1980s. Only the abstract was read. No new dataset is reported there.

## Key findings
- Distress is correlated within an industry, so the best buyers are short of cash at the same moment as the seller.
- Assets therefore become cheap in bad times. This illiquidity is a private cost of leverage that firms should price in before they borrow.
- Industries whose assets have many unconstrained buyers can carry more debt.

## Replication and critique
- No retraction (OpenAlex record).
- The paper is theory. The best-known market test is [[coval-2007-asset-fire-sales]], which moves the idea from real assets to mutual fund stock holdings.
- [[wardlaw-2020-flow-pressure]] shows that the standard measure used in that empirical line is contaminated by the stock's own return, which weakens much of the later evidence.
- [[shleifer-1997-limits-of-arbitrage]] shares both authors and extends the same logic to arbitrage capital.

## What it changes in the map
It supplies the core mechanism for forced selling: the seller's loss is set by the buyers' constraints, not by the asset's quality. It predicts that forced sales bite hardest when holders are similar and distressed together.

## Cards that depend on it
Forced selling; liquidity cascades; positioning and crowded trades.
