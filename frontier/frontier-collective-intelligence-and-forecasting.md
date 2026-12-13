---
id: frontier-collective-intelligence-and-forecasting
type: note
title: "Frontier review: collective intelligence and forecasting after 2020"
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-13
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Full check run. All 25 cited source notes and the 10 cards and 5 ledger claims opened; every grade beside a link matches its file. Abstracts re-fetched at OpenAlex for becker-2019, himmelstein-2021, grossmann-2023, bailey-2022, da-2020, becker-2021, frey-2021, almaatouq-2020, pfander-2025, ashery-2025 and katsagounos-2021; directions, sample sizes and percentages match, none retracted. Himmelstein correlations (0.29 to 0.41, 0.49 to 0.66; n 326 and 547) checked in Tables 2 and 8 of the publisher PDF. Katsagounos counts (195 engaged, 14 questions, 38 in the top 25%, 2 in the top 2%) checked in the PMC full text."
    - "Moved in place: grossmann-2023 from Shown to Suspected. It is one paper; the bin rule needs replication or more than one large study. Heading narrowed from 'credentials' to expert teams on societal trends; the two 2026 reproduction reports, whose conclusions are unread, are now stated."
    - "Fixed in place: item 1 said 1,120 people were all in networks; the count includes control groups. Gurcay-2015 flagged as not showing the gain is at group level. Item 2 now states the shared funder. Pfander item narrowed from 'lay crowds' to individual ratings, with the authors' crowd reading marked as theirs. Three What-changed bullets softened: the harm side is suspected, deliberative rules 'can' cancel polarization, and committed-minorities has human evidence plus one model-only study."
    - "Fixed in place: two Unknown bullets on language models stated a world-level gap. OpenAlex search on 2026-12-13 found outside studies: Schoenegger 2024 (doi 10.1126/sciadv.adp1528), Karger 2025 ForecastBench (arXiv 2409.19839), Kim 2025 correlated errors (arXiv 2506.07962). The bullets now say the library has no note on them; they are not cited as support."
    - "Searches for critiques, failed replications and retractions (OpenAlex citing works for becker-2021, da-2020, grossmann-2023, almaatouq-2020, pfander-2025; 2026-12-13) found no failed replication or retraction. A 2026 methodological critique of the short-headline paradigm (doi 10.1016/j.metip.2026.100286) bears on pfander-2025; it has no note."
    - "No trading advice, no manipulation recipe, no close wording found."
---
Scope: crowd estimates, deliberation, forecasting tournaments, prediction markets, human-AI crowds and model ensembles. Market material describes mechanisms only. Cards used: [[wisdom-of-crowds]] (contested), [[forecasting-and-calibration]] (contested), [[informational-cascades]] (contested), [[group-polarization]] (contested), [[informational-conformity]] (contested), [[analyst-herding]] (contested), [[network-degree-and-hubs]] (contested), [[epistemic-vigilance]] (contested), [[committed-minorities]] (contested), [[synthetic-consensus]] (hypothesis).

## Shown

**Exchange after a private first estimate lowers the error of the crowd average.** [[becker-2019-wisdom-partisan-crowds]] is preregistered; its first experiment had 1,120 people in groups of 35, counting evenly connected networks and no-exchange controls. The error of the group mean fell in all 24 networks, by 35% on average; a second experiment found 31%. Unrelated labs agree: [[jayles-2017-social-information]], [[gurcay-2015-social-influence-estimation]] (its abstract does not say the gain is in the group average), and [[navajas-2018-debates]] (N = 5,180), where the average of four group answers beat thousands of first answers. Limits: numeric questions with a true answer, and no outside replication of the exact design. Ledger: [[exchange-after-first-estimates-helps]] (solid).

**Accuracy differences between forecasters persist.** [[himmelstein-2021-forecasting-forecaster-accuracy]] used a later tournament with new forecasters. First-half accuracy correlated with second-half accuracy at 0.29 to 0.41 among 326 volunteers and 0.49 to 0.66 among 547 paid forecasters. [[katsagounos-2021-superforecasting-reality-check]], an outside conceptual replication with 195 engaged experts and 14 questions, confirmed 38 forecasters in the top 25% band and only 2 in the top 2% band. [[mellers-2015-superforecasters]] is the original project. The later tournament had the same funder, and one Himmelstein author worked on the original project. The stability is moderate; rankings move. Ledger: [[forecasting-accuracy-differences-persist]] (solid).

**People discount what others tell them.** [[bailey-2022-weight-of-advice-meta]] pooled 129 datasets with 17,296 participants. People moved 32%, 37% and 48% of the way toward advice from low, neutral and high quality advisers. The setting is private advice, not a crowd.

## Suspected

