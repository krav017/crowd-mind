---
id: schoenegger-2024-silicon-crowd
type: source-note
title: "Wisdom of the silicon crowd: LLM ensemble prediction capabilities rival human crowd accuracy"
authors: ["Schoenegger, Philipp", "Tuminauskaite, Indre", "Park, Peter S.", "Bastos, Rafael Valdece Sousa", "Tetlock, Philip E."]
year: 2024
venue: "Science Advances, 10(45), eadp1528"
doi_or_url: 10.1126/sciadv.adp1528
verified: true
verified_via: https://api.crossref.org/works/10.1126/sciadv.adp1528
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: tetlock-forecasting
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-20
review:
  verdict: minor
  date: 2026-12-13
  signoff:
    - verdict: minor
      date: 2026-12-13
      scope: "library sign-off, phase 5"
      checks:
        - "Crossref and OpenAlex re-fetched: five authors, Science Advances 10(45) eadp1528, 8 November 2024, not retracted. 12 models, 31 questions, 925 humans, the no-information benchmark, acquiescence bias, GPT-4 and Claude 2 gaining 17 to 28%, and the human-model average all match the abstract."
        - "independence_group tetlock-forecasting confirmed: Tetlock is on the Crossref author list."
      fixes:
        - "Thesis said single models do worse; the abstract attributes that to past research, not to this study. Reworded."
        - "Map section called it the 'first' peer-reviewed evidence; no opened page supports priority. 'First' removed."
librarian_fix_r6s:
  date: 2026-12-19
  agent: librarian
  trigger: "Gate 5 sweep r6-g1, finding F4-1: the note was written from the abstract; the open full text gives the pooling rule, what the human benchmark is, Table 2 and an open data record."
  opened:
    - "Full text, PMC11800985, through NCBI efetch, https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11800985&retmode=xml (HTTP 200, 132,184 bytes, CC BY 4.0). Read: Methods, Results of both studies, Tables 1 to 3, Discussion, Limitations, acknowledgments, data statement."
    - "Zenodo record, https://zenodo.org/api/records/12798818 (HTTP 200): title LLM Crowd Forecasting, dataset, published 2024-07-23, CC BY 4.0, two files. Both files downloaded from the record's file links (HTTP 200; 13,548 and 10,618 bytes) and their cells counted."
    - "Crossref, https://api.crossref.org/works/10.1126/sciadv.adp1528 (HTTP 200): five authors, Science Advances 10(45), 8 November 2024, no update listed. OpenAlex, https://api.openalex.org/works/doi:10.1126/sciadv.adp1528 (HTTP 200): is_retracted false."
  confirmed:
    - "Median rule: Methods, Study 1, sixth paragraph; Results, Study 1, fourth paragraph."
    - "Human benchmark is the public community median per question; 925 counts people with at least one forecast in the tournament: Methods, Study 1, second and sixth paragraphs."
    - "Table 2: 0.15, 0.16, 0.19, 0.21, 0.21, 0.22, 0.23, 0.24, 0.24, 0.25, 0.25, 0.38; human 0.19. Crowd 0.20 (SD 0.12) against human 0.19 (SD 0.19), t(60) = 0.19, p = 0.850; equivalence test not preregistered."
    - "Three models with internet access (Table 1); queries within 48 hours of question opening; 15 of 31 questions collected before the community forecast was revealed; mean forecast 57.35% and 14 of 31 resolved yes."
    - "Data Study 1.xlsx: 36 data rows, 31 forecast columns, 1,007 numeric cells by this note's count; no outcome or human column."
  corrections_to_the_old_note:
    - "Thesis said averaging; the rule is the median."
    - "Method said the model aggregate was compared with the aggregate of 925 human forecasters. The benchmark is one published community median per question; 925 is the tournament-wide count of people with at least one forecast."
    - "Key findings were from the abstract only; they now carry the full-text figures with locators."
  differences_from_the_sweep:
    - "The sweep's gain of about 0.12 is a share of the mean member score (0.0275 of 0.2275), not 0.12 Brier points. The note gives both the absolute gap and the share, labelled as its own arithmetic."
    - "The sweep says model-side gain and error agreement can be computed from the Zenodo file. The file has no outcome column, so outcomes must be added first. The note says so."
    - "The paper prints two sets of updated Study 2 scores (0.14 and 0.15; 0.13 and 0.14). Recorded, not resolved."
  not_opened: "Supplementary tables S1 to S6 (question list, per-question accuracy, pairwise tests)."
  status_change: "verified to draft; reviewer_agent cleared for a skeptic re-check."
