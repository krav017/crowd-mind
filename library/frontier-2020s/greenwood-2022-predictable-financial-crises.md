---
id: greenwood-2022-predictable-financial-crises
type: source-note
title: "Predictable Financial Crises"
authors: ["Greenwood, Robin", "Hanson, Samuel G.", "Shleifer, Andrei", "Sørensen, Jakob Ahm"]
year: 2022
venue: "The Journal of Finance, 77(2), 863-921"
doi_or_url: 10.1111/jofi.13105
verified: true
verified_via: https://api.openalex.org/works/doi:10.1111/jofi.13105
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group:
shares_authors_with: [greenwood-2019-bubbles-for-fama]
status: verified
author_agent: librarian
reviewer_agent: skeptic
skeptic_twin_r6: {date: 2026-12-27, checked: "git diff HEAD read. Author lists of this paper and greenwood-2019 opened at OpenAlex: Greenwood and Shleifer wrote both, so the link fits the last row of DECISIONS. The surname rule joined them before, and the recomputed unit counts do not move. Deps line equals a fresh grep. No trading advice. wording_check offline: 0 prose hits.", verdict: pass}
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - Record and abstract re-fetched on OpenAlex and Crossref. The 40% and 7% figures are in the abstract.
    - Fixed the description of Goetzmann, Manninen and Tyler (2026). Their abstract reports replicating the industry run-up findings out of sample, not a weakening.
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read by the skeptic; rewording only: every changed sentence and record line compared with the old one; numbers, units, names, dates, direction, comparison group and hedges unchanged; numbers also compared by script", verdict: pass, signature: "signature written 2026-12-27 by the orchestrator on the owner's approval, from the skeptic's verdict recorded in commit 4dd8e51; note unchanged since"}
librarian_twin_r2: {date: 2026-12-27, changed: "Replication and critique: the 2026 working paper now gets both halves of its abstract, opened today at OpenAlex and NBER (2019 industry findings repeated out of sample; booms not a reliable predictor of crashes); deps line lists citing files"}
skeptic_twin_r2: {date: 2026-12-27, checked: "git diff HEAD read, each changed sentence against the OpenAlex abstract of 10.3386/w34903 opened today: both halves given (2019 findings replicated out of sample on 1871 to 1938 data; booms not a reliable predictor of crashes; higher volatility). The abstract covers stock market booms and industry portfolios, not credit, so the last sentence on scope holds. The NBER page returned 403 to this check; nothing rests on it alone. Deps line matches a grep.", verdict: pass}
librarian_twin_r6: {date: 2026-12-27, changed: "shares_authors_with set to greenwood-2019 (Greenwood and Shleifer wrote both; author lists opened at OpenAlex and Crossref); the surname rule already joined them, so no count moves; deps line re-checked"}
---
## Thesis
Financial crises can be forecast in probability terms. When credit and asset prices have both grown fast, a crisis in the next few years becomes far more likely. The authors read this as support for the Kindleberger-Minsky boom-bust credit cycle.

## Method
The paper uses historical data on financial crises around the world after the Second World War. It sorts country-years by how fast credit and asset prices grew in the three preceding years, separately for non-financial businesses and for households, and measures how often a crisis follows. Only the abstract was read.

## Key findings
- Rapid growth in both credit and asset prices over three years is followed by a crisis within the next three years with about 40% probability.
- In normal times, with neither elevated, the probability is roughly 7%.
- The pattern holds for business credit and for household credit.
- The authors argue this favours policy that leans against early credit booms.
- Number of countries and crises: not read on an opened page. Not verified.

## Replication and critique
- No retraction (OpenAlex and Crossref records).
- It extends [[schularick-2012-credit-booms-gone-bust]], which used credit alone on a longer sample.
- Even in the red zone, most three-year windows end without a crisis. [[gorton-2020-good-booms-bad-booms]] stresses that many booms are benign.
- Greenwood and Shleifer also wrote [[greenwood-2019-bubbles-for-fama]], so the two notes are linked and count as one source. Goetzmann, Manninen and Tyler (2026, NBER working paper, DOI 10.3386/w34903) extended that paper's industry run-up analysis through 2024 and tested it on 1871 to 1938 data. Their abstract (opened at https://api.openalex.org/works/doi:10.3386/w34903 and on the NBER page on 2026-12-27) says two things: the 2019 findings were repeated out of sample, and booms are not a reliable predictor of crashes, though they do predict higher volatility. It does not explain how the two fit, and the full text was not read. Both bear on equity run-ups, not on the credit result here. No independent out-of-sample test of this paper was opened.
- [[fama-2014-two-pillars]] holds that price declines are not predictable.

## What it changes in the map
It gives the mania anatomy a base rate: joint credit and price booms move crisis risk from rare to likely, without dating it. This describes probabilities and is no instruction to buy or sell.

## Cards that depend on it
As of 2026-12-27 these files cite the note (grep of `map`, `ledger`, `cases`, `frontier`, `mind`, `synthesis`, `exams`, `methods`, `applications`): card [[minsky-kindleberger-anatomy]]; claim [[bubbles-are-identifiable-in-advance]]; case [[us-housing-bubble-2008]]; other file `applications/trading/crowd-patterns-in-markets.md`.
