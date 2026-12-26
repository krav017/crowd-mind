---
id: detect-capitulation
type: playbook
title: "Detect capitulation"
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-26
skeptic_mind_final_p8: {date: 2026-12-26, checked: "git diff 6cdd6ba: two body sentences changed (steps 3 and 6). Step 3 compared with the card forced-selling (Boundary conditions; Best counter-evidence: with the flow measure corrected, outflows are followed by a very small quarterly decline, and the library has no data study of leveraged holders facing margin calls; How to use it: the leveraged case is strong in theory and untested here) and with synthesis/unified-model.md sections 6 and 9 (draft today); the playbook says no more than either. Absence line re-run by library grep for margin call, fire sale, forced sale, liquidation and deleveraging: 18 notes, none a data study of that case. Step 6 compared with the card institutional-herding (Boundary conditions and Best counter-evidence: readings from different samples may not compare cleanly). The line that the map has no card and the ledger no claim for capitulation re-run by grep of map, ledger, cases, frontier and library notes: no hit. Output is a description with a probability; no buy or sell instruction. validate.py: no grade-label warning. wording_check --offline --cross --paths mind/playbooks: 0 prose hits.", verdict: pass}
skeptic_recheck_p8: {date: 2026-12-26, checked: "git diff ebc3b01: one body sentence changed (step 7). Compared with ledger/claims/loss-aversion.md as it stands (grade contested, lowered from solid on 2026-12-20; covers direction only) and the card loss-aversion-model (contested). 'One re-analysis puts balanced tasks near 1' compared with the walasek-2024-loss-aversion-meta note, Replication and critique: equal-sized, unordered items, coefficient about 1.07, not significantly above 1. The old contrast between a solid claim and a contested card is gone. validate.py: no grade-label warning. wording_check --offline --cross: 0 prose hits.", verdict: pass}
skeptic_forced_flow_p8: {date: 2026-12-26, checked: "Twin check of one sentence, step 3, after the forced-flow fails in mind/03 and mind/05; no other line re-read. The step is about forced sellers only. Read against the card forced-selling (Evidence: one empirical study, of fund outflows, and one critique of its method; Best counter-evidence: a very small decline with the measure corrected, and no data study of leveraged holders facing margin calls) and the notes coval-2007-asset-fire-sales and wardlaw-2020-flow-pressure. True as scoped to forced selling; the scope was not in the sentence, and the library also holds measured forced buying (allen-2021-volkswagen-short-squeeze, schultz-2024-short-squeezes). Words changed, no substance: the one measured case, fund outflows became the one measured case of forced selling on the card, fund outflows. Status stays verified. wording_check --offline --cross: 0 prose hits.", verdict: minor}
theorist_fix_p8:
  date: '2026-12-26'
  agent: theorist
  triage:
  - 'work/fix-skeptic-ledger-handoffs.md, For the theorist: loss-aversion claim downgraded solid to contested on 2026-12-20'
  opened:
  - 'ledger/claims/loss-aversion.md read as it stands (grade contested, grade_history entry of 2026-12-20, status draft). Card loss-aversion-model read (contested).'
  changes:
  - 'Step 7: the direction of loss aversion is no longer called solid. Claim and card are both contested; the contrast between them is dropped.'
  status_change: 'verified to draft, reviewer_agent cleared; needs the skeptic recheck.'
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "every grade next to a link checked against the linked card or claim file; all match"
    - "capitulation itself is labelled hypothesis with a proposed test; no card or claim exists for it"
    - "worked-example statements traced to institutional-herding, forced-selling and liquidity-cascades; 6 May 2010 matches the card"
mind_final_p8:
  date: '2026-12-26'
  agent: theorist
  brief: work/brief-mind-final.md
  opened:
  - 'Cards forced-selling and institutional-herding (Boundary conditions, Best counter-evidence, How to use it); synthesis/unified-model.md sections 6 and 9; grep for capitulation in map/ and ledger/ (no hit).'
  changes:
  - 'synthesis: Step 3, the leveraged case is now stated as strongest in theory and untested in the library, with the small measured effect after fund outflows. No number added.'
  - 'synthesis: Step 6 now carries the card limit that readings from different samples may not compare cleanly.'
  - 'absence: the line that the map has no card and the ledger no claim for capitulation was re-checked and kept.'
  run_check: 'python3 tools/wording_check.py --offline --cross --paths mind after the edits: 23 files scanned, 0 prose hits, 0 long quotes.'
  status_change: 'verified to draft, reviewer_agent cleared; needs the skeptic recheck.'
---
# Detect capitulation

## When to use

Use this during or after a steep decline, when you must judge whether selling is now driven by forced and exhausted holders and not by new information. "Capitulation" is a trader's term. The map has no card for it and the ledger has no claim. Treat it as a `hypothesis`. Proposed test: define a climax day in advance by volume, breadth and forced-flow data, then count over many declines how often such days fell near the low.

