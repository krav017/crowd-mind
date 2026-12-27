---
id: detect-capitulation
type: playbook
title: "Detect capitulation"
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-27
skeptic_r6_p8: {date: 2026-12-27, checked: "git diff e38ced7 read whole, then the whole file. Step 6 and the worked example against the cai-2019-bond-herding note and the published abstract opened today (https://ideas.repec.org/a/eee/jfinec/v131y2019i1p139-167.html) and the working-paper abstract (https://api.openalex.org/works/doi:10.17016/feds.2016.091): herding above the level documented for equities, sell herding stronger and more persistent, price distortion from sell herds most pronounced in speculative-grade, small and illiquid bonds and in the crisis, buy herds lasting, sell herds reversing. Step 3 against the forced-selling card, the wardlaw-2020 note and its abstract (https://api.openalex.org/works/doi:10.1111/jofi.12962). Flash crash contrast against the case flash-crash-2010 (Timeline, Who moved first, Mechanisms that fired), the liquidity-cascades card and the kirilenko-2017, menkveld-2019 and cftc-2015 notes; no contradiction with synthesis links 7 and 8 as signed. Grade labels: 15 links by script, all equal today. Absence lines tried by grep over library, map, ledger/claims, cases and frontier: capitulation (two open texts only), climax (one open text), disposition effect (one tier line), margin call, fire sale, liquidation and deleveraging (no data study of margin calls forcing sales by leveraged holders); all kept. Four places: carryback at min-score 3 (frey-2014, on the card), Replication and critique of the cai-2019 note, sibling cards and case. No leads for this file. No buy or sell instruction. wording_check --offline --cross: 0 prose hits.", verdict: minor, fix: "Step 3: the faulty flow measure is the standard one of the studies built on the 2007 design, not that study's own; reworded from the card (Best counter-evidence, Real example) and the Wardlaw abstract. No change of substance."}
r6_p8: {date: 2026-12-27, changed: "Step 3: the fund-outflow result is stated with its corrected measure; step 6 and worked example: the bond finding follows the card and the cai-2019 note as they stand (herding above the levels reported for shares, sell herds stronger and longer, the price distortion worst in speculative-grade, small and illiquid bonds), and the study is marked as measuring selling together, not selling under force; flash crash contrast: the one-seller account is given as the official one, with the contested first mover and the case linked, and the missing funding loop tied to what the audit study did not test"}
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
3. **Identify forced sellers.** Who must sell whatever they believe? See [[forced-selling]] (`contested`). In theory it is strongest when holders are leveraged, similar and funded by the same lenders. The library holds no data study of that case. The one data study of forced sales on the card is of mutual funds facing outflows. With the standard flow measure of the studies built on it corrected, the fall that follows outflows is very small.
4. **Check the buyers.** A fall can feed on itself when those who normally absorb selling lose the capital or the will ([[liquidity-cascades]], `contested`).
5. **Check indiscriminate selling.** Are strong and weak assets falling together? That fits constraint and also broad bad news.
6. **Check who is herding.** Institutional herding in United States corporate bonds reads well above the levels reported for shares, and sell herds there are stronger and last longer than buy herds. The price distortion that follows sell herds is worst in speculative-grade, small and illiquid bonds ([[institutional-herding]], `contested`; [[cai-2019-bond-herding]]). The card adds that results from different samples are not directly comparable, so treat the gap between bonds and shares as a direction, not a ratio.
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

Steps 3 and 6: institutions sold the same bonds in the same direction. The price distortion that followed sell herds was worst in speculative-grade, small and illiquid bonds, and in this period. The study measures selling together, not selling under force: the [[forced-selling]] card notes that fund outflows or a downgrade can produce the same pattern.

Step 4: these are thin assets with few outside buyers. That is the setting where [[forced-selling]] and [[liquidity-cascades]] predict the largest discounts. No card holds data on leveraged holders facing margin calls, so the forced share is inferred.

Sell herds were followed by large price drops that later reversed. Buy herds in the same market did not reverse. That fits temporary price pressure.

Step 11, rivals. Common information: funds receive the same news and ratings. Selection: funds with the same style or mandate hold the same bonds and sell them together.

Now the contrast. The Flash Crash of 6 May 2010, in [[liquidity-cascades]], looked like a climax on the chart. On the official account, and in audit data for one futures contract, the fall followed one large automated sell program, in a market whose depth had already shrunk. Who moved first that day is contested: a regulator's complaint of 2015 alleges that a program of very large sell orders, most of them cancelled, had pressed on the price for over two hours before the drop, and a third reading, which its authors call suggestive, is that arbitrage between venues broke down and left the seller with local buyers only (case [[flash-crash-2010]], Who moved first). The selling pressure was large and temporary. No funding loop is shown: the audit study does not test the margin loop, the joint official report never mentions margin or leverage, and the large seller was hedging (case, Timeline and Mechanisms that fired).

Lesson: the checks can show that constrained, same-direction selling was likely. The reversal was visible only afterwards. An honest note at the time gives a high probability to pressure-driven selling and a much lower one to any single day being the low.
