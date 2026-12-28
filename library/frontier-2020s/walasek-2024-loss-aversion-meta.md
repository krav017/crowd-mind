---
id: walasek-2024-loss-aversion-meta
type: source-note
title: "A meta-analysis of loss aversion in risky contexts"
authors: ["Walasek, Lukasz", "Mullett, Timothy L.", "Stewart, Neil"]
year: 2024
venue: "Journal of Economic Psychology, 103, 102740"
doi_or_url: 10.1016/j.joep.2024.102740
verified: true
verified_via: https://api.openalex.org/works/doi:10.1016/j.joep.2024.102740
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: meta-analysis
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched by the skeptic on Crossref and OpenAlex; title, authors, year, venue, pages and every number compared with the opened abstract; no retraction flag; wording is not close to the abstract; 1.31, 1.10 to 1.53 and 2.25 match"
    - "fix: added the Yechiam and Zeif 2025 re-meta-analysis, whose abstract the skeptic opened on RePEc; it is the major critique of the pooled estimates and was missing"
last_checked: 2026-12-20
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'fix-skeptic-ledger-handoffs, librarian items 2 and 6'
  opened:
  - 'https://ideas.repec.org/a/eee/joepsy/v107y2025ics0167487025000133.html (200): Yechiam and Zeif, abstract read; 84 papers, 163 estimates, n = 149,218, coefficient near 1.07.'
  changed:
  - 'Replication and critique: the sentence on the balanced-task coefficient was reworded to remove two runs shared with the abstract at RePEc; no fact changed. The no-note-yet clause for that paper holds and stays.'
  - 'Cards that depend on it: the files that cite the note are named.'
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. Reworded sentence checked against the Yechiam and Zeif abstract re-fetched at RePEc: symmetric gains and losses, no ordering, about 1.07, not significantly above 1.0. Fixed in place: the rewording had turned not significantly above 1 into not reliably above 1; the statistical term was restored. Cards line confirmed by grep: prospect-theory, loss-aversion-model and the claim loss-aversion.", verdict: minor}
---
## Thesis
When the loss aversion parameter of cumulative prospect theory is estimated from individual choices between mixed gambles, the average is far below the textbook value. Losses weigh a little more than gains, not twice as much, and the data behind the estimate are thin.

## Method
Random-effects meta-analysis of studies that fitted the lambda parameter of cumulative prospect theory to individual choices between risky prospects. The authors refit models to the datasets they could obtain. Record read on Crossref; abstract read on OpenAlex.

## Key findings
- Pooled lambda is 1.31, 95% interval 1.10 to 1.53.
- The benchmark cited in the abstract is the 1992 estimate by Tversky and Kahneman of 2.25.
- Few studies have estimated lambda from individual choices between mixed gambles, and few datasets are fit for refitting.
- Much of the data is of poor quality, so parameters cannot be estimated precisely.

## Replication and critique
No retraction (Crossref has no update record; OpenAlex `is_retracted` false). A larger meta-analysis, [[brown-2024-loss-aversion-meta-analysis]], pools reported estimates from many methods and finds a mean near 2. The two differ in scope: this paper uses only choice data it could refit under one model. The interval here still sits above 1, so it supports the direction of the asymmetry and disputes its size. For the argument that the asymmetry is not general see [[gal-2018-loss-of-loss-aversion]] and [[yechiam-2019-acceptable-losses]]; for stake size see [[zeif-2022-loss-aversion-small-losses]]; for a defence see [[mrkva-2020-moderating-loss-aversion]]. A 2018 SSRN version exists (doi 10.2139/ssrn.3189088). Yechiam and Zeif (2025, Journal of Economic Psychology, doi 10.1016/j.joep.2025.102801, abstract read by the skeptic at https://ideas.repec.org/a/eee/joepsy/v107y2025ics0167487025000133.html, no note yet) re-analysed the Brown dataset: 84 papers, 163 estimates, n = 149,218. Strong loss aversion appeared where losses were smaller than gains or items were ordered by size. Where gains and losses were equal in size and the items were not ordered, the coefficient came out near 1.07, not significantly above 1. That paper comes from the same lab as the Yechiam and Zeif notes.

## What it changes in the map
It sets the lower bound for the size of loss aversion in risky choice. A card should state a range of roughly 1.3 to 2, depending on method, note that one re-analysis puts balanced designs near 1, and never use the bare "losses hurt twice as much". It fills the gap flagged in the loss-aversion ledger claim.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[framing-effects]]`, `[[loss-aversion-model]]`, `[[prospect-theory]]`; claims: `[[loss-aversion]]`; methods: `[[evidence-literacy]]`; exams: `[[exam-evidence-and-dead-claims]]`; other notes: `[[brown-2024-loss-aversion-meta-analysis]]`, `[[gal-2018-loss-of-loss-aversion]]`, `[[kahneman-1979-prospect-theory]]`.

Loss aversion. Prospect theory. Framing of offers and prices. As of 2026-12-20 the cards [[prospect-theory]] and [[loss-aversion-model]] and the ledger claim [[loss-aversion]] cite it.
