---
id: karger-2025-forecastbench
type: source-note
title: "ForecastBench: A Dynamic Benchmark of AI Forecasting Capabilities"
authors: ["Karger, Ezra", "Bastani, Houtan", "Chen, Yueh-Han", "Jacobs, Zachary", "Halawi, Danny", "Zhang, Fred", "Tetlock, Philip E."]
year: 2025
venue: "International Conference on Learning Representations 2025 (per OpenAlex); arXiv 2409.19839"
doi_or_url: https://arxiv.org/abs/2409.19839
verified: true
verified_via: http://export.arxiv.org/api/query?id_list=2409.19839
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: dataset
independence_group: tetlock-forecasting
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-26
review:
  verdict: pass
  date: 2026-12-13
  signoff:
    - verdict: pass
      date: 2026-12-13
      scope: "library sign-off, phase 5"
      checks:
        - "arXiv API re-fetched (HTTPS): seven authors, first posted 30 September 2024, version dated 28 February 2025. OpenAlex lists ICLR 2025. 1,000 questions, the N = 200 subset, expert, public and model forecasts, p < 0.001 and the leaderboard all match the abstract."
        - "independence_group tetlock-forecasting confirmed: Tetlock is on the arXiv author list."
librarian_fix_r6s:
  date: 2026-12-19
  agent: librarian
  trigger: "Gate 5 sweep r6-g1, finding F4-2: the note was written from the abstract. The full text shows the human entries are pooled medians, the paper scores a pooled model entry, and member-level forecasts are public."
  opened:
    - "arXiv HTML version 5, https://arxiv.org/html/2409.19839v5 (HTTP 200, 819,103 bytes). Read: sections 1, 2, 3.2 to 3.5, 4, 5 and 6; Appendices A, B.2, D, E, G, I, J.3; Tables 2, 3, 16 to 20. Section 3.1 (question bank) and Appendices C, F, H text, K, L, M were not read."
    - "arXiv API, https://export.arxiv.org/api/query?id_list=2409.19839 (HTTP 200): seven authors, published 2024-09-30, version 5 updated 2025-02-28."
    - "Datasets page, https://www.forecastbench.org/datasets/ (HTTP 200): links the GitHub dataset repository, its Hugging Face mirror, the two individual-level human files of the 2024-07-21 round, and two direct downloads (1.3 GB and 91 MB). Footer: content licensed CC BY-SA 4.0. The two file URLs printed in Appendix I returned HTTP 404."
    - "Superforecaster file, https://raw.githubusercontent.com/forecastingresearch/forecastbench-datasets/main/datasets/forecast_sets/2024-07-21/2024-07-21.ForecastBench.human_super_individual.json (HTTP 200, 4,595,808 bytes; SHA-256 66382a5f...5629af, same as the Hugging Face copy)."
    - "Public file: the GitHub raw URL returned a Git LFS pointer (HTTP 200, 133 bytes: oid sha256 4b366108...c2b1fd, size 23,526,935). The file itself came from https://huggingface.co/datasets/forecastingresearch/forecastbench-datasets/resolve/main/datasets/forecast_sets/2024-07-21/2024-07-21.ForecastBench.human_public_individual.json (HTTP 200, 23,526,935 bytes; SHA-256 equal to the pointer's oid)."
  counted_in_the_files:
    - "Public: 47,679 records in the forecasts array; 500 distinct user_id; 189 distinct id; 41 to 63 distinct users per id (mean 49.8); 296 records with forecast below 0 or above 1."
    - "Superforecasters: 7,693 records; 40 distinct user_id; 189 distinct id; 3 to 29 distinct users per id (mean 10.5)."
    - "Method: one script loaded each JSON file and counted the forecasts array; downloads kept apart from scripts and read with python3 -I. The 1.3 GB model forecast archive was not downloaded."
  confirmed_against_the_sweep:
    - "Group medians as entries; 500 public members with 20 questions each, at least 40 responses per question; 39 superforecasters, 9 days, a group stage, at least 3 forecasts per question."
    - "Table 2: 0.096, 0.121, 0.122. Table 19: LLM Crowd rows 0.155, 0.157, 0.157; best single entry 0.123; member-style rows 0.159, 0.159, 0.168. Appendix E: 0.207, 0.214, 0.178 and pooled 0.194 to 0.197."
    - "Question sets built 10 days before the due date for people; model teams get theirs 24 hours before. CC BY-SA 4.0 for data."
    - "File counts reproduced exactly: 47,679 and 500 and 189 and 41 to 63; 7,693 and 40 and 189 and 3 to 29."
  corrections_to_the_old_note:
    - "Thesis and Key findings said expert forecasters beat the best model. The winning entry is the median of a superforecaster group, a pooled forecast."
    - "Replication and critique said ForecastBench compares models with expert forecasters. It compares model entries with two pooled human medians and also scores a pooled model entry."
  not_confirmed:
    - "Whether the public members could search the web: not stated in the sections read."
    - "Why the files hold 189 question ids and 40 superforecaster ids against the paper's 200 questions and 39 people."
    - "Which LLM Crowd row uses which pooling rule: Table 19 does not label them."
  status_change: "verified to draft; reviewer_agent cleared for a skeptic re-check."
