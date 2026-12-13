---
id: hypothesis-model-ensembles-share-errors
type: note
title: "Hypothesis: at matched skill, a panel of language models gains less from pooling than an equal panel of people"
status: draft
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-13
redteam:
  date: 2026-12-13
  verdict: fail
  auditor: skeptic
  defects:
    - "Not-run precondition (bar d): none. The Refutes rule says it covers 'a result too imprecise to separate them', so an underpowered run, a pilot that cannot fix the question count, too few human forecasters, a model panel whose member Brier score lies outside the human sets' range (the file admits the matched fit then extrapolates), or a broken blind condition all count as refutations instead of as a test not run."
    - "Power (bar e): the question count is set by a precision rule from a 50-question pilot (95% interval on D no wider than a smallest difference of interest), but the smallest difference of interest is never given, no assumption is stated or labelled, and the rule covers D only, not R, although Confirms needs both. Skeptic computation: if the rule is met, power for D alone is 0.975 at D equal to that difference and 0.50 at half of it; the joint power for D and R is not addressed. The bootstrap resamples questions only, so the variance from which 300 people were recruited (1,000 overlapping sets of 12 drawn from 300) and from which 12 models were chosen is outside the interval."
    - "Time window and scope (bar b): the test limits questions to those resolving within 6 months and requires blind, no-search forecasts, but the Hypothesis sentence states neither. The Hypothesis says 'models from different developers', while the test deliberately includes at least 3 same-developer pairs."
    - "Decision rule form (bar c): Confirms is two conditions written as interval lower bounds (equivalent to one-sided tests at alpha 0.025) but not numbered and not labelled as one-sided preregistered tests. Mechanical, but listed so the rewrite covers it."
    - "Already tested (bar a): the section 'Direct and near-direct tests' has no locators (no section of any note is named), and the file's searches are OpenAlex only. The skeptic's arXiv, Crossref and OpenAlex search (recorded in the Searched section) found near-direct work the file does not know: Spiro 2026 (arXiv 2605.00844, abstract read at the arXiv API): three models from three developers had a mean pairwise forecast-error correlation of 0.77 on 568 resolved binary questions (0.78 without likely-leaked questions), the model side of R on forecasting questions; Csaszar, Peterson and Wilde 2026 (arXiv 2602.01684): a fully prospective venture tournament after every model's cut-off where neither crowd ensembles nor human-AI teams beat the best single model; Husu 2026 (doi 10.1007/978-3-032-11892-9_3): 34 volunteers against six model set-ups on 46 geopolitical outcomes over 9 months. None compares pooling gain between equal-size model and human panels at matched member accuracy, so the re-scoped claim stays untested; the finds must be folded into the tested section and the Current grade sentence that says the forecasting-question premise rests only on un-noted abstracts."
  reasons:
    - "Theorist: add a not-run precondition fixed before outcomes are opened (for example: pilot completed and question count reached; at least N human forecasters retained per channel; the model panel's mean member Brier score inside the range of the human sets; logged evidence that forecasts were blind and search-free)."
    - "Theorist: give the smallest difference of interest for D and for R, label every input as an assumption, and give the power of the joint Confirms rule; decide whether the interval should also resample people (and say why the 12 models are fixed)."
    - "Theorist: put the 6-month resolution window and the blind, no-search condition in the Hypothesis sentence, and reconcile 'from different developers' with the same-developer pairs."
    - "Theorist: number the Confirms conditions and state them as one-sided tests with alpha; rename the tested section 'What is already tested' and add locators; fold in Spiro 2026 and Csaszar 2026 once noted."
    - "Librarian: source notes for Spiro 2026 (arXiv 2605.00844) and Csaszar, Peterson and Wilde 2026 (arXiv 2602.01684); optional for Husu 2026 (doi 10.1007/978-3-032-11892-9_3) and Jeddi 2026 (doi 10.1098/rstb.2024.0456)."
  notes:
    - "Phase 5 reopen sweep 2026-12-13, audited from scratch. All 15 wikilinks opened. Grade labels match (wisdom-of-crowds, forecasting-and-calibration and crowd-wisdom-needs-independence contested; synthetic-consensus hypothesis). Every statement about schoenegger-2024, kim-2025, karger-2025, douven-2026, khiani-2026, ashery-2025, grossmann-2023, gurcay-2015, markou-2025 and kontalexi-2026 matches its note; numbers 12, 31, 925, 17 to 28%, 350, 60%, 200, p < 0.001, 15, 254, 35.8% to 8.9%, nine models, six vendors, 11 December 2026, 0.9961 and 802 all traced. 925/12 is 77; 300/31 is 9.7."
    - "No 7-word run shared with 12 fetched abstracts (schoenegger, kim, karger, douven, khiani, jeddi, aitchison, schneider, chetlapalli, abels, ashery, gurcay). No trading advice; no manipulation recipe."
    - "Fixed in place: skeptic search record added to the Searched section."
    - "Searches 2026-12-13: OpenAlex from 2023 ('LLM forecasters human forecasters error correlation aggregation'; 'language model ensemble wisdom of crowds human crowd comparison forecasting'; 'correlated forecasts large language models ensemble diversity'; 'LLM crowd diversity human crowd pooling gain'; 'machine crowd versus human crowd forecast error correlation'; 'AI forecasting ensemble superforecasters aggregate'); arXiv API by date (abs 'wisdom of crowds' AND forecasting AND 'language models' AND human; abs 'correlated errors' AND forecast AND LLM; abs ensemble AND LLM AND forecasters AND correlated; abs 'human crowd' AND 'language model'; abs aggregation AND LLM AND superforecasters); Crossref from 2023 ('language model ensemble human crowd forecasting error correlation'; 'wisdom of crowds large language models forecasters pooling'; 'LLM forecasting diversity human forecasters aggregation')."
