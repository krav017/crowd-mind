---
id: hypothesis-finfluencer-audience-ignores-accuracy
type: note
title: "Hypothesis: finfluencer audiences grow with bullish tone, not with past accuracy"
status: draft
author_agent: theorist
reviewer_agent:
last_checked: 2026-12-13
---

Part of [[frontier-retail-investors-and-social-finance]].

## Hypothesis

Among accounts that post public stock calls, follower growth over the next 3 months rises with the share of bullish calls and does not rise with the accuracy of the account's earlier calls.

## Why it is plausible

- One working paper classed 56% of financial influencers as negatively skilled and found that this group had more followers and more effect on retail trading than the skilled 28% ([[kakhbod-2023-finfluencers]]).
- On an investor network, a self-declared bull was five times more likely than a bear to follow a user bullish on the same stock ([[cookson-2023-echo-chambers]]). If most retail users are long, bullish voices collect followers.
- Card logic: [[finfluencers]] (contested) states that reach and accuracy come apart. [[source-credibility]] (contested) and [[prestige-bias]] (contested) say audiences read follower count as a cue of competence. [[engagement-ranking]] (contested) rewards posts that draw reactions, not posts that prove right.

## What would count against it

- Accuracy predicts follower growth as strongly as tone does.
- The negative-skill finding fails on a second platform.
- Followers leave after wrong bullish calls at the same rate as after wrong bearish calls.

## Proposed test

- **Design:** preregistered panel study, observational, on a platform other than the one in the source paper.
- **Sample:** at least 2,000 public accounts with 1,000 or more followers that made at least 20 dated calls on named stocks in a 12-month window.
- **Data:** public posts, follower counts sampled weekly, daily stock returns.
- **Measures:** tone is the share of calls that are bullish. Accuracy is the share of calls followed by a 20-day abnormal return in the called direction. Outcome is follower growth over the following 3 months, with account size, posting rate and market return held fixed.
- **Confirms:** tone predicts growth; accuracy has a coefficient near zero with a tight interval; the result holds in both rising and falling market months.
- **Refutes:** accuracy predicts growth at least as well as tone, or tone predicts growth only in rising markets.
- **Feasibility:** all inputs are public. Follower histories must be collected forward, so the study needs about 15 months from start to result, or a year if archived counts exist.

## Rival explanations

- **Independent people responding to the same signal.** A rising market makes bullish accounts look right and draws new users to the platform at the same time. Growth and tone then share a cause. The falling-market check addresses this.
- **Selection, not influence.** Optimists choose optimistic accounts and would have bought anyway. Audience growth then measures matching, not persuasion. This test cannot separate the two.
- **Platform ranking.** The feed may promote frequent or emotional posts. Tone would then be a proxy for what the ranking rewards.

## Current grade

`hypothesis`. No ledger claim grades it. The related claim [[influencers-start-cascades]] is `contested`. Use: discount audience size as proof of skill.