review_r6sign:
  date: 2026-12-20
  verdict: minor
  reviewer: skeptic
  opened:
    - "https://api.crossref.org/works/10.1126/sciadv.adp1528 (HTTP 200): title, five authors in order, Science Advances 10(45) eadp1528, 8 November 2024, no update relation."
    - "https://api.openalex.org/works/doi:10.1126/sciadv.adp1528 (HTTP 200): is_retracted false, 2024-11-08."
    - "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11800985&retmode=xml (HTTP 200, 132,184 bytes): abstract, Methods, Results, Discussion, Limitations, Tables 1 to 3, acknowledgments, data statement; paragraphs counted per section from the XML."
    - "https://zenodo.org/api/records/12798818 (HTTP 200): LLM Crowd Forecasting, 2024-07-23, cc-by-4.0, two files; both files downloaded (HTTP 200, 13,548 and 10,618 bytes) and their cells counted."
  checked:
    - "Every added or changed locator, number and design detail opened at its place: Methods Study 1 paragraphs 1 to 6 (web interfaces, Metaculus tournament October 2023 to January 2024, 925 with at least one forecast, free choice of questions, 48-hour queries, 15 of 31 before the community forecast was revealed, community median read at end of entry day or day 2, median rule); Results Study 1 paragraphs 1 to 13 (1,007 and 109; 57.35, SD 20.93; 14 of 31; 0.25 benchmark; 0.20 SD 0.12, t(30) = -2.35, p = 0.026; 0.19 SD 0.19, t(60) = 0.19, p = 0.850; equivalence bounds 0.081, t(60) = 2.16 and -1.78, p = 0.017 and 0.040; F(12, 354) = 2.64, p = 0.002; 9 of 12; calibration; 38 forecasts at 50%); Table 1 internet access (Bard, Coral, GPT-4 Bing); Table 2 all twelve scores and human 0.19; Study 2 (186 and 186; 0.17 to 0.14, p = 0.003; 0.22 to 0.15, p < 0.001; exploratory 0.13, 0.14 and 0.12); Discussion paragraphs 4 and 8; Limitations; acknowledgments coding error; funding and competing interests. All match."
    - "Data file: Data Study 1.xlsx has a header and 36 rows (12 models by 3 runs), 31 forecast columns, 1,007 numeric cells, no outcome or human column. Data Study 2.xlsx has 6 rows, cells of two ranges split by a semicolon. Match."
    - "Note arithmetic re-done: mean of the twelve Table 2 scores 2.73 / 12 = 0.2275; gap 0.0275, 12%; without Coral 0.2136, gap about 0.014, 6%. Match."
    - "Own words: no run of 7 or more tokens shared with the abstract or full text (script check, whole file)."
    - "evidence_type primary-study, independence_group tetlock-forecasting, access open: right."
  fixes:
    - "Method, Study 2: locator 'Methods, Study 2, third paragraph' widened to 'third and fourth paragraphs'; the forecast ranges are in the fourth."
    - "Method, Human benchmark: 'The paper gives no count of forecasters per question' narrowed to 'The main text gives no count', since supplementary tables S1 to S6 (S2 holds distributional statistics) were not opened."
---
## Thesis
Pool the probability forecasts of several language models by taking their median, and the result forecasts about as well as the published community forecast of a human tournament. Earlier work, as the abstract summarises it, found single models trail human crowds.

## Method
Study 1. Twelve language models gave probabilities on 31 binary questions from a public tournament on the Metaculus platform, held between October 2023 and January 2024 (Methods, Study 1, second paragraph). Every model was queried through a web interface three times per question, in the first 48 hours after each question opened (first and third paragraphs). Three of the twelve had internet access: Bard, Coral and GPT-4 with Bing (Table 1). The team collected 1,007 forecasts; 109 are missing (Results, Study 1, first paragraph).

