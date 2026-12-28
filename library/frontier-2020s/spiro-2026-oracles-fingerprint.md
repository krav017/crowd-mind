---
id: spiro-2026-oracles-fingerprint
type: source-note
title: "The Oracle's Fingerprint: Correlated AI Forecasting Errors and the Limits of Bias Transmission"
authors: ["Spiro, Theodor"]
year: 2026
venue: "arXiv 2605.00844 (cs.CY), preprint, not peer reviewed"
doi_or_url: https://arxiv.org/abs/2605.00844
verified: true
verified_via: http://export.arxiv.org/api/query?id_list=2605.00844
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: metaculus-resolved-binary
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-20
review:
  verdict: pass
  date: 2026-12-14
  notes:
    - "arXiv API record re-opened (export.arxiv.org/api/query?id_list=2605.00844): title, single author Theodor Spiro, v1 7 April 2026, cs.CY and cs.AI, comment 23 pages, 3 figures, 5 tables. OpenAlex W7160324019 re-opened: preprint, CC BY, is_retracted false, 6 citing works."
    - "Full text re-read in the v1 PDF. Matched at the stated printed pages: data rules and 568 and 179 questions (pp. 5-6); models, temperature 0.1, post-resolution forecasting, leakage rule, 154 of 568 (27.1%), clean 414 (p. 6); Table 1 Brier 0.183, 0.161, 0.182 against 0.084, clean 0.242, 0.212, 0.248 against 0.100, bias +0.118, +0.071, +0.140 (p. 7); Table 2 0.822, 0.748, 0.742, mean 0.771, clean mean 0.781, Mannes 0.1 to 0.3 cited (p. 8); three named causes (p. 9); Study 2 r = 0.201, beta 0.023, SE 0.025, p = 0.36, 23% power, Levene p = 0.94 (pp. 10-11); Study 3 0.874, -0.275, permutation p = 0.92, seven categories on p. 6 against five on p. 12 with a Society row in Table 5 (pp. 12-13); 1.3 effective forecasters and the printed formula (p. 14); limits (pp. 15-16); placeholder repository link (appendix E, p. 20); kappa 0.836 (appendix C)."
    - "Librarian's own reading checked: 3 / (1 + 2 x 0.77) = 1.18, and the printed variance factor differs from the standard form; the outcome-term simulation re-run with the stated settings gives 0.950, 0.845 and 0.745. Both are labelled as the librarian's reading, not paper results."
    - "Critique search: OpenAlex citing works (cites:W7160324019, 6 works) read by title; none is a reply, replication or critique. No retraction. Grade use: single-author preprint, model side only; cited correctly as near-direct, not as support for a comparison with people."
    - "No 7-word run shared with the abstract or full text other than the paper's title. Own words throughout; one short quoted term."
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits.", verdict: pass}
---
## Thesis
Three language models from three developers make nearly the same forecasting mistakes on the same questions. The author calls this an "epistemic monoculture" at the model level. He then asks whether the shared model bias has leaked into a human forecasting crowd since ChatGPT launched. On an elite platform he finds no sign of that leak. The human crowd's pre-2022 bias pattern by topic already looked like the models' pattern, which he reads as the models having inherited biases from humans, not made new ones of their own.

