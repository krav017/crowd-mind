---
id: investor-sentiment-predicts-returns
type: claim
claim: High investor sentiment predicts low subsequent returns for hard-to-value stocks
grade: contested
supporting: [baker-2006-investor-sentiment, baker-2007-investor-sentiment-stock-market, baker-2012-global-local-sentiment, stambaugh-2012-short-of-it, huang-2015-sentiment-aligned, gric-2023-sentiment-meta-analysis, leong-2025-sentiment-replication]
opposing: [sibley-2016-information-content-sentiment]
status: verified
author_agent: skeptic
reviewer_agent: librarian
last_checked: 2026-12-30
librarian_countersign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read; two changed passages and one list entry. Leong paragraph against the leong-2025 note (Method; Key findings; Replication and critique): replication by a team with no author of the 2006 study, effect significant in 1963 to 2002 and in 2002 to 2023, forecasting strength of sentiment measures can shift or reverse, effect disappears in China when its preconditions fail, abstract only with no coefficients, does not answer the business-cycle reading in sibley-2016: all match. Re-read line (first half of the up test met, second half not): the library notes that pair sentiment with the business cycle or risk were grepped today (baker-2006, huang-2015, kumar-2006, lee-1991, sibley-2016, leong-2025, black-1986) and none holds a test that separates mood from the cycle for hard-to-value stocks. Lists: 8 slugs exist, all verified true (gric-2023 reads draft pending the g-k signatures). leong-2025 as supporting is fair; its limits are in the body. Units: supporting 6, opposing 1. Grade contested is the lower grade and stands on the unanswered risk reading. No grade change. wording_check offline cross: 0 prose hits.", verdict: pass}
grade_history:
  - {date: 2026-12-13, grade: contested, reason: "seed grade from the build brief"}
skeptic_fix_p8:
  date: 2026-12-20
  agent: skeptic
  triage:
  - 'absence-triage-T1: S-B investor-sentiment-predicts-returns (line 33)'
  - 'task item 2: re-read of the grade test against leong-2025'
  opened:
  - 'library/frontier-2020s/leong-2025-sentiment-replication.md, read in full (verified: true, evidence_type replication; status draft for a wording fix).'
  - library/bench/sibley-2016-information-content-sentiment.md, Replication and critique.
  - 'https://api.openalex.org/works/doi:10.1111/ecin.13290 (200): abstract rebuilt; original sample 1963 to 2002 and new sample 2002 to 2023 confirmed, strength can shift or invert, effect absent in China when conditions fail; is_retracted false.'
  changes:
  - 'Why this grade, last paragraph: the stale not-in-the-library line now cites the note and says what the replication does and does not settle.'
  - 'What would change the grade: a dated re-read added under the up-to-solid test; first half met, second half not met.'
  lists: 'leong-2025-sentiment-replication added to supporting: it confirms the main effect in old and new samples. Its drift and China findings are limits and are stated in the body.'
  grade_effect: none; contested stands. The up-to-solid test has two parts and only the first is met. The risk reading in sibley-2016 is still unanswered.
  twins: 'python3 tools/twins.py --slug leong-2025-sentiment-replication: the copy in map/6-markets/sentiment/sentiment-measures.md agrees; no other ledger copy.'
  status_change: verified to draft; reviewer_agent cleared; needs the librarian countersign.
carryback_p8: {date: 2026-12-27, added: [hou-2020-replicating-anomalies, tetlock-2007-media-sentiment, cookson-2024-social-signal, bollen-2011-twitter-mood, edmans-2007-sports-sentiment], thin_lines_changed: 3, r3_fix: {date: 2026-12-27, added: [edmans-2007-sports-sentiment], changed: "after the librarian fail in work/r3-countersign.md: the line that nothing answers the risk reading was too wide; the held mood event study and two partial answers named, the letter of the solid rule addressed, supporting lines counted by author"}}
librarian_carryback_p8: {date: 2026-12-27, checked: "git diff HEAD and 81371a7 read against the fail in work/r3-countersign.md: cured. edmans-2007 (abstract opened at OpenAlex: -49 basis points, stronger in small stocks), stambaugh-2012, huang-2015, sibley-2016 and leong-2025 match. Fixed in place: the author count follows the relinked stambaugh-2012 and baker-2006 notes (four lines, not five); the Huang reading now carries the caveat of its own note. Search line re-tried by library grep: holds. Units 4 for, 1 against. Contested, the lower grade, stands because the claim says sentiment does the predicting. wording_check offline cross: 0 prose hits.", verdict: minor}
redteam_fix_r2: {date: 2026-12-30, changed: "Why not solid: the statement on the meta-analysis is limited to what the library holds"}
librarian_redteam_r2: {date: 2026-12-30, checked: "The narrowed sentence tried by a grep of library/ for meta-analysis notes on investor sentiment: gric-2023 is the only one held. Its measure and outcome match the note. Grade contested holds", verdict: pass}
---
## Why this grade

The return pattern is well documented. What it means is disputed. That is contested.

For the claim:

