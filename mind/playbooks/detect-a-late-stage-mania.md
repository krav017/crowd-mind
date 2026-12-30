---
id: detect-a-late-stage-mania
type: playbook
title: "Detect a late-stage mania"
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-30
redteam_fix_r2: {date: 2026-12-30, changed: "Worked example, steps 8 and 10: the two hedge fund studies are said to share one kind of holdings record, with the size of each sample, and the clearing records are named as the only separate source; step 11: the absence line is scoped to crowd members, and the two nearest held tests of mood against a stock index are added with their results"}
skeptic_redteam_r2: {date: 2026-12-30, checked: "git show 1230f89 read. Steps 8 and 10 against Brunnermeier and Nagel, author's copy, section I.B, opened today (CDA/Spectrum, Thomson Financial, 13F, 53 managers) and against the copy of Griffin and colleagues saved by the auditor on 2026-12-28 (Thomson Financial 13f database, 688 hedge fund firms, Nasdaq clearing records, daily view around the peak); the sell-off and the faster buying by individuals against the Griffin abstract at OpenAlex. Step 11 against the Bollen and Edmans notes, the Edmans abstract at OpenAlex and the collective-euphoria card; the absence line is no wider than the card's search, and a grep of the notes for joy, happiness and positive affect finds nothing that breaks it. Grades beside the change hold.", verdict: pass}
skeptic_r6_p8: {date: 2026-12-27, checked: "git diff e38ced7 read whole, then the whole file. Step 1 and worked example step 1 against the notes goetzmann-2015, goetzmann-2026 and greenwood-2019, the claim bubbles-are-identifiable-in-advance, and the abstracts opened today (https://api.openalex.org/works/doi:10.3386/w34903: 1792 to 2024, bubbles extremely rare, 2019 findings repeated on 1871 to 1938 data with no list of which, booms no reliable predictor of crashes, higher volatility both ways; https://api.openalex.org/works/doi:10.3386/w23191: 1926 to 2014, substantially heightened crash probability, no rate). Worked example step 9 against the fama-2014 note and the Nobel Foundation copy of the lecture opened today (https://www.nobelprize.org/uploads/2018/06/fama-lecture.pdf: 1518 on 3 December 1996, 1739 on 11 March 2003, about 15% above). Steps 8 and 10 against the brunnermeier-2004 and griffin-2011 notes and both abstracts at OpenAlex. Step 12 against the pastor-2006 and phillips-2011 notes and the claim. Step 4 against the stage-model card (Boundary conditions), step 9 against sentiment-measures, step 11 against collective-euphoria (grade paragraph and its search). Grade labels: 24 links by script, all equal today; hypothesis carries its proposed test. Absence and only-one lines tried by grep: the one outside test of the 2019 analysis (six notes link it, one tests it); no data study of margin calls forcing sales; no held study that measures shared joy and then behaviour; all kept as scoped. Four places: carryback at min-score 3 (battalio-2006, greenwood-2022, shiller-2015: none contradicts a sentence here), Replication and critique of the seven cited notes, the sibling case dot-com-bubble-2000. Leads from both leads files: applied; the 40% against 7% crisis figure left out is an advisory, not a defect. No contradiction with the synthesis as signed. Probabilities only, no buy or sell instruction. wording_check --offline --cross: 0 prose hits.", verdict: pass}
r6_p8: {date: 2026-12-27, changed: "Step 1: both counts behind the base-rate line named as one unit, the industry result linked to its note, the 2026 outside test given with both halves of its abstract, and a chance asked for a further large rise as well as a large fall; step 4: the cash-boom line is an inference from the model, per the card; step 9: a measure can drift or flip sign; step 11: the absence line scoped to the library with the card's search; worked example: step 1 links the three notes and says the in-sample objection is not answered, step 9 adds the efficient-markets reply, steps 8 and 10 add the second team on who bought and sold, step 12 adds the calibrated-model rival and the critique of the dating test, and the answer asks for both tails"}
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

