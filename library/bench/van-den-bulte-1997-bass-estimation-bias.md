---
id: van-den-bulte-1997-bass-estimation-bias
type: source-note
title: "Bias and Systematic Change in the Parameter Estimates of Macro-Level Diffusion Models"
authors: ["Van den Bulte, Christophe", "Lilien, Gary L."]
year: 1997
venue: "Marketing Science, 16(4), 338-353"
doi_or_url: 10.1287/mksc.16.4.338
verified: true
verified_via: https://api.crossref.org/works/10.1287/mksc.16.4.338
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: bench
evidence_type: critique
independence_group: van-den-bulte-lab
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-13
review:
  verdict: pass
  date: 2026-12-13
---
## Thesis
Bass model estimates fitted before a market matures are biased and drift as new data arrive. The cause is statistical: three parameters are asked of a short, smooth series. Long-range forecasts built on early fits are therefore unreliable.

## Method
Analysis of nonlinear least squares estimation of the Bass model, using real and simulated diffusion series. One empirical analysis tracks 12 innovations as later observations are added. A second, on 6 innovations, tests whether more flexible models help. The simulation generates data from a true Bass process, so the model is correct by construction.

## Key findings
All figures are from the abstract in the Crossref record.
- The estimated market ceiling often sits close to the last observed cumulative count.
- Across the 12 innovations, a 10% rise in observed penetration went with roughly 5% more estimated market size, 10% less imitation and 15% more innovation.
- The same drift appeared in simulation with no misspecification.
- In settings typical of marketing use, market size can be underestimated by 20% and imitation overestimated by 30%.
- Bias grows with noise, with fewer data points and with heavier right censoring.
- Adding free parameters made the drift larger.

## Replication and critique
OpenAlex shows no retraction. The paper is itself the main methodological critique of [[bass-1969-new-product-growth]]. It is consistent with the method effects found in [[sultan-1990-meta-analysis-diffusion-models]]. It shares an author with [[van-den-bulte-2004-contagion-income-heterogeneity]]. It tests one estimator; other estimators are not covered by the abstract.

## What it changes in the map
The Bass card must separate two uses. Describing a finished diffusion curve is safe. Forecasting the ceiling and peak from early data is weak, and the imitation coefficient is inflated early on.

## Cards that depend on it
Bass diffusion model. S-curve forecasting.
