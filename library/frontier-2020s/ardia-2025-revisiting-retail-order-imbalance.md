---
id: ardia-2025-revisiting-retail-order-imbalance
type: source-note
title: "Revisiting Boehmer et al. (2021): recent period, alternative method, different conclusions"
authors: ["Ardia, David", "Aymard, Clément", "Cenesizoglu, Tolga"]
year: 2025
venue: "Financial Markets and Portfolio Management, 40(2), 273-306"
doi_or_url: 10.1007/s11408-025-00487-4
verified: true
verified_via: https://api.crossref.org/works/10.1007/s11408-025-00487-4
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: replication
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-13
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Crossref record re-opened (FMPM 40(2), 273-306, three authors, online 18 September 2025, print June 2026). arXiv abstract page 2403.17095 re-opened (submitted 25 March 2024, links SSRN 10.2139/ssrn.4703056): weaker predictive power in 2016-2021, no large-cap weekly prediction, long-short no longer profitable, QMP agrees in 2010-2015 and disagrees after. All match. evidence_type replication fits."
---
## Thesis
The finding that retail order imbalance predicts next-week stock returns is fragile. It weakens in a later sample and depends on how retail trades are identified and signed.

## Method
A re-examination of [[boehmer-2021-tracking-retail]]. First, the authors rerun the original 2010-2015 analysis on 2016-2021 data. Second, they replace the original rule for flagging and signing retail trades with the quote-midpoint method and compare conclusions in both periods.

Sources opened: Crossref record above (title, three authors, volume 40, issue 2, pages 273-306; online 18 September 2025, print issue June 2026). Abstract read on the arXiv page of the preprint, https://arxiv.org/abs/2403.17095 (version 1, 25 March 2024; the arXiv page links SSRN doi 10.2139/ssrn.4703056). The arXiv API returned a rate-limit error; the abstract page itself loaded. Full text not read.

## Key findings
From the arXiv abstract:
- In 2016-2021 the predictive power of retail order imbalance weakens markedly.
- Past imbalance no longer predicts weekly returns of large-cap stocks.
- A long-short strategy sorted on past imbalance is no longer profitable in the later period.
- With the quote-midpoint method, results match the original paper in 2010-2015, but the two methods disagree in 2016-2021.
- Effect sizes and sample counts: not verified.

## Replication and critique
- This note is itself a replication and critique. No retraction; no citing works in OpenAlex as of 2026-12-13. No reply from the original authors was found.
- It agrees with the measurement concern in the Boehmer note: Barber and colleagues 2024 (Journal of Finance, doi 10.1111/jofi.13334, abstract recorded in [[boehmer-2021-tracking-retail]]) found the original flagging rule misses or mis-signs many known retail trades.
- A weaker signal after 2016 could come from the measure failing, from markets adapting, or from a change in retail order routing. The abstract does not separate these.

## What it changes in the map
Any card that uses retail order imbalance as a measure of what the retail crowd is doing should state the sample period and the signing method, and treat post-2016 results as uncertain. Describes evidence; not advice.

## Cards that depend on it
None yet. Measuring retail order flow; retail herding.
