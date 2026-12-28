---
id: simoiu-2019-wisdom-at-scale
type: source-note
title: "Studying the \"Wisdom of Crowds\" at Scale"
authors: ["Simoiu, Camelia", "Sumanth, Chiraag", "Mysore, Alok", "Goel, Sharad"]
year: 2019
venue: "Proceedings of the AAAI Conference on Human Computation and Crowdsourcing, 7, 171-179"
doi_or_url: 10.1609/hcomp.v7i1.5271
verified: true
verified_via: https://api.openalex.org/works/doi:10.1609/hcomp.v7i1.5271
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: primary-study
independence_group: simoiu-wisdom-at-scale-dataset
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-20
librarian_fix_l5:
  date: 2026-12-20
  agent: librarian
  answers: "work/gate5/sweep-r6-g4.md F1-1 and F1-2 (Requests): conditions, median display, prediction domains, Table 3, no-rebound result, public data; shared independence group with kontalexi-2026."
  opened:
    - "https://ojs.aaai.org/index.php/HCOMP/article/download/5271/5123 (HTTP 200, 874,969 bytes, application/pdf): 9 printed pages, pp. 171-179, text layer on every page (5,951 to 11,487 characters per page). Read all of pp. 171-179, including Tables 1 to 3, the captions of Figures 3 to 7 and the data availability statement."
    - "https://api.openalex.org/works/doi:10.1609/hcomp.v7i1.5271 (HTTP 200): four authors, volume 7, pp. 171-179, is_retracted false."
    - "https://github.com/stanford-policylab/wisdom-of-crowds and https://api.github.com/repos/stanford-policylab/wisdom-of-crowds: HTTP 403 both; the repository was not read. No workaround tried."
  changes:
    - "Method: four randomized conditions, what each showed, first three respondents blind, Mechanical Turk, pay, gamification, question sourcing, scoring by percentile rank, social arms benchmarked against control respondents."
    - "Key findings: 66 and 60 question-level, 86 and 87 domain-level ranks with standard errors; Table 3 for all four conditions; significance as the paper states it; Figure 7 no-rebound result; 'herding sometimes' replaced by 'one display out of three'."
    - "Prediction domains described from p. 174 and Table 2, including a mismatch between the two."
    - "Removed 'the opened abstract gives no effect sizes'. Replication and critique: Kontalexi 2026 reanalysis of the same data named; data availability; Table 3 oddity."
    - "independence_group set to simoiu-wisdom-at-scale-dataset, the same value as kontalexi-2026-mean-vs-median."
    - "status verified to draft; reviewer_agent cleared."
  not_confirmed:
    - "The public data set itself (GitHub, HTTP 403)."
    - "Figures 6 and 7 values: not read; only the captions and the text about them were used."
    - "Preregistration: none mentioned in the text read; not searched elsewhere."
  wording_check: "Script check of the whole file against the extracted text of pp. 171-179: no run of 7 or more words shared apart from the title. No quotation used."
review_r6sign:
  date: 2026-12-20
  verdict: minor
  reviewer: skeptic
  opened:
    - "https://api.openalex.org/works/doi:10.1609/hcomp.v7i1.5271 (HTTP 200): title, Simoiu, Sumanth, Mysore, Goel, 2019, HCOMP volume 7, pp. 171-179, is_retracted false."
    - "https://ojs.aaai.org/index.php/HCOMP/article/download/5271/5123 (HTTP 200, 874,969 bytes, application/pdf): pdfinfo 9 pages, text on all 9 (4,630 to 6,440 characters per page plain, 6,002 to 11,556 with layout). Read pp. 173-179 in full; Table 2 (p. 175) and Table 3 (p. 177) read as extracted text."
  checked:
    - "p. 173: up to 1,000 questions in 50 domains of 20. p. 174: about 100 undergraduates drew questions at random; six pilots; 5 of 50 domains ask a chance of a future event, scored 100 or 0; four randomized conditions as described, first three respondents blind; three weeks; $0.40 per domain, bonus 0 to $0.20, average $0.10, about $9 an hour; avatars and timer; English-speaking US respondents only. p. 175: Table 2 Prediction rows are three chance questions, a Rotten Tomatoes rating and an NCAA round; crowd rank method with averaged ties. pp. 175-176: social arms benchmarked to control respondents. p. 176: about 510,000 answers from 1,707 people, more than 100 per question per arm; 66 (s.e. 0.8) and 60 (s.e. 0.6); 86 (s.e. 2.9) and 87 (s.e. 2.2); more than 20 points. p. 177: retail prices 32 points, country population 13 points; Table 3 caption 20 numerical and 30 categorical domains; all sixteen ranks and the eight absolute values (0.22, 0.17, 0.16, 0.19; 0.72, 0.72, 0.71, 0.67) match. p. 178: consensus worse in all four cells, numerical domain-level not significant, other three significant; most recent and most confident not significant; Figure 7 caption and text on no rebound and anchoring despite the shown count. p. 179: data on GitHub."
    - "Absence: no preregistration word in the text (searched preregist, pre-regist: 0 hits)."
    - "Own words: no run of 7 or more tokens shared with the extracted text apart from the title, venue name and GitHub address (script, whole file). No quotation."
    - "evidence_type primary-study, access open, independence_group simoiu-wisdom-at-scale-dataset shared with kontalexi-2026-mean-vs-median: correct."
  fixes:
    - "Method, Scoring: 'ranks each person's total over the 20 questions' became 'overall score on the 20 questions'. The paper (p. 176) uses the count correct for categorical domains and the mean question rank for numerical ones, so 'total' was wrong for numerical domains."
    - "librarian_fix_l5 opened item: cut 'the 10th PDF page is empty'; pdfinfo reports 9 pages."
