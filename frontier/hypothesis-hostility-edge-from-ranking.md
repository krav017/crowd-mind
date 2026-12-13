---
id: hypothesis-hostility-edge-from-ranking
type: note
title: "Hypothesis: the engagement edge of out-party attacks comes mostly from ranking and a vocal minority"
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-13
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Full check run. Every cited note, card and claim opened; numbers trace to notes; both ledger claims do name the chronological-feed test as open. milli-2025 abstract re-fetched at OpenAlex and matches."
    - "Fixed in place: the Refutes line did not negate the hypothesis as stated (it tested the per-impression edge, not the total edge). It now does."
    - "Fixed in place: the moral-outrage card was credited with a statement only the ingroup-and-outgroup card makes; kasper-2025 marked as stated intention; milli-2025 wording aligned with its abstract; the two-source overlap is shares, not all engagement."
    - "Hypothesis is falsifiable with a numeric threshold. No trading advice, no manipulation recipe, no close wording found."
redteam:
  date: 2026-12-13
  verdict: minor
  auditor: skeptic
  defects:
    - "Absence claim (1): 'No source in the library separates user choice from what the feed shows' was too wide; milli-2025, cited a few lines above, compares ranking's selection with users' stated preferences. No search list was given."
    - "Decision rule (1): Confirms used 'a small share of users' and Refutes 'broadly spread' with no threshold, so the vocal-minority part had no exact complement; a ranked-arm edge of zero or below was unassigned."
    - "Search for a direct test (1): the file recorded none. Gauthier and colleagues 2026 (Nature, X, random time-ordered or ranked feed for seven weeks, engagement measured) is the closest test and was not named."
  fixes:
    - "Absence claim narrowed to engagement with attack and praise posts across feed arms, with the library search and its six hits listed."
    - "Confirms rewritten as (a) a positive ranked-arm edge with the time-ordered edge under half of it and (b) the most active 10% producing more than half of attack-post engagement, using the file's own measure 3; Refutes is every other result; the per-impression comparison is reported, not decisive."
    - "Current grade now records the OpenAlex search and the Gauthier 2026 abstract (read at OpenAlex), with the instruction to re-scope if the full paper splits engagement by post type."
  notes:
    - "Phase 5 red-team, random.seed(20261216). All 15 wikilinks opened; grade labels match (ingroup-and-outgroup solid, others contested)."
    - "Abstracts re-fetched at OpenAlex: milli-2025 (ranking amplified hostile out-group content; users did not prefer the political tweets chosen), kasper-2025 (three studies, N = 609, preferred in-party favouring posts), rebasso-2026 (did not select moral-emotional content), marks-2025 (62,118 posts, 484 accounts, in-group solidarity surged after the July 2024 crises), martin-gutierrez-2024 (in-party love spread more efficiently), Gauthier 2026. All match."
    - "Untested check: OpenAlex searches from 2025 (chronological feed with out-group animosity and engagement; engagement ranking and out-party hostility; reverse-chronological experiment and hostility) found no test of attack versus praise engagement across feed arms; the Prosocial Ranking Challenge (arXiv 2603.19626) measured use time and polarization, not the attack edge."
    - "No 7-word run shared with the fetched abstracts after one added phrase was reworded. No trading advice; no manipulation recipe."
---

Part of [[frontier-feeds-and-polarization]].

## Hypothesis

Among users randomly given a time-ordered feed, the extra engagement that out-party attack posts earn over in-party praise posts is less than half the extra engagement seen among users on an engagement-ranked feed.

## Why it is plausible