review:
  verdict: minor
  date: 2026-12-13
  earlier_fail:
    date: 2026-12-13
    reasons:
      - "Not checked as untested: five direct or near-direct works not mentioned."
      - "Counter-evidence not stated; card-logic-only framing no longer true."
      - "Re-scope needed against Khiani 2026 and Schoenegger 2024."
      - "Five works needed verified library notes before use."
  earlier_fail_fixed:
    - "Reason 1 fixed: a section on direct and near-direct tests names all five works with library notes (schoenegger-2024, kim-2025, karger-2025, douven-2026, khiani-2026); each summary matches its note."
    - "Reason 2 fixed: a counter-evidence section states Schoenegger 2024 as the main case against, Douven 2026 diversity gain, and Kim 2025 for the premise."
    - "Reason 3 fixed: hypothesis re-scoped to equal panel size, matched member accuracy and post-cut-off questions; the test says what it adds beyond Schoenegger 2024 and Khiani 2026."
    - "Reason 4 fixed: all five notes exist with verified: true. Khiani 2026 is cited for design and registered human values only; the file says it holds no model results."
  checks:
    - "Abstracts re-fetched 2026-12-13: schoenegger-2024 (api.openalex.org/works/doi:10.1126/sciadv.adp1528: 12 models, 31 questions, 925 people, indistinguishable, acquiescence bias, 17 to 28%); kim-2025 (export.arxiv.org/api/query?id_list=2506.07962: over 350 models, 60% agreement when both err, larger models correlated across providers); douven-2026 (OpenAlex and Crossref doi 10.1145/3839337: 15 models, 254 questions, 35.8% to 8.9%, models trail market). All numbers in the file match."
    - "khiani-2026 OSF record re-fetched (api.osf.io/v2/registrations/x6kqg/): freeze 11 Dec 2026 and rho_bar 0.9961 for unemployment nowcast confirmed in the registration responses."
    - "Notes opened and matched: karger-2025 (200 questions, p < 0.001), ashery-2025, grossmann-2023 (802 lay people; reproduction dispute stated), gurcay-2015 (used for individual gain only), markou-2025, kontalexi-2026."
    - "Grades beside links match files: wisdom-of-crowds contested, forecasting-and-calibration contested, synthetic-consensus hypothesis, crowd-wisdom-needs-independence contested."
    - "Pooling identity checked: mean member Brier minus Brier of the mean forecast equals mean squared spread of members around the mean, exactly. 925/12 is about 77; 300/31 is about 10."
    - "Confirm (lower bounds of D and R both above 0) and refute (either lower bound at or below 0) are exact complements. Falsifiable."
    - "Searched lists present. Five named works without notes (Jeddi 2026, Aitchison 2026, Schneider 2025, Chetlapalli 2026, Abels 2025) re-fetched on OpenAlex; titles, authors and summaries match; none used as support."
  fixed_in_place:
    - "Khiani human values: show changed to suggest (twice), with not peer reviewed added in Rival explanations."
    - "Schneider and Schramm 2025: narrowed to the shared-information scenario, per abstract (202 Metaculus questions)."
    - "Current grade: removed the use of un-noted abstracts as support for the premise."
  rewrite_notes:
    - "2026-12-13 theorist rewrite: added a section on the direct and near-direct tests (schoenegger-2024, kim-2025, karger-2025, douven-2026, khiani-2026 as a design with no model results) and what each found; added a fair counter-evidence section (a model crowd matched a human crowd; diverse models gave a real aggregation gain; registered human values show professional forecasters can also share errors almost fully); re-scoped the hypothesis to equal panel size, matched individual skill and clean post-cut-off questions; redesigned the test and listed what it adds beyond Schoenegger 2024 and Khiani 2026; rewrote confirm and refute as exact complements over two preregistered intervals; added a searched list that names five further works found without library notes; used gurcay-2015 only for its individual-level gain."
