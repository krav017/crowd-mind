---
id: hypothesis-hostile-content-dose
type: note
title: "Hypothesis: hostile-content dose, not ranking as such, moves out-party feeling"
status: draft
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-13
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Full check run. Every cited note, card and claim opened; numbers trace to notes; the ledger claim does name the 3-month replication. piccardi-2025 and guess-2023-feed-algorithms abstracts re-fetched at OpenAlex and match."
    - "Fixed in place: the file said the ingroup-and-outgroup card names threat as the trigger for hostility. The card says its sources do not settle the trigger. Sentence downgraded to a stated guess."
    - "Fixed in place: one experiment was written as several; milli-2025 scoped to Twitter; a power caveat added to the test."
    - "Hypothesis is falsifiable and the three-arm design can refute it. No trading advice, no manipulation recipe, no close wording found."
redteam:
  date: 2026-12-13
  verdict: fail
  auditor: skeptic
  defects:
    - "Untested status (1): a near-direct test exists and the file does not know it. The Prosocial Ranking Challenge (arXiv 2603.19626, 2026, abstract read at OpenAlex): 9,386 desktop users randomly assigned to control or one of five alternative rankers via a browser extension, across three platforms for six months in the 2024 US election; the preregistered affective polarization index fell by 0.03 SD, including a 1.5-degree drop in the in-party minus out-party thermometer gap. That is a 3-month-plus reranking test with a small positive result, though the rankers favoured bridging content rather than only demoting hostile posts, and there is no time-ordered arm."
    - "Untested status (2): the time-ordered arm has been run on a second platform. Gauthier and colleagues 2026 (Nature, doi 10.1038/s41586-026-10098-2, abstract read at OpenAlex): seven weeks on X, random time-ordered or ranked feed; neither switch changed affective polarization. The file cites only guess-2023-feed-algorithms for this arm."
    - "Decision rule (1): Confirms and Refutes are not complements. A down-ranking gap above zero but smaller than, yet not equal to, the time-ordered gap; or a week-12 gap that has gone by week 16, confirms nothing and refutes nothing. Week-16 persistence is required to confirm but is not part of the Hypothesis statement. 'Equal gaps' has no tolerance."
  reasons:
    - "Theorist: add a 'What is already tested' section with the Prosocial Ranking Challenge and Gauthier 2026, decide whether the claim must be re-scoped (for example to demotion of hostile posts alone, against a bridging ranker, or to effects beyond six months), and redesign the test against them."
    - "Theorist: make Confirms and Refutes exact complements, put the persistence condition either in the Hypothesis or among reported results, and give 'equal' a preregistered tolerance or replace it with a one-sided test."
    - "Librarian: source notes for arXiv 2603.19626 and doi 10.1038/s41586-026-10098-2."
  notes:
    - "Phase 5 red-team, random.seed(20261216). All 10 wikilinks opened; grade labels match. piccardi-2025 abstract re-fetched at OpenAlex (1,256 participants, 10 days, more than 2 points) and milli-2025; both match. holliday-2025 decay statement matches its note."
    - "Not a wording or number problem: no 7-word run shared with the fetched abstracts; no trading advice; no manipulation recipe."
---

Part of [[frontier-feeds-and-polarization]].

## Hypothesis

Over at least 3 months, lowering the share of hostile out-party posts in a user's feed lowers out-party hostility, and the change is larger than the change from switching the same kind of user to a time-ordered feed.

## Why it is plausible

- The one experiment that targeted hostile posts found an effect. Moving them down or up shifted out-party warmth by roughly 2 points on a 100-point scale in 10 days ([[piccardi-2025-feed-reranking]]).
- The experiment that removed ranking wholesale found no attitude change over 3 months ([[guess-2023-feed-algorithms]]). A time-ordered feed is a mixed treatment: on Facebook it cut uncivil content but raised political and untrustworthy content.
- Cutting like-minded sources by a third also did nothing ([[nyhan-2023-like-minded-sources]]). Like-minded is not the same as hostile.
- On Twitter, ranking did raise the hostile share ([[milli-2025-engagement-divisive-content]]), which is the path in [[engagement-ranking]] (contested).
- Card logic: [[ingroup-and-outgroup]] (solid) says bias is mostly help for one's own side. Hostility needs something extra, and the card says its sources do not settle what. This hypothesis guesses that hostile posts are one such extra. See [[affective-polarization]] (contested).

## What would count against it

- A preregistered rerun of the reranking design with a null result.
- An effect at 10 days that is gone by month 3 while treatment continues.
- A time-ordered arm that moves feeling as much as the down-ranking arm.
- An effect that vanishes within two weeks after treatment ends, the decay reported for survey treatments in [[holliday-2025-depolarization-hard]]. That would confirm a mood effect, not a lasting one.

## Proposed test

- **Design:** preregistered field experiment with three arms: hostile posts ranked down, time-ordered feed, untouched feed. Random assignment by user.
- **Tool:** a browser extension that reranks the real feed without platform help, the method of [[piccardi-2025-feed-reranking]].
- **Sample:** at least 3,000 active adult users, about 1,000 per arm, on one platform.
- **Duration:** 12 weeks of treatment, then 4 weeks of follow-up with the extension off.
- **Measures:** out-party feeling thermometer at weeks 0, 2, 6, 12 and 16. Logged share of hostile posts shown, as the dose check. Secondary: issue positions, support for norm violations.
- **Confirms:** the down-ranking arm is warmer toward the out-party than control at week 12, the gap exceeds the time-ordered arm's gap, and some of it remains at week 16.
- **Refutes:** no gap at week 12, or equal gaps in both treatment arms. Power to detect a gap of about 2 points with 1,000 per arm is not computed here; the preregistration must fix the smallest gap of interest so that a null is informative.
- **Feasibility:** recruitment, 16 weeks in the field and analysis fit in one year.

## Rival explanations

- **Independent people responding to the same signal.** Campaign events move every arm at once. The control arm handles this only if events do not interact with treatment.
- **Selection, not influence.** Volunteers who install a research extension are more political than typical users. The effect may not exist where hostile content is rare.
- **Demand effects.** Participants who notice a calmer feed may answer as they think they should.
- **Mood, not attitude.** Less hostile content may lift general mood and with it every thermometer, including in-party warmth.

## Current grade

`hypothesis`. No ledger claim grades this narrow version. The broad claim [[algorithms-drive-polarization]] is `contested`, and its file names a 3-month independent replication as the result that would raise the narrow version.