The output describes who is selling and why, with a probability. It is not a call that the low is in, and not a trade instruction.

## Inputs needed

- Price and volume through the decline, with times.
- Dated news flow for the asset and the wider market.
- Leverage and forced-flow data: margin calls, fund redemptions, liquidations, collateral rules.
- Cross-asset behaviour: did unrelated assets fall together?
- Sentiment measures, each with its own history.
- A reference class of past steep declines, including ones that kept falling.

## Steps

1. **Start with the base rate.** In past declines this deep, how often did a climax-like day mark the low? No card gives that number. Write "unknown" unless you have counted it yourself.
2. **Check the news.** If fresh bad information is still arriving, independent sellers responding to the same signal is the default reading.
3. **Identify forced sellers.** Who must sell whatever they believe? See [[forced-selling]] (`contested`). In theory it is strongest when holders are leveraged, similar and funded by the same lenders. The library holds no data study of that case, and the one measured case of forced selling on the card, fund outflows, shows a very small price effect.
4. **Check the buyers.** A fall can feed on itself when those who normally absorb selling lose the capital or the will ([[liquidity-cascades]], `contested`).
5. **Check indiscriminate selling.** Are strong and weak assets falling together? That fits constraint and also broad bad news.
6. **Check who is herding.** Institutional sell herds are far stronger in corporate bonds than in shares, most of all in small, illiquid, speculative-grade issues ([[institutional-herding]], `contested`). The card adds that readings from different samples may not compare cleanly, so treat "far stronger" as a direction, not a ratio.
7. **Check the long-term holders.** Losses may weigh more than equal gains. Since 2026-12-20 even the direction is `contested` in the ledger ([[loss-aversion]]), and so is the card [[loss-aversion-model]]: the size is disputed, and one re-analysis puts balanced tasks near 1. Neither file tests the story that holders "give up late".
8. **Check the story and the mood.** Shared fear usually produces avoidance and protective action, not wild flight ([[collective-fear]], `contested`). Read sentiment only against its own history ([[sentiment-measures]], `contested`).
9. **Ask what remains to be forced.** If large leveraged or crowded positions remain, more forced waves are possible ([[positioning-and-crowding]], `contested`).
10. **Ask who can step in.** A discount lasts until fresh capital arrives. Arbitrage capital can be scarce when gaps are widest ([[limits-to-arbitrage]], `contested`).
11. **Build the rivals.** Fundamentals: the asset may truly be worth less. Common information: every holder saw the same bad news. Selection: "climax" days are noticed only in declines that later ended.
12. **State a probability and a horizon.** Use [[05-forecasting-protocol]]. Give two separate numbers: the chance that forced selling is under way, and the chance that the decline is over.

## Checks

- Forced selling is shown by data on leverage, redemptions or liquidations. It is not inferred from the size of the fall. The [[forced-selling]] card records a sharp fall in which app users added to holdings.
- "Forced selling is occurring" is kept apart from "the decline is over".
- Each mechanism carries its grade. No sentence tells the reader what to trade.

## Common errors

- **Calling it panic.** Sellers meeting a margin call follow a rule. The crowd with a primitive group mind is `dead` ([[the-group-mind]], [[le-bon-group-mind]]).
- **Hindsight.** Lows are easy to mark on an old chart. See [[07-failure-modes]].
- **Expecting a reversal as proof.** The main critique in [[forced-selling]] found only a very small decline after outflows and no later reversal, once the standard measure was cleaned.

## Worked example

United States corporate bonds in the financial crisis, as described in [[institutional-herding]].

Step 2: the period was a financial crisis, so bad news was arriving. Common information explains part of the selling; no card says how much.

Steps 3 and 6: institutions sold the same bonds in the same direction. Sell herds were concentrated in speculative-grade and illiquid issues.

Step 4: these are thin assets with few outside buyers. That is the setting where [[forced-selling]] and [[liquidity-cascades]] predict the largest discounts. No card holds data on leveraged holders facing margin calls, so the forced share is inferred.

Sell herds were followed by large price drops that later reversed. Buy herds in the same market did not reverse. That fits temporary price pressure.

Step 11, rivals. Common information: funds receive the same news and ratings. Selection: funds with the same style or mandate hold the same bonds and sell them together.

Now the contrast. The Flash Crash of 6 May 2010, in [[liquidity-cascades]], looked like a climax on the chart. Audit data traced it to one large automated sell program. The selling pressure was large and temporary, and no funding loop was shown.

Lesson: the checks can show that constrained, same-direction selling was likely. The reversal was visible only afterwards. An honest note at the time gives a high probability to pressure-driven selling and a much lower one to any single day being the low.
