---
id: douven-2026-llm-crowds
type: source-note
title: "Wisdom of LLM Crowds: Aggregation and Contamination in Language Model Ensembles"
authors: ["Douven, Igor"]
year: 2026
venue: "ACM Transactions on Social Computing, 9(3), 1-18"
doi_or_url: 10.1145/3839337
verified: true
verified_via: https://api.crossref.org/works/10.1145/3839337
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group:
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
        - "Crossref and OpenAlex re-fetched: single author, ACM Transactions on Social Computing 9(3) 1-18, issued 7 September 2026, CC BY 4.0, abstract on both. 15 models, 254 questions, MLP and logistic aggregators, symbolic regression, 35.8% to 8.9%, moderate rank stability and the market comparison all match the abstract."
      fixes:
        - "Thesis said contamination explains 'much of the apparent skill of the largest models'. The abstract reports that the gap between large and small models shrank on clean questions, not that their skill came from contamination. Reworded."
librarian_fix_r6s:
  date: 2026-12-19
  agent: librarian
  trigger: "Gate 5 sweep r6-g1, finding F4-4: the note was written from the abstract. The full text gives the clean-subset design, the plain-mean and median scores there, and what the 35.8% and 8.9% are gaps between."
  version_read: "arXiv version 2 (dated 2026-07-22). The ACM version of record was not read: https://dl.acm.org/doi/10.1145/3839337 and https://dl.acm.org/doi/pdf/10.1145/3839337 both returned HTTP 403; no retry with another client."
  opened:
    - "arXiv HTML version 2, https://arxiv.org/html/2607.18269v2 (HTTP 200, 263,413 bytes). Read: section 1 in part, sections 2.1 to 2.8, 3 to 3.5, 4.1 to 4.5, acknowledgments, supplementary-materials statement; Tables 1 to 6."
    - "arXiv API, https://export.arxiv.org/api/query?id_list=2607.18269 (HTTP 200): one author, version 2 updated 2026-07-22."
    - "Crossref, https://api.crossref.org/works/10.1145/3839337 (HTTP 200): ACM Transactions on Social Computing 9(3), 1-18, 7 September 2026, CC BY 4.0, no update listed. OpenAlex record for the DOI (HTTP 200): abstract re-read."
  confirmed:
    - "Section 2.1: 208 questions (107 yes, 101 no); 48 resolve after 1 September 2025; 46 added; clean subset 94 (44 yes, 50 no); 254 in all; 160 used for training."
    - "Section 3.1: on the 94, logistic regression 0.241, neural network 0.264, arithmetic mean 0.313, median 0.343."
    - "Table 2: single models 0.273 to 0.413 on the 208 set. Section 3.5 and Table 6: arithmetic mean of 15 models 0.266 on the 208 set."
    - "Table 3: 35.8% and 8.9% are local-crowd against cloud-crowd gaps under the arithmetic mean (0.345 against 0.254; 0.340 against 0.312)."
    - "Section 3.4: weights follow error decorrelation (rs = +0.482), not accuracy rank (rs = -0.075)."
  corrections_to_the_old_note:
    - "Thesis said that on clean questions models still trail the prediction market. The market comparison uses all 208 questions with the market read at each model's cut-off, not the clean subset."
    - "Thesis said a crowd of models can be wiser than any single model. On the 94 clean questions that holds for the two learned mixes and also for the plain arithmetic mean, by a small margin over the best single model, read from Figure 1; it does not hold for the median, the geometric mean or the harmonic mean. (Item corrected by librarian_fix_l5 on 2026-12-20; it first said the two learned mixes only.)"
    - "Replication and critique said the abstract does not give the train and test split. The full text does: 160 older questions for fitting, 94 clean ones for scoring."
  derived_by_this_note:
    - "Mean of the fifteen Table 2 scores: 5.136 / 15 = 0.342; gap to the pooled 0.266 is 0.076, or 22%. Matches the sweep's figure of near 0.22, which is a share, not Brier points."
    - "The comparison with 0.25 is this note's; the paper does not make it."
  not_confirmed:
    - "Single-model Brier scores on the 94 clean questions: the text prints none. They were read from Figure 1 by librarian_fix_l5 on 2026-12-20 (see that block); the readings are approximate and are labelled as figure readings in the body. (Item corrected on 2026-12-20; it first left Figure 1 unread.)"
    - "Whether the ACM version of record differs from arXiv version 2. The arXiv API summary words two abstract sentences differently from the version 2 HTML abstract (outperformed against achieved lower Brier scores; match against perform comparably); the figures are the same."
  status_change: "verified to draft; reviewer_agent cleared for a skeptic re-check."
