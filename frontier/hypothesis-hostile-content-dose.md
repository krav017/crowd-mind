---
id: hypothesis-hostile-content-dose
type: note
title: "Hypothesis: demoting hostile out-party posts alone warms out-party feeling, more at a higher dose, over 26 weeks"
status: verified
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
    - "theorist fix 2026-12-13: added What is already tested (Prosocial Ranking Challenge, Gauthier 2026, guess-2023-feed-algorithms, piccardi-2025, located). Re-scoped the claim from demotion versus a time-ordered feed over 3 months to demotion alone at two strengths against an untouched feed at 26 weeks, and said why each existing test leaves it open. Redesigned the test as untouched, half-dose and full-dose arms. Confirms is three numbered conditions with one-sided tests; Refutes is every other result; a dose-separation and attrition precondition defines a test that was not run. Persistence dropped from the decision rule and reported only; no equal-gap rule remains. Power calculation added with stated assumptions. Searched record added."
    - "skeptic recheck 2026-12-13: minor, verified. All three red-team reasons fixed: What is already tested covers the Challenge (preprint, same group as piccardi-2025) and Gauthier 2026, located; the re-scoped claim (hostile-post demotion alone, two strengths, untouched control, 26 weeks) is untested by both and by the skeptic's own search; Confirms is three one-sided preregistered conditions and Refutes is every other result; a dose-separation and retention precondition defines a test not run; persistence is reported only. Power re-computed (residual s.d. 16): condition 2 needs 3,165.5 per demotion arm at 1 point, one-sided alpha 0.05, power 0.80, so 3,166; condition 1 then needs 597.1 controls at 2 points, one-sided alpha 0.025, so 598; total 6,930, enrol 13,860. Marginal powers 0.80, 0.80, and 0.92 for condition 3; the product of 1 and 2 is 0.64; a simulation of 400,000 draws gives 0.67 for 1 and 2 and 0.66 for all three, so the stated 0.64 or more holds. All 12 wikilinks opened; numbers, locators and grade labels match. Fixes in place: two absence statements narrowed after new finds (six-week toxicity-hiding extension trials; Nextdoor filtering trials at 12% and 95%; abstracts opened at OpenAlex; none measures out-party feeling); time-ordered nulls restated as two studies on three platforms; Gauthier shift restated as toward conservative positions, the note's wording; the power sentence now covers all three Confirms conditions; an unsupported detail about the Rathje study removed; title changed from 'in proportion to dose' to 'more at a higher dose', since the test checks order, not proportion; skeptic search added to Searched. No close wording (no 6-word run shared with the Challenge, Gauthier or Piccardi abstracts), no trading advice, no manipulation recipe."
---
Part of [[frontier-feeds-and-polarization]].

## Hypothesis

Over 26 weeks, demoting hostile out-party posts alone, with no bridging or other content promoted on purpose, warms feeling toward the out-party, and the warming grows with the share of those posts demoted.

## What is already tested

Four field experiments bear on this claim. None settles it.

