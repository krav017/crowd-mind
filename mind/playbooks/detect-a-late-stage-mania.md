---
id: detect-a-late-stage-mania
type: playbook
title: "Detect a late-stage mania"
status: draft
author_agent: theorist
reviewer_agent:
last_checked: 2026-12-13
---
# Detect a late-stage mania

## When to use

Use this when an asset class has risen for a long time and you must judge whether crowd dynamics now carry the price. The output is a probability that the episode is in a late, fragile stage. It is not a timing call and not an instruction to buy or sell.

Know the limits before you start. Whether bubbles can be identified before they burst is `contested` ([[bubbles-are-identifiable-in-advance]]). Raised risk can be flagged; the date cannot, and even the raised risk is disputed. The stage model in [[minsky-kindleberger-anatomy]] (`contested`) is a description applied after the event. No source in the library tests the sequence itself. Use it as a checklist, not a law.

## Inputs needed

- A long price history and a valuation measure suited to the asset.
- The story told about the asset, and how it changed over time.
- Who buys now versus a year ago: new accounts, retail share, first-time participants.
- Credit and leverage: margin debt, borrowing against the asset, derivatives use.
- Supply response: new issues, new listings, new funds.
- Attention and sentiment series, each with its own history.
- A reference class of similar past rises, including those that did not crash.

## Steps

1. **Start with the base rate.** Of past rises this steep, how many ended in a large fall, and over what window? Use [[05-forecasting-protocol]]. The stage-model card states that most price booms do not crash.
2. **Name the displacement.** What real change started the rise? The model begins with a new opportunity, so a true story is the normal case.
3. **Track the story.** Has it moved from "this is improving" to "the old measures no longer apply"? Stories matter most where facts are ambiguous and feedback is slow ([[narrative-economics]], `contested`). A rise in mentions of a word is not a narrative.
4. **Check credit.** The model needs credit: a boom paid for with cash can fall without a wider crisis ([[minsky-kindleberger-anatomy]]). Leverage also creates future forced sellers ([[forced-selling]], `contested`).
5. **Check the marginal buyer.** Look for a shift to new, inexperienced buyers who all pick the same few names ([[attention-driven-trading]], [[retail-herding]], [[trading-apps]], all `contested`).
6. **Check the price and belief loop.** Does the rising price serve as the main evidence for the story? See [[market-reflexivity]] (`contested`). The loop needs a channel from price to fundamentals, such as collateral lending or share issuance. In assets with no earnings anchor, buyers may treat price as proof of adoption ([[crypto-cycles]], `contested`).
7. **Check supply.** The ledger records that share issuance, volatility and turnover add information after a sharp run-up. That sits inside a `contested` claim ([[bubbles-are-identifiable-in-advance]]).
8. **Check positioning.** Many similar, leveraged holders carry exit risk, but crowding alone has mixed evidence as a crash predictor ([[positioning-and-crowding]], `contested`).
9. **Check sentiment against its own history.** High readings tend to precede low returns, mostly in stocks that are hard to value and hard to arbitrage ([[sentiment-measures]], `contested`; [[investor-sentiment-predicts-returns]], `contested`). A measure can drift or flip sign between periods.
10. **Check the sceptics.** Can informed traders lean against the price, or is it too costly and risky ([[limits-to-arbitrage]], `contested`)? Their absence explains why a gap lasts. It does not show a gap exists.
11. **Do not score mood directly.** Shared joy as a cause is a `hypothesis` ([[collective-euphoria]]). No study has measured it and shown that it changes collective behaviour. Proposed test: measure shared positive emotion among buyers before the price moves, then check whether it predicts buying after past returns are controlled.
12. **Build the rivals.** Fundamentals: the rise may be earned by real growth or adoption. Common information: buyers each respond to the same good news. Selection: you are studying this asset because it rose.
13. **State a probability and a horizon.** Count the checks that fired. Adjust the base rate modestly. Log the forecast with a resolve date.

## Checks

- A base rate was written down before any case detail was scored.
- At least one similar past rise that did not crash was examined.
- Each fired signal has a dated observation behind it, not a feeling.
- Credit and supply evidence come from published data.
- The fundamentals rival was argued in its strongest form.
- Every signal is reported with its `contested` grade. The output is a probability with a horizon and no trade instruction.

## Common errors

- **Hindsight.** Past manias look obvious because we know the ending. The case histories sample on crashes. See [[07-failure-modes]].
- **Calling the top.** No source in the library gives a timing rule.
- **Leaning on legend.** Tulip mania as national ruin is `dead` ([[tulip-mania-as-economic-catastrophe]]). Do not use it as a reference case.
- **Counting anecdotes.** One stranger with a stock tip is a story, not a measure.
- **Treating sentiment as sufficient.** Enthusiasm without credit or new supply is a weaker signal.
- **Mind-reading the crowd.** "Greed" explains nothing. Name the loop and who will be forced to act.

## Worked example

United States technology shares, 1998 to 2000, as described in [[positioning-and-crowding]], [[market-reflexivity]] and [[collective-euphoria]].

Step 1: the base rate was low then as now. The ledger records that a boom raises crash risk only slightly in a count across world markets.

Step 2: the displacement is assumed to be real. No card measures it, so it is not scored.

Step 9: a valuation warning existed years early. In 1996 the chairman of the Federal Reserve spoke of "irrational exuberance". The market peak came in 2000. Valuation said nothing about timing.

Steps 8 and 10: the informed money did not fight the rise. A study of hedge fund holdings found the funds heavily invested in technology stocks. They captured the rise and cut holdings of individual stocks shortly before those stocks fell. Skilled holders were crowded in, and many got out. Funds that timed it badly and closed may be missing from the data.

Step 6: the [[market-reflexivity]] card reads this as informed money joining the trend. It is one episode.

Step 12, rivals. Fundamentals: whether mood or fundamentals drove prices is, in the words of the [[collective-euphoria]] card, the open question. Selection: this episode is studied because it crashed. Explosive price behaviour was dated to the mid-1990s, but only after the event.

Answer for an analyst at the time: several checks fired, so the probability of a large fall over a multi-year horizon deserved to sit above the base rate. That analyst could have held the view for years and been wrong on timing. The gap between flagging risk and dating the fall is the main lesson, and it is why the parent claim stays `contested`.
