---
id: brunnermeier-2005-predatory-trading
type: source-note
title: "Predatory Trading"
authors: ["Brunnermeier, Markus K.", "Pedersen, Lasse Heje"]
year: 2005
venue: "The Journal of Finance, 60(4), 1825-1863"
doi_or_url: 10.1111/j.1540-6261.2005.00781.x
verified: true
verified_via: https://api.openalex.org/works/doi:10.1111/j.1540-6261.2005.00781.x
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
    - "marked the short-squeeze extension as the library's reading, not a finding; reworded one line close to the abstract"
---
## Thesis
When one trader must cut a position, other traders have a reason to trade in the same direction first and reverse later. Their trading forces or exploits the victim's exit. Liquidity is therefore lowest at the moment it is most needed.

## Method
A theoretical model of strategic traders, one or more of whom may be forced to liquidate. The authors solve for how the others trade around that need. Only the abstract was read. It reports no data.

## Key findings
- When one trader has to sell, the others sell alongside and repurchase later.
- Prices overshoot, and the distressed trader receives less for the position.
- A trader can profit from setting off another trader's crisis.
- A crisis can spread from one trader to others and from one market to others.
- The model is stated for forced sellers. Applying it to short squeezes (others buy ahead of a short seller who must buy) is this library's reading. The abstract does not mention squeezes.

## Replication and critique
- No retraction (OpenAlex record).
- The paper is theory. It does not measure how common predation is.
- [[schultz-2024-short-squeezes]] measures squeezes caused by share recalls and finds them very unlikely for most stocks and concentrated in hard-to-borrow ones.
- [[allen-2021-volkswagen-short-squeeze]] documents one extreme squeeze where a large holder's announcement trapped short sellers.
- [[coval-2007-asset-fire-sales]] reports that forced mutual fund trades are predictable, which gives the incentive this model needs. [[wardlaw-2020-flow-pressure]] disputes the size of those effects.
- [[brunnermeier-2009-market-funding-liquidity]] shares both authors.

## What it changes in the map
It makes forced exits a game, not an accident. Known, large, constrained positions invite others to push against them.

## Cards that depend on it
Short squeezes; forced selling; positioning and crowded trades.
