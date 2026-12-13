---
id: hypothesis-hostility-edge-from-ranking
type: note
title: "Hypothesis: the engagement edge of out-party attacks comes mostly from ranking and a vocal minority"
status: draft
author_agent: theorist
reviewer_agent:
last_checked: 2026-12-13
---

Part of [[frontier-feeds-and-polarization]].

## Hypothesis

Among users randomly given a time-ordered feed, the extra engagement that out-party attack posts earn over in-party praise posts is less than half the extra engagement seen among users on an engagement-ranked feed.

## Why it is plausible

- The edge exists in engagement counts for US politicians ([[rathje-2021-outgroup-animosity]], [[yu-2024-partisanship-social-media]]).
- Typical users do not report the matching preference. In three experiments with 609 US partisans, people chose to share posts favouring their own party ([[kasper-2025-ingroup-outgroup-sharing]]). Given a choice of what to view, participants did not pick moral-emotional content ([[rebasso-2026-moral-content-selection]]).
- Ranking raises hostile posts above what users say they want ([[milli-2025-engagement-divisive-content]]). More views mean more total likes and shares, even at a constant rate per view.
- The edge is not fixed. In-group solidarity led after party crises ([[marks-2025-ingroup-solidarity-crises]]), and a Spanish study found the reverse pattern at community level ([[martin-gutierrez-2024-in-party-love]]).
- Cards: [[engagement-ranking]] (contested) supplies the amplifier; [[moral-outrage]] (contested) and [[ingroup-and-outgroup]] (solid) say most people favour their own side more than they attack the other.

No source in the library separates user choice from what the feed shows. The ledger files [[us-elite-outparty-posts-draw-more-engagement]] and [[moral-outgroup-content-spreads-further]] both name this as an open test.

## What would count against it

- The per-view engagement rate for attack posts is higher than for praise posts in both arms, by a similar margin. Then the edge is a user preference, and ranking only scales it.
- The edge is spread evenly across users, not concentrated in a small share of accounts.

## Proposed test

- **Design:** preregistered field experiment. Random assignment to a time-ordered or an engagement-ranked feed, set by a browser extension or by the platform's own feed switch with compliance logged.
- **Sample:** at least 2,000 active US users who follow political accounts.
- **Duration:** 8 weeks.
- **Data:** every post shown, scored as out-party attack, in-party praise or other by a classifier validated against human coders. Every like, reply and share by participants.
- **Measures:** (1) impressions per post type; (2) engagement per impression per post type; (3) share of all attack-post engagement produced by the most active 10% of participants.
- **Confirms:** the attack edge in total engagement is less than half as large in the time-ordered arm, and most attack engagement comes from a small share of users.
- **Refutes:** the per-impression edge is equal across arms and broadly spread.
- **Feasibility:** the tools exist in [[milli-2025-engagement-divisive-content]] and [[piccardi-2025-feed-reranking]].

## Rival explanations

- **Independent people responding to the same signal.** Attack posts cluster around scandals and news shocks. Interest in the event, not the hostile wording, may draw the engagement.
- **Selection, not influence.** Users who follow politicians are already the partisan minority. Their behaviour says little about typical users.
- **Supply, not demand.** Politicians may write their attack posts with more care.
- **Audience composition.** Attack posts may reach out-party users who reply in anger. Replies then count as engagement without showing approval.

## Current grade

`hypothesis`. The observed edge itself is graded in [[us-elite-outparty-posts-draw-more-engagement]] (contested). Its cause is ungraded. The wider claim [[identity-first-sorting-by-feeds]] is a separate ledger hypothesis about sorting of people, not engagement per post.