- **Demotion alone, 10 days.** Posts scored for partisan animosity and antidemocratic attitudes were moved down or up in the real X feeds of 1,256 people for 10 days during the 2024 campaign ([[piccardi-2025-feed-reranking]], section Method). Out-party feeling moved by roughly 2 points on a 100-point thermometer, in opposite directions ([[piccardi-2025-feed-reranking]], section Key findings). One demotion strength. No independent replication found.
- **Demotion bundled with bridging, months.** The Prosocial Ranking Challenge assigned 9,386 desktop users of Facebook, Reddit and X to the platform feed or one of five researcher-built rankers, September 2024 to February 2025 ([[stray-2026-prosocial-ranking-challenge]], section Method). Pooled over rankers, the preregistered affective polarization index fell by 0.03 s.d. (0.027 in the text), and the in-party minus out-party thermometer gap narrowed by 1.5 points ([[stray-2026-prosocial-ranking-challenge]], section Key findings). Alone, only two arms were significant: the one that promoted bridging posts and demoted toxic ones, and the one that added news. Bridging promotion without demotion was not significant, yet the two bridging arms could not be told apart (same note, section Key findings). It is a preprint. It shares authors and method with the Piccardi study, so the two count as one line of evidence, not two ([[stray-2026-prosocial-ranking-challenge]], section Replication and critique).
- **Ranking switched on or off, X, 7 weeks.** In a preregistered experiment, 4,965 active X users stayed on the ranked or the time-ordered feed for about 7 weeks in 2023 ([[gauthier-2026-x-feed-algorithm]], section Method). Affective polarization did not move in either direction; the text calls these precisely estimated nulls. Switching the ranked feed on moved issue views toward conservative positions by about 0.11 to 0.12 s.d.; switching it off had no comparable effect ([[gauthier-2026-x-feed-algorithm]], section Key findings). The feed content it records is slant and source type; engagement is not split by hostile and friendly posts (same note, section Key findings).
- **Ranking switched off, Facebook and Instagram, 3 months.** A time-ordered feed in the 2020 election left affective polarization unchanged. On Facebook it also cut uncivil content and slurs, while it raised political content and content from untrustworthy sources ([[guess-2023-feed-algorithms]], section Key findings).

Why the claim was re-scoped, and why the new scope is still open:

1. The old claim compared hostile-post demotion with a time-ordered feed. The time-ordered arm has now been run in two studies on three platforms, with no change in affective polarization ([[guess-2023-feed-algorithms]], section Key findings; [[gauthier-2026-x-feed-algorithm]], section Key findings). A third run adds little. The open question sits in the demotion arm, so the time-ordered arm is dropped.
2. Demotion of hostile posts alone, with out-party feeling as the outcome, has run for 10 days only. Other tests hid toxic or offensive posts alone, two of them for six weeks, but their abstracts report engagement, platform behaviour and mental health, not out-party feeling (see the Searched section). The months-long test bundled demotion with bridging promotion, and its arms cannot separate the two ([[stray-2026-prosocial-ranking-challenge]], section Replication and critique).
3. No experiment found randomizes users to more than one demotion strength. The Nextdoor filtering trials had a weak and a strong filter, but in two separate trials (see the Searched section). With one strength, a result cannot show that the dose of hostile posts, rather than any visible change to the feed, does the work.
4. The Challenge's endline survey ran 10 to 20 January 2025 ([[stray-2026-prosocial-ranking-challenge]], section Method), in a study that began in September 2024. A 26-week endline goes past it.

So the claim tested here is narrower: demotion alone, at two strengths, against an untouched feed, measured at 26 weeks. No direct test was found (searched: see the Searched section).

## Why it is plausible

- Demotion alone moved out-party feeling in 10 days ([[piccardi-2025-feed-reranking]], section Key findings).
- In the months-long test, the bridging arm that also demoted toxic posts was significant and the bridging arm without demotion was not ([[stray-2026-prosocial-ranking-challenge]], section Key findings). The two arms were not distinguishable, so this only hints that demotion carries part of the effect.
- Removing the ranker wholesale did nothing to affective polarization in two studies on three platforms. That fits the view that the content in the feed, not the presence of a ranker, is the lever.
- On Twitter, ranking did raise the hostile share ([[milli-2025-engagement-divisive-content]]), which is the path in [[engagement-ranking]] (contested).
- Card logic: [[ingroup-and-outgroup]] (solid) says bias is mostly help for one's own side. Hostility needs something extra, and the card says its sources do not settle what. This hypothesis guesses that hostile posts are one such extra. See [[affective-polarization]] (contested).

## What would count against it

