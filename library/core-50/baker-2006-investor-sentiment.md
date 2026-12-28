---
id: baker-2006-investor-sentiment
type: source-note
title: "Investor Sentiment and the Cross-Section of Stock Returns"
authors: ["Baker, Malcolm", "Wurgler, Jeffrey"]
year: 2006
venue: "The Journal of Finance, 61(4), 1645-1680"
doi_or_url: 10.1111/j.1540-6261.2006.00885.x
verified: true
verified_via: https://api.crossref.org/works/10.1111/j.1540-6261.2006.00885.x
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: F
evidence_type: primary-study
independence_group: baker-wurgler-sentiment-index
status: verified
author_agent: librarian
reviewer_agent: skeptic
skeptic_twin_r6: {date: 2026-12-27, checked: "git diff HEAD read. Author lists of this paper and of the 2007 and 2012 papers opened at OpenAlex: Baker and Wurgler wrote all three, so the shared label fits the last row of DECISIONS. Units of the citing cards and claims recomputed with the validator's functions, HEAD against now: as the librarian reports, no solid grade falls below the rule. Deps line equals a fresh grep. No trading advice. wording_check offline: 0 prose hits.", verdict: pass}
last_checked: 2026-12-27
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'absence-triage-T1 X0209, X0210 (L-B); Appendix A'
  opened:
  - 'https://api.openalex.org/works/doi:10.1111/ecin.13290 (200): Leong and colleagues, abstract read; samples 1963 to 2002 and 2002 to 2023.'
  - 'https://api.openalex.org/works/doi:10.1093/rfs/hhu080 (200): Huang and colleagues, abstract read.'
  - 'No page for Sibley 2016: OpenAlex and Crossref serve no abstract; its sentences were already in this note and are unchanged.'
  changed:
  - 'Replication and critique: sentences added for the Leong 2025 replication and extension.'
  - 'Replication and critique: the Sibley 2016 and Huang 2015 studies are now linked to their notes.'
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; wording_check offline: 0 prose hits, 0 quote-rule hits. Sibley and Huang: DOIs equal the doi_or_url of the linked notes; their sentences keep the 63% figure and every finding. New Leong sentences checked against the abstract of doi 10.1111/ecin.13290 re-fetched at OpenAlex today: samples 1963 to 2002 and 2002 to 2023, predictive strength can shift or invert, effect absent in China when conditions are not met; the five authors share none with Baker and Wurgler. The closing sentence (mood or business cycle not settled) is the note's inference; the abstract does not address it.", verdict: pass}
librarian_twin_r6: {date: 2026-12-27, changed: "independence_group set to the label of the 2007 and 2012 papers by the same two authors (author lists opened at OpenAlex and Crossref); one sentence on it; deps line lists the citing files"}
---
## Thesis
Waves of investor optimism and pessimism do not hit all stocks equally. They move most the stocks that are hard to value and hard to arbitrage. So market-wide sentiment should predict which kinds of stocks do well or badly afterwards.

## Method
An empirical study of United States stock returns. The authors measure sentiment at the start of each period with a set of market proxies and then compare later returns across groups of stocks sorted by traits such as size, age, volatility, profitability, dividends, growth and distress. The abstract was read in the Crossref record. Sample length and the construction of the index are in the full text, which was not opened.

## Key findings
- Seven groups of stocks respond most: small firms, young firms, volatile stocks, loss-makers, non-payers of dividends, extreme-growth stocks and distressed firms.
- When sentiment starts a period low, these groups go on to beat other stocks.
- When sentiment starts high, the same groups go on to lag.
- The pattern matches the prediction: speculative, hard-to-arbitrage stocks are the ones the crowd misprices most.
- The abstract gives directions only. No effect sizes are quoted here.

## Replication and critique
No retraction is flagged in OpenAlex. The paper is very widely cited and its index became a standard tool. Three lines of follow-up matter. First, a rival reading. [[sibley-2016-information-content-sentiment]] (preprint abstract read at https://api.crossref.org/works/10.2139/ssrn.2176348) reports that about 63% of the variation in the index is explained by business-cycle and risk variables. In the authors' split of the index, the forecasting power sits in that part. The leftover part forecasts little. On that reading the index measures economic conditions, not crowd mood. Second, a refinement. [[huang-2015-sentiment-aligned]] strips a common noise component from the same proxies. The new index forecasts the whole market better than earlier sentiment indices, both inside and outside the fitting sample. The authors read the result as biased beliefs about future cash flows, which supports the mood reading. Both papers use United States data and overlapping proxies, so they are not independent samples. Third, a replication. [[leong-2025-sentiment-replication]], by a team with no author in common with this paper, confirms the cross-sectional effect in the original sample, 1963 to 2002, and in a new one, 2002 to 2023. It also reports that the forecasting power of sentiment measures can shift or reverse as the years pass, and that the expected effect is absent in China when its preconditions are not met. The replication confirms the return pattern. It does not settle whether the index measures mood or the business cycle. On counting: Baker and Wurgler also wrote [[baker-2007-investor-sentiment-stock-market]] and, with Yuan, [[baker-2012-global-local-sentiment]]. The three carry one group label and count as one source. [[stambaugh-2012-short-of-it]] counts with them through Yuan.

## What it changes in the map
It turns sentiment from a loose word into a measured variable with a testable cross-sectional prediction. The direction of the result is well supported. The interpretation, mood versus risk, stays contested.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[noise-traders]]`, `[[sentiment-measures]]`; claims: `[[investor-sentiment-predicts-returns]]`, `[[limits-to-arbitrage-let-mispricing-persist]]`; other notes: `[[baker-2007-investor-sentiment-stock-market]]`, `[[baker-2012-global-local-sentiment]]`, `[[delong-1990-noise-trader-risk]]`, `[[edmans-2007-sports-sentiment]]`, `[[gric-2023-sentiment-meta-analysis]]`, `[[huang-2015-sentiment-aligned]]`, `[[lee-1991-closed-end-fund-puzzle]]`, `[[leong-2025-sentiment-replication]]`, `[[sibley-2016-information-content-sentiment]]`, `[[stambaugh-2012-short-of-it]]`, `[[tetlock-2007-media-sentiment]]`.
