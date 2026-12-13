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
    - "theorist fix 2026-12-13: switched the test to a cluster-randomized saturation design (none, 2 scattered members, or every member treated) with a power calculation: residual s.d. 14.3 points, ICC 0.05 (sensitivity 0.02 and 0.10), 20 members per cluster, one-sided alpha 0.025, power 0.80, smallest per-person difference of interest 2 points; 130 whole-cluster, 301 scattered and 56 control clusters. Confirms is two numbered conditions with thresholds; Refutes is every other result; a delivery and attrition precondition defines a test that was not run. Searched record added, citing the red-team searches and four new OpenAlex searches. Design-gap line removed. Claim names the feed change and the per-treated-person comparison; scope otherwise unchanged."
---
Part of [[frontier-feeds-and-polarization]].

## Hypothesis

When hostile out-party posts are demoted in the feeds of every member of a connected cluster, out-party feeling warms more per treated person than when the same change reaches only a few scattered members whose contacts stay untreated.

## What is already tested

No direct test was found. Every feed experiment in the library treats individuals and leaves their contacts untreated (searched: library and OpenAlex, see the Searched section).

- The reshare experiment removed reshares for the treated user only; friends kept sharing ([[guess-2023-reshares]]). Deactivated users still lived among active ones ([[allcott-2024-deactivation-2020-election]]). Both notes name this as a design limit.
- The two 2026 experiments also assigned feeds person by person: each X user kept a ranked or time-ordered feed ([[gauthier-2026-x-feed-algorithm]], section Method), and each Challenge participant got one ranker ([[stray-2026-prosocial-ranking-challenge]], section Method).
- The nearest whole-network design in the library is the staggered arrival of Facebook at US colleges, where a whole campus was exposed at once ([[braghieri-2022-social-media-mental-health]], section Method). It measured mental health, not out-party feeling, and it studies adoption, not a feed change.

## Why it is plausible

- Attitudes are held in groups. A person whose feed cools still hears the same talk from the same contacts. [[group-polarization]] (contested) and [[homophily]] (contested) both predict that the cluster, not the feed, anchors the view.
- Talk among partisans does move attitudes. One 30-minute same-party discussion raised affective polarization by about 5 points on a scale from -100 to +100, relative to mixed groups ([[hobolt-2023-partisan-echo-chambers]]).
- On X, the ranked feed's effect on issue views ran through the accounts people began to follow, and it outlasted the switch back ([[gauthier-2026-x-feed-algorithm]], section Key findings). Who one is connected to carried the effect there. That effect was on issue views, not on affective polarization.
- Social feedback goes with what people post next: in observational Twitter data, likes and shares on an outraged post were followed by more outrage ([[brady-2021-social-learning-outrage]]; see [[moral-outrage]], contested). All of that evidence comes from one group. If a whole cluster sees and rewards less hostile content, the norm can shift. This is a positive loop in the sense of [[feedback-loops]] (contested).

## What would count against it

- Whole-cluster and scattered treatment give the same per-person effect.
- Both give a precise null. That would extend the Meta result and weaken [[algorithms-drive-polarization]] further.
- Treated clusters change what they see but not what they post or say to each other.

## Proposed test