## Method
Record opened at the arXiv API (single author, v1 dated 7 April 2026, categories cs.CY and cs.AI, comment "23 pages, 3 figures, 5 tables") and at OpenAlex (https://api.openalex.org/works/doi:10.48550/arXiv.2605.00844: W7160324019, type preprint, CC BY, is_retracted false, no institution listed). Crossref returned "Resource not found" for the arXiv DOI. Full text read in the arXiv PDF (https://arxiv.org/pdf/2605.00844v1). Page numbers below are the printed page numbers of that PDF.

- Data (pp. 5-6, section 3): all resolved binary Metaculus questions with resolution dates from January 2019 to December 2025, at least 20 forecasters and a non-null community forecast. 568 questions in Study 1; 179 questions open across the ChatGPT launch in Study 2.
- Models (p. 6, section 3.3; prompt in appendix A, p. 19): GPT-4o, Claude Sonnet and Gemini 1.5 Pro, one fixed prompt with title and background, temperature 0.1, one probability per question. Forecasts were made in 2025, after the questions had resolved, so leakage is possible.
- Leakage screen (p. 6, section 3.3.1; appendix B, p. 19): a question is flagged as likely leaked when all three models were above 0.95 or below 0.05 and all were right. 154 of 568 (27.1%) were flagged, leaving a clean set of 414.
- Study 1 (p. 7, section 4.2): signed error is forecast minus outcome (0 or 1). Primary outcome is the pairwise Pearson correlation of those error vectors across models. Also Brier score, mean signed error and expected calibration error.
- Study 2 (pp. 9-10, sections 5.2-5.3): within-question design. Community forecast before 1 November 2022 versus after 1 February 2023, regressed on the pull toward the true outcome and the pull toward the model forecast.
- Study 3 (p. 12, section 6.2): mean model bias and mean community bias per topic category, correlated across 5 categories, before and after the ChatGPT launch. Categories were coded by two LLM runs (kappa 0.836, appendix C, p. 19).

## Key findings
- Accuracy (Table 1, p. 7): Brier scores on the full set were 0.183 (GPT-4o), 0.161 (Claude), 0.182 (Gemini) against 0.084 for the Metaculus community forecast. On the clean set: 0.242, 0.212, 0.248 against 0.100. All three models leaned toward "Yes" (mean signed error +0.118, +0.071, +0.140).
- Error correlation (Table 2, p. 8): pairwise correlations 0.822 (GPT-4o and Claude), 0.748 (GPT-4o and Gemini), 0.742 (Claude and Gemini); mean 0.771 on 568 questions. On the 414 clean questions the mean was 0.781. The paper cites Mannes, Soll and Larrick 2014 for human crowd error correlations of 0.1 to 0.3 (p. 8); that range is a citation, not a measurement in this paper.
- Effective size (p. 14, section 7.2): the author states that three models at this correlation act like about 1.3 independent forecasters.
- Study 2 (Table 3, p. 10; p. 11): community shifts correlated with the model pull at r = 0.201 (p = 0.007, N = 179). With the pull toward truth in the model, the model-pull coefficient was 0.023 (SE 0.025, p = 0.36; 95% interval -0.027 to 0.073). Power to detect an effect of that size was about 23%. No change in the spread of community forecasts (Levene p = 0.94).
- Study 3 (Table 4, p. 12; Table 5, p. 12): fingerprint correlation 0.874 before ChatGPT (p = 0.053, 5 categories) and -0.275 after (p = 0.654). A permutation test of the change gave p = 0.92 (p. 13). The author says this part is suggestive only (p. 15).
- The author names three possible causes of shared model errors without testing them: overlapping training data, convergence from human-feedback tuning, and shared transformer design (p. 9).

## Replication and critique
- Searches 2026-12-13: OpenAlex record (is_retracted false; 6 citing works listed, none a critique or replication by title); OpenAlex citing-works filter (cites:W7160324019); OpenAlex search "correlated errors language models forecasting monoculture" from 2025; arXiv API author search (one other paper by the same author, on a different topic); arXiv abstract page shows v1 only. No retraction, erratum, reply or replication found.
- Closest independent work in the library: [[kim-2025-correlated-llm-errors]] found correlated errors across many models on benchmark questions, a different task and team. [[schoenegger-2024-silicon-crowd]] found a 12-model crowd matched a human crowd on 31 questions, which cuts against the idea that shared model errors ruin pooling. [[douven-2026-llm-crowds]] reports a real aggregation gain from diverse models.
- Limits stated by the author (pp. 15-16): forecasts were made after resolution, so leakage and context mismatch remain; one prompt; Metaculus users are an elite group; Study 2 is not randomized and is underpowered; Study 3 has only 5 data points.
- Librarian's own reading, for the skeptic to check:
  - The metric is the correlation of forecast minus outcome. Both models' errors contain the same outcome term, so two well-calibrated forecasters whose own noise is fully independent will still show a high error correlation when outcomes are uncertain. A quick simulation by the librarian (true probability drawn uniformly from 0 to 1, each forecaster adds independent normal noise, clipped to 0.01-0.99, 20,000 questions, seed 1) gave error correlations of about 0.95, 0.85 and 0.75 for noise SDs of 0.1, 0.2 and 0.3. This is not a number from the paper. It means the 0.77 headline, read alone, does not separate shared model bias from shared outcome noise. A residual measure (for example, correlation of errors after removing the community forecast's error, or the same metric computed between pairs of human forecasters) would be needed. The paper does not report the model-to-community error correlation or a human-to-human figure on the same metric.
  - The comparison with the 0.1 to 0.3 human range (p. 8) mixes metrics unless the cited range uses the same signed-error measure on binary outcomes; the paper does not show that it does.
  - With the standard formula for the effective number of equally correlated forecasters, k / (1 + (k - 1) r), 3 models at r = 0.77 give about 1.18, not 1.3. The formula printed on p. 14 also differs from that standard form. The qualitative point stands either way.
  - Study 3 lists seven categories on p. 6, names five on p. 12 including Science/Environment, but Table 5 shows Society and no Science/Environment row. The category set is unclear.
  - Data and code availability (appendix E, p. 20) prints a placeholder instead of a repository link, so the analysis cannot be rerun from the paper as posted.

## What it changes in the map
- Gives near-direct, numeric evidence for the model side of R in [[hypothesis-model-ensembles-share-errors]]: three models from three developers, 568 real forecasting questions, high pairwise error correlation that survives a leakage screen. It does not give a matched human panel on the same metric, so it does not test the hypothesis's comparison of pooling gains.
- Supports the premise behind [[crowd-wisdom-needs-independence]] and [[synthetic-consensus]]: a panel of models from different firms may behave like close to one forecaster. Because of the metric issue above, treat the size of that effect as uncertain.
- The Study 2 null result is weak evidence against fast transmission of model bias into an elite human crowd; low power means it is not evidence of absence. Relevant to [[forecasting-and-calibration]] and [[wisdom-of-crowds]].

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): frontier: `[[frontier-collective-intelligence-and-forecasting]]`, `[[hypothesis-model-ensembles-share-errors]]`, `[[review]]`.

- [[hypothesis-model-ensembles-share-errors]] (frontier file; the theorist must add it to "What is already tested").
- Candidate support for [[synthetic-consensus]], [[wisdom-of-crowds]], [[forecasting-and-calibration]] and the ledger claim [[crowd-wisdom-needs-independence]], once reviewed.
