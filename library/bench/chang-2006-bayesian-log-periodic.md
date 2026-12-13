---
id: chang-2006-bayesian-log-periodic
type: source-note
title: "A Bayesian analysis of log-periodic precursors to financial crashes"
authors: ["Chang, George", "Feigenbaum, James"]
year: 2006
venue: "Quantitative Finance, 6(1), 15-36"
doi_or_url: 10.1080/14697680500511017
verified: true
verified_via: https://api.openalex.org/works/doi:10.1080/14697680500511017
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: bench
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
    - "record re-fetched at OpenAlex (and EconPapers or the author copy where OpenAlex has no abstract); metadata, numbers and wording compared with the opened abstract"
    - "reworded phrases that ran close to the abstract; meaning unchanged"
    - "Feigenbaum 2001 abstract confirmed at OpenAlex"
  redteam:
    - "red-team 2026-12-13: record and abstract re-fetched at OpenAlex; one bullet reworded because six words ran verbatim with the abstract"
---
## Thesis
Physicists report that prices oscillate in a log-periodic pattern before a crash. A Bayesian test on the best-known case gives that claim weak support.

## Method
The authors apply Bayesian model comparison to the Johansen-Ledoit-Sornette model, using the S&P 500 index before the October 1987 crash. They compare the model with a null model that has no log-periodic term, with and without modelling the probability of a crash. They describe this as the first Bayesian test of the idea. Only the abstract was read.

## Key findings
- Ignoring crash probabilities, the null model without log-periodicity has the higher marginal likelihood.
- Including crash probabilities, the log-periodic model wins, but only if information from standard classical methods is set aside.
- If the model is true, the parameter values that curve fitting produces are improbable under the posterior.
- The data say almost nothing about how the oscillation is shaped, including the frequency that the literature stresses.

## Replication and critique
- No retraction (OpenAlex record).
- An earlier paper by the second author (Feigenbaum 2001, Quantitative Finance, DOI 10.1088/1469-7688/1/3/306) found the log-periodic component for 1987 was not statistically significant once the last year before the crash was left out.
- [[bree-2013-lppl-testing]] gives a mixed verdict on a different market.
- This is one crash and one index. It tests the model's statistical footing, not a live forecasting record.
- Replies from the group behind [[sornette-2003-stock-markets-crash]] were not searched in depth.

## What it changes in the map
It weakens the strongest technical claim for calling the end of a bubble. The best-known fit does not beat a plain model on fair terms. Log-periodic timing stays contested at best.

## Cards that depend on it
Log-periodic power law; crash predictability; bubble identification; curve fitting versus inference.
