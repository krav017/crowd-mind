---
id: antonakis-2010-causal-claims
type: source-note
title: "On making causal claims: A review and recommendations"
authors: ["Antonakis, John", "Bendahan, Samuel", "Jacquart, Philippe", "Lalive, Rafael"]
year: 2010
venue: "The Leadership Quarterly, 21(6), 1086-1120"
doi_or_url: 10.1016/j.leaqua.2010.10.010
verified: true
verified_via: https://api.crossref.org/works/10.1016/j.leaqua.2010.10.010
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: critique
independence_group:
shares_authors_with: [antonakis-2021-charismatic-speech]
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched on OpenAlex and the HAL API; metadata, numbers and wording compared with the opened record"
    - "no change needed; 110 articles, 10 years, 66% to 90% and 10 suggestions all match the HAL abstract"
librarian_twin_r8: {date: 2026-12-27, changed: "author rule of 2026-12-27 (DECISIONS.md): link set to antonakis-2021 and stated in the text; author lists and author IDs opened today at OpenAlex; deps line lists the citing files"}
skeptic_twin_r8: {date: 2026-12-27, checked: "OpenAlex author lists opened for this note and the notes it is joined to: same first author, link right under the author rule; joined unit recomputed with the validator's functions, no solid grade touched, and no citing card or claim states a count that turns false. Dependents list checked. wording_check offline: 0 prose hits", verdict: pass}
---
## Thesis
Most leadership research draws causal conclusions from correlational data that cannot support them. The paper states when a causal claim is allowed and how to earn it without an experiment.

## Method
A methods review in three parts. It first lists the design and estimation conditions for causal reading, with the randomized experiment as the benchmark. It then presents remedies. Last, it audits a representative sample of 110 leadership articles from top journals over the previous 10 years. The abstract was read on the HAL API record (https://api.archives-ouvertes.fr/search/?q=halId_s:hal-02313119); Crossref confirmed the bibliographic data.

## Key findings
- Endogeneity makes an estimate uninterpretable as a cause. The abstract lists its forms: omitted variables, omitted selection, simultaneity, common-method variance and measurement error.
- Remedies named: fixed-effects panels, sample-selection models, instrumental variables, regression discontinuity and difference-in-differences.
- In the audit, researchers failed to address at least 66% and up to 90% of the conditions that invalidate causal claims.
- The paper ends with 10 suggestions for non-experimental research.

## Replication and critique
OpenAlex lists no retraction. The paper is a critique of a field, not of one theory. It names no specific leadership model in its abstract, so applying it to identity leadership or charisma is an inference by this library. The inference is direct for surveys in which the same followers rate both the leader and the outcome. It fits the survey-experiment gap in [[barreto-2017-prototypical-leaders]] and the measurement objections in [[van-knippenberg-2013-charisma-critique]]. The first author later ran the kind of experiment the paper asks for: [[antonakis-2021-charismatic-speech]]. The two notes are linked and count as one independent unit.

## What it changes in the map
It sets the bar for leadership evidence. Survey correlations between a leadership rating and follower outcomes count as weak support. Randomized manipulation of leader behaviour counts as strong support.

## Cards that depend on it
As of 2026-12-27 these files cite the note (grep of `map`, `ledger`, `cases`, `frontier`, `mind`, `synthesis`, `exams`, `methods`, `applications`): cards [[charisma]], [[freud-leader-identification]], [[identity-leadership-model]], [[uncertainty-identity]]; claim [[identity-leadership]].
