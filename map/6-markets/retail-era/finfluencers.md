---
id: finfluencers
type: model-card
title: Finfluencers
branch: 6
grade: contested
sources: [kakhbod-2023-finfluencers, cookson-2023-echo-chambers, chen-2014-stock-opinions-social-media, bradley-2024-wallstreetbets-research, pedersen-2022-game-on, bakshy-2011-everyones-influencer, cha-2010-million-follower-fallacy]
related: [homophily, echo-chambers, source-credibility, prestige-bias, parasocial-bonds, social-proof, network-degree-and-hubs, epistemic-vigilance, wisdom-of-crowds, retail-herding, attention-driven-trading, meme-stocks, trading-apps, crypto-cycles, engagement-ranking]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-13
glossary:
  finfluencer: A person who gives investment opinions to a large social media audience.
  negative skill: Advice that is followed by returns below the benchmark more often than chance would give.
  abnormal return: A return minus the return expected from a benchmark.
  selective exposure: Choosing to see sources that agree with a view already held.
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Opened all seven source notes; all verified: true after this batch. Re-fetched the Kakhbod abstract on EconPapers and the Cookson and Chen abstracts on OpenAlex: 28%, 2.6%, 16%, 56%, -2.3%, 400,000 users, five times, 62 and 24 messages over 50 days all match."
    - "Grade contested stands: the central study is an unreviewed working paper on one platform with no replication; Chen 2014 and Bradley 2024 point the other way; related ledger claims are contested."
    - "No retraction flags. Counter-evidence is fair and the contrarian result is explicitly not advice. Four rivals, ten sections, usable diagnostics. Detection items only for undisclosed promotion."
  fixes:
    - "Mechanism step 3 stated an unsourced fact about small investors and shorting; reworded as an explicit assumption."
---
## Claim
In financial social media, audience size does not track accuracy and may run against it, because followers choose voices that match their optimism and platforms reward engagement, not results.

## Mechanism
1. An investor holds a position and wants to feel right about it.
2. The investor follows accounts that agree (see [[homophily]], [[echo-chambers]]).
3. Small investors who hold shares and do not short have more use for bullish voices than bearish ones. This step is an assumption; no source here measures it.
4. Confident, optimistic accounts gain followers. Follower count then works as a cue of competence (see [[social-proof]], [[prestige-bias]]).
5. Nobody scores the advice. Followers rarely track outcomes, so poor records are not punished (see [[epistemic-vigilance]]).
6. Advice from large accounts moves retail orders and follower beliefs. Followers become too optimistic.
7. Prices move with the flow and later drift back. Followers bear the loss.

## Boundary conditions
- Applies to personality-led advice with large followings. It does not apply to pooled written analysis from many contributors.
- Strongest where followers already hold the asset and trade on their beliefs.
- Weakens where track records are public and easy to check.
- Information value can vanish when a community becomes famous.
- The central study covers one platform and is a working paper.

## Evidence
- [[kakhbod-2023-finfluencers]]: tweet-level data, advice scored against later abnormal returns. 28% of influencers were skilled, with monthly abnormal returns of 2.6%. 16% were unskilled. 56% had negative skill, with -2.3% a month. Negatively skilled accounts had more followers and more effect on retail trading. Working paper. The shares depend on the statistical model. Returns are before costs.
- [[cookson-2023-echo-chambers]]: about 400,000 StockTwits users. A bull is five times more likely than a bear to follow a user bullish on the same stock. Over 50 days, bulls see 62 more bullish and 24 fewer bearish messages than bears. Beliefs formed this way go with lower later returns.
- [[pedersen-2022-game-on]]: theory. In a network of naive learners, the views of stubborn nodes come to dominate.
- [[bakshy-2011-everyones-influencer]] and [[cha-2010-million-follower-fallacy]]: outside finance, large accounts produce large cascades on average, but follower count alone says little about who moves others, and no single account is a reliable trigger.

Each finance study stands alone. None is a replication, a meta-analysis or a large preregistered study. The ledger grades [[influencers-start-cascades]] and [[retail-attention-herds-predict-poor-returns]] as contested. This card is graded contested.

## Best counter-evidence
[[chen-2014-stock-opinions-social-media]] measured the tone of articles and reader comments on a large United States investor platform. Both predicted later stock returns and earnings surprises. Predicting earnings points to real information, not only price pressure. [[bradley-2024-wallstreetbets-research]] found that research posts on Wallstreetbets predicted returns and cash-flow news before the GameStop squeeze. Kakhbod and colleagues also find that more than a quarter of influencers are skilled. The fair reading: skill exists online, and popularity is a poor guide to where it sits.

## Rival explanations
- Selection, not influence. Followers were already optimistic and would have bought anyway. The influencer is a mirror. The echo-chamber study shows selective following but cannot show that exposure caused the losses.
- Independent people responding to the same signal. Influencers and followers both react to the same news or price move.
- Chasing, not leading. Influencers post about stocks that have already risen. Reversal after their posts is the ordinary attention pattern in [[attention-driven-trading]].
- Model artefact. With many accounts and short records, luck can pass for negative skill.

## Real example
Reddit's Wallstreetbets around January 2021. Before the GameStop squeeze, research posts on the forum predicted returns, and retail trades after a post were informative. After the squeeze made the forum famous, both stopped. A larger share of posts pushed price pressure and attention-grabbing stocks.

## How to use it
- Trading: treat follower count as a measure of reach, not skill. A heavily promoted name carries a higher probability of crowded, optimistic retail positioning. Weigh sources by scored track record.
- Marketing: reach and persuasion are different things. Many ordinary voices with real experience of a product are often a more reliable seed than one star. Paid promotion must be disclosed, and claims must rest on real results.
- Sales: a client who quotes an influencer is often seeking agreement. Ask what evidence would change the view.
- Detection: undisclosed payment, price targets without analysis, urgency and deleted past calls mark promotion.
- No instruction to buy or sell follows from this card, including the contrarian result in the source.

## How it fails or backfires
- Dismissing all online analysis throws away the skilled minority and the informative forums.
- Betting against popular accounts as a rule. The result is one working paper, before costs, on one platform.
- Brands that hire reach without checking record inherit the influencer's failures.

## Diagnostic questions
1. Is there a scored, public record of this account's past calls?
2. Did the audience already hold the asset before following?
3. Does the account ever post bearish or losing calls?
4. Is the content analysis of cash flows, or confidence and price pressure?
5. Did the post come before the price move or after it?
6. Is payment or a holding disclosed?