librarian_fix_l5:
  date: 2026-12-20
  agent: librarian
  answers: "review_r6sign fail (skeptic, 2026-12-20) and work/gate5/sign-r6-results.md S1b: Thesis, Key findings bullet 2, What it changes, corrections_to_the_old_note item 2, not_confirmed item 1."
  opened:
    - "https://arxiv.org/html/2607.18269v2 (HTTP 200, 263,413 bytes): Figure 1 caption (94 clean items, sorted by Brier score, 95% bootstrap brackets for single models and fixed rules, none for learned mixes); section 3.1 median sentence (0.343, behind the arithmetic mean 0.313, ahead of the geometric and harmonic means); section 4.1."
    - "https://arxiv.org/html/2607.18269v2/aggregation_results_final.svg (HTTP 200, 91,731 bytes): Figure 1, rendered with headless Chrome at 1,800 px wide and read by eye. Bar tops were also converted to the axis scale from the SVG coordinates; that conversion returns the four printed values (0.241, 0.264, 0.313, 0.343) to three decimals, so the other bars are read with the same scale."
  figure_readings:
    - "Single models, best to worst (approximate): Claude Sonnet 0.33, Claude Haiku 0.34, GPT-5.2 0.34, Gemini Flash 0.34, DeepSeek 0.35, LLaMA 3.1 0.35, Gemma 2 0.35, Gemini Pro 0.35, Claude Opus 0.37, GPT-5.4 0.37, Mistral 7B 0.38, Phi-4 0.39, GPT-5.4 Mini 0.40, Gemini FL 0.41, Qwen 2.5 0.42."
    - "Fixed rules: arithmetic mean 0.313 (printed), median 0.343 (printed), geometric or log-odds mean about 0.36, harmonic mean about 0.39. Dashed best-individual line about 0.33; dotted arithmetic-mean line 0.313."
    - "The arithmetic mean's bracket (about 0.26 to 0.37) overlaps Claude Sonnet's (about 0.25 to 0.40)."
  changes:
    - "Thesis: the plain mean also beat every single model on the clean set (small, untested margin, read from Figure 1); the median did not; learned mixes did better still."
    - "Key findings bullet 2: Figure 1 readings added, labelled as read by eye, with the overlap of intervals and the lack of a test."
    - "What it changes in the map: 'not from equal-weight averaging' replaced; all singles and all four fixed rules scored worse than 0.25."
    - "librarian_fix_r6s: corrections item 2 and not_confirmed item 1 corrected in place, each marked as corrected."
  not_confirmed:
    - "Exact single-model clean-set scores: not printed; readings above are from the figure, accurate to about 0.01."
    - "ACM version of record: not re-opened (HTTP 403 on 2026-12-19); figure taken from arXiv version 2."
  wording_check: "Script check of the changed sentences against the v2 text: no run of 7 or more words shared. No quotation added."
