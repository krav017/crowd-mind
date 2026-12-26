---
id: andersen-2014-vpin-dispute
type: source-note
title: "Reflecting on the VPIN dispute"
authors: ["Andersen, Torben G.", "Bondarenko, Oleg"]
year: 2014
venue: "Journal of Financial Markets, 17, 53-64"
doi_or_url: 10.1016/j.finmar.2013.08.002
verified: true
verified_via: https://api.openalex.org/works?per-page=4&search=VPIN%20and%20the%20flash%20crash%20Andersen%20Bondarenko
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: critique
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-26
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits.", verdict: pass}
---
## Thesis
The VPIN order-flow toxicity measure did not warn of the Flash Crash. It mostly reflects trading volume and volatility, and its behaviour depends on how trades are classified as buys or sells.

## Method
This is a reply in a published exchange. Andersen and Bondarenko review the tests they ran earlier, which used tick-level S&P 500 futures data, and answer a rejoinder by Easley, Lopez de Prado and O'Hara. Only the abstract was read, at OpenAlex. Metadata were checked at Crossref.

## Key findings
- VPIN is correlated with volume and volatility by construction.
- After controlling for current volume and volatility, VPIN adds no power to predict future volatility.
- VPIN did not reach unusual extremes before the Flash Crash.
- With standard trade-by-trade classification, VPIN behaves in the opposite way to the original claim.
- The abstract gives no coefficients or sample sizes, so none are given here.

## Replication and critique
No retraction flag at OpenAlex. The target is Easley, Lopez de Prado and O'Hara (Journal of Portfolio Management, 2011, DOI 10.3905/jpm.2011.37.2.118; abstract opened at OpenAlex, no note yet). That paper argues VPIN showed rising toxicity in the hours and days before the collapse. The same authors published a rejoinder (DOI 10.1016/j.finmar.2013.06.007; record opened, no abstract). A Lawrence Berkeley group reported support for VPIN on 94 futures contracts (DOI 10.2172/1165210; abstract opened). The dispute is unresolved, so the claim that the crash was predictable from order flow is contested.

## What it changes in the map
It blocks a tempting story: that a single toxicity gauge foresaw 6 May 2010. Early-warning claims need controls for volume and volatility. See [[cftc-sec-2010-flash-crash-findings]] for the event itself.

## Cards that depend on it
Liquidity cascades; early-warning indicators. Case: Flash Crash 2010.
