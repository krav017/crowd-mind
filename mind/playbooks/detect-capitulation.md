---
id: detect-capitulation
type: playbook
title: "Detect capitulation"
status: draft
author_agent: theorist
reviewer_agent:
last_checked: 2026-12-13
---
# Detect capitulation

## When to use

Use this during or after a steep decline, when you must judge whether selling is now driven by forced and exhausted holders and not by new information. "Capitulation" is a trader's term. The map has no card for it and the ledger has no claim. Treat the concept as a `hypothesis`. Proposed test: define a climax day in advance by volume, breadth and forced-flow data, then count over many declines how often such days fell near the low.

The output describes who is selling and why, with a probability. It is not a call that the low is in. It is not an instruction to buy or sell.

## Inputs needed

- Price and volume through the decline, with times.
- Dated news flow for the asset and the wider market.
- Leverage and forced-flow data: margin calls, fund redemptions, liquidations, collateral rules.
- Cross-asset behaviour: did unrelated assets fall together?
- Liquidity measures: spreads, depth, gaps between trades.
- Sentiment measures, each with its own history.
- A reference class of past steep declines, including ones that kept falling.

## Steps

1. **Start with the base rate.** In past declines this deep, how often did a climax-like day mark the low? No card gives that number. Write "unknown" unless you have counted it yourself.
2. **Check the news.** If fresh bad information is still arriving, independent sellers responding to the same signal is the default reading.
3. **Identify forced sellers.** Who must sell whatever they believe? See [[forced-selling]] (`contested`). It is strongest when holders are leveraged, similar and funded by the same lenders. It is weak for unlevered funds in large, liquid stocks. A manager who chooses to sell on bad news is not a forced seller.
4. **Check the buyers.** A fall can feed on itself when those who normally absorb selling lose the capital or the will ([[liquidity-cascades]], `contested`). The loop is strongest when stress is broad. A fast crash is not proof of a funding loop.
5. **Check indiscriminate selling.** Are strong and weak assets falling together? That fits constraint-driven sales. It also fits one piece of bad news hitting everything.
6. **Check who is herding.** Institutional sell herds are far stronger in corporate bonds than in shares, most of all in small, illiquid, speculative-grade issues ([[institutional-herding]], `contested`).
7. **Check the long-term holders.** Losses may weigh more than equal gains. The direction is `solid` in the ledger ([[loss-aversion]]). The size is disputed, so the card [[loss-aversion-model]] is `contested`. Neither file tests the trader's story that holders "give up late". Treat that story as untested.
8. **Check the story and the mood.** Shared fear usually produces avoidance and protective action, not wild flight ([[collective-fear]], `contested`). Read sentiment only against its own history ([[sentiment-measures]], `contested`).
9. **Ask what remains to be forced.** If large leveraged or crowded positions remain, more forced waves are possible ([[positioning-and-crowding]], `contested`).
10. **Ask who can step in.** A discount lasts until fresh capital arrives. Arbitrage capital can be scarce exactly when gaps are widest ([[limits-to-arbitrage]], `contested`).
11. **Build the rivals.** Fundamentals: the asset may truly be worth less. Common information: every holder saw the same bad news. Selection: "climax" days are noticed only in declines that later ended, and absorbed shocks are never written up. One large order: a big sale in a thin market needs no cascade.
12. **State a probability and a horizon.** Use [[05-forecasting-protocol]]. Give two separate numbers: the chance that forced selling is under way, and the chance that the decline is over.

## Checks

- Forced selling is shown by data on leverage, redemptions or liquidations. It is not inferred from the size of the fall. The [[forced-selling]] card records a sharp fall in which app users added to holdings.
- At least one past decline with a false climax was reviewed.
- Cross-asset evidence was examined.
- The fundamentals rival was stated in its strongest form.
- "Forced selling is occurring" is kept apart from "the decline is over".
- Each mechanism carries its grade. No sentence tells the reader what to trade.

## Common errors

- **Calling it panic.** Sellers meeting a margin call follow a rule. The crowd with a primitive group mind is `dead` ([[the-group-mind]], [[le-bon-group-mind]]). Runs can be sensible copying under uncertainty, a boundary noted in [[panic-myth]] (`contested`).
- **Hindsight.** Lows are easy to mark on an old chart. See [[07-failure-modes]].
- **One-signal calls.** A volume spike alone is weak evidence.
- **Expecting a reversal as proof.** The main critique in [[forced-selling]] found only a very small decline after outflows and no later reversal, once the standard measure was cleaned.
- **Reading mood from headlines.** One study in [[sentiment-measures]] found that pessimistic newspaper columns were followed by falls that then reversed. That is one measure in one period.

## Worked example

United States corporate bonds in the financial crisis, as described in [[institutional-herding]].

Step 2: the period was a financial crisis, so bad news was arriving. Common information explains part of the selling, and no card says how much.

Steps 3 and 6: institutions sold the same bonds in the same direction. Sell herds were concentrated in speculative-grade and illiquid issues. The card says price distortion from sell herding was worst in that period.

Step 4: these are thin assets with few outside buyers. That is the setting where [[forced-selling]] and [[liquidity-cascades]] predict the largest discounts. The cards hold no data study of leveraged holders facing margin calls, so the forced share is inferred, not measured.

The outcome supports the concept in part. Sell herds were followed by large price drops that later reversed. Buy herds in the same market did not reverse. News about value should not reverse, so the pattern fits temporary price pressure.

Step 11, rivals. Common information: funds receive the same news and ratings, which the card calls the known weak point of every herding measure. Selection: funds with the same style or mandate hold the same bonds and sell them together. Client flows: outflows force funds to sell, so the clients herd, not the managers.

Now the contrast. The Flash Crash of 6 May 2010, in [[liquidity-cascades]], looked like a climax on the chart. Audit data traced it to one large automated sell program. The most active intermediaries traded as they had before. The selling pressure was large and temporary, and no funding loop was shown.

Lesson: the checks can show that constrained, same-direction selling was likely. The reversal was visible only afterwards. An honest note at the time would give a high probability to pressure-driven selling and a much lower one to any single day being the low.