review_r6sign_s1b:
  date: 2026-12-20
  verdict: fail
  reviewer: skeptic
  opened:
    - "https://api.crossref.org/works/10.1145/3839337 (HTTP 200): title, Douven, ACM Transactions on Social Computing 9(3) 1-18, 7 September 2026, CC BY 4.0, no update relation."
    - "https://api.openalex.org/works/doi:10.1145/3839337 (HTTP 200): is_retracted false."
    - "https://export.arxiv.org/api/query?id_list=2607.18269 (HTTP 200): one author, published 2026-05-26, updated 2026-07-22."
    - "https://arxiv.org/html/2607.18269v2 (HTTP 200, 263,413 bytes): abstract, sections 1 to 4.5, Tables 1 to 6, footnotes 6 to 9, acknowledgments, supplementary-materials statement."
    - "https://arxiv.org/html/2607.18269v2/aggregation_results_final.svg (HTTP 200, 91,731 bytes): Figure 1, rendered with headless Chrome and read by eye."
  checked:
    - "Confirmed at their places: section 2.1 (June 2024 to March 2026, 75 traders, 208 with 107 and 101, cut-off August 2025, 1 September 2025, 48 plus 46, 94 with 44 and 50, 254, 160 for training); Table 1 (5 local, 10 cloud, March 2023 to August 2025); section 2.3 and Box 1 (no search; 12 of 3,120 and 4 of 1,410 unusable); section 2.4 (four fixed rules, MLP and logistic regression fitted on 160 and scored on 94); section 2.8 and footnote 7 (two market baselines, about 55 markets, 26%); section 3.1 (0.241, 0.264, 0.313, 0.343; 62 of 94, p = .002, permutation p = .049; 23%, permutation p = .002, 46 of 94, p = .837); Table 2 (0.273 to 0.413); Table 3 and footnote 8 (0.345 and 0.254, 35.8%; 0.340 and 0.312, 8.9%; median 33.6% and 3.1%; 13.4%); section 3.2 and Table 4 (+0.05 to +0.26, rho 0.532); section 3.3 (0.231 on 203, 0.265, 0.243); section 3.4 (+0.482, -0.075, nine negative weights); section 3.5 and Table 6 (0.098, 0.266, 1.61 to 2.64, mean 1.95, 2.01); section 4.1; section 4.4; section 4.5; acknowledgments thank two referees and an associate editor; OSF repository named."
    - "Note arithmetic: the fifteen Table 2 scores sum to 5.136, mean 0.342, gap to 0.266 is 0.076, 22%. Match. Absence search for 0.25, chance, uninform in the v2 text: no hit. Holds."
    - "Own words: no run of 7 or more tokens shared with the v2 text apart from the title (script check, whole file)."
  reasons:
    - "Thesis, second sentence: 'A plain average or median did not manage that on questions no model could have seen resolved.' False for the plain average. Figure 1 (94 clean items, bars sorted by Brier score) puts the arithmetic mean third, after the two learned mixes and before every single model; its dotted line (0.313) sits below the dashed 'best individual' line (Claude Sonnet 4.6, read by eye at about 0.33). The median (0.343) does sit behind several single models. The text does not print single-model clean scores, so the fix must say the comparison is read from Figure 1."
    - "librarian_fix_r6s, corrections_to_the_old_note, second item ('holds for the two learned mixes only') and not_confirmed, first item (single-model clean scores 'shown only in Figure 1'): Figure 1 was not read. It shows the plain mean also below every single model, and every single model above 0.32, so worse than a constant 0.5 (0.25) on the clean set."
    - "What it changes in the map: 'the gain from pooling models came from learned weights ... not from equal-weight averaging' is one-sided for the same reason. The plain mean beat the best single model on the clean set, by a margin read from the figure of about 0.01 to 0.02 that the paper does not test."
  fix_for_librarian:
    - "Thesis: state that on the 94 clean questions the plain mean of 15 models (0.313) scored better than every single model and the median (0.343) did not, read from Figure 1 (no printed single-model numbers); the learned mixes scored better still."
    - "Key findings, second bullet: add the Figure 1 reading: plain mean below the best single model (Claude Sonnet 4.6, about 0.33 by eye); every single model above about 0.32 on the clean set, worse than 0.25; median behind Claude Sonnet, Claude Haiku and GPT-5.2."
    - "What it changes in the map: replace 'not from equal-weight averaging' with what the figure shows: the plain mean beat every single model by a small, untested margin; the learned mixes gained more; all single models and both simple rules scored worse than a constant 0.5."
    - "Correct the second corrections_to_the_old_note item and the first not_confirmed item to match."
