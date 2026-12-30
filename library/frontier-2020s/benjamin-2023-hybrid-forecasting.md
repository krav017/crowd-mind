---
id: benjamin-2023-hybrid-forecasting
type: source-note
title: "Hybrid forecasting of geopolitical events"
authors: ["Benjamin, Daniel M.", "Morstatter, Fred", "Abbas, Ali E.", "Abeliuk, Andres", "Atanasov, Pavel", "Bennett, Stephen", "Beger, Andreas", "Birari, Saurabh", "Budescu, David V.", "Catasta, Michele", "Ferrara, Emilio", "Haravitch, Lucas", "Himmelstein, Mark", "Hossain, KSM Tozammel", "Huang, Yuzhong", "Jin, Woojeong", "Joseph, Regina", "Leskovec, Jure", "Matsui, Akira", "Mirtaheri, Mehrnoosh", "Ren, Xiang", "Satyukov, Gleb", "Sethi, Rajiv", "Singh, Amandeep", "Sosic, Rok", "Steyvers, Mark", "Szekely, Pedro A.", "Ward, Michael D.", "Galstyan, Aram"]
year: 2023
venue: "AI Magazine, 44(1), 112-128"
doi_or_url: 10.1002/aaai.12085
verified: true
verified_via: https://api.crossref.org/works/10.1002/aaai.12085
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: hybrid-forecasting-competition
status: verified
author_agent: librarian
reviewer_agent: skeptic
skeptic_twin_r5: {date: 2026-12-27, checked: "git diff HEAD. arXiv 2412.10981v1 PDF, pp. 8 and 14, sections 3.6, 5.5 and 5.6, and reference 34: random assignment, about 30 minutes, once in the second active week, reading control without tips, d = 0.56, t(410) = 3.55, up to 7% against an order by closing date and popularity: all match; the passage gives no group sizes and no preregistration for the main contrast. Deps line equals a fresh grep. wording_check offline and a 6-word check against the PDF: 0 hits.", verdict: pass}
last_checked: 2026-12-30
review:
  verdict: minor
  date: 2026-12-13
  signoff:
    - verdict: minor
      date: 2026-12-13
      scope: "library sign-off, phase 5 reopen"
      checks:
        - "Crossref (https://api.crossref.org/works/10.1002/aaai.12085) and OpenAlex re-fetched: 29 authors, AI Magazine 44(1) 112-128, CC BY-NC 4.0, no update-to; OpenAlex is_retracted false, 39 citing works now (38 when noted)."
        - "arXiv full text (https://arxiv.org/pdf/2412.10981v1, 20 pages, dated 18 February 2023) opened. Checked: RCT-B April to November 2019, 398 questions, mean duration 87.07 days, $20 per task, at least five forecasts (p. 9); 547 SAGE users, 538 control from the same pool on a different platform (pp. 6, 10); 177 of 398 with charts (p. 6); Table 1 0.3065 against 0.3398 and 0.3052 against 0.3325, d = 0.126 (p. 10); backcast 31% and 97% of the 0.0333 gap (p. 11); machine weight of eight or four average forecasters (p. 11); Table 3 means -0.021, 0.051, 0.039, 0.002 and z-Brier -0.618 against -0.545 (p. 11); correlation 0.3 (p. 13); 6% and 2%-3% (p. 13); d = 0.56 and up to 7% (p. 14); modest gains (pp. 15-16). All match."
        - "Fixed in place: Method said questions had 2 to 5 answer options; p. 9 gives 205 with two options and 193 with more than two (154 ordinal, 39 nominal) and no maximum. Replaced with those counts."
        - "independence_group hybrid-forecasting-competition is correct (same RCT-B season as himmelstein-2021; Atanasov, Budescu and Himmelstein are shared authors). No 7-word run shared with the abstract or full text other than the title. No trading advice."
