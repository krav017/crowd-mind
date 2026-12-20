---
id: lee-1991-closed-end-fund-puzzle
type: source-note
title: "Investor Sentiment and the Closed-End Fund Puzzle"
authors: ["Lee, Charles M. C.", "Shleifer, Andrei", "Thaler, Richard H."]
year: 1991
venue: "The Journal of Finance, 46(1), 75-109"
doi_or_url: 10.1111/j.1540-6261.1991.tb03746.x
verified: true
verified_via: https://api.openalex.org/works/doi:10.1111/j.1540-6261.1991.tb03746.x
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: primary-study
independence_group: shleifer-noise-trader-program
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-20
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "record and abstract re-fetched at OpenAlex; the three predictions match the abstract; the note carries no effect sizes"
    - "added a missing major critique: Elton, Gruber and Busse 1998, abstract opened at OpenAlex"
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits", verdict: pass}
---
## Thesis
Closed-end funds often trade below the value of the assets they hold. The authors propose that the gap moves with the mood of individual investors. If so, the discount is a direct trace of noise-trader sentiment in prices.

## Method
An empirical test of three predictions from the noise-trader model of [[delong-1990-noise-trader-risk]]. One: discounts on different funds move together. Two: new funds start when existing funds trade at a premium, or at only a small discount. Three: discounts move with the prices of other assets held by the same kind of investor. The authors use US closed-end fund and small-stock data. Only the abstract was read. Sample sizes and periods are not verified.

## Key findings
- The data support all three predictions, according to the abstract.
- Closed-end funds and small stocks both tend to be held by individuals.
- Discounts narrow when small stocks do well.

## Replication and critique
- No retraction (OpenAlex record).
- Direct challenge: Chen, Kan and Miller, "Are the Discounts on Closed-End Funds a Sentiment Index?", Journal of Finance 48(2), 795-800, 1993, DOI 10.1111/j.1540-6261.1993.tb04741.x. The record was opened at Crossref and OpenAlex. No abstract is available there, so its argument is not summarised here. A reply and a rejoinder ran in the same issue.
- Skeptic addition, second critique: Elton, Gruber and Busse, "Do Investors Care about Sentiment?", Journal of Business 71(4), 477-500, 1998, DOI 10.1086/209754, abstract opened at https://api.openalex.org/works?search=Do%20Investors%20Care%20about%20Sentiment. They find no evidence that the change in the closed-end fund discount is an important factor in common stock returns, and no support for small-investor sentiment as a priced factor. No note yet.
- The paper shares an author and a model with the 1990 theory paper. It is not an independent test of that model.
- The discount later became one input of the index in [[baker-2006-investor-sentiment]]. [[sibley-2016-information-content-sentiment]] argues that index mostly tracks the business cycle.

## What it changes in the map
It is the first data test of the noise-trader model and the origin of the closed-end fund discount as a sentiment proxy. It ties sentiment to who holds an asset: individuals.

## Cards that depend on it
Noise traders; sentiment measures; limits to arbitrage.