review_r6sign:
  date: 2026-12-20
  verdict: pass
  reviewer: skeptic
  opened:
    - "https://export.arxiv.org/api/query?id_list=2409.19839 (HTTP 200): seven authors in order, published 2024-09-30, updated 2025-02-28."
    - "https://api.openalex.org/works/doi:10.48550/arxiv.2409.19839 (HTTP 200): International Conference on Learning Representations listed as a location, 2025, is_retracted false."
    - "https://arxiv.org/html/2409.19839v5 (HTTP 200, 819,103 bytes): abstract, sections 1 to 8, Appendices A, B.2, D, E, G, I, Tables 2, 3, 16, 17, 19, 20."
    - "https://www.forecastbench.org/datasets/ (HTTP 200): links the GitHub dataset repository, the two 2024-07-21 individual human files, the Hugging Face mirror, the 1.3 GB and 91 MB downloads; footer CC BY-SA 4.0."
    - "Superforecaster file from raw.githubusercontent.com (HTTP 200, 4,595,808 bytes) and from the Hugging Face mirror (HTTP 200, same SHA-256 66382a5f...5629af). Public file: GitHub raw returned the 133-byte LFS pointer (oid 4b366108...c2b1fd, size 23,526,935); Hugging Face copy HTTP 200, 23,526,935 bytes, SHA-256 equal to the oid."
    - "The two Appendix I URLs on www.forecastbench.org (HTTP 404 each)."
  checked:
    - "Sections 3.2, 3.3, 4.1, 4.2, 5.1, 5.2: 1,000 questions, 500 combination; 200-question human set, no combination questions; 8 horizons 7 days to 10 years; sets built 10 days ahead, model teams 24 hours; market questions scored against the platform crowd until resolved; missing forecasts filled with the crowd forecast or 0.5; each group scored by its median; 500 public via Prolific and Facebook, 20 random questions, at least 40 and on average 49 per question; 39 superforecasters, 9 days, group stage about halfway, at least 3 and on average 8 per question; 17 models, six set-ups, freeze values; LLM ensemble of GPT-4o, Claude 3.5 Sonnet and Gemini 1.5 Pro, three superforecaster prompts, nine forecasts, three pooling rules."
    - "Table 2 (N = 422, 76, 498): 0.118, 0.074, 0.096 [0.076, 0.116]; 0.153, 0.089, 0.121 [0.101, 0.141]; Claude 3.5 Sonnet freeze values scratchpad 0.138, 0.107, 0.122 [0.099, 0.146]; all p < 0.001; notes 1 and 4. Section 5.2: 0.136 without freeze values; r = -0.68, p = 0.003. Table 20 text: 0.076, 0.096, GPT-4o 0.130."
    - "Table 19 (N = 6,389): three LLM Crowd rows 0.155, 0.157, 0.157 (data 0.242 to 0.244, market 0.068 to 0.071), unlabelled by rule; best entry 0.123; member rows Gemini 1.5 Pro superforecaster 1 at 0.159, Claude 3.5 Sonnet superforecaster 2 at 0.159, GPT-4o superforecaster 3 at 0.168 (market 0.124 to 0.131, data 0.186 to 0.211); last row 0.171. Sections 5.2 and 6 do not discuss the pooled rows."
    - "Appendix E: Table 16 0.207, 0.214, 0.178; Table 17 median and trimmed mean 0.197, geometric means 0.194. Appendix A: CC BY-SA 4.0 data, MIT code. Appendix G: questions treated as independent. Appendix I: medians, individual forecasts forthcoming, 2024-07-21 file names. Abstract: super-human on many benchmarks."
    - "File counts re-run with python3 -I: public 47,679 records, 500 user ids, 189 question ids, 41 to 63 users per id (mean 49.8), 296 forecasts outside 0 to 1, fields as listed; superforecasters 7,693 records, 40 user ids, 189 ids, 3 to 29 per id (mean 10.5), plus searches and consulted_urls. All match."
    - "Own words: no run of 7 or more tokens shared with the full text apart from the title (script check, whole file)."
    - "evidence_type dataset, independence_group tetlock-forecasting, access open: right."
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read by the skeptic; rewording only: every changed sentence and record line compared with the old one; numbers, units, names, dates, direction, comparison group and hedges unchanged; numbers also compared by script", verdict: pass, signature: "signature written 2026-12-27 by the orchestrator on the owner's approval, from the skeptic's verdict recorded in commit 4dd8e51; note unchanged since"}
---
## Thesis
To judge machine forecasters fairly, ask only about events that have not yet happened. On such questions the pooled forecast of a group of superforecasters, their median, beat every model entry. The median of a general-public sample scored level with the best model entry.

