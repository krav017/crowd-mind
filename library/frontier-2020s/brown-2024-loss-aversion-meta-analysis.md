---
id: brown-2024-loss-aversion-meta-analysis
type: source-note
title: "Meta-analysis of Empirical Estimates of Loss Aversion"
authors: ["Brown, Alexander L.", "Imai, Taisuke", "Vieider, Ferdinand M.", "Camerer, Colin F."]
year: 2024
venue: "Journal of Economic Literature, 62(2), 485-516"
doi_or_url: 10.1257/jel.20221698
verified: true
verified_via: https://api.openalex.org/works/doi:10.1257/jel.20221698
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: meta-analysis
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-30
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "added the lower competing meta-analytic estimate (Walasek, Mullett and Stewart 2024), abstract opened via OpenAlex"
librarian_wording_p8: {date: 2026-12-20, runs: 2, change: "reworded runs shared with the source text; no fact changed"}
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'absence-triage-T1 X0069 (L-A); Appendix A'
  opened:
  - 'https://api.openalex.org/works/doi:10.1016/j.joep.2024.102740 (200): Walasek and colleagues, abstract read; pooled 1.31, 95% interval 1.10 to 1.53.'
  changed:
  - 'Replication and critique: the Walasek 2024 meta-analysis is now linked to its note; the stale no-note clause is cut. Figures re-read on the abstract; unchanged.'
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. Walasek link: DOI equals doi_or_url of walasek-2024-loss-aversion-meta; abstract re-fetched at OpenAlex today: 1.31, 95% interval 1.10 to 1.53; few usable datasets; much of the data poor.", verdict: pass}
redteam_fix_r2: {date: 2026-12-30, changed: "Replication and critique: the 2025 re-analysis of this dataset by Yechiam and Zeif added from its abstract; What it changes: the role in the claim's grade brought up to its contested status"}
skeptic_redteam_r2: {date: 2026-12-30, checked: "IDEAS abstract of 10.1016/j.joep.2025.102801 re-opened: 84 papers, 163 estimates, n = 149,218, about 1.07 and not significantly above 1.0 for symmetric unordered tasks; grade history of the claim loss-aversion: solid 2026-12-13, contested 2026-12-20", verdict: pass}
---
## Thesis
Across the published literature, estimated loss aversion coefficients centre close to 2. On average, a loss counts roughly twice as much as an equal gain in the studies that have tried to measure it.

## Method
Meta-analysis of loss aversion coefficients reported from 1992 to 2017. The abstract reports 607 estimates; they come from 150 articles spread over economics, psychology, neuroscience and other fields. The authors also coded features of each study design and tested whether they predict the size of the estimate. Record and abstract opened via OpenAlex.

## Key findings
- Mean loss aversion coefficient: 1.955.
- 95% probability interval for the true mean: 1.820 to 2.102.
- Differences in mean estimates showed a substantial correlation with only a few of the coded design features.
- The abstract does not report a publication-bias correction; that detail is not verified here.

## Replication and critique
OpenAlex shows no retraction. The result conflicts in emphasis with [[gal-2018-loss-of-loss-aversion]] and [[yechiam-2019-acceptable-losses]], who argue that the asymmetry is not general. The gap may be partly about stakes: [[zeif-2022-loss-aversion-small-losses]] finds no asymmetry for small amounts once gains and losses are presented symmetrically, and a moderate one at 100 dollars. A pooled mean near 2 can coexist with a coefficient near 1 for small stakes. A second meta-analysis gives a much lower number. [[walasek-2024-loss-aversion-meta]] refitted prospect theory to the few usable datasets of choices between mixed gambles. It reports a pooled coefficient of 1.31, 95% interval 1.10 to 1.53, and calls much of the data poor. Both pooled values are above 1; they disagree on size. The sharpest challenge re-analyses this paper's own data. Yechiam and Zeif (2025, Journal of Economic Psychology 107, 102801, doi 10.1016/j.joep.2025.102801; abstract opened at https://ideas.repec.org/a/eee/joepsy/v107y2025ics0167487025000133.html on 2026-12-30; no note of its own) could sort 84 papers, with 163 estimates and n = 149,218. Strong loss aversion came back where losses were smaller than gains, or where items were ordered by size. With equal-sized gains and losses and no ordering the coefficient was about 1.07, not significantly above 1. The authors are the lab behind the Yechiam and Zeif notes linked above. The Brown meta-analysis pools estimates that were mostly obtained with a parametric model that assumes loss aversion exists, so it measures its size given the model more than it tests its existence.

## What it changes in the map
It gives the average of published estimates: about 2, interval 1.8 to 2.1, from 150 articles. It was the meta-analytic leg for the first grade of the claim [[loss-aversion]], which has been contested since 2026-12-20. Keep the boundary condition attached: stake size and task design move the coefficient, and in balanced, unordered tasks the re-analysis puts it near 1.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[framing-effects]]`, `[[loss-aversion-model]]`, `[[prospect-theory]]`; claims: `[[loss-aversion]]`; methods: `[[evidence-literacy]]`; exams: `[[exam-evidence-and-dead-claims]]`; other notes: `[[gal-2018-loss-of-loss-aversion]]`, `[[kahneman-1979-prospect-theory]]`, `[[ruggeri-2020-prospect-theory-replication]]`, `[[walasek-2024-loss-aversion-meta]]`, `[[yechiam-2019-acceptable-losses]]`, `[[zeif-2022-loss-aversion-small-losses]]`.

Loss aversion. Prospect theory. Endowment effect. Loss-framed versus gain-framed offers.
