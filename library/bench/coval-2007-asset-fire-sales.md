---
id: coval-2007-asset-fire-sales
type: source-note
title: "Asset fire sales (and purchases) in equity markets"
authors: ["Coval, Joshua", "Stafford, Erik"]
year: 2007
venue: "Journal of Financial Economics, 86(2), 479-512"
doi_or_url: 10.1016/j.jfineco.2006.09.007
verified: true
verified_via: https://api.crossref.org/works?rows=4&query.bibliographic=Coval%20Stafford%20Asset%20fire%20sales%20%28and%20purchases%29%20in%20equity%20markets%20Journal%20of%20Financial%20Economics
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
    - "added the Berger 2023 selection-bias critique"
---
## Thesis
Mutual funds that lose a lot of investor money must sell what they hold. When several such funds hold the same stocks, their sales push those prices down for reasons unrelated to the companies. Large inflows do the reverse.

## Method
The authors use mutual fund holdings and flows from 1980 to 2003. They identify trades that are driven by investor flows, not by manager choice, and track the prices of stocks held in common by funds under heavy flow pressure. The journal record was confirmed at Crossref. The abstract was read on the Crossref record of the working-paper version (DOI 10.2139/ssrn.718201), so details may differ from the published text.

## Key findings
- Funds with large outflows cut existing positions. Funds with large inflows add to them.
- This creates price pressure in the stocks those funds share.
- Investors who take the other side earn significant returns for supplying liquidity.
- Future flow-driven trades can be predicted, which gives others a reason to trade ahead of them.
- The abstract reports no effect sizes.

## Replication and critique
- No retraction notice on the Crossref or OpenAlex records.
- [[wardlaw-2020-flow-pressure]] is the main critique. It shows that the flow-pressure measure built by later papers on this design contains the stock's own realised return. Once that is removed, outflows produce a negligible quarterly decline and no later reversal.
- Berger (Journal of Financial and Quantitative Analysis, 2023, 58(3), DOI 10.1017/s0022109022001223; abstract opened at OpenAlex, no note yet) adds a second critique. Flow-based instruments assume managers sell in proportion to portfolio weights. They do not, and the resulting selection bias is reported to double regression coefficients in simulations.
- The mechanism comes from [[shleifer-1992-liquidation-values]].

## What it changes in the map
It is the standard empirical reference for forced selling in stocks, and for the claim that forced flows are predictable and can be front-run. After the 2020 critique its size estimates should be held loosely.

## Cards that depend on it
Forced selling; liquidity cascades; positioning and crowded trades.
