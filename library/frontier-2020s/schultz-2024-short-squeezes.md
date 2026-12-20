---
id: schultz-2024-short-squeezes
type: source-note
title: "Short Squeezes and Their Consequences"
authors: ["Schultz, Paul"]
year: 2024
venue: "Journal of Financial and Quantitative Analysis, 59(1), 68-96"
doi_or_url: 10.1017/s0022109022001533
verified: true
verified_via: https://api.openalex.org/works/doi:10.1017/s0022109022001533
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-20
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched at OpenAlex or Crossref; metadata, findings and wording compared with the opened abstract; no retraction flag"
    - "added the Allen et al. 2025 prevalence figures as a limit on the recall-only base rate; reworded one phrase"
librarian_wording_p8: {date: 2026-12-20, runs: 2, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits.", verdict: pass}
---
## Thesis
A short squeeze in the strict sense happens when a lender recalls borrowed shares and the short seller cannot find a replacement loan. The position must then be closed early. This is rare for most stocks and common enough to matter for a small group.

## Method
An empirical study of share recalls and forced closures in the stock lending market, with estimates of what squeezes cost short sellers. Only the abstract was read. It does not state the sample, the dates or the data provider.

## Key findings
- A squeeze is very unlikely for most stocks.
- For the hardest-to-borrow stocks squeezes are not rare.
- In those stocks squeezes carry high trading costs, which significantly lower short-selling returns.
- Squeezed short sellers also miss significant abnormal returns, because they are forced out before the price falls.
- The abstract gives no percentages.

## Replication and critique
- No retraction (OpenAlex record).
- This is counter-evidence to the popular picture of squeezes as a general hazard of shorting. The hazard is concentrated.
- The definition is narrow. It covers squeezes that start with a lender's recall. It does not cover squeezes that start with a sharp price rise and margin pressure, as in [[allen-2021-volkswagen-short-squeeze]].
- Stice-Lawrence, Wong and Zhao (Journal of Accounting Research, 2025, DOI 10.1111/1475-679x.12595; abstract opened at OpenAlex, no note yet) estimate that 15% of public short-selling attacks are followed by a squeeze. That is a different population with a different definition.

- Allen, Haas, Pirovano and Tengulov (Journal of Banking & Finance, 2025, DOI 10.1016/j.jbankfin.2025.107436; abstract opened at OpenAlex, no note yet) measure squeezes set off by sharp price rises as well as by recalls. Single stock-day squeezes are rare and short. Yet 9.9% of United States stocks have a price-driven squeeze in a quarter and 8.7% a recall-driven one. By that count squeezes are less rare than the recall-only picture suggests.

## What it changes in the map
It gives the base-rate view. Squeeze risk should be assessed from how hard the stock is to borrow. Short interest alone says little.

## Cards that depend on it
Short squeezes; positioning and crowded trades.