- The full-dose arm does not beat the untouched feed at 26 weeks. The 10-day effect would then be a short-run one.
- The half-dose and full-dose arms do equally well. A visible change to the feed, not the dose of hostile posts, would then be doing the work.
- The Facebook result already leans this way: a time-ordered feed cut uncivil content and moved no attitude in 3 months ([[guess-2023-feed-algorithms]], section Key findings). That cut came mixed with more political and untrustworthy content, so it is not a clean dose test.
- The effect vanishes within two weeks after the extension is switched off, the decay reported for survey treatments in [[holliday-2025-depolarization-hard]]. This is reported, not part of the decision rule: it would mark the effect as one that needs continued exposure.

## Proposed test

- **Design:** preregistered field experiment, random assignment by user, stratified by platform and party. Three arms. Control: platform feed untouched. Half dose: a random half of the hostile out-party posts in the top 50 feed items are moved below position 50. Full dose: all of them are moved below position 50. Nothing is added or promoted on purpose in any arm.
- **Tool:** a browser extension that reranks the real feed without platform help, the method of [[piccardi-2025-feed-reranking]] and [[stray-2026-prosocial-ranking-challenge]]. One classifier scores partisan animosity toward the user's out-party, set from the party the user names at baseline. Users who name no party or leaning are excluded. Two human coders score a random sample of posts to check the classifier; agreement is reported.
- **Platforms:** Facebook, Reddit and X on desktop, as in the Challenge.
- **Duration:** 26 weeks of treatment, then 4 weeks with the extension off.
- **Primary outcome:** out-party feeling thermometer, 0 to 100, at week 26, analysed by regression on arm with the baseline value as covariate.
- **Quantities:** E_full is the full-dose arm minus control. E_half is the half-dose arm minus control.
- **Precondition, checked before outcomes are opened:** (a) Dose separation. Over weeks 1 to 26, the logged share of hostile out-party posts in the top 50 items, relative to control, is cut by 35% to 65% in the half-dose arm and by at least 85% in the full-dose arm. (b) Retention. Week-26 outcomes exist for at least 50% of enrolled users in every arm, and arm retention rates lie within 5 percentage points of each other. If (a) or (b) fails, no test has been run and the grade stays `hypothesis`.
- **Confirms:** all three hold. (1) E_full is above zero, one-sided test at alpha 0.025. (2) E_full minus E_half is above zero, one-sided test at alpha 0.05. (3) The point estimate of E_half is above zero.
- **Refutes:** every other result from a test that meets the precondition, that is, (1), (2) or (3) fails. No rule needs two estimates to be equal.
- **Reported, not decisive:** E_full and E_half at week 30, four weeks after the extension is off; the in-party minus out-party gap; an affective polarization index built as in the Challenge; issue positions; support for norm violations; in-party warmth, as a check on general mood.
- **Power.** Assumptions, not sourced numbers: out-party thermometer s.d. 20 points; correlation 0.6 between baseline and week-26 scores; so a residual s.d. of 16 points. The preregistration replaces them with pilot values and resizes if the need rises. Smallest effect of interest for (1): E_full of 2 points, about the 10-day demotion effect ([[piccardi-2025-feed-reranking]], section Key findings). For (2): 1 point, half of 2, which a straight-line dose-response would give at half the dose. Power 0.80 for each condition.
- **Sample:** 3,166 completers in each demotion arm and 598 in control, 6,930 in all. Retention to week 26 is assumed at 50%, between the Challenge's endline (3,739 responses from 9,386 users, [[stray-2026-prosocial-ranking-challenge]], section Method) and the shorter X study (4,965 of 6,043, [[gauthier-2026-x-feed-algorithm]], section Method). Enrol about 13,900. All three Confirms conditions together have power of about 0.64 or more (0.66 in a skeptic simulation) if the true effects equal the smallest effects of interest, and more if they are larger.
- **Feasibility:** the Challenge drew 17,095 installs ([[stray-2026-prosocial-ranking-challenge]], section Method), so 13,900 is within reach. Recruitment, 30 weeks in the field and analysis fit in about 15 months.

