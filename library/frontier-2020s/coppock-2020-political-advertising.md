---
id: coppock-2020-political-advertising
type: source-note
title: "The small effects of political advertising are small regardless of context, message, sender, or receiver: Evidence from 59 real-time randomized experiments"
authors: ["Coppock, Alexander", "Hill, Seth J.", "Vavreck, Lynn"]
year: 2020
venue: "Science Advances"
doi_or_url: 10.1126/sciadv.abc4046
verified: true
verified_via: https://api.openalex.org/works/doi:10.1126/sciadv.abc4046
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-19
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "added the 2026 Canadian conceptual replication"
librarian_wording_r6:
  date: 2026-12-19
  agent: librarian
  changed:
    - before: "Average effects of persuasive messages are small. A common defence"
      after: "Persuasive messages have small effects on average. A common defence"
    - before: "receiver (partisanship), content (attack or promotional) and context (battleground state or not,"
      after: "receiver (partisanship), content (promotional or attack) and context (battleground state or not,"
review_wording_r6:
  date: 2026-12-19
  agent: skeptic
  verdict: pass
  checked: "Rewording only; meaning, numbers and links unchanged against the diff."
  run_check: "OpenAlex abstract re-fetched by DOI; no run of 7 or more tokens in the body is shared with it."
---
## Thesis
Persuasive messages have small effects on average. A common defence is that averages hide big effects for the right ad, audience or moment. The authors test that defence and reject it.

## Method
A survey experiment repeated weekly during the 2016 United States presidential campaign. The team tested 49 real campaign advertisements in 59 separate randomised experiments on about 34,000 people. They looked for differences in effect by sender (candidate or outside group), receiver (partisanship), content (promotional or attack) and context (battleground state or not, primary or general, early or late).

## Key findings
- Average effects on candidate favourability and vote choice were small.
- The small averages did not conceal substantial variation.
- Effects were similarly small in primary and general elections, in battleground states, and for Democrats, Republicans and independents.
- Large offsetting effects are not the reason the average is small.
- No point estimates were read on the opened page.

## Replication and critique
OpenAlex lists no retraction. The finding matches the field-experiment meta-analysis [[kalla-2018-minimal-persuasive-effects]] from a different team. Limits: these are survey experiments with a single forced exposure and immediate measurement. Real campaigns repeat ads many times, and the study does not test cumulative exposure. The 2016 race featured two very well-known candidates, where minds are hardest to move. The sample is large, but I found no statement on the opened page that the design was preregistered, so it is filed as a primary study. Commercial advertising shows the same pattern in [[shapiro-2021-tv-advertising]].

A conceptual replication outside the United States agrees: Déry, Dufresne and Ouellet (2026, Canadian Journal of Political Science, DOI 10.1017/s0008423926101309, abstract read on OpenAlex, no note yet) tested 15 advertisements on 3,346 respondents in the 2025 Canadian federal election and found very small, mostly homogeneous effects.

## What it changes in the map
It closes the main escape route for the "easy persuasion" claim. Targeting and message craft do not rescue large effects, at least for presidential ads.

## Cards that depend on it
Limits of mass persuasion. Minimal effects. Microtargeting claims. Advertising effectiveness.
