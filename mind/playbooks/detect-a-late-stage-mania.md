---
id: detect-a-late-stage-mania
type: playbook
title: "Detect a late-stage mania"
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-26
skeptic_mind_final_p8: {date: 2026-12-26, checked: "git diff 6cdd6ba: four body places changed (step 1, step 4, one common error, worked example step 1). Step 1 and the worked example compared with the goetzmann-2015-bubble-investing note (world equity markets, a boom raises crash risk only a little; verified true) and the greenwood-2019-bubbles-for-fama note (United States industries 1926 to 2014, substantially higher crash probability, published 2019 so the sample holds the 1998 to 2000 episode; the out-of-sample dispute in Replication and critique; verified true), with the claim bubbles-are-identifiable-in-advance and the card minsky-kindleberger-anatomy (most price booms do not crash). No number added. Step 4 compared with the card forced-selling, Best counter-evidence (no data study of leveraged holders facing margin calls); absence line re-run by library grep for margin call, fire sale, forced sale, liquidation and deleveraging, 18 notes, none a data study of that case. Says no more than synthesis/unified-model.md sections 2 and 6 (draft today). Output is a probability; no buy or sell instruction in the file. validate.py: no grade-label warning. wording_check --offline --cross --paths mind/playbooks: 0 prose hits.", verdict: pass}
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "every grade next to a link checked against the linked card or claim file; all match"
    - "fix: 'low then as now' cut to what the ledger records; the explosive-price dating now reads mid-1995, Nasdaq, and links the ledger claim that holds it"
    - "collective-euphoria kept as hypothesis with a proposed test; output is a probability, no trade instruction"
mind_final_p8:
  date: '2026-12-26'
  agent: theorist
  brief: work/brief-mind-final.md
  opened:
  - 'Cards minsky-kindleberger-anatomy and forced-selling; claim bubbles-are-identifiable-in-advance; notes goetzmann-2015-bubble-investing and greenwood-2019-bubbles-for-fama (verified: true); synthesis/unified-model.md sections 2 and 6.'
  changes:
  - 'synthesis: Step 1 now names the national-market count behind the card line and sets the disputed industry run-up result beside it, with the claim link.'
  - 'synthesis: Step 4, future forced sellers are now stated as theory with no data study in the library, as the forced-selling card says.'
  - 'synthesis: Common errors, the forced-to-act phrase now says could, not will.'
  - 'synthesis: Worked example step 1 now gives two reference classes that disagree, not a single low base rate. The industry study covers United States industries to 2014 (greenwood note, Method), so its sample includes the episode. No number added.'
  run_check: 'python3 tools/wording_check.py --offline --cross --paths mind after the edits: 23 files scanned, 0 prose hits, 0 long quotes.'
  status_change: 'verified to draft, reviewer_agent cleared; needs the skeptic recheck.'
---
# Detect a late-stage mania

## When to use

Use this when an asset class has risen for a long time and you must judge whether crowd dynamics now carry the price. The output is a probability that the episode is in a late, fragile stage. It is not a timing call or a trade instruction.

Know the limits before you start. Whether bubbles can be identified before they burst is `contested` ([[bubbles-are-identifiable-in-advance]]). The stage model in [[minsky-kindleberger-anatomy]] (`contested`) is a description applied after the event.

## Inputs needed

- A long price history and a valuation measure suited to the asset.
- The story told about the asset, and how it changed over time.
- Who buys now versus a year ago: new accounts, retail share, first-time participants.
- Credit and leverage: margin debt, borrowing against the asset, derivatives use.
- Supply response: new issues, new listings, new funds.
- Attention and sentiment series, each with its own history.
- A reference class of similar past rises, including those that did not crash.

## Steps