---
## Thesis
Earlier demonstrations of crowd wisdom used different tasks, sample sizes and methods, so nobody could say how far the effect generalises. This study runs one design across many domains to find out, and adds a randomized test of three ways of showing earlier answers.

## Method
Read from the full paper (AAAI open access PDF, pp. 171-179).
- **Questions.** 1,000 questions in 50 domains of 20 questions each: 20 domains with numerical (open-ended) answers and 30 with categorical answers (p. 173; Table 3 caption, p. 177). A volunteer group of about 100 undergraduates drew the questions at random from online lists, and six small pilots checked wording and difficulty (p. 174).
- **Prediction domains.** The text says 5 of the 50 domains asked for the chance of a future event on a 0 to 100% scale, scored as 100 if it happened and 0 if not (p. 174). Table 2 (p. 175) lists five domains under Prediction, but only three of them ask for a chance: political events before a 2017 date, Academy Award winners, and technology or business events before a 2017 date. The other two ask for a Rotten Tomatoes rating and for the round an NCAA basketball team would reach in 2017 (categorical). The two places do not fully agree.
- **Conditions.** Each participant was randomly assigned to one of four arms (p. 174). Control: no information on others. Most recent: the last three answers. Most confident: three earlier answers with the highest self-rated confidence. Consensus: the running median for numerical questions, and the three most frequent choices for categorical ones. In all three social arms the first three respondents saw nothing.
- **Platform and pay.** Amazon Mechanical Turk, three weeks, United States only. $0.40 per finished domain plus a rank-based bonus of up to $0.20 (average $0.10), about $9 an hour; avatars and a per-question timer added a game element (p. 174).
- **Sample.** About 510,000 answers from 1,707 people; on average more than 100 people answered each question in each arm (p. 176).
- **Scoring.** The crowd answer is the median (numerical) or the most chosen option (categorical). Its accuracy is its percentile rank among individual answers, by distance from the truth, ties averaged. A domain-level score ranks each person's overall score on the 20 questions. Crowds in the social arms are ranked against control respondents (pp. 175-176).
- No preregistration is mentioned in the text.

## Key findings
- **Crowd against individuals, control arm.** Mean question-level crowd rank was 66 (s.e. 0.8) for numerical and 60 (s.e. 0.6) for categorical questions. At the domain level it was 86 (s.e. 2.9) and 87 (s.e. 2.2), more than 20 points higher (p. 176). Some categorical crowds ranked below 50, which the authors put down mostly to how ties are ranked.
- **Why the domain level is higher.** Domains where the same people did not do well every time gained most when scores were summed: 32 points in a retail-price domain against 13 in a country-population domain, where a steady group of strong respondents beat the crowd (p. 177, Figure 5).
- **Table 3, p. 177** (mean crowd rank; numerical, then categorical; question level, then domain level):
  - Control: 66, 60; 86, 87.
  - Most recent: 69, 60; 88, 85.
  - Most confident: 67, 59; 81, 83.
  - Consensus: 63, 57; 81, 80.
- **What was significant** (p. 178). Consensus scored below control in all four cells; three of the gaps were significant, and the numerical domain-level gap was not. Neither of the other two social arms differed significantly from control. So one display out of three, the running consensus, lowered crowd rank.
- **Absolute accuracy, same table.** For categorical questions the crowd was right on 72% of questions in control and 67% under consensus. For numerical questions the table prints mean absolute relative error of 0.22 in control and 0.19 under consensus (0.17 and 0.16 in the other two social arms), lower error with the display. The paper does not comment on this.
- **No rebound** (p. 178, Figure 7). Questions were split by whether the first three, always blind, answers started accurate or not. Under consensus, questions with a poor start did not recover; in the most-recent and most-confident arms they did. The authors read this as anchoring on the shown consensus, even though the number of answers behind it was shown.

## Replication and critique
- OpenAlex lists no retraction (re-checked 2026-12-20). Conference paper, with lighter review than a journal.
- The data and the question media are stated to be public on GitHub (p. 179). The repository returned HTTP 403 here and was not read.
- [[kontalexi-2026-mean-vs-median]] reanalyses the control and consensus arms of these data for the 20 numerical domains. It is not an independent study; both notes carry the same independence group.
- Limits: Mechanical Turk with game-like pay; people, not questions, were randomized; accuracy is a rank against other answers, not a proper scoring rule; the event questions resolved in 2017. The rise in rank and the fall in absolute error under some displays point in different directions in Table 3 and are not reconciled in the text.
- A broad conceptual replication of [[galton-1907-vox-populi]] by an unrelated team. On social influence it agrees with [[lorenz-2011-social-influence-wisdom]] for one display only. Results that social information can help, as in [[becker-2017-network-dynamics-wisdom]] and [[jayles-2017-social-information]], are not contradicted: two of the three displays did no harm.

## What it changes in the map
Crowd wisdom becomes a measured average with wide spread: reliable over a set of questions, unreliable on any one. It also makes the display format a variable. A shown running consensus lowered crowd rank and locked in bad starts; showing a few recent or confident answers did not.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[wisdom-of-crowds]]`; claims: `[[crowd-wisdom-needs-independence]]`, `[[exchange-after-first-estimates-helps]]`; frontier: `[[frontier-collective-intelligence-and-forecasting]]`, `[[hypothesis-blind-first-forecast-gain]]`, `[[review]]`; mind: `[[05-forecasting-protocol]]`, `[[write-a-forecast]]`; methods: `[[forecasting]]`; other notes: `[[galton-1907-vox-populi]]`, `[[kontalexi-2026-mean-vs-median]]`.

Wisdom of crowds and its conditions. Herding and information cascades.
