---
id: investor-sentiment-predicts-returns
type: claim
claim: High investor sentiment predicts low subsequent returns for hard-to-value stocks
grade: contested
supporting: [baker-2006-investor-sentiment, baker-2007-investor-sentiment-stock-market, baker-2012-global-local-sentiment, stambaugh-2012-short-of-it, huang-2015-sentiment-aligned, gric-2023-sentiment-meta-analysis]
opposing: [sibley-2016-information-content-sentiment]
status: verified
author_agent: skeptic
reviewer_agent: librarian
last_checked: 2026-12-13
grade_history:
  - {date: 2026-12-13, grade: contested, reason: "seed grade from the build brief"}
---
## Why this grade

The return pattern is well documented. What it means is disputed. That is contested.

For the claim:

- [[baker-2006-investor-sentiment]] found that small, young, volatile, loss-making and distressed stocks lag after high sentiment and lead after low sentiment. [[baker-2007-investor-sentiment-stock-market]] is the same authors' summary. [[baker-2012-global-local-sentiment]] repeats the pattern in six markets. These three share one team and one index. Count them as one source.
- [[stambaugh-2012-short-of-it]] found return anomalies stronger after high sentiment, with the profit in the short leg. The team is mostly different, but one author also co-wrote the six-market study, and it uses the same index.
- [[huang-2015-sentiment-aligned]] rebuilt the index from the same proxies and reports stronger forecasts for the whole market.
- [[gric-2023-sentiment-meta-analysis]] pooled 1311 estimates from 30 studies. The effect is negative after correction for publication bias, and smaller than papers report. It covers survey measures and says nothing about hard-to-value stocks.

Against:

- [[sibley-2016-information-content-sentiment]] found that about 63% of the index's variation tracks business-cycle and risk variables. That part carries the forecasting power. The leftover part forecasts little. On this reading the index measures economic conditions, not mood.
- A critique recorded in the Stambaugh note shows that series such as sunspots and Manhattan weather also "predict" anomaly returns in such regressions. The Stambaugh team replied with a simulation, also recorded in that note: of 200 million simulated persistent series, none supported the conclusions as strongly as sentiment. That reply is a self-check, not an independent test.

Why not solid: every supporting test of the cross-sectional claim uses one index or its proxies. The only meta-analysis covers a different measure and a different outcome. The rival risk reading is unanswered in the library.

Not in the library: Leong and colleagues, Economic Inquiry, online 2025, a replication of the 2006 study. Its abstract confirms the effect in the original sample and in 2002 to 2023, reports that the strength of sentiment measures can change or reverse over time, and finds the effect absent in China when its preconditions are not met. Opened at https://api.openalex.org/works/doi:10.1111/ecin.13290.

## What would change the grade

Up to solid: a verified note for the Leong replication, plus a test that separates mood from the business cycle. For example, the residual of the index after removing cycle variables, or a survey measure, predicts returns of hard-to-value stocks out of sample.

Down to dead: independent out-of-sample tests in which the cross-sectional pattern vanishes after 2006, or a demonstration that the index does no better than randomly generated persistent series across the full set of tests.
