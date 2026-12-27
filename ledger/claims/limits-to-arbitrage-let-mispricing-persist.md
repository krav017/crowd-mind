---
id: limits-to-arbitrage-let-mispricing-persist
type: claim
claim: Noise-trader risk and limits to arbitrage let mispricing persist
grade: contested
supporting: [delong-1990-noise-trader-risk, shleifer-1997-limits-of-arbitrage, gromb-2010-limits-of-arbitrage, mitchell-2002-limited-arbitrage, dejong-2009-dual-listed-arbitrage, lamont-2003-carve-outs, brunnermeier-2004-hedge-funds-bubble, griffin-2011-tech-bubble, pontiff-1996-costly-arbitrage, mclean-2016-academic-research-predictability, jacobs-2020-anomalies-across-globe, muravyev-2025-anomalies-short-sale-costs, chu-2020-causal-limits-arbitrage, du-2018-cip-deviations, lee-1991-closed-end-fund-puzzle, baker-2006-investor-sentiment, leong-2025-sentiment-replication, gric-2023-sentiment-meta-analysis, baker-2012-global-local-sentiment, kumar-2006-retail-sentiment-comovement, stambaugh-2012-short-of-it, ofek-2003-dotcom-mania]
opposing: [battalio-2006-options-bubble, hou-2020-replicating-anomalies, sibley-2016-information-content-sentiment, heath-2023-reusing-natural-experiments]
status: verified
author_agent: skeptic
reviewer_agent: librarian
last_checked: 2026-12-27
librarian_countersign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read; three changed passages and one list entry. Froot sentences against the froot-1999 note, Replication and critique: the 2009 dual-listed paper extends the twin-share evidence to 12 companies with a different team and does not rerun the test, so it is not a formal replication: match. Hou sentences against the hou-2020 note (Key findings; Replication and critique): 452 anomalies, 65% fail at 1.96, 82% at 2.78, abstract only, down-weighting microcaps removes the hardest-to-arbitrage stocks so the result fits two readings: match, and the same figures as the twin in anomaly-returns-persist-where-arbitrage-is-costly. Up test: the replication route is correctly marked not met. Lists: 9 slugs exist, all verified true. hou-2020 as opposing is fair. Units: supporting 7, opposing 2; no supporting note is a replication, meta-analysis or large preregistered study. Grade contested follows. History rows for solid and contested on 2026-12-13 present. wording_check offline cross: 0 prose hits.", verdict: pass}
grade_history:
  - {date: 2026-12-13, grade: solid, reason: "seed grade from the build brief"}
  - {date: 2026-12-13, grade: contested, reason: "No supporting source is a replication, meta-analysis or large preregistered study, and none was found. The evidence is three independent sets of case studies plus theory. The rule for solid is not met."}
skeptic_fix_p8:
  date: 2026-12-20
  agent: skeptic
  triage:
  - 'absence-triage-T1: X0191 (L-B downstream, Hou 2020)'
  - 'absence-triage-T1: L-C class (dejong-2009 twin: the twin-share abstract said to be unopened)'
  opened:
  - 'library/bench/hou-2020-replicating-anomalies.md and library/bench/froot-1999-location-of-trade.md, read in full (both verified: true, status verified).'
  - 'https://api.openalex.org/works/doi:10.1093/rfs/hhy131 (200): abstract rebuilt; 65% of 452, 1.96, 2.78, 82% match; is_retracted false.'
  changes:
  - 'New search paragraph: the Hou, Xue and Zhang rival reading of the pooled anomaly evidence added, with the two-readings caveat.'
  - 'Why not solid: the sentence that the earlier twin-share abstract could not be opened is replaced; the froot-1999 note exists and records an extension, not a rerun.'
  - 'What would change the grade, up to solid: the twin-share route is restated against the existing note and marked not met.'
  lists: 'hou-2020-replicating-anomalies added to opposing: if most anomalies are not real, there is less mispricing for limits to explain.'
  grade_effect: none; contested stands.
  twins: 'python3 tools/twins.py --slug hou-2020-replicating-anomalies: map/6-markets/sentiment/limits-to-arbitrage.md agrees; the narrow claim anomaly-returns-persist-where-arbitrage-is-costly is fixed in this pass.'
  status_change: verified to draft; reviewer_agent cleared; needs the librarian countersign.
