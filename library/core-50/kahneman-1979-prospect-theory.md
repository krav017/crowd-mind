---
id: kahneman-1979-prospect-theory
type: source-note
title: "Prospect Theory: An Analysis of Decision under Risk"
authors: ["Kahneman, Daniel", "Tversky, Amos"]
year: 1979
venue: "Econometrica, 47(2), 263"
doi_or_url: 10.2307/1914185
verified: true
verified_via: https://api.crossref.org/works/10.2307/1914185
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: E
evidence_type: primary-study
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-26
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the abstract of another library source; no fact changed"}
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'absence-triage-T1 Appendix A; wording-flags-4 (unlinked study); stale line of the class in L-C and S-B (loss-aversion)'
  opened:
  - 'https://ideas.repec.org/a/eee/joepsy/v107y2025ics0167487025000133.html (200): Yechiam and Zeif, abstract read; 84 papers, 163 estimates, n = 149,218, coefficient about 1.07.'
  - 'https://api.openalex.org/works/doi:10.1016/j.joep.2024.102740 (200): Walasek and colleagues, abstract read; 1.31, 95% interval 1.10 to 1.53.'
  changed:
  - 'Appendix A (absence-triage-T1): study named by DOI now linked to its note; no fact changed.'
  - 'Replication and critique: the stale sentence that the Yechiam and Zeif 2025 abstract was not available is replaced by what the abstract says; the Walasek 2024 meta-analysis is added with its pooled value.'
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read by the skeptic; Old DOIs equal the Ruggeri, Brown and Gal notes. Walasek 2024 at OpenAlex (1.31; 1.10 to 1.53). Yechiam and Zeif 2025 at RePEc (84, 163, 149,218, about 1.07, not significantly above 1).", verdict: pass, signature: "signature written 2026-12-27 by the orchestrator on the owner's approval, from the skeptic's verdict recorded in commit 4dd8e51; note unchanged since"}
---
## Thesis
Expected utility theory does not describe how people actually choose under risk. People judge outcomes as gains and losses from a reference point, not as final wealth. They also replace probabilities with decision weights. The paper offers prospect theory as a descriptive alternative.

## Method
A critique plus a new formal theory, backed by responses to hypothetical choice problems between risky prospects. The abstract was read at https://api.openalex.org/works/doi:10.2307/1914185. It does not give sample sizes, so none are recorded. Crossref lists only the first page, 263.

## Key findings
- Certainty effect: a sure outcome counts for more than a likely one of similar expected size.
- So people tend to take a sure gain over a gamble, and to gamble to avoid a sure loss.
- Isolation effect: people drop the parts that options share, so the same choice framed differently gets different answers.
- Value is counted on gains and losses. Each extra unit of gain adds less. In most cases each extra unit of loss also hurts less. A loss weighs more than a gain of the same size.
- People act as if most chances were smaller than stated, but treat small chances as larger than they are. The authors suggest this is one reason people buy both insurance and lottery-type bets.

## Replication and critique
OpenAlex flags no retraction. The theory dates from 1979 and is graded here against later tests, not taken as settled. Direct replication: [[ruggeri-2020-prospect-theory-replication]] reran the original items with 4,098 participants in 19 countries and 13 languages. 94% of the items replicated, though somewhat attenuated, and 12 of 13 theoretical contrasts held. Loss aversion is the contested part. [[brown-2024-loss-aversion-meta-analysis]] pooled 607 estimates from 150 articles and put the mean loss aversion coefficient at 1.955. Against this, [[gal-2018-loss-of-loss-aversion]] argues that the evidence does not show losses to be generally more impactful than gains. A second meta-analysis, [[walasek-2024-loss-aversion-meta]], refitted the usable choice data and reports a pooled coefficient of 1.31 (95% interval 1.10 to 1.53). Yechiam and Zeif (2025, Journal of Economic Psychology, doi 10.1016/j.joep.2025.102801; abstract opened at https://ideas.repec.org/a/eee/joepsy/v107y2025ics0167487025000133.html; no note of its own, also recorded in the Walasek note) re-analysed the Brown dataset: 84 papers, 163 estimates, n = 149,218. Strong loss aversion appeared where losses were smaller than gains or items were ordered by size. Where gains and losses were equal in size and unordered, the coefficient came out near 1.07, which the authors could not tell apart from 1. A 2025 preprint by Adam-Troian and colleagues (doi 10.31234/osf.io/z5n9g_v2; abstract opened) replicated most effects with territorial stakes but not the reflection effect. Known limits: hypothetical stakes and choices from description.

## What it changes in the map
It gives the individual-level rule that crowds in markets and campaigns inherit: reference points, loss framing and distorted small probabilities. The choice patterns are well replicated. A universal loss aversion constant is contested.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[framing-effects]]`, `[[loss-aversion-model]]`, `[[prospect-theory]]`; claims: `[[loss-aversion]]`; other notes: `[[hertwig-2004-decisions-from-experience]]`, `[[kahneman-2011-thinking-fast-slow]]`, `[[ruggeri-2020-prospect-theory-replication]]`, `[[tversky-1981-framing-decisions]]`, `[[wulff-2018-description-experience-meta]]`, `[[yechiam-2019-acceptable-losses]]`.

Reference dependence. Loss aversion. Certainty effect. Probability weighting. Framing effects. Disposition effect and panic selling (mechanism only, no trading advice). Summarised for general readers in [[kahneman-2011-thinking-fast-slow]].
