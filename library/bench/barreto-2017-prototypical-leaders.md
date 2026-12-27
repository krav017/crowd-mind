---
id: barreto-2017-prototypical-leaders
type: source-note
title: "Evaluation of and support for group prototypical leaders: a meta-analysis of twenty years of empirical research"
authors: ["Barreto, Nicolas B.", "Hogg, Michael A."]
year: 2017
venue: "Social Influence"
doi_or_url: 10.1080/15534510.2017.1316771
verified: true
verified_via: https://api.openalex.org/works/doi:10.1080/15534510.2017.1316771
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: meta-analysis
independence_group: 
shares_authors_with: [hogg-2001-social-identity-leadership]
status: verified
author_agent: librarian
reviewer_agent: skeptic
skeptic_twin_r6: {date: 2026-12-27, checked: "git diff HEAD read. Author lists of this paper, hogg-2001 and steffens-2021 opened at OpenAlex: Hogg is last author here and sole author of the 2001 theory paper, on the same question, so the link fits the last row of DECISIONS. Effect on counting recomputed with the validator's functions: the claim identity-leadership falls from 2 units to 1; it is contested, so no floor is broken. The sentence on counting says the same. Deps line equals a fresh grep. wording_check offline: 0 prose hits.", verdict: pass}
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
librarian_wording_p8: {date: 2026-12-20, runs: 2, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits.", verdict: pass}
librarian_twin_r6: {date: 2026-12-27, changed: "shares_authors_with set to hogg-2001 (Hogg is last author here and sole author there, on the same theory; author lists opened at OpenAlex and Crossref), with its effect on counting stated; deps line lists the citing files"}
---
## Thesis
The social identity theory of leadership says leaders who are typical of their group are judged more favourably than less typical ones. The authors measure how much of leader evaluation this explains across 20 years of studies.

## Method
The meta-analysis pools 35 independent studies, N = 6,678. The effect measure is the correlation between leader group prototypicality and evaluation of the leader. Moderators: research method (correlational or experimental) and type of evaluation (trust or effectiveness).

## Key findings
- Overall effect r = .49, described as large.
- Of the variance in how leaders were evaluated, 24% was accounted for by prototypicality.
- Correlational studies: r = .60. Experiments: r = .35.
- Leader trust: r = .63. Leader effectiveness: r = .43.

## Replication and critique
OpenAlex lists no retraction. This is a different lab from the group behind [[haslam-2020-leadership]] and [[steffens-2021-leader-prototypicality]], but not a neutral one: Hogg is a founder of the theory under test. He is last author here and sole author of [[hogg-2001-social-identity-leadership]], which set the theory out, so the two notes are linked and count as one source. The group label on the 2001 note also covers both of the notes named above. So this pool adds no separate source beside [[steffens-2021-leader-prototypicality]] in a count, although the two meta-analyses share no author. Three cautions follow from the numbers. The gap between surveys (.60) and experiments (.35) suggests the survey figure is inflated by common-method variance or reverse causation, where liked leaders come to be seen as typical. The experimental estimate is the safer one. Outcomes are ratings of leaders, mostly from the same respondents who rated prototypicality, not objective group performance. With 35 studies the pool is small, and the abstract opened reports no publication-bias correction. The claim also has a second half, that leaders gain influence by advancing group interests, which this paper does not test.

## What it changes in the map
It gives a second meta-analytic estimate from another lab for the prototypicality half of identity leadership, and the method split tells an analyst which number to trust. It does not supply independent, adversarial confirmation.

## Cards that depend on it
As of 2026-12-27 these files cite the note (grep of `map`, `ledger`, `cases`, `frontier`, `mind`, `synthesis`, `exams`, `methods`, `applications`): cards [[charisma]], [[freud-leader-identification]], [[identity-leadership-model]], [[self-categorization-theory]], [[uncertainty-identity]]; claim [[identity-leadership]].