- **Expert teams did not beat simple benchmarks on societal trends.** [[grossmann-2023-societal-change-forecasts]] ran two tournaments with preregistered forecasts, 86 and 120 teams of social scientists, monthly series for one year. On average the teams did no better than a historical mean, a random walk, a linear trend, or the pooled forecasts of 802 lay people. Domain expertise, simple models and prior data helped. One paper; the horizon included the pandemic. Two 2026 reproduction reports exist, and their conclusions were not read.
- **Seeing others before the first answer hurts the aggregate.** Two unrelated teams agree. [[frey-2021-sequential-wisdom]]: visible earlier votes made majorities wrong more often, and on hard tasks a wrong majority stayed wrong. [[da-2020-harnessing-wisdom-crowds]]: randomized blind forecasts on an earnings platform gave a more accurate consensus. Neither is a replication or preregistered, and both lack sample sizes in their notes, so the ledger holds [[crowd-wisdom-needs-independence]] at contested.
- **Exchange improves averages and worsens votes.** One lab, one new dataset plus three reanalysed ([[becker-2021-crowd-classification]]). Influence grew the first majority whether it was right or wrong.
- **Influence that follows proven accuracy helps.** One paper, 719 and 702 participants: networks free to rewire had 18% lower group error than fixed ones, 40% after adapting ([[almaatouq-2020-adaptive-networks]]). The task gave fast, exact feedback.
- **Network shape alone does not predict the result.** A pooled reanalysis of four datasets, 2,885 people, not independent of them ([[almaatouq-2022-initial-estimates]]).
- **Short training improves forecasts.** [[chang-2016-forecasting-training]] reports 6 to 11% better Brier scores. [[hauenstein-2024-teams-training]] reanalysed the same project and found the training and teaming effects reduced, removed or reversed. Ledger: [[forecasting-skill-is-real-and-trainable]] (contested).
- **Deliberation polarizes only without structure or mix.** [[hobolt-2023-partisan-echo-chambers]], preregistered, 724 partisans: same-party talk widened the policy gap by more than 1 point on a 0 to 10 scale against mixed talk. [[fishkin-2021-america-one-room]] (526 deliberators, 844 controls) and [[luskin-2022-deliberative-distortions]] (2,601 group-issue pairs) found no routine polarization, but share one programme. [[gronlund-2015-enclave-deliberation]] is the outside test. Ledger: [[unstructured-like-minded-talk-polarizes]] (contested).
- **Lay people tell true news from fact-checked false news.** A preregistered meta-analysis of 194,438 participants found true news rated more accurate than false, d = 1.12 ([[pfander-2025-news-judgements-meta]]). These are individual survey ratings; the authors read them as support for crowd fact-checking. The false items were already fact-checked. Posts that community raters flagged spread less, in one observational study ([[drolsbach-2023-community-fact-checked]]).
- **Model populations behave like crowds.** Language-model agents converged on conventions and showed a group lean that single agents lacked ([[ashery-2025-llm-conventions]]). One study, no humans.

## Unknown

- Prediction markets after 2020. The library holds no source note that tests one.
- Whether language models forecast as well as human crowds, and whether pooling several models gains what pooling people gains. Outside studies exist (a 2024 test of a model ensemble against a tournament crowd, a 2025 forecasting benchmark, a 2025 study of error correlation across models), but the library holds no source note for them, so none is cited here.
- Human-AI hybrid crowds. [[himmelstein-2021-forecasting-forecaster-accuracy]] draws on a hybrid competition, but its note reports no human-machine comparison. Outside studies that mix human and model forecasts exist and have no source note.
- Whether the blind-first rule holds outside earnings forecasts and two-option quizzes.
- Whether the skill that persists is judgment or strategic responding to the scoring rule ([[hauenstein-2024-teams-training]]).
- Horizons beyond about one year, and questions of opinion.
- Whether adaptive networks help when feedback is slow or noisy, as in most real crowds.
- What happens to a crowd estimate when some inputs are machine-written ([[synthetic-consensus]]; [[schroeder-2026-ai-swarms]] is a forecast, not a measurement).

## What changed since 2020

- The slogan was independence. The working rule in [[wisdom-of-crowds]] is now order and structure: private first answer, then evenly spread exchange. The suspected harm comes from sequence and visibility, the mechanism of [[informational-cascades]].
- Independence moved up a level. Small groups may argue if the groups stay apart.
- The aggregate matters. A mean can improve while a vote gets worse, which limits any rule taken from numeric tasks.
- Central voices are not always harmful. Centrality earned by accuracy helped; that qualifies [[network-degree-and-hubs]].
- Forecasting skill left its founding project. [[forecasting-and-calibration]] now rests on outside tournaments for persistence, and the training claim weakened.
- Expert teams were scored against simple benchmarks and lay pools, and did not win.
- [[group-polarization]] gained a boundary: mixed membership and deliberative rules can cancel it.
- People under-use others' estimates, which sets a ceiling on [[informational-conformity]] and fits [[epistemic-vigilance]].
- Machines entered as possible crowd members. [[committed-minorities]] now cites one study of language-model agents with no humans in it. Forecast accuracy of model crowds has no source note in the library yet.
- Forecaster herding stays disputed: [[analyst-herding]] has a new incentive test in [[kim-2023-do-analysts-herd]] that opposes older results.

## Open hypotheses

- [[hypothesis-blind-first-forecast-gain]]: hiding others' forecasts until the first entry lowers consensus error outside earnings.
- [[hypothesis-exchange-helps-mean-hurts-vote]]: in the same groups, exchange lowers mean error and lowers majority accuracy where the first majority is wrong.
- [[hypothesis-model-ensembles-share-errors]]: language-model forecasters err together more than people do, so pooling them gains less.