- The edge exists in share counts for US politicians ([[rathje-2021-outgroup-animosity]], [[yu-2024-partisanship-social-media]]).
- Typical users do not report the matching preference. In three experiments with 609 US partisans, people said they would rather share posts favouring their own party ([[kasper-2025-ingroup-outgroup-sharing]]). Given a choice of what to view, participants did not pick moral-emotional content ([[rebasso-2026-moral-content-selection]]).
- On Twitter, ranking raised hostile out-group posts, and users did not prefer the political tweets it selected ([[milli-2025-engagement-divisive-content]]). More views mean more total likes and shares, even at a constant rate per view.
- The edge is not fixed. In-group solidarity led after party crises ([[marks-2025-ingroup-solidarity-crises]]), and a Spanish study found the reverse pattern at community level ([[martin-gutierrez-2024-in-party-love]]).
- Cards: [[engagement-ranking]] (contested) supplies the amplifier; [[moral-outrage]] (contested) says outrage grows where an audience rewards it; [[ingroup-and-outgroup]] (solid) says bias is mostly help for one's own side, not harm to the other.

No source in the library measures engagement with attack and praise posts under a time-ordered feed against an engagement-ranked one. [[milli-2025-engagement-divisive-content]] compares what ranking selects with what users say they prefer, not with what they engage with (searched 2026-12-13: library/ for chronological and time-ordered feeds; hits guess-2023-feed-algorithms, huszar-2022-algorithmic-amplification-politics, milli-2025, piccardi-2025-feed-reranking, thorp-2024-context-matters and bagchi-2024-algorithms-curb-misinformation, none splitting engagement by post type across feed arms). The ledger files [[us-elite-outparty-posts-draw-more-engagement]] and [[moral-outgroup-content-spreads-further]] both name this as an open test.

## What would count against it

- The per-view engagement rate for attack posts is higher than for praise posts in both arms, by a similar margin. Then the edge is a user preference, and ranking only scales it.
- The edge is spread evenly across users, not concentrated in a small share of accounts.

## Proposed test

- **Design:** preregistered field experiment. Random assignment to a time-ordered or an engagement-ranked feed, set by a browser extension or by the platform's own feed switch with compliance logged.
- **Sample:** at least 2,000 active US users who follow political accounts.
- **Duration:** 8 weeks.
- **Data:** every post shown, scored as out-party attack, in-party praise or other by a classifier validated against human coders. Every like, reply and share by participants.
- **Measures:** (1) impressions per post type; (2) engagement per impression per post type; (3) share of all attack-post engagement produced by the most active 10% of participants.
- **Confirms:** both hold. (a) The ranked arm shows a positive attack edge in total engagement (attack minus praise), and the edge in the time-ordered arm is less than half of it. (b) The most active 10% of participants produce more than half of all attack-post engagement (measure 3).
- **Refutes:** every other result: (a) fails, including a ranked-arm edge of zero or below, or (b) fails. Reported, not decisive: an equal per-impression edge across arms shows a user preference that ranking only scales.
- **Feasibility:** the tools exist in [[milli-2025-engagement-divisive-content]] and [[piccardi-2025-feed-reranking]].

## Rival explanations

- **Independent people responding to the same signal.** Attack posts cluster around scandals and news shocks. Interest in the event, not the hostile wording, may draw the engagement.
- **Selection, not influence.** Users who follow politicians are already the partisan minority. Their behaviour says little about typical users.
- **Supply, not demand.** Politicians may write their attack posts with more care.
- **Audience composition.** Attack posts may reach out-party users who reply in anger. Replies then count as engagement without showing approval.

## Current grade

`hypothesis`. Searched for a direct test on 2026-12-13 at OpenAlex (chronological feed with out-group animosity and engagement; engagement-based ranking with out-party hostility). Closest, with no note: Gauthier and colleagues 2026 (doi 10.1038/s41586-026-10098-2, abstract read at OpenAlex) put active US users of X at random on a time-ordered or a ranked feed for seven weeks in 2023; the ranked feed raised engagement, but the abstract does not split engagement by attack and praise posts. Whether the full paper does was not checked; if it does, it is a direct test and this file must be re-scoped. The observed edge itself is graded in [[us-elite-outparty-posts-draw-more-engagement]] (contested). Its cause is ungraded. The wider claim [[identity-first-sorting-by-feeds]] is a separate ledger hypothesis about sorting of people, not engagement per post.
