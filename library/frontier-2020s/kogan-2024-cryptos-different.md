---
id: kogan-2024-cryptos-different
type: source-note
title: "Are cryptos different? Evidence from retail trading"
authors: ["Kogan, Shimon", "Makarov, Igor", "Niessner, Marina", "Schoar, Antoinette"]
year: 2024
venue: "Journal of Financial Economics, 159, 103897"
doi_or_url: 10.1016/j.jfineco.2024.103897
verified: true
verified_via: https://api.openalex.org/works/doi:10.1016/j.jfineco.2024.103897
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-19
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Record and abstract re-fetched by the skeptic on OpenAlex; title, authors, year, venue, volume and pages match; is_retracted false; every statement and number in the note is in the abstract; wording is the note's own."
librarian_wording_r6:
  date: 2026-12-19
  agent: librarian
  changed:
    - before: "- In cryptocurrencies, the same traders follow a momentum-like pattern."
      after: "- In cryptocurrencies, the pattern these same traders follow is momentum-like."
review_wording_r6:
  date: 2026-12-19
  agent: skeptic
  verdict: pass
  checked: "Rewording only; meaning, numbers and links unchanged against the diff."
  run_check: "OpenAlex abstract re-fetched by DOI; no run of 7 or more tokens in the body is shared with it."
---
## Thesis
The same retail traders behave in opposite ways across assets. They lean against price moves in stocks and gold, and chase price moves in cryptocurrencies.

## Method
Observational study of account-level trading data from the retail platform eToro. Because the same people trade several asset classes, the authors compare each trader's response to price changes in stocks, gold and cryptocurrencies. They then test a list of ordinary explanations for the gap. Record and abstract opened via OpenAlex; journal details confirmed on Crossref.

## Key findings
- In stocks and gold, retail traders are contrarian: they buy dips and sell rises.
- In cryptocurrencies, the pattern these same traders follow is momentum-like.
- The gap is not explained by trader characteristics, the mix of investors, inattention, fee differences or a taste for lottery-like assets.
- The authors' conjecture: traders believe a rising crypto price makes wide adoption more likely, so a price rise raises their expected future price.
The abstract gives no sample size or effect sizes; none are recorded here.

## Replication and critique
No retraction (OpenAlex). No independent replication on another broker's data was found. The adoption-belief explanation is a conjecture, reached by ruling other causes out, not by measuring beliefs. eToro users are one self-selected population, and the platform promotes copying other traders, which may itself favour trend-following. The sample period is dominated by rising crypto prices. The finding fits the momentum and attention results in [[liu-2021-risks-returns-cryptocurrency]]. [[griffin-2020-bitcoin-untethered]] points to supply-side price support as a different source of trends.

## What it changes in the map
It shows the crowd's rule changes with the asset. Contrarian retail flow damps stock moves; momentum retail flow amplifies crypto moves. That gives crypto cycles a behavioral amplifier that stock manias lack. Descriptive; not advice.

## Cards that depend on it
Crypto cycles. Retail herding.
