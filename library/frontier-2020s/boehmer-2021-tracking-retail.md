---
id: boehmer-2021-tracking-retail
type: source-note
title: "Tracking Retail Investor Activity"
authors: ["Boehmer, Ekkehart", "Jones, Charles M.", "Zhang, Xiaoyan", "Zhang, Xinran"]
year: 2021
venue: "The Journal of Finance, 76(5), 2249-2305"
doi_or_url: 10.1111/jofi.13033
verified: true
verified_via: https://api.openalex.org/works/doi:10.1111/jofi.13033
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-26
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "the Barber, Huang, Jorion, Odean and Schwarz 2024 validation study was opened and its error rates recorded"
librarian_wording_p8: {date: 2026-12-20, runs: 2, change: "reworded runs shared with the source text; no fact changed"}
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'absence-triage-T1 X0230 (L-B)'
  opened:
  - 'https://api.semanticscholar.org/graph/v1/paper/DOI:10.1007/s11408-025-00487-4?fields=title,abstract (200): Ardia and colleagues, published abstract read. link.springer.com returned a bot-check page (200, 3,038 bytes) and was not read.'
  changed:
  - 'Replication and critique: sentences added for the Ardia 2025 re-run on 2016 to 2021 (weaker signal under the original algorithm; stronger support under the quote-midpoint method).'
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. New Ardia sentences checked against the published abstract (Semantic Scholar record for doi 10.1007/s11408-025-00487-4) and the arXiv abstract (2403.17095), both re-fetched today: no weekly prediction for large-cap stocks and no profit for the long-short strategy in 2016-2021; with quote-midpoint signing the 2010-2015 conclusions stand and the later sample supports the original results more strongly than the original algorithm does. Barber 2024 figures (85,000 trades, 35%, 28%, 30%) unchanged and re-read at OpenAlex.", verdict: pass}
---
## Thesis
Retail buying and selling can be identified from public US trade data, and stocks that retail investors buy on balance outperform those they sell over the next week.

## Method
The authors propose a simple way to flag marketable retail purchases and sales in US equity transactions data that are recent and open to the public. They then test whether the resulting retail order imbalance predicts stock returns and decompose the predictive power into candidate sources. Record and abstract opened via OpenAlex. Sample period is not in the abstract.

## Key findings
- Over the following week, stocks with net retail buying outperformed stocks with net retail selling by about 10 basis points.
- Less than half of that predictive power comes from persistence in order flow.
- The remainder is not explained by contrarian trading, used as a proxy for liquidity provision, or by public news sentiment.
- The authors call the evidence that retail orders hold private firm-level information suggestive only.

## Replication and critique
No retraction (OpenAlex). Opposes the broad claim at the one-week horizon and agrees with the weekly result in [[barber-2009-retail-trades-move-markets]] and with [[kelley-2013-how-wise-are-crowds]]. The effect is small. [[barber-2024-resolving-paradox]] studies retail order imbalance and reports that the sign turns strongly negative among stocks with heavy retail trading. A 2024 Journal of Finance paper by Barber, Huang, Jorion, Odean and Schwarz (doi 10.1111/jofi.13334, record seen in an OpenAlex search) tested this identification method with 85,000 of the authors' own retail trades placed from December 2021 to June 2022 (abstract opened at https://api.openalex.org/works/doi:10.1111/jofi.13334, no note yet). The method flagged 35% of those trades as retail, gave the wrong buy or sell sign to 28% of the flagged trades, and produced uninformative imbalance measures for 30% of stocks. Results built on this method carry that measurement error. [[ardia-2025-revisiting-retail-order-imbalance]] re-ran the analysis on 2016 to 2021. With the original algorithm the signal is much weaker: past imbalance no longer predicts weekly returns of large-cap stocks, and the matching long-short strategy stops making money. With the quote-midpoint method of signing trades, the conclusions for the original period stand, and the later sample backs the original results more strongly than the original algorithm does. So the finding depends on the period and on how retail trades are signed.

## What it changes in the map
Short-horizon retail imbalance has a small positive relation to returns on average. The poor-return claim must be limited to attention-driven concentration and to longer horizons. Describes evidence; not advice.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[attention-driven-trading]]`, `[[noise-traders]]`, `[[retail-herding]]`, `[[trading-apps]]`; claims: `[[retail-attention-herds-predict-poor-returns]]`; frontier: `[[frontier-retail-investors-and-social-finance]]`, `[[review]]`; other notes: `[[ardia-2025-revisiting-retail-order-imbalance]]`, `[[barber-2008-all-that-glitters]]`, `[[barber-2009-retail-trades-move-markets]]`, `[[barber-2024-resolving-paradox]]`, `[[da-2011-in-search-of-attention]]`, `[[hvidkjaer-2008-small-trades]]`, `[[kelley-2013-how-wise-are-crowds]]`, `[[leung-2014-systematic-trading-omxh]]`.

Retail herding. Measuring retail order flow. Horizon dependence.
