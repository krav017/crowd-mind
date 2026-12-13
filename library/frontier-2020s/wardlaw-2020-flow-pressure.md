---
id: wardlaw-2020-flow-pressure
type: source-note
title: "Measuring Mutual Fund Flow Pressure as Shock to Stock Returns"
authors: ["Wardlaw, Malcolm"]
year: 2020
venue: "The Journal of Finance, 75(6), 3221-3243"
doi_or_url: 10.1111/jofi.12962
verified: true
verified_via: https://api.openalex.org/works?per-page=4&search=Measuring%20Mutual%20Fund%20Flow%20Pressure%20as%20Shock%20to%20Stock%20Returns
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: critique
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
    - "reworded a phrase close to the abstract; added the Berger 2023 critique"
---
## Thesis
A large literature treats price drops caused by mutual fund outflows as shocks unrelated to company fundamentals. The usual way of computing that pressure is flawed. The measure is, by construction, partly a function of the stock's own return in the same quarter.

## Method
A methodological critique. The author takes apart the standard outflow-pressure variable, shows where the realised return enters it, rebuilds the measure without that component and re-runs established results. Only the abstract was read.

## Key findings
- The standard measure is not independent of fundamentals, because it embeds the return it is meant to explain.
- With the return component removed, outflows are followed by only a very small quarterly fall in returns.
- There is no later reversal, which is the signature a temporary forced-sale discount should leave.
- Many published results that used the measure no longer hold.
- The abstract gives no numbers.

## Replication and critique
- No retraction (OpenAlex record).
- This is itself the critique of the design that grew out of [[coval-2007-asset-fire-sales]].
- Its scope is limited. It tests one instrument, in equity mutual funds, at quarterly frequency. It does not test forced sales by leveraged holders facing margin calls, where [[brunnermeier-2009-market-funding-liquidity]] and [[shleifer-1992-liquidation-values]] place the strongest effects.
- Berger (Journal of Financial and Quantitative Analysis, 2023, 58(3), DOI 10.1017/s0022109022001223; abstract opened at OpenAlex, no note yet) adds a second critique. Flow-based instruments assume managers sell in proportion to portfolio weights. They do not, and the resulting selection bias is reported to double regression coefficients in simulations.
- Later work has proposed corrected flow measures. None was opened for this note, so none is cited.

## What it changes in the map
It moves "mutual fund outflows cause large, reversing price drops" from established to contested. A card on forced selling should separate two cases: unlevered funds meeting redemptions, where the measured effect is small, and leveraged holders forced out by lenders, where this critique does not apply.

## Cards that depend on it
Forced selling; positioning and crowded trades.
