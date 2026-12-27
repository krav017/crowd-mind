---
id: cftc-2021-tether-bitfinex-order
type: source-note
title: "CFTC Orders Tether and Bitfinex to Pay Fines Totaling $42.5 Million (Release 8450-21)"
authors: ["Commodity Futures Trading Commission"]
year: 2021
venue: "U.S. Commodity Futures Trading Commission, press release 8450-21, 15 October 2021"
doi_or_url: https://www.cftc.gov/PressRoom/PressReleases/8450-21
verified_via: https://www.cftc.gov/PressRoom/PressReleases/8450-21
access: open
tier: frontier
evidence_type: report
independence_group:
verified: true
verified_on: 2026-12-13
unverified_reason:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-26
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Skeptic re-opened CFTC release 8450-21 dated 15 October 2021. Traced: 41 million and 1.5 million dollar penalties; 1 June 2016 to 25 February 2019; 27.6% of days in a 26-month sample from 2016 through 2018; unsecured receivables and non-fiat assets; commingling with Bitfinex funds; audits not completed; transfers during a liquidity crisis."
    - "The note correctly limits the finding: settled order, reserve claim false, no finding that issuance moved the Bitcoin price."
  fixes:
    - "Removed 'largest': the release does not rank the token."
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. Wording-only change.", verdict: pass}
---
## Thesis
A US regulator found that the Tether dollar-pegged token was not fully backed during the 2017 boom, despite the issuer's public claims. The order was settled, not tried in court.

## Method
Official announcement of two settled enforcement orders, opened on the regulator's site. It summarises the findings of the orders against the Tether companies and against the operators of the Bitfinex trading platform. The orders themselves were not opened. Settled findings are the agency's account, accepted without a trial.

## Key findings
All figures are from the opened release.
- Penalties: 41 million US dollars for Tether and 1.5 million for Bitfinex.
- From at least 1 June 2016 to 25 February 2019 the issuer said every token was backed by fiat currency held in its bank accounts.
- In a 26-month sample from 2016 through 2018, fiat reserves covered the tokens in circulation on only 27.6% of days.
- Non-fiat assets and unsecured receivables were among the reserves, which were also mixed with Bitfinex operating and customer funds.
- The promised routine professional audits were not completed.
- Reserve funds were moved to Bitfinex, including during a liquidity shortfall there.

## Replication and critique
This is an enforcement finding, not a study. It shows the reserve claim was false; it does not show that token issuance raised the Bitcoin price. That causal step is argued in [[griffin-2020-bitcoin-untethered]] and disputed by the time-series work summarised there. No reversal or withdrawal of the order was searched for beyond the release page.

## What it changes in the map
It moves one premise of the manipulation account from allegation to regulator finding. During the 2017 rise, buyers relied on a backing claim that was untrue on most sampled days. Crowd confidence partly rested on false proof.

## Cards that depend on it
Cited, as of 2026-12-27, by: cards [[crypto-cycles]]; cases [[bitcoin-bubble-2017]], [[crypto-cycle-2021]]; frontier [[frontier-retail-investors-and-social-finance]].
Earlier plan: Candidate use: the 2017 case, and cards on false social proof and trust in intermediaries.
