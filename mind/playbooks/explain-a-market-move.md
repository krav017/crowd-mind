---
id: explain-a-market-move
type: playbook
title: "Explain a market move"
status: draft
author_agent: theorist
reviewer_agent:
last_checked: 2026-12-13
---
# Explain a market move

## When to use

Use this when a price moved sharply and someone asks whether a crowd did it. The playbook separates four causes: new information, forced trading, herding and noise. It describes mechanisms and probabilities. It gives no instruction to buy or sell.

## Inputs needed

- The price and volume path, with times.
- A dated list of public news about the asset, its sector and the wider market.
- The move in comparable assets over the same window.
- Positioning data where it exists: short interest, leverage, options activity, fund flows.
- Who traded: retail, institutions, market makers, if any source reports it.
- Attention measures: search interest, forum activity, press volume, with times.

## Steps

1. **Restate the move.** Size, speed, window and volume. Separate the tape from the commentary about it.
2. **Check for news first.** Did public information arrive before the move? If yes, many independent traders responding to the same signal is the default explanation.
3. **Check the comparables.** If the whole sector or market moved the same way, the cause is probably common. If one asset moved alone, look closer.
4. **Check for forced actors.** Margin calls, short covering, redemptions, option hedging and index changes make people trade whatever they believe. Forced flows need no psychology.
5. **Check the order of attention and price.** Did attention rise before the price or after it? Attention that follows price suggests people chasing the move.
6. **Check for herding proper.** Rational people can follow others on thin information, and such cascades are fragile (`solid`). Ask whether traders could see each other's choices and whether a small piece of public information reversed the move.
7. **Check who herded.** Crowded retail buying driven by attention has been followed by poor returns in one large study of app users (`solid`, one platform and period). Institutional herding has a different driver: career risk and the safety of the consensus (not yet graded in the ledger; hold as `contested`).
8. **Check for a feedback loop.** Did the rising price itself recruit buyers, whose buying raised the price? Name the link at each step. Loss aversion (`solid`) can add a loop on the way down, as holders react more to losses than to equal gains.
9. **Build the rivals.** Use [[tell-herding-from-common-information]] and [[04-rival-explanations]]. Include selection: the traders in this asset may be an unusual group who would act alike without any influence.
10. **Weigh and answer.** Assign rough shares to information, forced flow, herding and noise. Give a confidence level and what would change it. Use [[05-forecasting-protocol]] for any forward claim.

## Checks

- Every candidate cause has a timestamp that precedes the part of the move it explains.
- The news search covered the sector and the macro calendar, not only the company.
- Forced-flow evidence comes from positioning data, not from a guess.
- The write-up contains an explicit "noise" share. Some moves have no findable cause.
- No sentence tells the reader what to trade.

## Common errors

- **Reading the headline backwards.** Press reports attach a reason to every move after the fact. That is narrative, not cause. See [[07-failure-modes]].
- **Calling common information herding.** Similar trades after the same news need no imitation.
- **Missing mechanics.** A squeeze looks like mania on a chart. The difference is in positioning.
- **Assuming the crowd is retail.** Professionals herd too, for different reasons.
- **Hindsight on reversals.** A move that later reversed was not therefore irrational when it happened.

## Worked example

GameStop, January 2021, in general terms. The share price of a struggling video game retailer rose many times over within weeks, then fell back sharply.

Step 2: no company news matched the scale of the move. Step 3: a handful of other heavily shorted shares rose in the same days, while the wider market did not. So the cause was specific to a group of assets with a shared feature.

Step 4: the shared feature was very heavy short selling. As the price rose, short sellers faced losses and bought shares to close. Options activity added hedging purchases by dealers. These are forced flows.

Step 5 and 6: a large public forum showed members' positions and gains to each other. Attention rose with the price and then ahead of it. Choices were visible, the group had a shared identity and a shared opponent. That fits herding with identity, on top of the mechanics.

Step 8: the loop is nameable. Price rise, forced covering, further rise, press coverage, new buyers. The loop weakened when several brokers restricted buying.

Step 9, rivals. Common information: the short interest figures were public, so independent traders could each have spotted the same squeeze setup. Selection: forum members were already risk-seeking traders. Both have support.

Answer: forced covering and dealer hedging explain much of the size. Coordinated attention explains the trigger and the persistence. Confidence is moderate. Trade-level data showing that institutions supplied most of the buying would shift weight away from the retail crowd.