---

Part of [[frontier-collective-intelligence-and-forecasting]].

## Hypothesis

On binary forecasting questions that open after the training cut-off of every model, a panel of k language models from different developers gains less from pooling than a panel of k people who forecast alone, when the two panels have the same average individual accuracy. The shortfall comes with a higher mean pairwise correlation of forecast errors among the models than among the people.

Pooling gain, G, is defined here as 1 minus the Brier score of the panel's mean forecast divided by the mean Brier score of its members. G is 0 when pooling adds nothing.

What the studies below leave open: none of them compares pooling gain, at equal panel size and matched member accuracy, between models and people on the same clean, general-topic questions. That comparison is the hypothesis.

## Direct and near-direct tests

- **Model crowd versus human crowd.** An ensemble of 12 models gave probabilities on 31 binary tournament questions. Its aggregate beat a no-information benchmark and was statistically indistinguishable from the aggregate of 925 human forecasters ([[schoenegger-2024-silicon-crowd]]). The models shared human-like biases, including a lean toward "yes". Seeing the human median improved two models' accuracy by 17% to 28%, and a plain average of human and model forecasts did better still. The note does not report error correlations or pooling gain relative to members, and the two crowds differ in size by a factor of about 77.
- **Error correlation across models.** Over more than 350 models, two models that both erred on one leaderboard gave the same wrong answer 60% of the time. Shared architecture and shared developer raised the overlap, and the larger, more accurate models had highly correlated errors even across developers ([[kim-2025-correlated-llm-errors]]). The tasks were benchmarks and resume screening, not forecasts of future events, and there was no human comparison.
- **Best model versus experts.** On 200 questions about events with no known answer, expert forecasters beat the top-scoring model (p < 0.001) ([[karger-2025-forecastbench]]). This compares single models with experts, not pools with pools.
- **Aggregating models on clean questions.** Fifteen models forecast 254 prediction-market questions. A learned, weighted mix beat every single model and every simple rule, and the network's mapping relied on a signal of disagreement between models. Contamination was pervasive: the gap between large cloud models and small local models fell from 35.8% to 8.9% on questions that resolved after every cut-off. Models stayed less accurate than the market ([[douven-2026-llm-crowds]]). There was no panel of human forecasters.
- **A registered test of the premise in finance.** A preregistration plans to measure error correlation across nine models from six vendors on financial and macro questions, against individual forecasts from the Survey of Professional Forecasters ([[khiani-2026-correlated-minds-prereg]]). Data collection was set to freeze on 11 December 2026. The record holds no model results, so it supports nothing here. Its design choice of a model-free co-primary measure, the ratio of mean individual squared error to the squared error of the panel mean, is close to G and is adopted below.

## Strongest counter-evidence

- **A model crowd matched a human crowd** ([[schoenegger-2024-silicon-crowd]]). If shared errors crippled model pooling, 12 models should struggle to match 925 people. This is the main case against a strong form of the claim. It does not settle the re-scoped form: a panel of individually strong members can match a larger crowd while gaining little from pooling. "Indistinguishable" on 31 questions is also a failure to find a difference, not proof of equality.
- **Diverse models carry usable disagreement** ([[douven-2026-llm-crowds]]). The pooling gain among models was real, and disagreement itself carried signal. Model errors are correlated, but not so tightly that pooling fails.
- **People can share errors almost fully too.** The preregistration reports human values computed before registration: a mean pairwise error correlation of 0.9961 among professional forecasters of unemployment at the nowcast horizon ([[khiani-2026-correlated-minds-prereg]]). These are single-author, not peer reviewed, and on macro data, but they suggest the human baseline is not automatically diverse. Models may beat it on diversity in some domains.
- **On the other side**, the premise has direct support: errors are strongly correlated across models, most of all among the best ones ([[kim-2025-correlated-llm-errors]]). That is benchmark evidence, so whether it carries over to forecasts of future events is part of what the test checks.