redteam_fix_r1: {date: 2026-12-26, changed: "Dependents line corrected: it now lists the two frontier files that cite the note and marks the two cards it named as candidates that do not cite it."}
skeptic_redteam_fix_r1: {date: 2026-12-27, checked: "git diff 81371a7 read: only the dependents line changed. OpenAlex record and abstract re-opened (200; not retracted). Grep of map, cases, ledger, frontier and mind re-run today: the two frontier files cite the note, and the forecasting-and-calibration card now cites it too (carry-back sweep of 2026-12-26, after the librarian's edit), so 'No card cites it' had gone stale. Fixed in place: that card moved from candidate to citing file; wisdom-of-crowds still does not cite it. No fact about the study changed.", verdict: minor}
librarian_twin_r5: {date: 2026-12-27, changed: "training result given its design: random assignment, one session of about 30 minutes, reading control, what the passage leaves out; deps line lists the citing files"}
r6t_p8: {date: 2026-12-27, changed: "Replication and critique: one line added that Atanasov is also an author of mellers-2014-forecasting-tournament (Crossref author lists of both DOIs opened; one shared name of 29 and 13), stated and not linked under the rule on shared authors"}
skeptic_r6t_p8: {date: 2026-12-27, checked: "git diff HEAD read. Crossref author lists re-opened for 10.1002/aaai.12085 (29 names) and 10.1177/0956797614524255 (13 names): the one shared surname is Atanasov, in neither first nor last place: match. The rule on shared authors read in DECISIONS.md (2026-12-27): one shared name among many on other data is stated and not linked; independence_group unchanged, rightly. The mellers-2014 note is verified true. Lead cured. No neighbour line claims separate authors. wording_check offline cross: 0 prose hits. Pages opened on 2026-12-28 UTC.", verdict: pass}
redteam_fix_r2: {date: 2026-12-30, changed: "By the orchestrator, from the METH report: Method, the recalibration step works in opposite directions for single and pooled forecasts (section 3.5, p. 7)"}
skeptic_redteam_r2: {date: 2026-12-30, checked: "git diff HEAD: one sentence in Method, Aggregation, against arXiv 2412.10981v1, section 3.5, p. 7, opened today: individual forecasts made less extreme, aggregate forecasts more extreme (closer to 0% or 100%): match; the neighbouring items (recency, weights by accuracy and update habits, model forecasts weighted as several forecasters) sit on the same page. wording_check --offline --cross: 0 prose hits", verdict: pass}
---
## Thesis
A forecasting system that shows people machine forecasts and then blends human and machine forecasts can beat a human-only crowd on real geopolitical questions. The gains were consistent but small. The bigger payoff was scale: machine forecasts kept the blend accurate when fewer people answered each question.

## Method
Record opened at Crossref (title, 29 authors, AI Magazine 44(1), pages 112-128, March 2023, CC BY-NC 4.0, no update-to notice) and OpenAlex (W4361287583, is_retracted false). Abstract read at OpenAlex. The Wiley full text returned a bot check, so the full text was read in the authors' arXiv version, arXiv:2412.10981 v1 (https://arxiv.org/abs/2412.10981; arXiv lists the AI Magazine reference as its journal reference; the PDF is dated 18 February 2023). Page numbers below are pages of that arXiv PDF and may differ from the journal pages.

- Setting (p. 9): the SAGE system built by a USC-led team for IARPA's Hybrid Forecasting Competition, second trial (RCT-B), April to November 2019. 398 questions on politics, health, economics and science; 205 had two answer options and 193 had more (154 ordered, 39 unordered); mean open period about 87 days.
- People (pp. 6, 9-11): 547 SAGE forecasters recruited on Amazon Mechanical Turk, paid $20 per weekly task of at least 5 forecasts, plus small accuracy prizes. A separate control of 538 forecasters from the same pool used a different platform run by the competition's test team, with no charts or machine forecasts. 1,085 users in total.
- Within SAGE, random assignment to three arms (p. 6): B, historical data charts; C, charts plus an ARIMA machine forecast; D, C plus controls to adjust the model. Charts and model forecasts existed for 177 of the 398 questions.
- Aggregation (pp. 7-8): recent forecasts only, weights by past accuracy and update habits, a recalibration step that made single forecasts less extreme and pooled forecasts more extreme (section 3.5, p. 7), and machine forecasts entered with the weight of several average forecasters.
- Scoring (pp. 9-10): a Brier score variant from 0 (perfect) to 2, averaged over each question's open days. Up to 40 official and 60 experimental submission slots per team.