Pooling rule. The model crowd's forecast on a question is the median of the model forecasts, not their mean (Methods, Study 1, sixth paragraph; Results, Study 1, fourth paragraph). The Methods take the median over every forecast that is not missing; the Discussion, fourth paragraph, describes it as a median of each model's own median.

Human benchmark. It is one number per question: the tournament's public community median (Methods, Study 1, second and sixth paragraphs). The paper uses no individual human forecasts. The figure 925 counts the people who entered one or more forecasts anywhere in the tournament, and each of them chose how many questions to answer (second paragraph). The main text gives no count of forecasters per question. The community median was recorded at the close of the day on which the model forecast was entered, or at the close of the question's second day when the model forecast came on the first (fifth paragraph).

Timing. On 15 of the 31 questions the model data were gathered before the platform showed the community forecast to human forecasters (fifth paragraph). Every forecast was made before the outcome existed, so answers cannot have leaked from training data (Discussion, eighth paragraph).

Scoring. Brier score per question, averaged over the 31 questions. A constant forecast of 50% scores 0.25 (Results, Study 1, third paragraph).

Study 2. GPT-4 and Claude 2, without internet access, each gave a forecast range before and after being told the community median: 186 first forecasts and 186 updated ones (Methods, Study 2, third and fourth paragraphs; Results, Study 2, first paragraph).

Preregistration. The analysis plan was registered in advance on the Open Science Framework, and the paper marks the analyses that were not in it (Methods, first paragraph).

Open data. Zenodo record 12798818 (doi 10.5281/zenodo.12798818, published 23 July 2024, CC BY 4.0), opened through https://zenodo.org/api/records/12798818 on 2026-12-19. It holds two spreadsheets. `Data Study 1.xlsx` has one sheet: a header and 36 rows, three runs for each of the 12 models, with one column per question. This note counted 1,007 filled forecast cells in it, the same as the paper's total. It has no column for outcomes and none for the community medians. `Data Study 2.xlsx` has 6 rows, three runs for each of the two models; each cell holds two ranges split by a semicolon, which this note takes to be the forecast before and after. Neither file holds a human forecast.