review_r6sign:
  date: 2026-12-20
  verdict: minor
  reviewer: skeptic
  scope: "Re-check of librarian_fix_l5 against review_r6sign_s1b (the earlier fail, kept above under a renamed key)."
  opened:
    - "https://api.crossref.org/works/10.1145/3839337 (HTTP 200): title, Douven, ACM Transactions on Social Computing 9(3) 1-18, issued 2026-09-07, no update or relation."
    - "https://arxiv.org/html/2607.18269v2 (HTTP 200, 263,413 bytes): Figure 1 caption (94 clean items, sorted by Brier score, 95% bootstrap brackets for single models and classical rules, none for learned mixes); section 3.1 median sentence (0.343, behind the arithmetic mean 0.313, ahead of geometric and harmonic); section 4.1 (both learned mixes below all single models and all classical rules); Sonnet named as Claude Sonnet 4.6."
    - "https://arxiv.org/html/2607.18269v2/aggregation_results_final.svg (HTTP 200, 91,731 bytes): Figure 1 rendered by the skeptic with headless Chrome at 1,800 px and read by eye; bar tops and bracket ends also converted from SVG coordinates (0 at y 297.75, 0.10 per 53.92 units, checked against the 0.30 and 0.50 gridlines)."
  checked:
    - "Figure 1 by eye and by coordinates: learned mixes 0.241 and 0.264; arithmetic mean 0.313 (dotted line 0.313); best single Claude Sonnet 0.327 (dashed 'Best individual' line 0.327); Claude Haiku 0.335, GPT-5.2 0.337, median 0.343, Gemini Flash 0.344, DeepSeek 0.345, LLaMA 3.1 0.347, Gemma 2 0.349, Gemini Pro 0.351, geometric 0.361, Claude Opus 0.369, GPT-5.4 0.372, Mistral 7B 0.380, Phi-4 0.388, harmonic 0.394, GPT-5.4 Mini 0.395, Gemini FL 0.409, Qwen 2.5 0.417. Brackets: arithmetic mean 0.260 to 0.368, Claude Sonnet 0.254 to 0.402."
    - "Every body statement from librarian_fix_l5 holds: plain mean below every single model, margin over the best 0.014; median behind Claude Sonnet, Claude Haiku and GPT-5.2 only; geometric about 0.36, harmonic about 0.39; every single model above 0.32, worst Qwen 2.5 near 0.42; brackets overlap; no test of the gap in the text; all singles and all four fixed rules above 0.25. figure_readings agree to 0.01 (GPT-5.4 Mini reads 0.395, written 0.40: inside the stated accuracy)."
    - "Unchanged statements re-checked by search of the v2 text: 0.241, 0.264, 0.313, 0.343; Table 3 35.8% and 8.9%; section 4.1 market factor 1.6 to 2.6."
    - "Own words: no run of 7 or more tokens shared with the v2 text apart from the title (script, whole file). No quotation."
    - "evidence_type primary-study, access open (CC BY 4.0), independence_group empty: correct."
  fixes:
    - "Thesis, Key findings bullet 2, What it changes, and corrections_to_the_old_note item 2: 'beat every single model by a small margin' / 'by roughly 0.01 to 0.02' read as a margin over every model, which is false for most (up to about 0.10 over Qwen 2.5). Each now says the small margin is over the best single model. Word change that narrows; no new number."
    - "Old fail block renamed review_r6sign_s1b so the key is not duplicated."
  verdict_reason: "All four fail reasons of review_r6sign_s1b fixed by the librarian; figure readings confirmed independently; one wording ambiguity narrowed in place."
