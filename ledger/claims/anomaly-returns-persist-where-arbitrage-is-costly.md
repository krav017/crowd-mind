---
id: anomaly-returns-persist-where-arbitrage-is-costly
type: claim
claim: Published stock-return anomalies do not vanish once known; they shrink after publication in the United States, persist in other markets, and what remains sits in stocks that are costly to trade or short
grade: contested
supporting: [mclean-2016-academic-research-predictability, jacobs-2020-anomalies-across-globe, muravyev-2025-anomalies-short-sale-costs, pontiff-1996-costly-arbitrage, chu-2020-causal-limits-arbitrage]
opposing: [heath-2023-reusing-natural-experiments, battalio-2006-options-bubble, hou-2020-replicating-anomalies]
status: verified
author_agent: skeptic
reviewer_agent: librarian
last_checked: 2026-12-27
librarian_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 read. All 8 listed notes opened, with their Replication and critique sections, and gromb-2010. 97, 58%, 241, 39, 162, 0.14%, -0.01%, 12%, 452, 65%, 96%, 82%, 98% of 161 and 93 countries match. Line that no second team with a note has repeated the non-US result: tried by library grep, holds. Units: 4 for (pontiff-1996 with mclean-2016 as one), 3 against. The US part alone would pass solid; persistence abroad rests on one study, so the joined sentence stays contested. Card limits-to-arbitrage agrees. wording_check --offline --cross: 0 prose hits.", verdict: minor, fixes: ["the one-in-ten figure is in the 2022 working paper, not in the published abstract; the sentence now says so, as the note and the card do"]}
librarian_countersign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read; two changed sentences and one list entry. Hou sentence against the hou-2020 note (Method; Key findings; Replication and critique): 452 anomalies, microcaps down-weighted, 65% fail at 1.96, 96% in trading frictions, 82% fail at 2.78, abstract only, two readings of the failures, two later papers without notes that find most anomalies replicate: all match. McLean rewording (2026-12-26) against the mclean-2016 note, Key findings: 97 predictors, 58% lower after publication, higher where the predictor portfolio sits in illiquid stocks with high idiosyncratic risk; the new sentence means what the old one meant and adds no period. Lists: 8 slugs exist, all verified true (heath-2023 reads draft pending the g-k signatures). hou-2020 as opposing is fair: it disputes how many anomalies are real. Units: supporting 4, opposing 3. Grade contested is the lower grade and stands; history rows present for solid and contested on 2026-12-13. wording_check offline cross: 0 prose hits.", verdict: pass}
grade_history:
  - {date: 2026-12-13, grade: solid, reason: "narrow version split from limits-to-arbitrage-let-mispricing-persist: a 97-predictor out-of-sample re-test, an independent 39-market repeat that its authors call a meta-analysis, and a third team's 162-anomaly borrow-fee study agree; no failed replication of the narrow statement was found"}
  - {date: 2026-12-13, grade: contested, reason: "Second-key review. The sentence is wider than its sources. Persistence outside the United States rests on one study, which reports no reliable decline and gives no return figures. The 2025 fee study finds nothing left once borrow fees are paid, so 'do not vanish' holds only before costs. The costly-stock pattern has two independent primary findings and no repeat of either."}
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "grade lowered from solid to contested; reasons in grade_history and in the body"
  notes:
    - "all seven cited notes opened; abstracts of McLean and Pontiff 2016 (OpenAlex) and Jacobs and Mueller 2020 (EconPapers) re-fetched, Muravyev 2025 also; every number in the body is in those abstracts or in a verified note"
    - "a sentence limited to the US post-publication decline would meet the solid rule: two independent teams, both re-tests"
skeptic_fix_p8:
  date: 2026-12-20
  agent: skeptic
  triage:
  - 'absence-triage-T1: X0042 (S-A)'
  opened:
  - 'library/bench/hou-2020-replicating-anomalies.md, read in full (verified: true, evidence_type replication).'
  - 'https://api.openalex.org/works/doi:10.1093/rfs/hhy131 (200): abstract rebuilt; 65%, 452, 96%, 1.96, 2.78 and 82% match; is_retracted false.'
  changes:
  - 'Why this grade, limits paragraph: the stale name-and-DOI citation marked as having no note now cites the library note, with its three failure rates and the two-readings caveat from the note.'
  lists: 'hou-2020-replicating-anomalies added to opposing: it disputes that most published anomalies are real. It does not dispute where surviving returns sit.'
  grade_effect: none; contested stands. The claim was already graded on its weakest part.
  twins: 'python3 tools/twins.py --slug hou-2020-replicating-anomalies: one other copy, map/6-markets/sentiment/limits-to-arbitrage.md, which agrees. The second ledger copy is in limits-to-arbitrage-let-mispricing-persist, fixed in the same pass.'
  status_change: verified to draft; reviewer_agent cleared; needs the librarian countersign.
  pass_2:
    date: 2026-12-26
    agent: skeptic
    triage:
    - 'work/cross-triage-rest.md, item R5: line 42, class reword'
    opened:
    - 'library/bench/mclean-2016-academic-research-predictability.md, Key findings read as they stood on 2026-12-26 (verified: true).'
    changes:
    - 'Why this grade, McLean bullet, third sentence: a 9-token run shared with the source abstract reworded from the note. The sentence now speaks of predictor portfolios concentrated in such stocks, as the note does. The triage wording said the returns stayed higher; the note gives no period for that finding, so the verb is kept as it was. No number or link changed.'
    grade_effect: 'none; contested stands. No changelog row.'
    status_change: 'none. Stays draft; reviewer_agent left empty for the librarian countersign.'
