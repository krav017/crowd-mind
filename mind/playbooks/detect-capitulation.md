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

Use this during or after a steep decline, when you need to judge whether selling is now driven by forced and exhausted holders rather than by new information. "Capitulation" is a trader's term, not a tested construct. Treat the whole concept as a `hypothesis` until the ledger grades it. The output is a description of who is selling and why, with a probability. It is not a call that the low is in, and not an instruction to buy or sell.

## Inputs needed

- Price and volume through the decline, with times.
- Dated news flow for the asset and the wider market.
- Leverage and forced-flow data: margin calls, fund redemptions, liquidations, collateral rules.
- Cross-asset behaviour: did unrelated assets fall together?
- Liquidity measures: spreads, depth, gaps between trades.
- Sentiment measures and survey data, with their history.
- A reference class of past steep declines, including ones that kept falling.

## Steps

1. **Start with the base rate.** In past declines of this depth, how often did a day that looked like a climax mark the low? Often it did not. Write the number or write "unknown".
2. **Check the news.** Is fresh bad information still arriving? If yes, independent sellers responding to the same signal is the default reading.
3. **Identify forced sellers.** Who must sell regardless of belief? Leveraged holders facing margin calls, funds meeting redemptions, institutions hitting risk limits.
4. **Check indiscriminate selling.** Are good and bad assets falling together? Are normally safe assets being sold to raise cash? Forced sellers sell what they can, not what they want.
5. **Check volume and speed.** Look for a spike in volume with a fast fall, compared with the earlier, slower part of the decline.
6. **Check liquidity.** Wide spreads, thin order books and price gaps mean buyers have stepped back. A small sale then moves price a lot.
7. **Check the holders who held.** Are long-term holders now selling? Loss aversion (`solid`) predicts people hold losers too long, then give up late.
8. **Check the story.** Has it turned from "temporary setback" to "this will never recover"? Are former advocates recanting in public?
9. **Check sentiment against its own history.** Extreme readings matter only relative to past extremes of the same measure.
10. **Ask what remains to be forced.** Is leverage now low or still high? If large leveraged positions remain, more forced selling is possible.
11. **Build the rivals.** Fundamentals: the asset may truly be worth less. Common information: everyone saw the same bad news. Selection: you notice "climax" days only in declines that later ended.
12. **State a probability and a horizon.** Use [[05-forecasting-protocol]]. Say what would raise or lower it.

## Checks

- Forced selling is shown by data on leverage, redemptions or liquidations, not inferred from the size of the fall.
- At least one past decline with a false climax was reviewed.
- Cross-asset evidence was examined.
- The fundamentals rival was stated in its strongest form.
- The write-up separates "forced selling is occurring" from "the decline is over". The first can be true without the second.
- No sentence tells the reader what to trade.

## Common errors

- **Calling it panic.** Sellers meeting a margin call are following a rule, not losing their minds. The idea of a crowd with a primitive group mind is `dead`.
- **Hindsight.** Lows are easy to mark on an old chart. See [[07-failure-modes]].
- **One-signal calls.** A volume spike alone is weak evidence.
- **Ignoring remaining leverage.** Declines can have several forced waves.
- **Assuming symmetry with manias.** Falls are faster because forced selling has deadlines. Buying rarely does.
- **Reading mood from headlines.** Press tone follows price.

## Worked example

Global markets in the autumn of 2008, in general terms.

Step 2: bad news was real and continuing. A major investment bank had failed and credit markets were strained. So the common-information reading explains a large part of the fall.

Step 3: forced sellers were well documented. Leveraged funds faced margin calls. Investors withdrew money from funds, which had to sell to pay them. Lenders demanded more collateral.

Step 4: selling was indiscriminate. Assets with little link to housing or banking fell alongside those at the centre of the crisis. Holders sold what was liquid. Step 6: spreads widened and normal buyers stepped back in many markets.

Step 8: the story moved from a contained housing problem to talk of the whole financial system failing.

Step 10 is the instructive part. Several days that autumn showed climax features: very high volume, steep falls, extreme sentiment readings. Yet leverage in the system was still being unwound, and broad share indices went lower months afterwards.

Step 11, rivals. Fundamentals: earnings and credit did deteriorate severely, so much of the fall was justified. Selection: the days later remembered as "capitulation" were picked with knowledge of what followed.

Lesson: the checks correctly identified forced, indiscriminate selling. They did not identify the end of the decline. An honest write-up at the time would have said forced selling was very likely under way, and given a far lower probability that any single day was the low.