---
## Thesis
A learned, weighted mix of language models can forecast better than any single model in the pool. On the 94 questions no model could have seen resolved, the plain mean of 15 models (0.313) also scored better than every single model, though its margin over the best one was small and the paper does not test it; the median (0.343) did not. The single-model comparison is read from Figure 1, which prints no single-model numbers. The learned mixes scored better than the plain mean. Much of the apparent edge of large cloud models over small local ones disappears on those clean questions, which points to answers seen in training. Read at each model's own cut-off date, the prediction market still beat every model.

## Method
Fifteen language models gave probabilities on 254 binary questions taken from Manifold Markets, a play-money prediction market (section 2.1).

Question counts (section 2.1). The first set has 208 questions with resolution dates from June 2024 to March 2026, each with 75 or more traders; 107 resolved yes and 101 no. The latest training cut-off among the models is August 2025, so the clean subset is defined as questions that resolve later than 1 September 2025. Only 48 of the 208 qualify. The author added 46 more questions chosen by the same rules, which gives a clean subset of 94 (44 yes, 50 no) and 254 questions in all. The other 160 questions of the first set are the training data for the learned mixes.

Models (section 2.2, Table 1). Five small models run locally and ten cloud models, with stated cut-offs from March 2023 to August 2025. The prompt told each model to answer from training knowledge and not to search the internet (section 2.3). After retries, 12 of 3,120 model-question queries on the first set and 4 of 1,410 on the clean subset gave no usable number.

Pooling rules (section 2.4). Four fixed rules: arithmetic mean, median, geometric (log-odds) mean and harmonic mean. Two learned rules: a small neural network and a logistic regression, both fitted on the 160 older questions and scored on the 94 clean ones. Symbolic regression was used to describe what the network had learned. Score: Brier.

Market comparison (section 2.8). Two baselines: the closing market price, and the market price at each model's cut-off date. Where a market had no trade before a cut-off, its opening probability was used; that happened for about 55 markets (26%) for each of the four earliest-cut-off models.

