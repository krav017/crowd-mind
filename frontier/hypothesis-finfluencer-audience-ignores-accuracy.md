---
id: hypothesis-finfluencer-audience-ignores-accuracy
type: note
title: "Hypothesis: finfluencer audiences grow with bullish tone, not with past accuracy"
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-13
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Opened all cited notes, cards and claims: kakhbod-2023, cookson-2023, finfluencers, source-credibility, prestige-bias, engagement-ranking and influencers-start-cascades; grades beside links match (all contested). Abstracts re-fetched: kakhbod-2023 at EconPapers (28%, 16%, 56%; antiskilled have more followers than skilled), cookson-2023 at OpenAlex (400,000 users; five times). Both match."
    - "Fixed in place: the card logic credited source-credibility with reading follower count as competence; the card says only that perceived expertise gives a modest edge, and prestige-bias is now stated as the card states it. Refutation rule now also covers tone failing to predict growth, which the hypothesis needs."
    - "Counter-evidence added: Dim 2025 (JFQA, doi 10.1017/S0022109024000930, abstract read at OpenAlex) finds a majority of social-media analysts skilled. It does not measure followers, so it disputes the premise, not the hypothesis. Needs a note."
    - "Absence check: no direct test found; the search is now named in Current grade. Plausible, falsifiable, with an equivalence-style confirmation and a stated refutation. No trading advice, no close wording."
---

Part of [[frontier-retail-investors-and-social-finance]].

## Hypothesis

Among accounts that post public stock calls, follower growth over the next 3 months rises with the share of bullish calls and does not rise with the accuracy of the account's earlier calls.

## Why it is plausible

- One working paper on one platform classed 56% of financial influencers as negatively skilled and found that this group had more followers and more effect on retail trading than the skilled 28%. It also found their advice made followers too optimistic most of the time ([[kakhbod-2023-finfluencers]]). The skill split is disputed: a peer-reviewed study of non-professional social-media analysts found 56% skilled and 44% negative, but did not measure followers (Dim 2025, doi 10.1017/S0022109024000930, abstract read at OpenAlex; no note yet).
- On an investor network, a self-declared bull was five times more likely than a bear to follow a user bullish on the same stock ([[cookson-2023-echo-chambers]]). If most retail users are long, bullish voices collect followers.
- Card logic: [[finfluencers]] (contested) states that reach and accuracy come apart. [[prestige-bias]] (contested) says that when skill is hidden, people copy those who already draw attention. [[source-credibility]] (contested) gives a modest, conditional edge to senders seen as expert. [[engagement-ranking]] (contested) rewards posts that draw reactions, not posts that prove right.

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
- **Refutes:** accuracy predicts growth at least as well as tone, tone does not predict growth, or tone predicts growth only in rising markets.
- **Feasibility:** all inputs are public. Follower histories must be collected forward, so the study needs about 15 months from start to result, or a year if archived counts exist.

## Rival explanations

- **Independent people responding to the same signal.** A rising market makes bullish accounts look right and draws new users to the platform at the same time. Growth and tone then share a cause. The falling-market check addresses this.
- **Selection, not influence.** Optimists choose optimistic accounts and would have bought anyway. Audience growth then measures matching, not persuasion. This test cannot separate the two.
- **Platform ranking.** The feed may promote frequent or emotional posts. Tone would then be a proxy for what the ranking rewards.

## Current grade

`hypothesis`. No ledger claim grades it. The related claim [[influencers-start-cascades]] is `contested`. Use: discount audience size as proof of skill.

Searched for a direct test on 2026-12-13: OpenAlex (finfluencer, follower growth with accuracy, StockTwits followers and skill) and web searches. None relates follower growth to both the tone and the past accuracy of calls. Related but indirect: the cross-section of followers and skill in [[kakhbod-2023-finfluencers]], the skill shares in Dim 2025, and a 2026 SSRN review of Indian finfluencers (Tomar, doi 10.2139/ssrn.6951058) that restates the Kakhbod result and adds no test.
