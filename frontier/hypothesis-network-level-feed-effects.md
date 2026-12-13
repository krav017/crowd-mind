---
id: hypothesis-network-level-feed-effects
type: note
title: "Hypothesis: feed changes applied to whole clusters move attitudes more than changes applied to lone users"
status: draft
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-13
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Full check run. Every cited note and card opened; numbers trace to notes (hobolt-2023: 724 people, about 5 points on a -100 to +100 scale). Both Meta notes do name individual-only treatment as a limit."
    - "Fixed in place: brady-2021 was stated as a causal effect of feedback; the note says the Twitter studies are observational and from one group. Sentence downgraded."
    - "Fixed in place: the proposed test could not refute the hypothesis as specified, because the single-member arm treats only 50 people. A design-gap line now says so and the one-year feasibility claim was removed. The hypothesis itself is falsifiable."
    - "Request to the theorist: add a power calculation and resize the single-member arm."
redteam:
  date: 2026-12-13
  verdict: fail
  auditor: skeptic
  defects:
    - "Falsifiability of the test (1): the file itself says the proposed test cannot refute the hypothesis (50 people treated in the single-member arm, no power calculation). The first review requested a power calculation and a resized arm; neither was done. A test that cannot refute does not meet the bar for a verified hypothesis file."
    - "Decision rule (1): Confirms ('clearly larger' and own hostile posting falls) and Refutes ('do not differ, with a tight interval') are not complements. A difference that is real but small, a larger effect with no fall in hostile posting, or a wide interval confirms nothing and refutes nothing. 'Clearly larger' has no threshold."
  reasons:
    - "Theorist: add a power calculation, resize the single-member arm (or switch to a saturation design with several treated shares per cluster), and state the smallest per-person difference of interest."
    - "Theorist: rewrite Confirms as numbered conditions with thresholds and make Refutes every other result, with a precondition under which no test has been run."
    - "Theorist: add a searched record for direct tests; this audit's OpenAlex searches from mid-2024 (cluster-randomized feed experiments with spillover; saturation designs for deactivation; network-level feed interventions; spillovers to untreated friends) found none, which can be cited."
  notes:
    - "Phase 5 red-team, random.seed(20261216). All 14 wikilinks opened; grade labels match. hobolt-2023 abstract re-fetched at OpenAlex (preregistered, echo chambers raise policy and affective polarization; 724 people, about 5 points on -100 to +100 and one 30-minute meeting from the verified note); brady-2021 abstract (7,331 users, 12.7 million tweets, N = 240) matches. guess-2023-reshares and allcott-2024 notes do name individual-only treatment as a limit, as the file says."
    - "No 7-word run shared with the fetched abstracts; no trading advice; no manipulation recipe."
---

Part of [[frontier-feeds-and-polarization]].

## Hypothesis

A feed change applied to every member of a connected cluster shifts out-party hostility more, per person, than the same change applied to scattered individuals whose contacts stay untreated.

## Why it is plausible

- Every null cited in the theme review comes from individual treatment. The reshare experiment removed reshares for the treated user only; friends kept sharing ([[guess-2023-reshares]]). Deactivated users still lived among active ones ([[allcott-2024-deactivation-2020-election]]). Both notes name this as a design limit.
- Attitudes are held in groups. A person whose feed cools still hears the same talk from the same contacts. [[group-polarization]] (contested) and [[homophily]] (contested) both predict that the cluster, not the feed, anchors the view.
- Talk among partisans does move attitudes. One 30-minute same-party discussion raised affective polarization by about 5 points on a scale from -100 to +100, relative to mixed groups ([[hobolt-2023-partisan-echo-chambers]]).
- Social feedback goes with what people post next: in observational Twitter data, likes and shares on an outraged post were followed by more outrage ([[brady-2021-social-learning-outrage]]; see [[moral-outrage]], contested). All of that evidence comes from one group. If a whole cluster sees and rewards less hostile content, the norm can shift. This is a positive loop in the sense of [[feedback-loops]] (contested).

## What would count against it

- Cluster treatment and individual treatment give the same per-person effect.
- Both give a precise null. That would extend the Meta result and weaken [[algorithms-drive-polarization]] further.
- Treated clusters change what they see but not what they post or say to each other.

## Proposed test

- **Design:** preregistered cluster-randomized field experiment with three arms: whole cluster treated, one random member per cluster treated, no one treated.
- **Units:** existing online communities or friend groups of 10 to 50 members who agree to join together. Target 150 clusters, 50 per arm, at least 3,000 people.
- **Treatment:** hostile out-party posts ranked down by a browser extension or a custom feed, the approach of [[piccardi-2025-feed-reranking]]. No platform cooperation needed.
- **Duration:** 12 weeks.
- **Measures:** out-party feeling thermometer at weeks 0, 6 and 12. Share of members' own posts scored as hostile. Perceived group norm on hostility.
- **Confirms:** per-person change in the whole-cluster arm is clearly larger than in the single-member arm, and members' own hostile posting falls.
- **Refutes:** the two treated arms do not differ, with an interval tight enough to exclude an effect of the size seen in the 10-day study.
- **Design gap (skeptic):** with 50 clusters in the single-member arm, only 50 people are treated there. Nothing here shows that 50 people can give the tight interval the refuting result needs. As specified, a null would be uninformative. The single-member arm needs more clusters, set by a power calculation, before this test can refute the hypothesis.
- **Feasibility:** cluster recruitment is the hard step. Whether one year is enough depends on the number of clusters the power calculation demands.

## Rival explanations

- **Independent people responding to the same signal.** Members of a cluster share news events and local shocks. Clusters, not persons, must be the unit of analysis.
- **Selection, not influence.** Groups that agree to enrol together are tighter and more trusting than typical networks. Effects may not transfer to loose networks.
- **Hawthorne effect.** A group that knows it is studied together may talk about the study and police its own tone.
- **Dose, not network.** In a treated cluster, less hostile content is produced, so each member's dose falls further. Then the gain is a dose effect, as in [[hypothesis-hostile-content-dose]]. Logging the dose per person separates the two.

## Current grade

`hypothesis`. No ledger claim grades it. It bears on [[algorithms-drive-polarization]] (contested) and on [[echo-chambers-enclose-most-users]] (contested).