1. **Start with the base rate.** Of past rises this steep, how many ended in a large fall, and over what window? Use [[05-forecasting-protocol]]. The stage-model card states that most price booms do not crash; the count behind that line is of national markets. For United States industries a sharp run-up went with a substantially higher chance of a crash, and that result is itself disputed ([[bubbles-are-identifiable-in-advance]]). Match the reference class to the unit: a whole market or one industry.
2. **Name the displacement.** What real change started the rise? A true story is the normal start.
3. **Track the story.** Has it moved from "this is improving" to "the old measures no longer apply"? Stories matter most where facts are ambiguous and feedback is slow ([[narrative-economics]], `contested`).
4. **Check credit.** The model needs credit: a boom paid for with cash can fall without a wider crisis ([[minsky-kindleberger-anatomy]]). In theory leverage also creates future forced sellers; the library holds no data study of that case ([[forced-selling]], `contested`).
5. **Check the marginal buyer.** Look for a shift to new, inexperienced buyers who all pick the same few names ([[attention-driven-trading]], [[retail-herding]], [[trading-apps]], all `contested`).
6. **Check the price and belief loop.** Does the rising price serve as the main evidence for the story? See [[market-reflexivity]] (`contested`). The loop needs a channel from price to fundamentals, such as collateral lending or share issuance. See also [[crypto-cycles]] (`contested`).
7. **Check supply.** The ledger records that share issuance, volatility and turnover add information after a sharp run-up. That sits inside a `contested` claim ([[bubbles-are-identifiable-in-advance]]).
8. **Check positioning.** Many similar, leveraged holders carry exit risk, but crowding alone has mixed evidence as a crash predictor ([[positioning-and-crowding]], `contested`).
9. **Check sentiment against its own history.** High readings tend to precede low returns, mostly in stocks that are hard to value and hard to arbitrage ([[sentiment-measures]], `contested`; [[investor-sentiment-predicts-returns]], `contested`).
10. **Check the sceptics.** Can informed traders lean against the price, or is it too costly and risky ([[limits-to-arbitrage]], `contested`)?
11. **Do not score mood directly.** Shared joy as a cause is a `hypothesis` ([[collective-euphoria]]). No study has measured it and shown that it changes collective behaviour. Proposed test: measure shared positive emotion among buyers before the price moves, then check whether it predicts buying after past returns are controlled.
12. **Build the rivals.** Fundamentals: the rise may be earned by real growth or adoption. Common information: buyers each respond to the same good news. Selection: you are studying this asset because it rose.
13. **State a probability and a horizon.** Adjust the base rate modestly for the checks that fired. Log the forecast with a resolve date.

## Checks

- A base rate was written down before any case detail was scored.
- At least one similar past rise that did not crash was examined.
- Every signal is reported with its `contested` grade. The output is a probability with a horizon and no trade instruction.

## Common errors

- **Hindsight.** Past manias look obvious because we know the ending. See [[07-failure-modes]].
- **Leaning on legend.** Tulip mania as national ruin is `dead` ([[tulip-mania-as-economic-catastrophe]]). Do not use it as a reference case.
- **Mind-reading the crowd.** "Greed" explains nothing. Name the loop and who could be forced to act.

## Worked example

United States technology shares, 1998 to 2000, as described in [[positioning-and-crowding]], [[market-reflexivity]] and [[collective-euphoria]].

Step 1: two reference classes disagree. In a count across world markets a boom raises crash risk only slightly. For United States industries a sharp run-up went with a substantially higher chance of a crash. That study was published after this episode, its sample includes the episode, and the claim file records that the result is disputed ([[bubbles-are-identifiable-in-advance]]). Technology shares were one sector, so the second class is the closer one. The starting probability sits between the two, and the spread is written down.

Step 9: a valuation warning existed years early. In 1996 the chairman of the Federal Reserve spoke of "irrational exuberance". The market peak came in 2000. Valuation said nothing about timing.

Steps 8 and 10: the informed money did not fight the rise. A study of hedge fund holdings found the funds heavily invested in technology stocks. They captured the rise and cut holdings of individual stocks shortly before those stocks fell.

Step 12, rivals. Fundamentals: whether mood or fundamentals drove prices is, in the words of the [[collective-euphoria]] card, the open question. Selection: this episode is studied because it crashed. The start of explosive Nasdaq prices was dated to mid-1995, but only after the event ([[bubbles-are-identifiable-in-advance]]).

Answer for an analyst at the time: several checks fired, so the probability of a large fall over a multi-year horizon deserved to sit above the base rate. That analyst could have been wrong on timing for years. Flagging risk is not dating the fall, which is why the parent claim stays `contested`.