- [[baker-2006-investor-sentiment]] found that small, young, volatile, loss-making and distressed stocks lag after high sentiment and lead after low sentiment. [[baker-2007-investor-sentiment-stock-market]] is the same authors' summary. [[baker-2012-global-local-sentiment]] repeats the pattern in six markets. These three share one team and one index. Count them as one source.
- [[stambaugh-2012-short-of-it]] found return anomalies stronger after high sentiment, with the profit in the short leg. The team is mostly different, but one author, Yuan, also co-wrote the six-market study, and it uses the same index. Count it with the Baker papers.
- [[huang-2015-sentiment-aligned]] rebuilt the index from the same proxies and reports stronger forecasts for the whole market. Its note records a 2024 re-test of 29 later predictors of the market in which more than a third were no longer significant even in sample; whether this index was one of them was not read.
- [[gric-2023-sentiment-meta-analysis]] pooled 1311 estimates from 30 studies. The effect is negative after correction for publication bias, and smaller than papers report. It covers survey measures and says nothing about hard-to-value stocks.

Against:

- [[sibley-2016-information-content-sentiment]] found that about 63% of the index's variation tracks business-cycle and risk variables. That part carries the forecasting power. The leftover part forecasts little. On this reading the index measures economic conditions, not mood.
- A critique recorded in the Stambaugh note shows that series such as sunspots and Manhattan weather also "predict" anomaly returns in such regressions. The Stambaugh team replied with a simulation, also recorded in that note: of 200 million simulated persistent series, none supported the conclusions as strongly as sentiment. That reply is a self-check, not an independent test.
- Published anomalies, the raw material of that study, are shaky as a group. A re-test of 452 published anomalies found that 65% missed the usual hurdle once tiny stocks were weighted down ([[hou-2020-replicating-anomalies]]). It does not test sentiment, whether the Stambaugh anomalies are among the failures was not read, and its note records two papers that find most anomalies do replicate.

Other measures, not counted in the lists. They do not test hard-to-value stocks as a class. High pessimism in one newspaper column went with a short price fall that then reversed ([[tetlock-2007-media-sentiment]]). On three investor platforms, 2012 to 2021, a more positive tone went with higher returns the next day, and that link vanished after January 2021 ([[cookson-2024-social-signal]]). One day is too short to show or rule out a later fall. One held event study takes its mood from outside the economy. National stock markets fell on the day after lost international football matches, by 49 basis points after a World Cup elimination, and more in small stocks ([[edmans-2007-sports-sentiment]]; abstract only). It shows a next-day fall after a drop in mood. It does not test low returns after high sentiment. The best-known online result, that Twitter mood forecast the Dow Jones index, could not be reproduced by others in 2017 ([[bollen-2011-twitter-mood]], Replication and critique).

Why not solid: every supporting test of the cross-sectional claim in the lists uses one index or its proxies. The only meta-analysis held in the library, [[gric-2023-sentiment-meta-analysis]], covers a different measure and a different outcome. The rival risk reading is not settled for the index. Two held studies lean against it. In the Stambaugh study returns move with sentiment only in the stocks sold short, a gap that a risk account must also explain ([[sibley-2016-information-content-sentiment]], Replication and critique). The Huang team reads its index's power as biased beliefs about cash flows, though the cycle critique reaches the proxies it uses too ([[huang-2015-sentiment-aligned]], Replication and critique). The football study shows that a mood free of the business cycle can move prices for a day, which is a different effect.

[[leong-2025-sentiment-replication]] is a replication of the 2006 study by a team that shares no author with it. It confirms the cross-sectional effect in the original sample, 1963 to 2002, and in a new one, 2002 to 2023. It also reports that how well sentiment measures forecast can drift or flip sign over the years, and that in China the effect disappears when its preconditions fail (note, Method; Key findings; abstract only, so no coefficients). So the return pattern now has an outside replication with later years. The replication does not answer the risk reading: a confirmed pattern can still reflect the business cycle and not mood (note, Replication and critique).

The letter of the `solid` rule is met for the return pattern alone: two teams, one of them a replication. The grade still stays `contested`, because the claim says that sentiment does the predicting. One paper disputes that the index measures sentiment, and the replication itself reports signs that drift. By author lists the seven supporting notes make four lines of work: Baker's three with Stambaugh, joined through Yuan; Huang; Gric; and Leong.

## What would change the grade

Up to solid: a test that separates mood from the business cycle for hard-to-value stocks. For example, the residual of the index after removing cycle variables, or a survey measure, predicts returns of hard-to-value stocks out of sample.

The outside replication that this section once asked for is held: [[leong-2025-sentiment-replication]]. [[sibley-2016-information-content-sentiment]] ran the residual test on the index and found little left. No note in the library holds a test that separates mood from the cycle for hard-to-value stocks and finds that mood still forecasts (searched 2026-12-20: the leong-2025, sibley-2016, gric-2023, huang-2015 and stambaugh-2012 notes, Key findings and Replication and critique; 2026-12-27: library grep for sentiment and mood). The nearest is [[edmans-2007-sports-sentiment]], a next-day test on national markets. The grade stays contested.

Down to dead: independent out-of-sample tests in which the cross-sectional pattern vanishes after 2006 (the Leong sample to 2023 points the other way), or a demonstration that the index does no better than randomly generated persistent series across the full set of tests.
