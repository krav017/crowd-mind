---
id: himmelstein-2021-forecasting-forecaster-accuracy
type: source-note
title: "Forecasting forecaster accuracy: Contributions of past performance and individual differences"
authors: ["Himmelstein, Mark", "Atanasov, Pavel", "Budescu, David V."]
year: 2021
venue: "Judgment and Decision Making, 16(2), 323-362"
doi_or_url: 10.1017/S1930297500008597
verified: true
verified_via: https://www.cambridge.org/core/services/aop-cambridge-core/content/view/914F973B8C6A9CDCD3F1EA7CF17048D2/S1930297500008597a.pdf
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: hybrid-forecasting-competition
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-14
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched at Crossref and OpenAlex; numbers re-read in the publisher PDF"
    - "between-period correlation ranges confirmed against Tables 2 and 8 of the PDF (Season 1: 0.29 to 0.41; Season 2: 0.49 to 0.66)"
    - "number fixed: the Season 2 split is 199 of 398 questions in the text, not 94; same-score Season 1 correlations added"
  redteam:
    - "2026-12-13 Phase 5 red-team, from scratch: pass. Crossref and OpenAlex re-fetched; title, three authors, JDM 16(2) 323-362, March 2021 and DOI match; is_retracted false; no Crossref update-to; CC BY-NC-ND confirms access open. Publisher PDF (verified_via) re-opened: IARPA HFC, SAGE team; Season 1 March to November 2018, core sample 326 of 559 active volunteers, 188 questions, halves of 94; Season 2 April to November 2019, 547 MTurk forecasters, 398 questions, first half 199 in the text and 94 in the Table 8 caption; Table 2 between-period values 0.29 to 0.41 with same-score 0.36, 0.40, 0.36; Table 8 0.49 to 0.66; out-of-sample test set 64 questions and 202 forecasters. All match. Second author appears on Good Judgment Project papers in the reference list. OpenAlex citing works (34) searched for comment, reply, replication, reanalysis, correction, retraction: none. No 7-word run shared with the abstract or PDF beyond a numeric phrase. frontier/review.md line 252 (0.29 to 0.66) matches. No change."
redteam_round2:
  date: 2026-12-14
  verdict: pass
  auditor: skeptic
  notes:
    - "Gate 5 red-team round 2, part A (seed 20261217), from scratch. Crossref: three authors, JDM 16(2) 323-362, March 2021, CC BY-NC-ND 3.0, no update-to. OpenAlex: is_retracted false, 34 citing works. Publisher PDF (verified_via) re-opened: Season 1 March to November 2018, 559 active, core 326, 188 questions, halves of 94; Table 2 between-period 0.29 to 0.41, same-score 0.36, 0.40, 0.36; Season 2 April to November 2019, 547 MTurk forecasters, 398 questions, first 199 in the text, Table 8 caption says 94; Table 8 between-period 0.49 to 0.66; out of sample 64 questions and 202 forecasters. All match."
    - "evidence_type primary-study is right. Critique search: all 34 citing works scanned for comment, reply, critique, replication, reanalysis, correction or retraction: none. No 7-word run shared with the abstract; no quote. No change."
---
## Thesis
Forecasting skill is a stable trait that can be measured. Early on, tests of intelligence help to spot good forecasters. Once a track record exists, past accuracy is the better guide to future accuracy.

## Method
Analysis of two seasons of the Hybrid Forecasting Competition, a geopolitical forecasting tournament funded by the same agency that funded the earlier Good Judgment Project but run later, with new forecasters and new questions. The data come from one of the competing research teams. Season 1 ran from March to November 2018 with volunteers; the core sample is 326 forecasters and 188 questions. Season 2 ran from April to November 2019 with 547 paid forecasters recruited on Amazon Mechanical Turk. Skill was scored three ways: a simple average, a hierarchical model and an item response model that allows for how close to resolution a forecast was made. Stability was tested by splitting each season into the first half of the questions to resolve and the second half. In Season 1 that is 94 and 94 questions. Season 2 had 398 questions and the text gives the first half as 199; the caption of its correlation table says 94, an inconsistency inside the paper. Record and abstract opened on OpenAlex; the full article was read in the publisher PDF.

## Key findings
- Accuracy on the first half of the questions predicted accuracy on the second half. Correlations between the two periods ran from 0.29 to 0.41 in Season 1. For the same score in both periods they were 0.36, 0.40 and 0.36.
- In Season 2 the same correlations ran from 0.49 to 0.66.
- Intelligence measured before forecasting consistently predicted accuracy.
- With little track record, psychometric measures were useful. As forecasts accumulated, past performance became the stronger predictor.
- The pattern held out of sample (202 forecasters, 64 questions) and improved weighted crowd aggregates.

## Replication and critique
No retraction (OpenAlex). No replication or critique was found among citing titles. This is the outside test of persistence that [[mellers-2015-superforecasters]] needed: a different tournament, different forecasters, and the result repeated in a second season with a very different population. Limits on independence: the second author worked on the Good Judgment Project, and the funder is the same. The stability is moderate. A correlation near 0.4 over a few months means skill is real but rankings move a lot. Periods are halves of one season, not separate years. The paper does not test training. It also does not single out an elite top 2%, which is the test run in [[katsagounos-2021-superforecasting-reality-check]]. For a critique of how the original project analysed skill and treatment effects see [[hauenstein-2024-teams-training]].

## What it changes in the map
It supplies rank stability with numbers from outside the original project. The persistence half of the forecasting-skill claim now rests on two tournaments and a third small study.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[forecasting-and-calibration]]`; claims: `[[forecasting-accuracy-differences-persist]]`, `[[forecasting-skill-is-real-and-trainable]]`; frontier: `[[frontier-collective-intelligence-and-forecasting]]`, `[[review]]`; methods: `[[forecasting]]`; synthesis: `[[unified-model]]`; other notes: `[[benjamin-2023-hybrid-forecasting]]`, `[[katsagounos-2021-superforecasting-reality-check]]`.

Forecasting skill and calibration. Weighting forecasters by track record.