1. **Start with the base rate.** Of past rises this steep, how many ended in a large fall, and over what window? Use [[05-forecasting-protocol]]. The stage-model card states that most price booms do not crash. Two counts stand behind that line. In national stock markets a boom raised the chance of a crash only a little ([[goetzmann-2015-bubble-investing]]). In United States shares from 1792 to 2024, a boom followed by a crash that takes back its gains was extremely rare ([[goetzmann-2026-bubbles-booms-crashes]], a working paper read in abstract only). The two share a first author and count as one unit. For United States industries a sharp run-up went with a substantially higher chance of a crash ([[greenwood-2019-bubbles-for-fama]], abstract only, no rate read), and that result is itself disputed ([[bubbles-are-identifiable-in-advance]]). The one outside test held is the same 2026 working paper. Its abstract says two things: the 2019 industry findings were repeated on data from 1871 to 1938, with no word on which findings, and a boom is no dependable sign of a crash, only of higher volatility afterwards. So it neither confirms nor refutes the crash result. Match the reference class to the unit: a whole market or one industry. If the volatility reading holds, a boom widens the spread of outcomes, so state a chance for a large fall and a chance for a further large rise.
2. **Name the displacement.** What real change started the rise? A true story is the normal start.
3. **Track the story.** Has it moved from "this is improving" to "the old measures no longer apply"? Stories matter most where facts are ambiguous and feedback is slow ([[narrative-economics]], `contested`).
4. **Check credit.** The model needs credit: a boom paid for with cash could fall without a banking crisis. The card marks that as an inference from the model, not a tested result ([[minsky-kindleberger-anatomy]]). In theory leverage also creates future forced sellers; the library holds no data study of that case ([[forced-selling]], `contested`).
5. **Check the marginal buyer.** Look for a shift to new, inexperienced buyers who all pick the same few names ([[attention-driven-trading]], [[retail-herding]], [[trading-apps]], all `contested`).
6. **Check the price and belief loop.** Does the rising price serve as the main evidence for the story? See [[market-reflexivity]] (`contested`). The loop needs a channel from price to fundamentals, such as collateral lending or share issuance. See also [[crypto-cycles]] (`contested`).
7. **Check supply.** The ledger records that share issuance, volatility and turnover add information after a sharp run-up. That sits inside a `contested` claim ([[bubbles-are-identifiable-in-advance]]).
8. **Check positioning.** Many similar, leveraged holders carry exit risk, but crowding alone has mixed evidence as a crash predictor ([[positioning-and-crowding]], `contested`).
9. **Check sentiment against its own history.** High readings tend to precede low returns, mostly in stocks that are hard to value and hard to arbitrage ([[sentiment-measures]], `contested`; [[investor-sentiment-predicts-returns]], `contested`). The card adds that a measure is not a fixed instrument: its strength can drift or flip sign between periods.
10. **Check the sceptics.** Can informed traders lean against the price, or is it too costly and risky ([[limits-to-arbitrage]], `contested`)?
11. **Do not score mood directly.** Shared joy as a cause is a `hypothesis` ([[collective-euphoria]]). No study in the library measures joy among the members of a crowd and then a change in what those people do; the crowd studies it holds are self-report surveys and interviews (the card's library search of 2026-12-27 for euphoria, excitement, joy, happiness, positive emotion and positive mood). The nearest held tests set a national or public mood against a stock index, and they do not point to joy. One scored Twitter posts on six moods, happy among them, and claimed to predict daily moves of the Dow Jones index. A later team could not reproduce the result, found no predictive value outside the sample, and reports that calm was the mood that had mattered ([[bollen-2011-twitter-mood]]). The other found that national stock indexes fell after soccer losses; its abstract reports no matching rise after wins ([[edmans-2007-sports-sentiment]]). Proposed test: measure shared positive emotion among buyers before the price moves, then check whether it predicts buying after past returns are controlled.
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

Step 1: two reference classes disagree. In a count across world markets a boom raises crash risk only slightly ([[goetzmann-2015-bubble-investing]]). For United States industries a sharp run-up went with a substantially higher chance of a crash ([[greenwood-2019-bubbles-for-fama]]). That study was published after this episode, and its sample, 1926 to 2014, includes the episode. One outside team has since tested it on older industry data, 1871 to 1938, which leave the episode out ([[goetzmann-2026-bubbles-booms-crashes]], a working paper read in abstract only). The abstract says the 2019 findings were repeated, without saying which, and also that booms do not reliably predict crashes. So the in-sample objection is not answered, and the claim file keeps the result as disputed ([[bubbles-are-identifiable-in-advance]]). Technology shares were one sector, so the second class is the closer one. The starting probability sits between the two, and the spread is written down.

Step 9: a valuation warning existed years early. In 1996 the chairman of the Federal Reserve spoke of "irrational exuberance". The market peak came in 2000. Valuation said nothing about timing. The efficient-markets reply uses the same years: Shiller's warning of December 1996 came with the market index at 1518, and at its low in March 2003 the index stood at 1739, about 15% above that level ([[fama-2014-two-pillars]]). The author of that lecture chose the case and the date of the warning.

Steps 8 and 10: the informed money did not fight the rise. A study of hedge fund holdings found the funds heavily invested in technology stocks. They captured the rise and cut holdings of individual stocks shortly before those stocks fell ([[brunnermeier-2004-hedge-funds-bubble]]). A second team agrees that hedge funds were the most aggressive buyers, but not from separate data. Both studies read hedge fund holdings from quarterly 13F filings in Thomson Financial databases: 53 managers in the first, 688 hedge fund firms in the second. The second team adds that the turn in March 2000 came with a broad sell-off by institutions, while individuals bought faster as prices fell. For the days around the peak it used Nasdaq clearing records, which the first study did not use ([[griffin-2011-tech-bubble]]). Two teams, one episode. The data sources and the two counts come from the data sections of the full texts (section I in each; the first opened 2026-12-30, the second 2026-12-28); the rest is in the abstracts.

Step 12, rivals. Fundamentals: whether mood or fundamentals drove prices is, in the words of the [[collective-euphoria]] card, the open question. One calibrated model reproduces the peak Nasdaq valuations with no bubble, from uncertainty about future profits that its authors judge high but plausible; it was fitted to one peak after the fact ([[pastor-2006-nasdaq-bubble]]). Selection: this episode is studied because it crashed. The start of explosive Nasdaq prices was dated to mid-1995, but only after the event, and the claim file records a critique that this kind of test can signal bubbles that are not there when volatility shifts for good ([[bubbles-are-identifiable-in-advance]]).

Answer for an analyst at the time: several checks fired, so the probability of a large fall over a multi-year horizon deserved to sit above the base rate. That analyst could have been wrong on timing for years, and an honest note would also have given a chance to a further large rise. Flagging risk is not dating the fall, which is why the parent claim stays `contested`.