## Method
A benchmark of 1,000 forecasting questions, generated automatically and refreshed every two weeks. Every question concerns a future event with no known answer at submission time, which rules out leakage from training data. Scores go on a public leaderboard (forecastbench.org).

Question sets (section 3.2). The model set has 1,000 questions. Half are standard yes-or-no questions; the other half pair two standard questions and ask for every yes/no combination. The human set is 200 standard questions sampled from the model set. Questions come from prediction markets and forecasting platforms and from data series. A data-series question is asked at eight horizons, from 7 days to 10 years.

Timing (section 3.2, Timeline). Question sets are built 10 days before the due date, so that a human survey can run. Model teams get their set one day (24 hours) ahead of that date. Forecasts from people and models fall due on the same date. The round reported is dated 21 July 2024 in the data file names (Appendix I).

Human groups (section 4; Appendices D and I). Each group is scored by the median of its members' forecasts on each question. That median is the group's leaderboard entry.
- General public: 500 people recruited through Prolific and Facebook adverts. Each answered 20 random questions from the 200 in a one-hour survey. Every question got 40 or more responses, 49 on average.
- Superforecasters: 39 people in a 9-day exercise. Each was given 20 random questions and could answer more. About halfway through they moved to a group stage where they could see and discuss one another's forecasts and reasons. Every question got 3 or more forecasts, 8 on average. Their forecasts are therefore not independent.

Model entries (sections 2 and 5.1). Seventeen models were run under six set-ups that vary the prompt and the information given. Some set-ups hand the model what the paper calls a freeze value: for a market question, the market's own crowd forecast on the day the set was built. A seventh entry type is a pooled one, labelled LLM Crowd in the tables: three models (Claude 3.5 Sonnet, Gemini 1.5 Pro and GPT-4o), each run with three prompts written by superforecasters, give nine forecasts per question, pooled three ways: by the median, by the geometric mean, and by the geometric mean of the log odds.

Scoring (notes to Table 2; section 3.3). Brier score. The overall score is the mean of the data-series score and the market score. Reported results cover four horizons: 7, 30, 90 and 180 days. A market question that has not yet resolved is scored against the platform's community forecast, not against an outcome. A missing model forecast is filled in: with the market's crowd forecast on a market question, with 0.5 on a data-series question.

Sources opened. Record: the arXiv API (first posted 30 September 2024; version 5 dated 28 February 2025). OpenAlex lists the work under ICLR 2025 (DOI 10.48550/arxiv.2409.19839). Full text: arXiv HTML version 5, https://arxiv.org/html/2409.19839v5, read on 2026-12-19: sections 1, 2, 3.2 to 3.5, 4, 5 and 6, Appendices A, B.2, D, E, G, I and J.3, and Tables 2, 3 and 16 to 20. Data: the datasets page https://www.forecastbench.org/datasets/ and the two human forecast files it links. The author list on arXiv gives "Chen Yueh-Han"; it is written here as surname, given name on the assumption that Chen is the surname.