## Key findings
- **Aggregate (p. 10, Table 1).** Best official SAGE slot Brier 0.3065 against 0.3398 for the best control slot; an effect size of d = 0.126 in favour of SAGE. Experimental slots: 0.3052 against 0.3325.
- **Where the gain came from (p. 11).** In backcasting, applying SAGE's human-aggregation rule to control forecasts alone recovered about 31% of the gap. Applying it to the pooled control and SAGE human forecasts recovered about 97%. Adding machine forecasts at the aggregation stage supplied the rest.
- **Individuals (pp. 11-12, Table 3).** Arms C and D beat arm B. By mean standardised Brier, the control group scored best of all four arms (-0.021 against 0.051, 0.039 and 0.002). Only the most skilled forecasters with model access beat control (z-Brier -0.618 against -0.545 for control). The interactive arm D did not add accuracy, and its tools were rarely used.
- **Models alone (pp. 12-13).** A simple ARIMA plus exponential-smoothing ensemble beat the average human forecast but trailed the best human-only aggregate. Model and human scores correlated only about 0.3 across questions, so they failed on different questions.
- **Scale (pp. 13-14).** Forecasters who saw model forecasts produced aggregates about 6% better in Brier score; adding models at the aggregation stage cut Brier scores by a further 2% to 3% (the paper writes "2%-3% points"). No single stage was statistically significant on its own. When human forecasts were randomly removed, including models slowed the loss of accuracy.
- **Training (p. 14, section 5.5).** Users were assigned at random to one training session of about 30 minutes or to a control group. The control group read popular articles about forecasting that held no tips on accuracy. The session came once, in a user's second active week. Trained users were more accurate afterwards (d = 0.56). For this contrast the passage gives no group sizes, no test statistic and no preregistration, and it sends readers to a 2019 conference paper for detail. Animated lessons beat static ones on accuracy (t = 3.55 on 410 degrees of freedom, p < .001). The lessons also taught when to trust a machine forecast (p. 8, section 3.6), so this is not a test of training in probability alone.
- **Question matching (p. 14, section 5.6).** A question-recommender gave up to 7% lower Brier scores than an order set by closing date and popularity.
- Authors' summary (p. 16): gains from hybrid forecasting were consistent but modest.

## Replication and critique
- Crossref shows no correction or retraction; OpenAlex is_retracted false (checked 2026-12-13).
- The main contrast is not a clean randomised human-only versus hybrid test. The control ran on another platform with another team's aggregation, and the best SAGE slot also fed on control forecasts. The paper's own backcast puts most of the gain on the human-aggregation rule, with machine forecasts adding only the last few percent.
- At the individual level, model access helped only skilled forecasters; the average control forecaster did at least as well.
- The program's test team set the rules and recruitment favoured retention over accuracy incentives, as the authors note (p. 16).
- Same competition and season as [[himmelstein-2021-forecasting-forecaster-accuracy]], with shared authors (Atanasov, Budescu, Himmelstein). Hence `independence_group: hybrid-forecasting-competition`. Abeliuk, Benjamin, Morstatter and Galstyan also published a 2020 study of machine influence on these forecasters (cited as their reference 3; no note).
- One author here, Pavel Atanasov, is also an author of [[mellers-2014-forecasting-tournament]], the training study from the earlier forecasting tournament. The Crossref author lists of the two papers, 29 names here and 13 there, share that one name (https://api.crossref.org/works/10.1002/aaai.12085 and https://api.crossref.org/works/10.1177/0956797614524255, opened 2026-12-27). So the training result in this paper does not come from a fully separate set of authors. It is one shared name among many, on other data, so by the rule on shared authors the tie is stated here and the two notes are not linked.
- OpenAlex lists 38 citing works (searched 2026-12-13, all titles read). None is a comment, reply, reanalysis or failed replication. Two reviews bear on it, no note yet: Mellers and colleagues 2023, doi 10.1177/17456916231185339, and Karimi and Carvalho 2026, doi 10.1287/deca.2025.0484 (both abstracts read at OpenAlex). Both describe hybrid systems as often helping, with open problems in trust and correlated errors.

## What it changes in the map
It is the largest direct field test of a human-machine forecasting crowd in the library. It moves human-AI hybrid crowds from untested to tested once, in one competition, with small aggregate gains. It also shows that how human forecasts are weighted mattered more than adding the machine. Pre-2023 machine models here are time-series methods, not language models, so it says nothing direct about crowds that include chatbots.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[forecasting-and-calibration]]`; claims: `[[forecasting-skill-is-real-and-trainable]]`; frontier: `[[frontier-collective-intelligence-and-forecasting]]`, `[[review]]`; mind: `[[05-forecasting-protocol]]`; methods: `[[forecasting]]`; exams: `[[exam-evidence-and-dead-claims]]`; other notes: `[[katsagounos-2021-superforecasting-reality-check]]`.

Candidate card, which does not cite it yet: [[wisdom-of-crowds]]. Related note: [[schoenegger-2024-silicon-crowd]].
