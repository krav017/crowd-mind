---
id: tetlock-2007-media-sentiment
type: source-note
title: "Giving Content to Investor Sentiment: The Role of Media in the Stock Market"
authors: ["Tetlock, Paul C."]
year: 2007
venue: "The Journal of Finance, 62(3), 1139-1168"
doi_or_url: 10.1111/j.1540-6261.2007.01232.x
verified: true
verified_via: https://api.openalex.org/works/doi:10.1111/j.1540-6261.2007.01232.x
verified_on: 2026-12-13
unverified_reason:
access: open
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
  notes:
    - "record and abstract re-fetched at OpenAlex; the note carries no effect sizes; Garcia 2013 abstract re-opened and the 1905-2005 span confirmed; no failed replication found in an OpenAlex search"
    - "red-team 2026-12-13 (second pass): the first and third Key findings bullets repeated abstract clauses almost word for word; all three reworded. Record and abstract re-fetched at OpenAlex; Garcia 2013 re-opened."
---
## Thesis
The tone of financial news can serve as a sentiment measure. Pessimistic news pushes prices down for a short time. The drop then reverses. That pattern fits mood-driven trading and does not fit news that carries new information about value.

## Method
A time-series study. The author scores the daily text of one widely read Wall Street Journal column for pessimism. He relates the score to later market returns and trading volume. He compares four readings of media content: sentiment, information about fundamentals, a proxy for volatility, and a sideshow with no link to prices. Only the abstract was read. Sample period and coefficients are not verified.

## Key findings
- When the column is very gloomy, the market tends to fall afterwards.
- The fall is then undone as prices move back to fundamental value.
- Trading volume rises after pessimism scores at either extreme, high or low.
- The author reads these results as consistent with models of noise and liquidity traders, such as [[delong-1990-noise-trader-risk]], and as inconsistent with the three other readings.

## Replication and critique
- No retraction (OpenAlex record).
- Independent extension: Garcia, Journal of Finance 68(3), 2013, DOI 10.1111/jofi.12027, abstract opened at https://api.openalex.org/works/doi:10.1111/jofi.12027. It scores two New York Times columns over 1905 to 2005 and finds that the predictive power of news tone is concentrated in recessions. It has no note yet. It supports the measure and narrows where it works.
- Limits visible in the abstract: one column, one newspaper, the whole market and not single stocks, and effects measured over days.
- No failed replication was found in this search.

## What it changes in the map
It adds a text-based family to the sentiment measures, next to market-based indexes like [[baker-2006-investor-sentiment]] and surveys like those in [[gric-2023-sentiment-meta-analysis]]. Its test, a price move that reverses, is a usable rule for telling sentiment from information.

## Cards that depend on it
Sentiment measures; noise traders; media and markets.
