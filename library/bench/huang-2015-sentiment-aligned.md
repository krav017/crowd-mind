---
id: huang-2015-sentiment-aligned
type: source-note
title: "Investor Sentiment Aligned: A Powerful Predictor of Stock Returns"
authors: ["Huang, Dashan", "Jiang, Fuwei", "Tu, Jun", "Zhou, Guofu"]
year: 2015
venue: "Review of Financial Studies, 28(3), 791-837"
doi_or_url: 10.1093/rfs/hhu080
verified: true
verified_via: https://api.openalex.org/works/doi:10.1093/rfs/hhu080
verified_on: 2026-12-13
unverified_reason:
access: paywalled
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
  fixes:
    - "record re-fetched at OpenAlex (and EconPapers or the author copy where OpenAlex has no abstract); metadata, numbers and wording compared with the opened abstract"
    - "reworded phrases that ran close to the abstract; meaning unchanged"
    - "added to Replication and critique: Goyal, Welch and Zafirov 2024 re-test of equity premium predictors (abstract opened)"
---
## Thesis
The usual sentiment index mixes signal with noise that its proxies share. Strip that common noise out, and sentiment forecasts the whole stock market much better.

## Method
The authors build a new index from the same kind of sentiment proxies, weighted to fit the task of forecasting aggregate returns. They test it in sample and out of sample, against macroeconomic predictors, and on portfolios grouped by industry, size, value and momentum. Record note: Crossref dates online publication to October 2014; the issue is volume 28, number 3, which is the 2015 volume. Only the abstract was read.

## Key findings
- The aligned index predicts aggregate market returns better than earlier sentiment indices, in and out of sample.
- The authors report the effect is significant in statistical and economic terms.
- It beats well-known macroeconomic predictors.
- It also predicts returns across portfolios formed on industry, size, value and momentum.
- The authors trace the power to biased beliefs about future cash flows.
- No coefficients or R-squared values were read. Not verified.

## Replication and critique
- No retraction (OpenAlex record).
- A different author team from Baker and Wurgler, but the inputs are the same family of proxies. It is not a fully independent test of [[baker-2006-investor-sentiment]].
- An index tuned to predict returns invites the worry that it is fitted to the sample. The out-of-sample tests answer part of that. No independent re-test was opened for this note.
- [[sibley-2016-information-content-sentiment]] argues the original index largely reflects business-cycle information. That critique applies to the proxies used here too.
- Skeptic addition: Goyal, Welch and Zafirov (2024, Review of Financial Studies 37(11), 3490-3557, DOI 10.1093/rfs/hhae044; abstract opened at https://api.openalex.org/works/doi:10.1093/rfs/hhae044) re-test 29 predictors of the equity premium published after 2008, with data to the end of 2021. More than one-third have lost significance even in sample, and half of the rest do poorly out of sample. The abstract does not name which variables fail. Whether the aligned index is among the survivors was not read. Not verified.

## What it changes in the map
It moves the sentiment claim from the cross-section to the aggregate market. It also shows the result depends on how the index is built. That cuts both ways: stronger evidence, more researcher freedom.

## Cards that depend on it
Investor sentiment; return predictability; index construction; overfitting risk.
