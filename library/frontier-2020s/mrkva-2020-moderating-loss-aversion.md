---
id: mrkva-2020-moderating-loss-aversion
type: source-note
title: "Moderating Loss Aversion: Loss Aversion Has Moderators, But Reports of its Death are Greatly Exaggerated"
authors: ["Mrkva, Kellen", "Johnson, Eric J.", "Gächter, Simon", "Herrmann, Andreas"]
year: 2020
venue: "Journal of Consumer Psychology, 30(3), 407-428"
doi_or_url: 10.1002/jcpy.1156
verified: true
verified_via: https://api.openalex.org/works/doi:10.1002/jcpy.1156
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-20
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "red-team 2026-12-13: 'unrepresentative laboratory samples' changed to match the abstract, which speaks of educated laboratory samples"
librarian_wording_p8: {date: 2026-12-20, runs: 3, change: "reworded runs shared with the source text; no fact changed"}
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'wording-flags-3 (W44)'
  opened:
  - 'https://api.openalex.org/works/doi:10.1002/jcpy.1156 (200): Mrkva and colleagues, abstract read; last sentence.'
  changed:
  - 'Key findings, last bullet: "reject" softened to the hedge the abstract uses.'
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits N 17,720 unchanged. Softened last finding checked against the last sentence of the cached OpenAlex abstract of doi 10.1002/jcpy.1156: the authors say their results cast doubt on the claims and do not say more.", verdict: pass}
---
## Thesis
Loss aversion is real but not constant. It shrinks with knowledge and experience and grows with age, which fits the view that people construct preferences on the spot when they know little.

## Method
Five samples with a combined N of 17,720, per the abstract. The studies measured loss aversion with several tasks and tested moderators, including domain knowledge, experience and age. One sample was car buyers, with knowledge measured per car attribute. Record and abstract opened via OpenAlex.

## Key findings
- People at every level of knowledge and experience were loss averse.
- More domain knowledge and more experience went with lower loss aversion.
- Among car buyers, knowing more about one attribute, such as fuel economy, went with lower loss aversion for that attribute only.
- Across measures and studies, loss aversion was higher among older consumers.
- The authors say their results cast doubt on two recent claims; they do not say the claims are refuted. One calls loss aversion a fallacy. The other puts it down fully to risk aversion, status quo bias or the educated samples common in laboratory studies.

## Replication and critique
No retraction (OpenAlex). The paper is a direct answer to [[gal-2018-loss-of-loss-aversion]]. It was challenged in turn by [[zeif-2022-loss-aversion-small-losses]], which replicated the results in the original task but found no loss aversion for small amounts after removing asymmetries in the size and order of gains and losses. So the measured coefficient depends on how the task is laid out. The moderator results are correlational.

## What it changes in the map
Supports the claim with large samples and supplies its moderators: knowledge, experience and age. Predicts that expert or experienced audiences respond less to loss framing.

## Cards that depend on it
Loss aversion. Preference construction. Expertise as a moderator. Loss-framed marketing and sales messages.
