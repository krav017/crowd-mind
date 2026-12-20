---
id: leong-2025-sentiment-replication
type: source-note
title: "Re-examining investor sentiment and stock returns: A replication and extension of Baker and Wurgler (2006)"
authors: ["Leong, Kaiwen", "Li, Dan", "Li, Huailu", "Peng, Chuangwei", "Xu, Zhanyu"]
year: 2025
venue: "Economic Inquiry, 64(1), 88-119"
doi_or_url: 10.1111/ecin.13290
verified: true
verified_via: https://api.openalex.org/works/doi:10.1111/ecin.13290
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: replication
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-20
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "record and abstract re-fetched at OpenAlex; sample years 1963-2002 and 2002-2023 are in the abstract; no retraction; replication typing is honest, no shared author with the 2006 paper"
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'fix-skeptic-ledger-handoffs, librarian item 6 (Cards line)'
  opened: []
  changed:
  - 'Cards that depend on it: the files that cite the note now are named (checked by grep on 2026-12-20). No fact changed.'
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits Cards line: citing files re-listed by grep today and compared with the names given. Outside library/ the card sentiment-measures and the ledger claim investor-sentiment-predicts-returns cite it.", verdict: pass}
---
## Thesis
The cross-sectional sentiment effect of [[baker-2006-investor-sentiment]] reproduces in the original data and survives in later data. But a sentiment measure is not a fixed instrument. Its forecasting sign and strength can drift, and the effect needs certain market conditions to appear.

## Method
A replication and extension by a team with no author in common with the original. The authors rerun the 2006 tests on the original sample, 1963 to 2002. They then apply them to a new US sample, 2002 to 2023. They add a monthly sentiment measure and repeat the analysis for China. Only the abstract was read. Sample sizes and coefficients are not verified.

## Key findings
- The sentiment effect across stocks is significant in the original sample, 1963 to 2002.
- It is also significant in the new sample, 2002 to 2023.
- How strongly sentiment indicators predict is not fixed: over time it can shift or reverse.
- In China the expected cross-sectional effect disappears when its preconditions fail. The abstract names variance in stock valuations as one such condition.

## Replication and critique
- No retraction (OpenAlex record). Online 2025; printed in the first issue of volume 64.
- This is itself the replication of the founding study. No independent re-test of it was found.
- It does not answer [[sibley-2016-information-content-sentiment]]: a confirmed return pattern can still reflect the business cycle and not mood.
- [[gric-2023-sentiment-meta-analysis]] covers survey measures, a different instrument, and finds a smaller effect after bias correction.

## What it changes in the map
It gives the sentiment-index result an independent replication with out-of-sample years. It also adds a limit: a given indicator can lose or flip its meaning, so any sentiment measure needs re-validation by period and by market.

## Cards that depend on it
Sentiment measures; investor sentiment and hard-to-value stocks; boundary conditions outside the United States. As of 2026-12-20 the card [[sentiment-measures]] and the ledger claim [[investor-sentiment-predicts-returns]] cite it.