## Key findings
- Table 2, the 200 human-set questions (498 scored forecasts: 422 on data series, 76 on markets), overall Brier score: superforecaster median 0.096 (95% CI 0.076 to 0.116); public median 0.121 (0.101 to 0.141); best model entry 0.122 (0.099 to 0.146). The best model entry is Claude 3.5 Sonnet with a scratchpad prompt and freeze values. Each gap to the superforecaster median has a bootstrapped p below 0.001.
- By question type in the same table: superforecaster median 0.118 on data series and 0.074 on markets; public median 0.153 and 0.089; best model entry 0.138 and 0.107.
- The top model entries all had the market crowd forecast as an input. The best entry without it scored 0.136 (section 5.2).
- With combination questions added (Table 20; section 5.2): superforecaster median 0.076, public median 0.096, best model entry (GPT-4o) 0.130. People did not answer combination questions. Their scores there are built from their answers to the two parts, assuming the parts are independent.
- Pooled model entries, Table 19 (the full 1,000-question model set, 6,389 scored forecasts): the three LLM Crowd rows score 0.155, 0.157 and 0.157 overall. The table does not say which pooling rule is which row. The best single entry in that table scores 0.123.
- Pool against its members, same table: three of the nine member entries (news, superforecaster prompt) are in the top 50, at 0.159 (Gemini 1.5 Pro), 0.159 (Claude 3.5 Sonnet) and 0.168 (GPT-4o). The other six are not listed; the table's last row scores 0.171. The pooled rows do far better than those three on market questions (0.068 to 0.071 against 0.124 to 0.131) and worse on data-series questions (0.242 to 0.244 against 0.186 to 0.211). The running text does not discuss the pooled rows' results (searched: version 5 text for crowd and ensemble).
- Appendix E, an older question set with known outcomes, used to pick the three pool members: single models scored 0.207 (GPT-4o), 0.214 (Gemini 1.5 Pro) and 0.178 (Claude 3.5 Sonnet) (Table 16). Pooled, they scored 0.194 with either geometric mean and 0.197 with the median or trimmed mean (Table 17). The pool was worse than its best member there.
- Model forecasting scores track general capability: across the Table 2 models the Brier score correlates with Chatbot Arena rating at r = -0.68, p = 0.003 (section 5.2).
- The authors contrast all this with super-human model scores on many static benchmarks (abstract).

Public data.
- Licence: the datasets are released under CC BY-SA 4.0 and the code under MIT (Appendix A).
- Version 5 says individual human forecasts were still to come (Appendix I). The datasets page, opened on 2026-12-19, now links individual-level files for the 21 July 2024 round, in a GitHub repository mirrored on Hugging Face.
- Public file (`2024-07-21.ForecastBench.human_public_individual.json`, 23,526,935 bytes, downloaded from the Hugging Face mirror; its SHA-256 matches the pointer in the GitHub repository). This note counted 47,679 forecast records from 500 user ids on 189 question ids, with 41 to 63 users per question. Fields: id, source, forecast, resolution_date, reasoning, direction, user_id. 296 records hold a forecast outside the range 0 to 1, so the raw file needs cleaning.
- Superforecaster file (`2024-07-21.ForecastBench.human_super_individual.json`, 4,595,808 bytes, downloaded from GitHub; the mirror copy is identical). This note counted 7,693 forecast records from 40 user ids on 189 question ids, with 3 to 29 users per question. It adds the fields searches and consulted_urls.
- Two counts differ from the paper and are not explained on the pages opened: 189 question ids against 200 questions, and 40 superforecaster ids against 39 people.
- The same page offers every submitted model forecast set as one 1.3 GB download and a processed set of 91 MB. Neither was downloaded.

## Replication and critique
- No retraction or comment found. The leaderboard is live, so the human-model gap in the paper is a snapshot and may have changed since.
- The human entries are pooled medians, not single experts. The headline result is one pooled human forecast against single model entries. The paper also scores a pooled model entry, but only three models go into it and its results are not discussed.
- The superforecaster median is not a pool of independent judgments: members saw and discussed each other's forecasts, and some questions rest on 3 forecasts.
- Unresolved market questions are scored against the market's community forecast. This note's caution: that rule favours entries that were handed a market crowd forecast as an input, and the top model entries all were.
- The significance tests treat questions as independent; the authors flag this (Appendix G).
- What a reanalysis could and could not do with the public files. They hold member-level forecasts from people and from models on the same future-only questions with one due date. Member accuracy is not matched, each public member answered about 20 questions, the superforecasters conferred, and the superforecaster file records web searches. This note did not search for such a reanalysis.
- Shares the author Tetlock with [[schoenegger-2024-silicon-crowd]], which found the median of twelve models level with a tournament's community median on 31 questions. The two are not in conflict: the benchmarks differ, a superforecaster median here and an open tournament's median there.
- [[douven-2026-llm-crowds]] independently stresses the same leakage problem: scores on questions that resolved before a model's training cutoff are inflated.

## What it changes in the map
Sets the standard design for testing machine forecasters: future-only questions, pooled human baselines from experts and from the public, and a public, dated leaderboard. Its data are the nearest public material for comparing people and models member by member on the same questions and date.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[forecasting-and-calibration]]`, `[[wisdom-of-crowds]]`; claims: `[[forecasting-accuracy-differences-persist]]`; frontier: `[[frontier-collective-intelligence-and-forecasting]]`, `[[hypothesis-model-ensembles-share-errors]]`, `[[review]]`; other notes: `[[douven-2026-llm-crowds]]`, `[[schoenegger-2024-silicon-crowd]]`.

Forecasting and calibration. Superforecasters. Frontier file hypothesis-model-ensembles-share-errors.
