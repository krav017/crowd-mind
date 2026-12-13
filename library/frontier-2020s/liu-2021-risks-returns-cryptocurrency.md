---
id: liu-2021-risks-returns-cryptocurrency
type: source-note
title: "Risks and Returns of Cryptocurrency"
authors: ["Liu, Yukun", "Tsyvinski, Aleh"]
year: 2021
venue: "The Review of Financial Studies, 34(6), 2689-2727"
doi_or_url: 10.1093/rfs/hhaa113
verified: true
verified_via: https://api.crossref.org/works/10.1093/rfs/hhaa113
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: liu-tsyvinski-crypto
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-13
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Record and abstract re-fetched by the skeptic on OpenAlex; title, authors, year, venue, volume and pages match; is_retracted false; every statement and number in the note is in the abstract; wording is the note's own."
  fixes:
    - "Replaced the unopened Grobys and Sapkota mention with its result from the abstract I opened (no significant momentum payoffs, 143 coins, 2014-2018) and added the Grobys and Shahzad 2025 critique."
  redteam:
    - "2026-12-13 red-team re-audit: minor; record and abstract re-fetched and match (Crossref, OpenAlex); three key-findings bullets were trimmed abstract sentences and were rewritten; the Grobys and Sapkota design is not stated in their abstract and is now marked as an assumption; Grobys 2019, Grobys 2025 and Liu, Tsyvinski and Wu 2022 records confirmed"
---
## Thesis
Cryptocurrency returns follow their own drivers. Momentum and investor attention inside the crypto market predict returns; production costs do not.

## Method
Empirical asset-pricing study of cryptocurrency returns. The authors build network factors that proxy for user adoption and production factors that proxy for the cost of producing coins. They test time-series momentum and use attention proxies as return predictors. Bibliographic record opened on Crossref; abstract opened via OpenAlex. Published online in September 2020, in print in 2021.

## Key findings
- The drivers and predictors of crypto returns are internal to the crypto market.
- Returns load on network factors, which track user adoption.
- Returns do not load on production factors.
- Each coin's own past return predicts its later return, and strongly (time-series momentum).
- Measures of how much attention investors pay are strong predictors of later returns.
The abstract reports no coefficients or sample dates; none are recorded here.

## Replication and critique
No retraction (OpenAlex). The sample is short and covers a market that rose enormously, so predictors fitted to it may not survive later cycles. Predictability on paper ignores trading costs and exchange failures. Skeptic addition: independent checks on crypto momentum do not agree with it. Grobys and Sapkota (Economics Letters 180, 2019, DOI 10.1016/j.econlet.2019.03.028; abstract opened at https://api.openalex.org/works/doi:10.1016/j.econlet.2019.03.028) took 143 cryptocurrencies over 2014 to 2018 and found no significant momentum payoffs. Their abstract does not state the design. If it is the usual cross-sectional test, which ranks coins against each other, it differs from the momentum here, which is each coin against its own past, and the two results are then not a direct contradiction. Grobys and Shahzad (International Journal of Finance and Economics, 2025, DOI 10.1002/ijfe.70036; abstract opened via an OpenAlex title search) argue that the variance of crypto momentum strategies is so heavy-tailed that the measured premium may not be realisable. Neither paper has a note yet. The same authors with Wu extended the work to cross-sectional factors in The Journal of Finance in 2022 (record seen on Crossref). [[griffin-2020-bitcoin-untethered]] offers a rival driver: price support by stablecoin issuance. [[kogan-2024-cryptos-different]] supplies the retail behavior that could produce momentum.

## What it changes in the map
It is the founding empirical statement of the crypto feedback loop: adoption, attention and past returns feed future returns. That is the engine a cycle card needs. It states regularities in past data. It is not a trading rule.

## Cards that depend on it
Crypto cycles. Attention and returns.
