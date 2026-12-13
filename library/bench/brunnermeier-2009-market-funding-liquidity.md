---
id: brunnermeier-2009-market-funding-liquidity
type: source-note
title: "Market Liquidity and Funding Liquidity"
authors: ["Brunnermeier, Markus K.", "Pedersen, Lasse Heje"]
year: 2009
venue: "The Review of Financial Studies, 22(6), 2201-2238"
doi_or_url: 10.1093/rfs/hhn098
verified: true
verified_via: https://api.openalex.org/works?per-page=4&search=Market%20Liquidity%20and%20Funding%20Liquidity%20Brunnermeier%20Pedersen
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: theory
independence_group: brunnermeier-pedersen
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
Two kinds of liquidity feed each other. Market liquidity is how easily an asset trades. Funding liquidity is how easily traders can finance their positions. Traders supply the first only while they have the second, and their margins depend on how liquid the asset is. Under some conditions the loop runs downhill.

## Method
A theoretical model of speculators who provide liquidity subject to capital and margin limits set by financiers. The authors derive when margins stabilise and when they destabilise, and compare the model's implications with known patterns. Only the abstract was read. It reports no new data.

## Key findings
- When margins rise as prices fall, losses force position cuts, which lowers prices and raises margins again. The paper calls these "liquidity spirals".
- The model reproduces five documented patterns: liquidity can vanish suddenly, it moves together across securities, it is tied to volatility, it shows flight to quality, and it moves with the market.
- It predicts that speculators' capital drives market liquidity and risk premiums.

## Replication and critique
- No retraction (OpenAlex record).
- The paper is a model.
- [[kirilenko-2017-flash-crash]] shows one fast crash in which the fastest intermediaries did not change behaviour, so not every sudden liquidity loss needs a funding story.
- [[brogaard-2018-hft-extreme-price-movements]] finds that fast traders usually absorb extreme moves in single stocks and stop doing so when many stocks move at once. That fits the model's commonality result.
- [[brunnermeier-2005-predatory-trading]] shares both authors. Do not count the two as independent.

## What it changes in the map
It is the founding mechanism for liquidity cascades: a loss becomes a margin call, the call becomes a sale, the sale becomes the next loss.

## Cards that depend on it
Liquidity cascades; forced selling; positioning and crowded trades.