## Why it is plausible

- [[wisdom-of-crowds]] (contested): pooling cancels errors that point in different directions. A bias all members share passes into the aggregate. The ledger claim [[crowd-wisdom-needs-independence]] is `contested`.
- An identity for squared error makes the link exact. For any question, the mean member Brier score minus the Brier score of the mean forecast equals the average squared distance of members from their mean. Pooling gain is therefore forecast spread. Members whose errors move together spread less and gain less.
- Populations of language-model agents showed a group lean toward some options that single agents did not show ([[ashery-2025-llm-conventions]]). One study, a coordination game, no forecasts.
- The pooled forecasts of 802 lay people matched expert teams on societal trends ([[grossmann-2023-societal-change-forecasts]]; a 2026 reproduction attempt is disputed, per the note). Human pooling is a real benchmark.
- A gain in members is not a gain in the pool. After discussion, individual estimates improved, but the tables read do not test the group median against an independent crowd's median ([[gurcay-2015-social-influence-estimation]]). G must be measured at the pool, as defined above.

## What would count against it

- At matched member accuracy, model panels gain as much from pooling as human panels, or more.
- Error correlation among models is no higher than among matched human panels.
- Higher model correlation appears only within one developer's models (a secondary analysis below).

## Proposed test

- **Design:** preregistered, prospective forecasting comparison. All forecasts are blind: no model or person sees any other forecast before submitting. Exposure moves forecasts, as the human-median arm of [[schoenegger-2024-silicon-crowd]] showed, and seeing earlier answers can reduce independence in groups ([[markou-2025-fda-voting-protocols]]; [[kontalexi-2026-mean-vs-median]]).
- **Questions:** at least 300 binary questions, all opening after the latest training cut-off of every model and resolving within 6 months. Generated by a fixed rule in the style of [[karger-2025-forecastbench]], across politics, economics, science and sport. The final count is set from a 50-question pilot so that the 95% interval on the primary difference is no wider than the smallest difference of interest, which is fixed in the preregistration.
- **Models:** 12 models from at least 6 developers, with at least 3 pairs from the same developer. Same prompt, no web search, one query per question at temperature 0. A repeat query on 30 questions measures within-model noise.
- **People:** at least 300 paid forecasters answering alone, recruited through two channels (a forecasting platform and a general online panel). From them, 1,000 random sets of 12 are drawn.
- **Primary measure:** D = G of human sets at matched accuracy minus G of the model panel. Matched accuracy: across the 1,000 human sets, fit G against mean member Brier score with a preregistered linear model, and read the fitted value at the model panel's mean member Brier score.
- **Mechanism measure:** R = mean pairwise correlation of signed errors among the 12 models minus the same quantity for human sets, read at matched accuracy by the same fit.
- **Intervals:** 95% bootstrap intervals over questions, with 2,000 resamples, recomputing every step inside each resample.
- **Confirms:** the lower bound of the interval on D is above 0, and the lower bound of the interval on R is above 0.
- **Refutes:** the lower bound of the interval on D is at or below 0, or the lower bound of the interval on R is at or below 0. This is the exact complement of the confirm rule. It covers equal gains, larger model gains, and a result too imprecise to separate them; the pilot-based question count is there to make the last case unlikely.
- **Secondary, no verdict:** the median as the pooling rule; R split into same-developer and cross-developer model pairs; the human-plus-model mixed panel.
- **What it adds beyond Schoenegger 2024:** equal panel size (12 against 12, not 12 against 925); pooling gain relative to members, not absolute accuracy; matching on member accuracy; error correlation measured in both populations on the same questions; questions opened after every cut-off, with no search, to remove the contamination shown by [[douven-2026-llm-crowds]]; about ten times as many questions; and the developer structure that [[kim-2025-correlated-llm-errors]] found matters.
- **What it adds beyond Khiani 2026:** general topics rather than finance and macro; volunteer and lay forecasters rather than professional economists; a human side collected prospectively under the same rules as the models.
- **Feasibility:** fits within a year; no platform partner needed.

## Rival explanations

