---
id: limits-to-arbitrage-let-mispricing-persist
type: claim
claim: Noise-trader risk and limits to arbitrage let mispricing persist
grade: contested
supporting: [delong-1990-noise-trader-risk, shleifer-1997-limits-of-arbitrage, gromb-2010-limits-of-arbitrage, mitchell-2002-limited-arbitrage, dejong-2009-dual-listed-arbitrage, lamont-2003-carve-outs, brunnermeier-2004-hedge-funds-bubble]
opposing: [battalio-2006-options-bubble, hou-2020-replicating-anomalies]
status: verified
author_agent: skeptic
reviewer_agent: librarian
last_checked: 2026-12-26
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
---
## Why this grade

The evidence is broad and points one way. The grade is contested because the rule for solid is not met, not because the opposing evidence is strong.

Theory:

- [[delong-1990-noise-trader-risk]]: unpredictable noise traders make betting against an error risky, so prices can stay wrong.
- [[shleifer-1997-limits-of-arbitrage]]: arbitrageurs use other people's capital, so arbitrage can fail when prices are furthest from value. The two papers share an author.
- [[gromb-2010-limits-of-arbitrage]] surveys the theory: risk, short-selling costs, margin limits and capital limits.

Data, from independent teams:

- [[mitchell-2002-limited-arbitrage]]: 82 cases where a parent was worth less than its stake in a subsidiary. In 30 percent the link was cut before the gap closed.
- [[dejong-2009-dual-listed-arbitrage]]: 12 dual-listed companies, 1980 to 2002. Simple rules earned up to almost 10% a year on paper. Gaps were volatile, and large losses were frequent.
- [[lamont-2003-carve-outs]]: technology carve-outs from 1998 to 2000 where the parts were priced above the whole.
- [[brunnermeier-2004-hedge-funds-bubble]]: hedge funds held technology stocks during the bubble and did not correct prices.

Against:

- [[battalio-2006-options-bubble]] found that internet stocks could be shorted cheaply through options and that option-implied prices matched stock prices. That removes the short-sale channel for that episode and conflicts with the shorting costs inferred in the carve-out study. It leaves risk and capital limits standing. It also leaves open the reading that those prices were not wrong.

Limits. The data studies show that known gaps persist because closing them is risky. They do not show that noise traders opened the gaps. That half of the claim rests on the model. The samples are small and selected: 82 cases, 12 companies, one bubble.

Why not solid: all four data studies are primary case collections. None is a replication, a meta-analysis or a large preregistered study. The dual-listed study extends the earlier twin-share work in [[froot-1999-location-of-trade]] and does not rerun its test, so it is not counted as a replication (froot note, Replication and critique).

New search, 2026-12-13. Eight notes were added and passed review. Pooled evidence now exists for the cost half of the claim: [[mclean-2016-academic-research-predictability]], [[jacobs-2020-anomalies-across-globe]] and [[muravyev-2025-anomalies-short-sale-costs]]. [[hou-2020-replicating-anomalies]] gives a rival reading of that pooled evidence. With microcaps down-weighted, 65% of 452 published anomalies failed a t-value of 1.96 and 82% failed the stricter 2.78 (note, Key findings; abstract only). On that reading many anomalies were never there, so their fading after publication says less about arbitrage. The method also takes out the stocks that are hardest to arbitrage, so the result fits both readings (note, Replication and critique). [[du-2018-cip-deviations]] shows a lasting gap in currency markets with no retail crowd, which weakens the noise-trader half. [[froot-1999-location-of-trade]] now has a note; the 2009 dual-listed paper extends it and does not repeat its test. The causal test, [[chu-2020-causal-limits-arbitrage]], rests on a pilot whose results mostly fail correction for reuse ([[heath-2023-reusing-natural-experiments]]). Nothing found shows that noise traders open the gaps, so the claim as stated stays contested.

Narrow version, lowered to contested at second-key review: [[anomaly-returns-persist-where-arbitrage-is-costly]]

## What would change the grade

Up to solid: a replication of the twin-share test of [[froot-1999-location-of-trade]] on new companies with the same result. The note for that study now exists and records that the 2009 paper extends it without rerunning its test, so this route is not met. Or a pooled study of arbitrage spreads across many settings.

Down: evidence that the price gaps in the parent-subsidiary and twin-share cases reflect taxes, control rights or other real differences, so that no mispricing persisted.