Sources opened. Record: Crossref and OpenAlex (https://api.openalex.org/works/doi:10.1126/sciadv.adp1528), published 8 November 2024. Full text: PMC11800985 through NCBI efetch (https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11800985&retmode=xml), read on 2026-12-19: Methods, Results, Discussion, Limitations, acknowledgments, data statement and Tables 1 to 3. Supplementary tables S1 to S6 were not opened.

## Key findings
- Against the 50% benchmark: the model crowd's mean Brier score was 0.20 (SD 0.12), better than 0.25, t(30) = -2.35, p = 0.026 (Results, Study 1, fourth paragraph).
- Against the community median: 0.20 for the model crowd and 0.19 (SD 0.19) for the human benchmark, t(60) = 0.19, p = 0.850. This test was preregistered (sixth paragraph).
- Equivalence: a further test, which was not preregistered, set its bounds at d = 0.5, which the paper equates to 0.081 Brier points. Both one-sided tests passed: t(60) = 2.16, p = 0.017 at the lower bound and t(60) = -1.78, p = 0.040 at the upper. The authors say bounds that wide cannot pin down a narrow null (seventh paragraph). The acknowledgments thank two readers for finding a coding error in this test, since corrected.
- Table 2, mean Brier score by model: GPT-4 0.15; GPT-4 with Bing 0.16; Bard 0.19; Falcon-180B 0.21; Claude 2 0.21; Solar-0-70B 0.22; PaLM 2 0.23; Mistral-7B-Instruct 0.24; Qwen-7B-Chat 0.24; GPT-3.5-Turbo-Instruct 0.25; Llama-2-70B 0.25; Coral 0.38. The human benchmark has 0.19 in the same table.
- Pool against members: the crowd's 0.20 is numerically better than 9 of the 12 models, and that difference is not significant after adjustment (eighth paragraph; Discussion, fourth paragraph). Two single models, GPT-4 (0.15) and GPT-4 with Bing (0.16), were numerically ahead of both the model crowd and the human benchmark.
- Computed by this note from the twelve printed Table 2 scores, not a figure in the paper: their unweighted mean is 0.2275. The crowd's 0.20 is about 0.03 below it, which is about 12% of that mean. Without Coral the mean of eleven is 0.214 and the gap is about 0.01, or 6%. The inputs are rounded to two decimals and the models missed different questions, so these are rough.
- Differences between models: an analysis of variance over the twelve models and the human benchmark was significant, F(12, 354) = 2.64, p = 0.002. In pairwise tests only pairs that include Coral differed. The paper could show no effect of internet access (eighth paragraph).
- Yes-bias: the mean model forecast was 57.35% (SD 20.93), while 14 of the 31 questions resolved yes (second paragraph). Models also favoured round numbers: 38 forecasts of exactly 50% and none of 49% or 51% (thirteenth paragraph).
- Calibration, not preregistered: most models were poorly calibrated and the pooled forecast was overconfident (eleventh paragraph).
- Study 2: after seeing the community median, GPT-4's Brier score went from 0.17 to 0.14 (p = 0.003) and Claude 2's from 0.22 to 0.15 (p < 0.001) (Results, Study 2, second paragraph). The abstract puts the gain at 17% to 28%.
- A plain average of the model forecast and the community median scored 0.12, better than either model's updated forecast. The comparison is exploratory. The paragraph that reports it prints the updated scores as 0.13 and 0.14, not the 0.14 and 0.15 given four paragraphs earlier (Results, Study 2, sixth paragraph).

## Replication and critique
- No retraction flag on OpenAlex or Crossref (re-opened 2026-12-19: OpenAlex `is_retracted` false; Crossref lists no update). An OpenAlex search of citing works for comment, reply, replication, critique and failed (2026-12-13) found no direct critique.
- The human side is a single published median per question, from a tournament in which people picked their own questions. The comparison is 12 models against that one number. It is not 12 models against 925 people on each question, and the paper supports no ratio of crowd sizes.
- Neither the paper nor the data record holds human member forecasts. The human crowd's gain from pooling, and the error correlation between people, cannot be computed from this source. Model-side versions can be computed from the data file only after the outcomes are added by hand.
- Small question set: 31 questions. The preregistered test is a failure to find a difference. The equivalence test came later, has wide bounds and needed a coding correction. The authors name the small set as their central limit (Discussion, Limitations).
- The pool was not shown to beat its members. The paper says it could not provide that evidence after adjusting for multiple comparisons (Discussion, fourth paragraph).
- Unequal conditions: three models could search the internet, and on the other 16 of the 31 questions (this note's subtraction from the paper's 15) the community forecast may already have been visible to human forecasters when the benchmark was read.
- Interests stated in the paper: the first author has a named forecaster role at Metaculus, one author wrote some of the tournament questions (Methods, Study 1, second paragraph), and the Forecasting Research Institute funded the work.
- Later work qualifies the result. [[karger-2025-forecastbench]] (shares the author Tetlock) found that a superforecaster median beat every model entry on 200 future-only questions. [[douven-2026-llm-crowds]] found that leakage across training cut-offs inflates model scores on past questions and that models trail a prediction market; it argues the two results do not conflict, because a tournament median and a live market are different benchmarks. [[kim-2025-correlated-llm-errors]] found model errors strongly correlated, which limits what pooling can gain.
- Tetlock is also an author of the Good Judgment Project papers ([[mellers-2015-superforecasters]]).

## What it changes in the map
Peer-reviewed evidence that the median of twelve models can match a tournament's community median on 31 real questions. As evidence for pooling itself it is thin: the pool did not significantly beat its members, and two single models scored better than it. It is still the main counter-case for the claim that model ensembles share errors so much that pooling is useless. It has no human member data, so it cannot compare the gain from pooling between people and models.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): frontier: `[[frontier-collective-intelligence-and-forecasting]]`, `[[hypothesis-model-ensembles-share-errors]]`, `[[review]]`; other notes: `[[abels-2025-hybrid-human-llm-crowds]]`, `[[douven-2026-llm-crowds]]`, `[[karger-2025-forecastbench]]`, `[[khiani-2026-correlated-minds-prereg]]`, `[[kim-2025-correlated-llm-errors]]`, `[[spiro-2026-oracles-fingerprint]]`.

Wisdom of crowds. Forecasting and calibration. Frontier file hypothesis-model-ensembles-share-errors.