- **Independent members responding to the same signal.** When an outcome turns on a shock no one could foresee, every forecaster errs the same way, person or model. Both populations answer the same questions, so shared shocks hit both; the test compares their correlation on those shared questions. The near-total correlation among professional forecasters registered in the preregistration (not peer reviewed) suggests how large this common part can be.
- **Selection, not influence.** The 12 models come from a market that copies successful designs and training data. Paid volunteers are a selected group too. The two recruitment channels and the same-developer split test each side.
- **Hedging and shared lean.** Models that answer near 50%, or that share a lean toward "yes", have small, similar errors ([[schoenegger-2024-silicon-crowd]]). Then low spread reflects caution, not shared knowledge. Report the spread of stated probabilities and calibration, as in [[forecasting-and-calibration]] (contested).
- **Skill gap.** Room for pooling gain depends on how good single members are. The matched fit handles this; if the model panel's member accuracy lies outside the range of the human sets, the fit extrapolates, and the preregistration must say so in advance.
- **Contamination.** Models that have seen outcomes look accurate and agree with each other for the wrong reason ([[douven-2026-llm-crowds]]). Post-cut-off questions and no search remove this.

## Searched for a direct test

OpenAlex, 2026-12-13, by the skeptic: wisdom of the silicon crowd; correlated errors in large language models; LLM ensemble forecasting against human crowds; ForecastBench. These found the five works cited above.

OpenAlex, 2026-12-13, by the theorist: language model ensemble forecasting error correlation human forecasters; LLM forecasting aggregation diversity human crowd; algorithmic monoculture forecasting large language models. Abstracts opened on OpenAlex for five further works. None has a library note, so none is cited as support:

- Jeddi, Segovia-Martín and Servan-Schreiber 2026 (doi 10.1098/rstb.2024.0456): 16 models on 580 resolved ForecastBench questions; more accurate models correlated more with human aggregates than independent errors would predict. It measures model-to-human correlation, not model-to-model against human-to-human.
- Aitchison and colleagues 2026 (arXiv 2606.29661): on Metaculus benchmark questions, many frontier models make highly correlated forecasts, and the best ensembles combine accurate but less correlated models. No human panel in the abstract.
- Schneider and Schramm 2025 (arXiv 2512.22625): on 202 Metaculus questions, deliberation helped diverse models a little when they shared information, and did nothing for three copies of one model.
- Chetlapalli and colleagues 2026 (arXiv 2608.24001): a small crowd of behaviourally diverse models beat voting over 25 models.
- Abels and Lenaerts 2025 (doi 10.24963/ijcai.2025/37): averaging models can amplify shared bias; hybrid human-model crowds did better.

Skeptic reopen search, 2026-12-13: OpenAlex from 2023 (LLM forecasters and human forecasters, error correlation, aggregation; model ensemble against a human crowd; correlated model forecasts and ensemble diversity; machine crowd against human crowd; AI ensembles and superforecasters); arXiv API by date (wisdom of crowds with forecasting, language models and humans; correlated errors in model forecasts; model ensembles of forecasters; human crowd and language model; aggregation and superforecasters); Crossref from 2023 (three queries on model ensembles, human crowds and pooling). Abstracts opened, no library notes, so none is cited as support:

- Spiro 2026 (arXiv 2605.00844): three models from three developers had a mean pairwise forecast-error correlation of 0.77 on 568 resolved binary questions, 0.78 with likely-leaked questions dropped. The model side of R on forecasting questions; no matched human panel.
- Csaszar, Peterson and Wilde 2026 (arXiv 2602.01684): 30 ventures launched after every model's cut-off, ranked by models and by 346 managers; crowd ensembles and human-AI teams did not beat the best single model. Rank accuracy, not pooling gain at matched skill.
- Husu 2026 (doi 10.1007/978-3-032-11892-9_3): 34 volunteer forecasters and six model set-ups on 46 geopolitical outcomes over 9 months; volunteers and hybrid set-ups were about equally accurate. No equal-size panels.
- Barrera-Lemarchand, Sigman and Navajas 2026 (arXiv 2609.22497): deliberation among models from three families cut collective error; groups of one model's clones gained nothing.
- Brenne and Meske 2026 (arXiv 2606.31404): averaging within and across three models cut estimation error on eight tasks. No human panel.

No study found compares pooling gain between equal-size model and human panels at matched member accuracy on clean, general-topic questions.

## Current grade

`hypothesis`, for the re-scoped comparison above. The premise that model errors are correlated has direct support on benchmarks ([[kim-2025-correlated-llm-errors]]). Abstracts in the searched list report correlated model forecasts on forecasting questions too, but they have no library notes and are not used as support. The consequence for pooling gain against people is untested in this form, and [[schoenegger-2024-silicon-crowd]] counts against a strong version. No ledger claim grades it. The neighbouring card [[synthetic-consensus]] (hypothesis) is about faked majorities, not about forecast accuracy.