## Rival explanations

- **Independent people responding to the same signal.** Elections and news events move every arm at once. Random assignment handles this only if events do not interact with treatment. Calendar time is the same in all arms.
- **Selection, not influence.** Volunteers who install a research extension are more political than typical users; the Challenge sample was 62% Democrats or leaners ([[stray-2026-prosocial-ranking-challenge]], section Method). The effect may not exist where hostile content is rare.
- **Visible change, not dose.** Any noticed change in the feed can make people answer more warmly. Condition (2) separates this: a visible-change effect predicts equal arms.
- **Demand effects.** Participants who notice a calmer feed may answer as they think they should.
- **Mood, not attitude.** Less hostile content may lift general mood and with it every thermometer. In-party warmth is reported for this reason.

## Searched

Searched 2026-12-13 for experiments that demote hostile or toxic posts alone for longer than 10 days, or at more than one strength.

- Library grep for rerank, downrank, toxic, hostile and chronological. Relevant notes: [[piccardi-2025-feed-reranking]], [[stray-2026-prosocial-ranking-challenge]], [[gauthier-2026-x-feed-algorithm]], [[guess-2023-feed-algorithms]], [[milli-2025-engagement-divisive-content]] and [[nyhan-2023-like-minded-sources]]. None demotes hostile posts alone past 10 days or at two strengths.
- OpenAlex, 2022 onward: "downranking toxic content field experiment affective polarization months"; "browser extension reranking hostile posts long-term affective polarization". Hits with notes: the Challenge and the Piccardi study. Nearest find without a note, abstract opened at OpenAlex, so not cited as support: Rathje and colleagues 2024, PsyArXiv doi 10.31234/osf.io/acbwg_v2. It paid X users to unfollow hyperpartisan influencers and reports warmer out-party feeling lasting months. That cuts whole accounts at one strength, so it does not test ranked demotion or dose. Record only, no abstract served: Beknazar-Yuzbashev and colleagues, SSRN doi 10.2139/ssrn.5130929, on toxic content and engagement.
- Skeptic recheck, 2026-12-13. OpenAlex, 2024 onward: "toxic content user engagement field experiment browser extension"; "downranking toxic content field experiment polarization"; "browser extension reranking feed affective polarization"; "demoting hostile partisan content feed experiment months". arXiv API, sorted by date: abs:"affective polarization" AND feed AND experiment; abs:toxic AND feed AND "field experiment"; abs:downranking AND polarization; abs:reranking AND polarization; abs:"browser extension" AND polarization; abs:offensive AND filtering AND randomized. New finds, abstracts opened at OpenAlex, no notes, so not cited as support. (1) Stalinski, Warwick record doi 10.82444/warw.35249689, same title as the SSRN paper above: a preregistered extension hid toxic content on Facebook, Twitter and YouTube for six weeks; the abstract reports less time spent and less toxic posting, and no attitude outcome. (2) Beknazar-Yuzbashev and colleagues 2026, doi 10.65864/d815h2wtjp: the same kind of extension for six weeks, 664 desktop users; the abstract reports worse mental-health scores. (3) Grüning and Katsaros 2026, arXiv 2607.21853: two randomized trials of about 100,000 Nextdoor users each; filters cut views of offensive content by 12% in one and 95% in the other, with no change in platform behaviour; no attitude outcome. (4) Allamong and colleagues 2025, OSF doi 10.31219/osf.io/yaq29_v1: a simulated feed with AI-written users varied incivility, and the uncivil feed lowered out-party ratings; a built app, not demotion in a real feed over months. None tests demotion of hostile out-party posts alone at two strengths over months with out-party feeling as the outcome.

## Current grade

`hypothesis`. No ledger claim grades this narrow version. The broad claim [[algorithms-drive-polarization]] is `contested`; its file names a 3-month independent replication of the reranking result as the result that would raise a narrow version.