Version read. arXiv version 2 (https://arxiv.org/html/2607.18269v2, dated 22 July 2026), read on 2026-12-19: sections 2.1 to 2.8, 3 to 3.5 and 4.1 to 4.5. Its acknowledgments thank two referees, so it postdates review. It is not the ACM version of record: dl.acm.org returned HTTP 403 for the article page and for the PDF, and neither was read. Record and abstract read on Crossref and on OpenAlex (https://api.openalex.org/works/doi:10.1145/3839337). Crossref issue date September 2026.

## Key findings
From arXiv version 2 unless marked.
- The clean subset, 94 questions (section 3.1). Logistic regression scored 0.241 and the neural network 0.264. The arithmetic mean of all 15 models scored 0.313 and the median 0.343.
- The paper states that both learned mixes scored better than every single model and every fixed rule on those 94 questions (section 4.1). Single-model scores on the clean subset appear only as bars in Figure 1, with no printed numbers. Read from that figure by eye (bars sorted by score, 95% bootstrap intervals for single models and fixed rules): the best single model is Claude Sonnet 4.6, at about 0.33, marked by a dashed line; the plain mean's dotted line at 0.313 sits below it, so the plain mean beat every single model, and its margin over the best one is roughly 0.01 to 0.02; the two intervals overlap, and the text gives no test of this gap. The median (0.343) sits behind Claude Sonnet, Claude Haiku and GPT-5.2. The geometric mean (about 0.36) and the harmonic mean (about 0.39) sit further back. Every single model sits above about 0.32, and the worst, Qwen 2.5, near 0.42.
- Tests against the arithmetic mean (section 3.1). Neural network: better on 62 of 94 questions, sign test p = .002, permutation test p = .049. Logistic regression: a 23% lower mean score, permutation test p = .002, but better on only 46 of 94 questions, sign test p = .837. Its edge sits in a few questions.
- This note's comparison, not the paper's: a constant answer of 0.5 scores 0.25 on the Brier scale. On the clean questions the plain mean (0.313), the median (0.343) and the neural network (0.264) all scored worse than that, and the logistic regression (0.241) only just better. The paper does not draw this comparison (searched: version 2 text for 0.25, chance, uninform).
- The first set, 208 questions (Table 2; section 3.5). Single models ranged from 0.273 (Claude Sonnet 4.6) to 0.413 (Mistral 7B). The arithmetic mean of all 15 scored 0.266. Outcomes of most of these questions predate some models' cut-offs.
- Computed by this note from the fifteen printed Table 2 scores, not a figure in the paper: their unweighted mean is 0.342. The mean-rule pool's 0.266 is 0.076 below it, about 22% of that mean, on a set where leakage is possible.
- What 35.8% and 8.9% measure (Table 3). They are gaps between two pooled crowds, not between single models: the 5 local models pooled by arithmetic mean against the 10 cloud models pooled the same way. On the 208 set the local crowd scored 0.345 and the cloud crowd 0.254, a gap of 35.8%. On the 94 clean questions they scored 0.340 and 0.312, a gap of 8.9%. Under the median the gap went from 33.6% to 3.1%. On the 48 clean questions nested in the first set the gap was 13.4% (footnote 8).
- Leakage signs (section 3.2, Table 4). Every model with enough questions inside its training window was more accurate on them than on later ones, by 0.05 to 0.26. Model rankings on the 208 set and on the clean subset correlated at rho = 0.532.
- What the learned weights follow (section 3.4). Across models, the size of a logistic-regression weight correlated with how independent that model's errors were (rs = +0.482) and not with its own accuracy rank (rs = -0.075). Nine of the fifteen weights were negative.
- Symbolic regression (section 3.3). The simplest useful formula contrasts two models, Gemini Pro and Claude Haiku. It scored 0.231 on 203 questions of the first set, against 0.265 for the 15-model mean on the same questions, and 0.243 on the clean subset.
- Market (section 3.5, Table 6). This comparison uses all 208 questions, not the clean subset. The closing market price scored 0.098 against 0.266 for the model mean. With the market read at each model's cut-off, every model's score was 1.61 to 2.64 times the market's (mean 1.95), and the model mean's was 2.01 times the market's at the August 2025 cut-off.

## Replication and critique
- Single author, one question set. No comment, reply or retraction found on OpenAlex (2026-12-13).
- The learned mixes were fitted on the 160 older questions, the ones open to leakage, and scored on the clean 94. The author names this as a shift between training and test conditions and says the weights might not be stable on other training sets (section 4.5).
- The logistic regression's edge over the plain mean is not consistent across questions (sign test p = .837).
- The clean subset is small. The author calls 94 questions too few for stable model rankings and asks for 200 to 300 (section 4.5). One prompt was used, and no large open-weight model was included.
- The market is play-money. For early cut-offs many market prices are opening values set by the market's creator, a point the author tests in a footnote and reports as not changing the result (section 2.8, footnote 7).
- Code and data are said to be in an Open Science Framework repository (Supplementary materials). The repository was not opened.
- Agrees with [[karger-2025-forecastbench]] (different team) that leakage must be removed before models are scored. Qualifies [[schoenegger-2024-silicon-crowd]]: the author argues the two do not conflict, because a tournament's one-shot median is a lower bar than a live market in which traders react to each other (section 4.4).

## What it changes in the map
On clean questions a plain equal-weight mean of 15 models still beat every single model, but its margin over the best one was small, read from Figure 1, and not tested in the paper; the median did not beat the best single model. The larger gain came from learned weights that exploit differences in error patterns. Every single model, and all four fixed pooling rules, scored worse than a constant 0.5 would (0.25), by this note's comparison. Published model-versus-human comparisons on past questions should be discounted for leakage. A live prediction market stayed far ahead of the models.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): frontier: `[[frontier-collective-intelligence-and-forecasting]]`, `[[hypothesis-model-ensembles-share-errors]]`, `[[review]]`; other notes: `[[karger-2025-forecastbench]]`, `[[schoenegger-2024-silicon-crowd]]`, `[[spiro-2026-oracles-fingerprint]]`.

Wisdom of crowds. Prediction markets. Forecasting and calibration. Frontier file hypothesis-model-ensembles-share-errors.
