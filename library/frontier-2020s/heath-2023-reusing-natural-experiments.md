---
id: heath-2023-reusing-natural-experiments
type: source-note
title: "Reusing Natural Experiments"
authors: ["Heath, Davidson", "Ringgenberg, Matthew C.", "Samadi, Mehrdad", "Werner, Ingrid M."]
year: 2023
venue: "The Journal of Finance, 78(4), 2329-2364"
doi_or_url: 10.1111/jofi.13250
verified: true
verified_via: https://api.openalex.org/works/doi:10.1111/jofi.13250
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: critique
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-26
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "added the result of a full-text check on the 2022 working-paper version (Federal Reserve IFDP 1339)"
  notes:
    - "record and abstract re-fetched at OpenAlex"
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read by the skeptic; rewording only: every changed sentence and record line compared with the old one; numbers, units, names, dates, direction, comparison group and hedges unchanged; numbers also compared by script", verdict: pass, signature: "signature written 2026-12-27 by the orchestrator on the owner's approval, from the skeptic's verdict recorded in commit 4dd8e51; note unchanged since"}
---
## Thesis
When many papers mine the same natural experiment for different outcomes, some will find effects by chance. Results from heavily reused settings need a stricter test.

## Method
Simulations built on real data show the multiple-testing problem that arises from reuse. The authors then give guidance for difference-in-differences, instrumental-variable and regression-discontinuity designs, and apply it to two much-used settings: the Regulation SHO pilot and state laws on business combinations. Abstract read through an OpenAlex title search; the journal record was then opened at OpenAlex by DOI. The abstract gives no counts of papers or of failed results.

## Key findings
- Reuse of one experiment across outcomes creates a multiple hypothesis testing problem.
- For both settings examined, many results that were significant under single tests do not survive the correction.
- The abstract does not list which results survive.

## Replication and critique
No retraction (OpenAlex). This is a methods critique, not a re-run of any one study. It bears directly on [[chu-2020-causal-limits-arbitrage]], which uses the Regulation SHO pilot. The abstract does not say whether that paper's anomaly result survives. The skeptic opened the 2022 working-paper version (Federal Reserve IFDP 1339, https://www.federalreserve.gov/econres/ifdp/files/ifdp1339.pdf). It covers 434 outcomes tested with the pilot. Of these, 219 were significant in the original papers, and about one in ten of those survive the correction. The working paper does not name the Chu paper or list results paper by paper, so its status stays unknown. The published version was not opened.

## What it changes in the map
Lowers the weight any single Regulation SHO finding can carry. The causal test of short-sale constraints should be held as one study from a crowded experiment until the full text is checked.

## Cards that depend on it
Limits to arbitrage. Short-sale constraints. Evidence literacy: multiple testing.
