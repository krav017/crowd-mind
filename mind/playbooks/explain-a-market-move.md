---
id: explain-a-market-move
type: playbook
title: "Explain a market move"
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-26
skeptic_recheck_p8: {date: 2026-12-26, checked: "git diff ebc3b01: two body places changed (step 9; the Checks line on grades). Compared with ledger/claims/loss-aversion.md as it stands (contested since 2026-12-20, direction only) and the card loss-aversion-model (contested). 'One re-analysis puts balanced tasks near 1' compared with the walasek-2024-loss-aversion-meta note, Replication and critique (about 1.07 for equal-sized, unordered items, not significantly above 1). Checks line: the laboratory cascade claim is the one solid item the playbook names; lab-cascades-form-but-subjects-under-follow is graded solid in the ledger today. validate.py: no grade-label warning. wording_check --offline --cross: 0 prose hits.", verdict: pass}
theorist_fix_p8:
  date: '2026-12-26'
  agent: theorist
  triage:
  - 'work/fix-skeptic-ledger-handoffs.md, For the theorist: loss-aversion claim downgraded solid to contested on 2026-12-20'
  opened:
  - 'ledger/claims/loss-aversion.md read as it stands (grade contested, grade_history entry of 2026-12-20, status draft). Card loss-aversion-model read (contested).'
  changes:
  - 'Step 9: the direction of loss aversion is no longer called solid. Claim and card are both contested; the contrast between them is dropped.'
  - 'Checks: the line that listed the direction of loss aversion as one of two solid items now names the laboratory cascade claim alone.'
  status_change: 'verified to draft, reviewer_agent cleared; needs the skeptic recheck.'
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "every grade next to a link checked against the linked card or claim file; all match"
    - "fix: removed 'within weeks' from the worked example; the meme-stocks card gives no duration"
    - "no buy or sell instruction; only the two solid ledger claims are called solid"
---
# Explain a market move

## When to use

Use this when a price moved sharply and someone asks whether a crowd did it. The playbook separates four causes: new information, forced trading, herding and noise. It describes mechanisms and probabilities. It gives no instruction to buy or sell.

## Inputs needed

- The price and volume path, with times.
- A dated list of public news on the asset, its sector and the wider market.
- The move in comparable assets over the same window.
- Positioning data where it exists: short interest, share lending, leverage, options activity, fund flows.
- Who traded: retail, institutions, market makers, if any source reports it.
- Attention measures: search interest, forum activity, press volume, with times.

## Steps

1. **Restate the move.** Size, speed, window and volume.
2. **Check for news first.** If public information arrived before the move, independent traders responding to the same signal is the default explanation.
3. **Check the comparables.** If the sector or the whole market moved the same way, the cause is probably common. If one asset moved alone, look closer.
4. **Check for forced actors.** Margin calls, redemptions, recalled share loans and risk limits make people trade whatever they believe. See [[forced-selling]], [[liquidity-cascades]] and [[short-squeezes]] (all `contested`). The squeeze card warns that short interest alone says little; scarce lendable shares matter more.
5. **Check positioning.** Many similar, leveraged holders carry a hidden exit risk, but the evidence that crowding alone predicts crashes is mixed ([[positioning-and-crowding]], `contested`).
6. **Check the order of attention and price.** Individual investors buy what catches their attention ([[attention-driven-trading]], `contested`). Attention that follows price suggests people chasing the move.
7. **Check for a cascade.** People who see earlier choices but not earlier evidence can rationally copy ([[informational-cascades]], `contested`; [[rational-herding-and-fragile-cascades]], `contested`). The laboratory result is firmer: cascades form, but subjects follow less often than would pay ([[lab-cascades-form-but-subjects-under-follow]], `solid`). One limit matters here: a price that moves with the order flow removes the gain from copying, and two laboratories found little or no herding in priced markets.
8. **Check who herded.** Small investors trade the same stocks at the same time more than chance predicts ([[retail-herding]], `contested`). Crowded retail buying followed by poor returns is `contested` ([[retail-attention-herds-predict-poor-returns]]). Professionals have their own driver, career risk ([[reputational-herding]], `contested`), and the measured effect is modest ([[institutional-herding]], `contested`; [[institutional-herding-is-modest]], `contested`).
9. **Check for a loop.** Did the price rise itself recruit buyers? Name each link. See [[market-reflexivity]] and [[feedback-loops]] (both `contested`). On the way down, losses may weigh more than equal gains. Since 2026-12-20 even the direction is `contested` in the ledger ([[loss-aversion]]), and so is the card [[loss-aversion-model]]: the size is disputed, and one re-analysis puts balanced tasks near 1.
10. **Ask why the gap lasted.** Informed traders may be unable or unwilling to lean against the move ([[limits-to-arbitrage]], [[noise-traders]], both `contested`).
11. **Build the rivals.** Use [[tell-herding-from-common-information]] and [[04-rival-explanations]]. Include selection: these traders may be an unusual group who would act alike anyway.
12. **Weigh and answer.** Give rough shares to information, forced flow, herding and noise. Add confidence and what would change it. Use [[05-forecasting-protocol]] for any forward claim.

## Checks

- Every candidate cause has a timestamp that precedes the part of the move it explains.
- Forced-flow evidence comes from positioning data, not from a guess.
- The write-up contains an explicit "noise" share. Some moves have no findable cause.
- Each mechanism named carries its grade. None is called `solid` except the laboratory cascade claim. The direction of loss aversion was `solid` until 2026-12-20 and is `contested` now.
- No sentence tells the reader what to trade.

## Common errors

- **Reading the headline backwards.** Press reports attach a reason to every move after the fact. See [[narrative-economics]] (`contested`) and [[07-failure-modes]].
- **Assuming the crowd is retail, or that retail is noise.** Professionals herd too, and the [[noise-traders]] card notes that pooled retail order flow predicts returns in the right direction at short horizons.

## Worked example

GameStop, January 2021, as described in [[meme-stocks]] (`contested`). The share price surged.

Step 2: no card records company news of matching scale. The information share is marked uncertain, not zero.

Steps 4 and 5: the [[meme-stocks]] card says a crowded short position makes such a surge far sharper. Forced buying by short sellers is the mechanism in [[short-squeezes]]. That card's one base-rate study covers recall-driven squeezes only and finds them very unlikely outside the hardest-to-borrow stocks. The mechanical share is plausible; its size is not established.

Step 6: commitment on Reddit's Wallstreetbets rose first, and the price surged after.

Step 8: the committed users sat at the centre of the discussion, and identity language strengthened as the episode ran. The card reads this as a committed core plus a shared identity that kept holders in ([[committed-minorities]], [[social-identity-theory]], both `contested`).

Step 11, rivals. Common information: research posts on the forum predicted returns before the squeeze, per [[finfluencers]] (`contested`). So early buyers may each have acted on real analysis, with no imitation. Selection: forum members may already have been risk-seeking traders who would act alike anyway. No card measures that.

Answer: a committed online core and forced buying by short sellers are the leading joint account. Confidence is low to moderate. Every card involved is `contested`. Trade-level data showing who supplied the buying would change the weights most.