carryback_p8: {date: 2026-12-27, added: [griffin-2011-tech-bubble, pontiff-1996-costly-arbitrage, lee-1991-closed-end-fund-puzzle, baker-2006-investor-sentiment, leong-2025-sentiment-replication, sibley-2016-information-content-sentiment, mclean-2016-academic-research-predictability, jacobs-2020-anomalies-across-globe, muravyev-2025-anomalies-short-sale-costs, chu-2020-causal-limits-arbitrage, du-2018-cip-deviations, heath-2023-reusing-natural-experiments, gric-2023-sentiment-meta-analysis, baker-2012-global-local-sentiment, kumar-2006-retail-sentiment-comovement, stambaugh-2012-short-of-it, ofek-2003-dotcom-mania], thin_lines_changed: 5, countersign_fix: "2026-12-27, after the librarian's fail in work/r3-countersign.md: Gric carried in; re-tests recounted as three and named with the meta-analysis; four more held studies that bear on the noise-trader half or the Battalio bullet carried in; the Regulation SHO line tied to the 2022 working paper. Units by author lists: 15 for (Shleifer, Thaler and Lee chain five notes; Baker, Wurgler and Yuan three; Pontiff two), 4 against"}
librarian_carryback_p8: {date: 2026-12-27, checked: "Second pass after the fail in work/r3-countersign.md. git diff HEAD read, whole file re-read. Failed points cured: Gric carried, three re-tests and one meta-analysis named. Notes opened: gric-2023, ofek-2003, kumar-2006, stambaugh-2012, baker-2012, sibley-2016, mclean-2016, jacobs-2020, battalio-2006, lamont-2003, heath-2023, chu-2020; Key findings of leong-2025, lee-1991, hou-2020, pontiff-1996, griffin-2011: match. Units from the author lists: 15 for, 4 against. Contested stands: no pooled source measures why a gap lasts, and the noise-trader half is disputed. Carryback at 3 screened. wording_check --offline --cross: 0 prose hits.", verdict: minor, fixes: ["adds content, for the skeptic to glance at: one sentence that retail buying can carry information (kelley-2013 note, Key findings), beside Kumar, as the card noise-traders does; body only, lists unchanged"]}
---
## Why this grade

The claim has two halves. That gaps persist because closing them is costly and risky has broad support, short of the rule for solid. That noise traders supply the gap or the risk has data tests too, and they are disputed.

Theory:

- [[delong-1990-noise-trader-risk]]: unpredictable noise traders make betting against an error risky, so prices can stay wrong.
- [[shleifer-1997-limits-of-arbitrage]]: arbitrageurs use other people's capital, so arbitrage can fail when prices are furthest from value. The two papers share an author.
- [[gromb-2010-limits-of-arbitrage]] surveys the theory: risk, short-selling costs, margin limits and capital limits.

Data, from independent teams:

- [[mitchell-2002-limited-arbitrage]]: 82 cases where a parent was worth less than its stake in a subsidiary. In 30 percent the link was cut before the gap closed.
- [[dejong-2009-dual-listed-arbitrage]]: 12 dual-listed companies, 1980 to 2002. Simple rules earned up to almost 10% a year on paper. Gaps were volatile, and large losses were frequent.
- [[lamont-2003-carve-outs]]: technology carve-outs from 1998 to 2000 where the parts were priced above the whole.
- [[brunnermeier-2004-hedge-funds-bubble]]: hedge funds held technology stocks during the bubble and did not correct prices. A separate team agrees: [[griffin-2011-tech-bubble]] found hedge funds the most aggressive buyers of the rise, and institutions, not individuals, taking most of the new supply.
- [[pontiff-1996-costly-arbitrage]]: closed-end funds trade further from the value of their holdings where the gap is costlier to arbitrage. The cost measures explain about a quarter of the variation. The author reads this as fitting noise-trader models.

Against:

- [[battalio-2006-options-bubble]] found that internet stocks could be shorted cheaply through options and that option-implied prices matched stock prices. If so, the short-sale channel drops out for that episode. Two studies disagree: the shorting costs inferred in the carve-out study, and [[ofek-2003-dotcom-mania]], which documents substantial limits on shorting internet stocks and ties the fall to insiders who could sell once lockups expired. No note settles it. The options result leaves risk and capital limits standing. It also leaves open the reading that those prices were not wrong.

Limits. The data studies above fit the view that known gaps persist because closing them is costly and risky. They do not show who opened the gaps. The case samples are small and selected: 82 cases, 12 companies, one bubble.