carryback_p8: {date: 2026-12-27, added: [], thin_lines_changed: 2, note: "no slug added; the two re-tests recorded in the hou-2020 note, without notes of their own, are now described and one is set against the no-second-team line"}
---
## Why this grade

Parent claim: [[limits-to-arbitrage-let-mispricing-persist]]

- [[mclean-2016-academic-research-predictability]] re-tested 97 published predictors. Returns fell 58% after publication, so part survived. They were higher for predictor portfolios concentrated in illiquid stocks with high idiosyncratic risk.
- [[jacobs-2020-anomalies-across-globe]] repeated the design on 241 anomalies in 39 markets. Only the United States showed a reliable post-publication decline. The authors call it a meta-analysis. This is the replication leg.
- [[muravyev-2025-anomalies-short-sale-costs]] covered 162 anomalies, all before short-sale costs unless stated. The average long-short return was 0.14% a month before borrow fees and -0.01% after. Without the 12% of stock-dates with high fees, no profit remained even before fees.

Second-key review, 2026-12-13. The sentence has three parts, and only one passes the solid rule.

- Shrinks after publication in the United States: passes. Two independent teams, both re-tests of published predictors, agree.
- Persists in other markets: one study. Its abstract reports no reliable decline outside the United States and gives no return figures. No second team with a note in the library has repeated it. The hou-2020 note records a 2023 paper by Jensen, Kelly and Pedersen that finds most factors hold up out of sample in data from 93 countries. That bears on this part, but it was read as an abstract, has no note and carries no weight on the grade.
- What remains sits in costly stocks: two independent teams agree, one with risk and liquidity, one with borrow fees. Each finding is original. Neither repeats the other's test. The fee study also finds an average of -0.01% a month after fees, so anomaly returns survive only before costs.

The joined sentence takes the grade of its weakest part: contested.

[[pontiff-1996-costly-arbitrage]] shows the same logic in closed-end funds but shares an author with the 2016 paper.

Limits and counter-evidence. The 39-market study infers arbitrage barriers; it does not measure them. The one causal test, [[chu-2020-causal-limits-arbitrage]], uses the Regulation SHO pilot. The 2022 working paper behind [[heath-2023-reusing-natural-experiments]] found that about one in ten significant results from that pilot survive multiple-testing correction, and does not say whether this one does (note, Replication and critique). So "anomalies weaken when shorting gets easier" is left out of the claim. [[battalio-2006-options-bubble]] found cheap synthetic shorting for internet stocks in one episode. Rival reading: [[hou-2020-replicating-anomalies]] rebuilt 452 published anomalies with microcaps down-weighted. 65% failed a t-value of 1.96, 96% in the trading-frictions category, and 82% failed the stricter 2.78 (note, Key findings; abstract only). That disputes how many anomalies are real, not where surviving returns sit. Down-weighting microcaps also takes out the stocks that are hardest to arbitrage, so the failures fit two readings: data mining, or mispricing held in hard-to-trade stocks (note, Replication and critique). The count is disputed. The note records two later papers, without notes of their own. With the original papers' methods, 98% of 161 clearly significant predictors reproduce (Chen and Zimmermann), and the Jensen paper above concludes that most factors replicate. Neither carries weight here.

The claim does not show that noise traders create these returns, and it does not rule out unmeasured risk. It describes a mechanism, not a trading rule.

## What would change the grade

Up to solid:
- A second team, on other data, finding that published anomalies keep their returns outside the United States. A source note for the 2023 Jensen, Kelly and Pedersen paper is the first step: does it test returns after publication, market by market?
- A repeat of the borrow-fee result on another fee dataset or period, or a pooled study of where post-publication returns sit.
- Or cut the sentence to the part that passes now: published anomaly returns shrink after publication in the United States and do not fall to zero before costs.

Would weaken it further:
- A pooled study that finds post-publication anomaly returns are no higher in illiquid, volatile or high-fee stocks than elsewhere.
- A re-analysis showing the non-US persistence in the 39-market study comes from data quality or anomaly construction, not from persistence.
- Evidence that the borrow-fee result fails on another fee dataset or period.

Wider claim to solid ("anomalies weaken when arbitrage gets easier"): a causal test outside the Regulation SHO pilot, or a full-text check showing the 2020 pilot result survives the multiple-testing correction.

The noise-trader half of the parent would need direct evidence that uninformed trading opens the gaps.