- **Design:** preregistered cluster-randomized saturation experiment. Each cluster is assigned one of three treated shares. None: no one treated (control). Scattered: exactly 2 members treated, 10% or less of a cluster of 20 or more. Whole: every member treated. In scattered clusters, the 2 treated members are drawn at random from pairs with no direct tie in the cluster's follow graph. A cluster with no such pair is excluded before randomization.
- **Units:** existing online communities or friend groups of 20 to 30 members who enrol together. The power calculation assumes 20 members per cluster with week-12 data.
- **Treatment:** hostile out-party posts moved down by a browser extension, the approach of [[piccardi-2025-feed-reranking]]. The same rule runs in every treated feed. No platform cooperation needed.
- **Duration:** 12 weeks.
- **Primary outcome:** out-party feeling thermometer, 0 to 100, at week 12, analysed by regression with the baseline value as covariate and standard errors clustered by cluster.
- **Quantities:** D is the mean of treated members in whole clusters minus the mean of treated members in scattered clusters. E100 is the mean of members in whole clusters minus the mean of members in control clusters.
- **Precondition, checked before outcomes are opened:** (a) Delivery. In both treated arms, extensions are logged active on at least 70% of days for at least 80% of treated members, and the logged share of hostile out-party posts in their top 50 feed items is cut by at least 70% relative to control members. (b) Retention. Week-12 outcomes exist for at least 80% of randomized clusters in each arm, for both treated members in at least 80% of scattered clusters, and arm retention rates lie within 5 percentage points of each other. If (a) or (b) fails, no test has been run and the grade stays `hypothesis`.
- **Confirms:** both hold. (1) D is above zero, one-sided test at alpha 0.025. (2) E100 is above zero, one-sided test at alpha 0.025.
- **Refutes:** every other result from a test that meets the precondition, that is, (1) or (2) fails.
- **Reported, not decisive:** members' own hostile posting share; perceived group norm on hostility; spillover to untreated members of scattered clusters, against control; D with each person's logged dose of hostile posts as a covariate; treated members of scattered clusters against control.
- **Smallest per-person difference of interest:** D of 2 points on the 100-point thermometer. That is about the whole 10-day individual effect of demotion ([[piccardi-2025-feed-reranking]], section Key findings), so the cluster must add at least that much again to matter.
- **Power assumptions, not sourced numbers:** thermometer s.d. 20 points and correlation 0.7 between baseline and week-12 scores, so a residual s.d. of 14.3 points; intraclass correlation (ICC) of 0.05 within clusters; 20 members per cluster; alpha 0.025 one-sided; power 0.80 per condition.
- **Power calculation:** Var(D) = s.d.^2 x [(1 + 19 x ICC) / (20 x K100) + (1 + ICC) / (2 x K10)], where K100 and K10 are the numbers of clusters. Power 0.80 for 2 points needs Var(D) of at most 0.51. Splitting clusters to minimize their total gives K100 = 130 and K10 = 301. For condition (2) at the same 2 points, 56 control clusters are enough. Total: 487 clusters, about 9,740 members with data: 2,600 in whole clusters, 602 treated and 5,418 untreated in scattered clusters, 1,120 in control.
- **Sensitivity:** with this sample, the minimum detectable D at power 0.80 is 1.9 points if the ICC is 0.02, 2.0 if 0.05 and 2.2 if 0.10; at 0.10 the power for 2 points falls to 0.73. The baseline wave measures the ICC of the thermometer. If it exceeds 0.05, the preregistration adds clusters: at 0.10 the need is 172 whole, 334 scattered and 88 control clusters.
- **Why the old design failed:** one treated member in each of 50 clusters gives a minimum detectable D of about 5.9 points under the same assumptions, three times the difference of interest.
- **Feasibility:** recruiting 487 enrolled groups is the binding step, and the scattered arm needs many clusters for 2 treated people each. More than one year is likely.

## Rival explanations

- **Independent people responding to the same signal.** Members of a cluster share news events and local shocks. Clusters, not persons, are the unit of randomization and of standard errors.
- **Selection, not influence.** Groups that agree to enrol together are tighter and more trusting than typical networks. Effects may not transfer to loose networks.
- **Hawthorne effect.** A group that knows it is studied together may talk about the study and police its own tone. Both treated arms are enrolled as groups, so this differs between arms only through how many members notice a change.
- **Dose, not network.** In a whole-treated cluster, less hostile content is produced, so each member's dose falls further. Then the gain is a dose effect, as in [[hypothesis-hostile-content-dose]]. The per-person logged dose is reported for this reason.

## Searched

Searched 2026-12-13 for experiments that assign a feed change to whole clusters, or vary the treated share within clusters.

- Phase 5 red-team, OpenAlex searches from mid-2024, recorded in this file's `redteam:` notes: cluster-randomized feed experiments with spillover; saturation designs for deactivation; network-level feed interventions; spillovers to untreated friends. None found.
- Library grep for cluster, saturation, spillover, interference and deactivation. Feed experiments found: [[guess-2023-reshares]], [[guess-2023-feed-algorithms]], [[allcott-2024-deactivation-2020-election]], [[piccardi-2025-feed-reranking]], [[gauthier-2026-x-feed-algorithm]] and [[stray-2026-prosocial-ranking-challenge]]. All assign treatment person by person. Whole-unit exposure: [[braghieri-2022-social-media-mental-health]], on mental health.
- OpenAlex, 2020 or 2022 onward: "cluster randomized social media feed experiment spillover polarization"; "saturation design social media deactivation spillover"; "network spillover feed ranking experiment friends untreated"; "group deactivation social media friends jointly randomized". No feed experiment randomized by cluster. Nearest find without a note, abstract opened at OpenAlex, so not cited as support: Bak-Coleman and colleagues 2025, arXiv doi 10.48550/arxiv.2505.09254, a perspective arguing that trials on individuals can miss collective effects of social media.

## Current grade

`hypothesis`. No ledger claim grades it. It bears on [[algorithms-drive-polarization]] (contested) and on [[echo-chambers-enclose-most-users]] (contested).