The noise-trader half. The model has data tests, and they are disputed. [[lee-1991-closed-end-fund-puzzle]] found that closed-end fund discounts move together and narrow when small stocks do well, as the model predicts; it shares one author with the 1990 and 1997 theory papers and another with the carve-out study, and its note records two critiques, one of them unread. [[baker-2006-investor-sentiment]] found that hard-to-value stocks lag after high sentiment. An outside team repeated that in the original years and in 2002 to 2023, with signs that drift over time ([[leong-2025-sentiment-replication]]). A meta-analysis of 30 primary studies that measure sentiment by survey also finds lower returns after high sentiment, and a smaller effect than most papers report once publication bias is corrected ([[gric-2023-sentiment-meta-analysis]]; abstract only; it does not cover the index used in the 2006 study, and its abstract does not mention hard-to-value stocks).

Three held studies tie the two halves together, each read as an abstract. [[kumar-2006-retail-sentiment-comovement]] found that small investors tend to buy and sell on the same side, and that this shared trading explains why stocks with a high retail share move together, more so where arbitrage is costly; it shares an author with the closed-end fund study. Retail trading is not all noise, though: in another study net retail buying went with higher returns the next month, without a reversal, and the aggressive orders foretold company news ([[kelley-2013-how-wise-are-crowds]], abstract only). [[stambaugh-2012-short-of-it]] found return anomalies stronger after high sentiment, with the extra profit on the short side, where betting against a price is harder. Its note records a critique, that sunspots and other persistent series pass the same kind of test, and the authors' reply. [[baker-2012-global-local-sentiment]] comes closest to showing who opens a gap: twin shares of one company tend to be priced higher in the market where sentiment is higher. It shares authors with the 2006 study and with Stambaugh's.

The rival reading comes from [[sibley-2016-information-content-sentiment]]: about 63% of the variation in the 2006 index follows business-cycle and risk variables, and that part does the predicting. All these tests show patterns in returns and prices. None measures the risk that keeps informed traders out. See [[investor-sentiment-predicts-returns]] and the card [[noise-traders]].

Why not solid: the case studies of price gaps and the two closed-end fund studies are primary studies. A second team with other cases or data backs the parent-company finding and the hedge-fund finding, but none of these is a formal repeat. Three supporting studies are re-tests ([[mclean-2016-academic-research-predictability]], [[jacobs-2020-anomalies-across-globe]] and [[leong-2025-sentiment-replication]]) and one is a meta-analysis ([[gric-2023-sentiment-meta-analysis]]). They repeat or pool return patterns. McLean finds higher returns where a predictor sits in illiquid stocks with high idiosyncratic risk, which fits the cost half, but none of the four measures why a known gap lasts. The dual-listed study extends the earlier twin-share work in [[froot-1999-location-of-trade]] and does not rerun its test, so it is not counted as a replication (froot note, Replication and critique).

New search, 2026-12-13. Eight notes were added and passed review. Pooled evidence now exists for the cost half of the claim: [[mclean-2016-academic-research-predictability]] (shares an author with the 1996 study, so the two are one voice), [[jacobs-2020-anomalies-across-globe]] and [[muravyev-2025-anomalies-short-sale-costs]]. [[hou-2020-replicating-anomalies]] gives a rival reading of that pooled evidence. With microcaps down-weighted, 65% of 452 published anomalies failed a t-value of 1.96 and 82% failed the stricter 2.78 (note, Key findings; abstract only). On that reading many anomalies were never there, so their fading after publication says less about arbitrage. The method also takes out the stocks that are hardest to arbitrage, so the result fits both readings (note, Replication and critique). The count is also disputed: the note records two re-tests without notes of their own, one reproducing 98% of 161 clearly significant predictors with the original methods, the other finding that most factors replicate, including in data from 93 countries. [[du-2018-cip-deviations]] shows a lasting gap in currency markets with no retail crowd, which weakens the noise-trader half. [[froot-1999-location-of-trade]] now has a note; the 2009 dual-listed paper extends it and does not repeat its test. The causal test, [[chu-2020-causal-limits-arbitrage]], rests on a pilot that many papers have reused. Many of the pilot's results fail a correction for that reuse ([[heath-2023-reusing-natural-experiments]]); in the 2022 working paper about one in ten of the significant ones survive, and this study is not named there. So it is unconfirmed, not refuted. No study cited here shows directly that uninformed trading opened a measured gap, and the indirect tests above are disputed, so the claim as stated stays contested.

Narrow version, lowered to contested at second-key review: [[anomaly-returns-persist-where-arbitrage-is-costly]]

## What would change the grade

Up to solid: a replication of the twin-share test of [[froot-1999-location-of-trade]] on new companies with the same result. The note for that study now exists and records that the 2009 paper extends it without rerunning its test, so this route is not met. Or a pooled study of arbitrage spreads across many settings.

Down: evidence that the price gaps in the parent-subsidiary and twin-share cases reflect taxes, control rights or other real differences, so that no mispricing persisted.
