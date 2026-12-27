---
id: wisdom-of-crowds
type: model-card
title: "Wisdom of crowds and its conditions"
branch: 5
grade: contested
sources: [galton-1907-vox-populi, surowiecki-2004-wisdom-of-crowds, simoiu-2019-wisdom-at-scale, lorenz-2011-social-influence-wisdom, frey-2021-sequential-wisdom, farrell-2011-social-influence-letter, almaatouq-2022-initial-estimates, becker-2017-network-dynamics-wisdom, jayles-2017-social-information, navajas-2018-debates, becker-2021-crowd-classification, becker-2019-wisdom-partisan-crowds, kontalexi-2026-mean-vs-median, almaatouq-2020-adaptive-networks, mercier-2022-discussion-crowds-wiser, gurcay-2015-social-influence-estimation, stein-2023-realtime-user-ratings, van-de-rijt-2019-self-correcting, da-2020-harnessing-wisdom-crowds, markou-2025-fda-voting-protocols, toyokawa-2019-wisdom-madness-crowds, grossmann-2023-societal-change-forecasts, godel-2021-crowdsourced-fact-checking, karger-2025-forecastbench, burdea-2025-communication-voting-truth, mellers-2014-forecasting-tournament]
related: [informational-cascades, reputational-herding, informational-conformity, forecasting-and-calibration, epistemic-vigilance, group-polarization, groupthink, network-degree-and-hubs, cumulative-advantage, sentiment-measures, positioning-and-crowding, analyst-herding]
status: verified
author_agent: theorist
reviewer_agent: skeptic
skeptic_twin_r6: {date: 2026-12-27, checked: "git diff HEAD: the added sentence against the burdea-2025 note and the abstract opened at OpenAlex: 250 students in groups of five, accuracy 0.22 to 0.44 on items most got wrong and 0.92 to 0.83 on items most got right, a split the authors call exploratory: match. The team shares no author with the Becker papers. In step with the ledger claim crowd-wisdom-needs-independence. Grade contested unchanged. All 25 sources verified and cited, 18 units. carryback.py at score 3 read. wording_check offline cross: 0 prose hits.", verdict: pass}
last_checked: 2026-12-27
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 and 884960f. Sign-5 fail cured. Abstracts of Almaatouq 2020, Jayles 2017 (OpenAlex) and Toyokawa 2019 (Europe PMC) opened today: beating the best member under rewiring and feedback, the underestimation point as a model prediction, and the task-difficulty and group-size result all match. gurcay-2015 (Table 8), grossmann-2023, godel-2021 and karger-2025 lines match their notes. The da-2020 sentence was compared with the full text (Zhi Da's page, Articles in Advance): correct as written. Carryback at score 3 read. wording_check --offline --cross: 0 prose hits.", verdict: pass}
carryback_p8: {date: 2026-12-27, added: [kontalexi-2026-mean-vs-median, almaatouq-2020-adaptive-networks, mercier-2022-discussion-crowds-wiser, gurcay-2015-social-influence-estimation, stein-2023-realtime-user-ratings, van-de-rijt-2019-self-correcting, da-2020-harnessing-wisdom-crowds, markou-2025-fda-voting-protocols], thin_lines_changed: 3, r2_sign5: {date: 2026-12-27, added: [toyokawa-2019-wisdom-madness-crowds, grossmann-2023-societal-change-forecasts, godel-2021-crowdsourced-fact-checking, karger-2025-forecastbench], thin_lines_changed: 1, changed: "the line on best members and experts now gives the held results on both; an experiment on task difficulty and group size added and difficulty named in the Claim; the underestimation point marked as a model prediction (abstract 10.1073/pnas.1703695114 opened 2026-12-27)"}, r3_twins: {date: 2026-12-27, added: [burdea-2025-communication-voting-truth], thin_lines_changed: 0, changed: "Becker 2017 bullet: chat before a vote, which did the reverse of a visible tally on hard items, added beside the vote limit"}, r7_twins: {date: 2026-12-27, added: [mellers-2014-forecasting-tournament], thin_lines_changed: 0, changed: "Field-evidence bullet: the tournament contrast that goes the other way added as an outside find without weight; report opened at cdn.aaai.org, pp. 38 to 41; grade untouched"}}
skeptic_twin_r7: {date: 2026-12-27, checked: "Tournament sentences against the first-year report, pp. 40 to 41, with Figure 3 viewed: about 0.29 against 0.32 for the plain mean, and one pooling rule on which the blind group leads. Read by eye and marked so. Unit count unchanged at 18; contested stands. Sources, links and grade labels by script; wording_check offline: 0 prose hits", verdict: pass}
skeptic_recheck_p8: {date: 2026-12-26, checked: "git diff ebc3b01: two Evidence bullets and the grade paragraph changed, two sources added. Becker 2017 bullet, the yes-or-no limit: compared with the becker-2021-crowd-classification note (verified; Thesis, Key findings, Replication and critique): exchange enlarges the side that led, the mean-up vote-down split rests on one team's reanalysis with thresholds set after the fact. New Becker 2019 bullet: compared with the becker-2019-wisdom-partisan-crowds note (verified, large-preregistered, group centola-lab): groups of 35 of one party, average of four neighbours shown twice, error of the mean down 35% and 31%, control error up 4% and not significant, both parties erring the same way, anonymous averaged influence. Grade paragraph: the absence line carries its search; rerun today, library notes typed replication, meta-analysis or large-preregistered that mention wisdom of crowds or aggregation: 7 notes, none pools or repeats the basic pooling effect. Contested stands under the ledger claim crowd-wisdom-needs-independence (contested). wording_check --offline --cross: 0 prose hits.", verdict: pass}
glossary:
  wisdom of crowds: "The finding that a pooled estimate from many people is often closer to the truth than a typical single estimate."
  aggregate: "The single number built from many answers, such as the median or the mean."
  shared bias: "An error that most members make in the same direction, which averaging cannot remove."
  centralised network: "A network in which a few well-connected people have most of the influence."
theorist_fix_r6:
  date: 2026-12-20
  agent: theorist
  changes:
    - "Evidence, Simoiu line (g4 F1-1 twin; L5; line 39). Old: nearly 2,000 people, over 500,000 responses; herding in some social-influence conditions; effect sizes not verified. New: 1,707 people, about 510,000 answers; control crowd rank 66 and 60 per question, 86 and 87 per domain; only the consensus display lowered rank (63, 57; 81, 80), significant in three of four cells; other two displays no different. Note simoiu-2019-wisdom-at-scale, Method and Key findings (Table 3, pp. 177-178)."
    - "Best counter-evidence, Frey line (S5a; line 48). Old: majorities wrong more often even though each individual vote grew more accurate. New: lab and 15-person online groups; 100-person groups only on hard questions; individual accuracy rose in the lab and 100-person groups but not significantly in 15-person groups (p = 0.409). Note frey-2021-sequential-wisdom, Key findings (Tables 1 and 2)."
recheck_r6:
  date: 2026-12-20
  agent: skeptic
  verdict: pass
  checked:
    - "Findings handled: sweep g4 F1-1 twin (old line 39) and F1-4 twin (Frey line)."
    - "Simoiu line against simoiu-2019-wisdom-at-scale: 1,000 questions, 50 domains, 1,707 people, about 510,000 answers (Method, p. 176); control 66 and 60 per question, 86 and 87 per domain; consensus 63, 57, 81, 80, three of four cells significant; other two displays no different (Key findings, Table 3, pp. 177-178). Match."
    - "Frey line against frey-2021-sequential-wisdom: lab and 15-person groups; 100-person gap not significant overall, only on hard questions; individual accuracy rose in the lab (p = 0.040) and in 100-person groups (68.6% to 74.7%), not significantly in 15-person groups (70.5% to 71.6%, p = 0.409). Match."
    - "All ten sources verified true and status verified. Grade contested equals the ledger claim crowd-wisdom-needs-independence (contested)."
    - "Own words: no 7-token run shared with the OpenAlex abstracts of simoiu-2019 and frey-2021 (script, whole body)."
  opened:
    - "https://api.openalex.org/works/doi:10.1609/hcomp.v7i1.5271 (200)"
    - "https://api.openalex.org/works/doi:10.1287/mnsc.2020.3713 (200)"
    - "Library notes simoiu-2019-wisdom-at-scale, frey-2021-sequential-wisdom"
theorist_fix_p8:
  date: '2026-12-20'
  agent: theorist
  triage:
  - 'absence-triage-T1: X0085 (downstream)'
  - 'Second pass: absence-triage-T3: T3-1 (A3503)'
  opened:
  - 'https://api.openalex.org/works/doi:10.1287/mnsc.2021.4127 (200): Becker 2021 abstract.'
  - Note becker-2021-crowd-classification read.
  - 'Second pass: https://api.openalex.org/works/doi:10.1073/pnas.1817195116 (200): Becker 2019 abstract (two web experiments, same-party networks, exchange raised accuracy and lowered polarization; no figures). The full text was not reachable today (PMC page served a challenge, PNAS 403, Europe PMC 500), so the 35%, 31%, 4% and group size are as the verified note records them from the PMC full text.'
  - 'Second pass: Note becker-2019-wisdom-partisan-crowds read in full (large-preregistered, independence_group centola-lab, shared with becker-2017). Ledger claim crowd-wisdom-needs-independence read (contested; it already cites the note).'
  changes:
  - 'Evidence, Becker 2017 bullet: added the limit for yes-or-no votes (exchange enlarges the first majority, so wrong-start groups get more wrong even where the mean improves), with the caveat that the split rests on one team reanalysis with thresholds set after the fact.'
  - 'Second pass: Evidence: new bullet for the preregistered partisan-crowds experiments (error of the group mean down 35% and 31%; limits: shared direction of bias, anonymous averaged influence).'
  - 'Second pass: Grade paragraph: "no replication, meta-analysis or large preregistered study" was false against the library. It now names the one large preregistered study, says it is the same lab as the 2017 network study and so no independent leg, and scopes the remaining absence (no replication or meta-analysis of the pooling effect) with a search record.'
  - 'Second pass: For the skeptic: grade kept at contested. The ledger claim says the benefit side for averaged peer information meets the solid rule while the claim as worded stays contested; this card states the wider claim and is capped by the ledger.'
  run_check: 'Copied-run check, new sentences, lower-case letter-and-digit tokens, 7 words, against every abstract or text listed under opened: no shared run.'
  status_change: verified to draft, reviewer_agent cleared; needs the skeptic recheck.
  sources_added:
  - becker-2021-crowd-classification
  - becker-2019-wisdom-partisan-crowds
  run_check_second_pass: 'Copied-run check, new sentences, lower-case letter-and-digit tokens, 7 words, against the Becker 2019 abstract: no shared run. Full text not available for the check.'
---
## Claim
The pooled estimate of many people beats the typical individual on factual questions when errors differ in direction, and whether social influence then helps or harms depends on who influences whom, in what order, and how hard the question is.

## Mechanism
1. Each person's estimate is the truth plus a personal error.
2. If errors point in different directions, they cancel when estimates are pooled. The median or mean lands near the truth.
3. Errors that all members share do not cancel. The aggregate inherits them.
4. Social influence changes the errors. It can pull people toward a better value, or copy one person's error into many answers.
5. Evenly spread influence after an independent first guess tends to help. Influence from a few central voices, or from a visible running tally, tends to make errors correlated.
6. Agreement then rises. Confidence rises with it, whether or not accuracy does.

## Boundary conditions
- Holds for questions with a factual or numeric answer. Opinion questions may behave differently; see [[group-polarization]].
- The crowd is reliable over many questions, not on any single one.
- The benchmark is the average member. Beating the best member is a stronger claim, and the held results split. Groups of 12 that could rewire whom they followed and got feedback on performance did beat their best member ([[almaatouq-2020-adaptive-networks]]). In chat groups of 8 to 10, the revised group estimate was worse than the best first-round individual on every question ([[gurcay-2015-social-influence-estimation]]).
- Against experts the results split as well. The pooled forecasts of 802 lay people did as well as teams of social scientists ([[grossmann-2023-societal-change-forecasts]]). Crowds of 25 readers fell short of professional fact-checkers ([[godel-2021-crowdsourced-fact-checking]]), and the median of 500 members of the public scored worse than the median of 39 proven forecasters ([[karger-2025-forecastbench]]).
- Fails when members share a bias, when early answers are public on hard questions, or when a few people dominate.
- The commonly quoted list of conditions from [[surowiecki-2004-wisdom-of-crowds]] is not verified in the library. Treat that book as the history of the slogan, not as evidence.

## Evidence
- [[galton-1907-vox-populi]]: 787 usable entries in an ox-weighing contest. The median was 1,207 lb against a true 1,198 lb, 0.8% too high. A 2014 re-examination by Wallis, logged in that note without a note of its own, corrected errors in the printed figures and reports that the mean guess hit the outcome exactly. One contest, so an illustration.
- [[simoiu-2019-wisdom-at-scale]]: 1,000 questions in 50 domains, 1,707 people, about 510,000 answers (Method). In the control arm the crowd's mean rank against individuals was 66 and 60 per question, numerical and categorical, and 86 and 87 per domain (Key findings). The advantage varied widely by question. Of three randomized displays of earlier answers, only one, the running consensus, lowered crowd rank: to 63 and 57 per question and 81 and 80 per domain, significant in three of the four cells (Key findings, Table 3, pp. 177-178). Showing the three most recent or most confident answers did not differ from control. For numerical questions the consensus shown was a running median. A 2026 preprint that reanalyses those arms finds the harm where many people simply copied the median, and no loss in the low-copying half of the 20 domains ([[kontalexi-2026-mean-vs-median]]; same data, one line of evidence).
- [[becker-2017-network-dynamics-wisdom]]: online network experiment. Group estimates improved after exchange in decentralised networks. Error tended to grow in centralised ones. A later paper by the same first author marks a limit: when numeric answers are turned into yes-or-no votes, exchange tends to enlarge whichever side led at the start, so a group that begins wrong becomes more wrong even where its mean estimate improves ([[becker-2021-crowd-classification]], Thesis and Key findings). That split rests on a reanalysis by one team, with vote thresholds set after the fact (same note, Replication and critique). Talk before a vote did the reverse in a study by an unrelated team: when 250 students voted in groups of five on whether statements were true, a short chat raised group accuracy from 0.22 to 0.44 on items most people got wrong and lowered it from 0.92 to 0.83 on items most got right, a split the authors call exploratory ([[burdea-2025-communication-voting-truth]]). Central voices are not harmful in every case: in groups of 12 whose members could see past accuracy and choose whom to follow, group error fell 18% against fixed networks ([[almaatouq-2020-adaptive-networks]]).
- [[becker-2019-wisdom-partisan-crowds]]: two preregistered web experiments from the same lab as the study above. Groups of 35 people of one party answered factual questions chosen to draw partisan bias. After a private first answer, each person saw the average answer of four neighbours, twice. The error of the group mean fell 35% on average in the first experiment and 31% in the second. In the second, the error of control groups, who answered three times with no exchange, rose 4%, not a significant change (Method and Key findings). Both parties erred in the same direction on these questions, and influence was an anonymous average with no talk and no central voice (Replication and critique).
- [[jayles-2017-social-information]]: laboratory experiments in France and Japan. Social information improved collective accuracy, on a measure suited to estimates that span orders of magnitude. The authors' model also predicts that a moderate dose of wrong information could offset people's shared tendency to underestimate. That is a prediction, not a tested result.
- [[navajas-2018-debates]]: live audience, N = 5,180. The average of four discussed group answers beat the average of thousands of first individual answers. A different team tested discussion in large rooms, N = 1,958. The error of the group mean fell in all six groups on one numeric question and did not improve on the other ([[mercier-2022-discussion-crowds-wiser]]). A third lab found that online discussion made members' second estimates better; it did not test the group's pooled answer ([[gurcay-2015-social-influence-estimation]]).
- [[toyokawa-2019-wisdom-madness-crowds]]: interactive online experiment, 699 participants, that varied task difficulty and group size. Harder tasks drew more majority-following, and people copied more in larger groups. So large groups on uncertain tasks were prone to herd, while small groups and easier tasks gave good crowd answers. The abstract gives no effect sizes, and no direct replication was found by its note.

The grade is contested. The library holds two large preregistered studies, and both cover the influence half only. [[becker-2019-wisdom-partisan-crowds]], above, finds a gain. It comes from the lab behind [[becker-2017-network-dynamics-wisdom]], so it is not an independent leg for that result, and its second experiment is the authors' own repeat of the first. No outside replication of it was found by its note (Replication and critique). [[stein-2023-realtime-user-ratings]], below, finds a gain or a loss depending on who answers first. On the basic pooling effect, the note for [[simoiu-2019-wisdom-at-scale]] calls that study a broad conceptual replication of Galton by an unrelated team; it is filed as a primary study. No direct replication or meta-analysis of the effect is in the library (searched: library notes typed replication, meta-analysis or large-preregistered that mention wisdom of crowds or aggregation, 2026-12-27; none pools or repeats it). The ledger grades [[crowd-wisdom-needs-independence]] as contested, and a card may not out-grade it.

## Best counter-evidence
- [[lorenz-2011-social-influence-wisdom]]: 144 participants, five rounds. Seeing others' estimates cut diversity and raised confidence. Collective error did not improve. No direct replication was found; its data were reanalysed in the 2022 paper below. [[farrell-2011-social-influence-letter]] replied that the same data show less diversity, not less accuracy.
- [[frey-2021-sequential-wisdom]]: when people chose in sequence with earlier choices visible, majorities were wrong more often, in the lab and in 15-person online groups. In 100-person groups the overall gap was not significant and appeared only on hard questions, where a wrong majority stayed wrong (Key findings, Tables 1 and 2). Individual votes grew more accurate in the lab and in 100-person groups, but not significantly in 15-person groups (p = 0.409) (same section). A preregistered follow-up by the same two authors and a third covers judgements of truth: 4,000 people in 80 groups rated short statements as true or false. With earlier ratings visible and the two political sides alternating, 68.5% of ratings were right against 64.0% without them. When everyone whose side a false statement flattered rated first, accuracy fell below the independent groups ([[stein-2023-realtime-user-ratings]]). In sequences with many choices and a clearly better option, the better option came to dominate in every trial ([[van-de-rijt-2019-self-correcting]], same line of work).
- Field evidence from other teams points the same way. On a platform for company earnings forecasts, the consensus was more accurate when others' numbers were withheld at random; users who looked at more of those numbers got better one by one and made the consensus worse ([[da-2020-harnessing-wisdom-crowds]]). After United States drug advisory committees moved from voting in turn to voting at the same time, drugs they backed had fewer later safety events ([[markou-2025-fda-voting-protocols]], a before-and-after comparison). One contrast on real forecasts points the other way. In the first year of a geopolitical tournament, chance decided who saw the spread of others' forecasts and who worked blind. Those who saw it did better, and so did the plain mean of their forecasts, a Brier score of about 0.29 against 0.32, read by eye from a figure with no test; under one of its five pooling rules the blind group was ahead (Ungar and colleagues 2012, pp. 38 to 41, opened 2026-12-27; no source note of its own, so no weight; recorded in [[mellers-2014-forecasting-tournament]]).
- The experiments disagree on the conditions, so the rule in step 5 is a reading of mixed results, not a tested law. [[almaatouq-2022-initial-estimates]] reanalyses four datasets with 2,885 participants and finds that network shape alone does not predict whether influence helps. The four are the experiments of Lorenz 2011, Becker 2017, Gurcay 2015 and Becker 2019, all cited on this card, so it is not independent of them. The spread of first guesses matters too.

## Rival explanations
- Independent people responding to the same signal. When answers cluster, members may each have seen the same public fact. Clustering then reflects shared evidence, not copying. If the shared fact is wrong, the whole crowd is wrong with no influence at all.
- Selection, not influence. Contest entrants choose to enter. Galton's crowd paid a fee and included butchers and farmers. The accuracy may come from who showed up, not from pooling ordinary judgments.
- Statistical artefact. For some error measures an average cannot do worse than the average member. Part of the "wisdom" is arithmetic, not insight.

## Real example
The Plymouth ox contest of 1907. About 800 people paid sixpence to guess the dressed weight of an ox. Galton analysed 787 legible cards and took the middle guess. It missed by 9 lb. He noted some conditions himself: no speeches swayed the entrants, a fee discouraged jokes, and a prize rewarded effort. He did not say that entrants judged alone; he thought the non-experts used whatever information they could pick up. Source: [[galton-1907-vox-populi]].

## How to use it
- Forecasting teams: collect a private first estimate from each person before any discussion. Then let small groups argue, keep the groups apart, and average across groups. See [[forecasting-and-calibration]].
- Trading: a consensus figure carries information only to the degree its inputs were formed apart. When forecasters watch each other, agreement measures copying; see [[analyst-herding]] and [[positioning-and-crowding]]. This describes the mechanism. It is not a signal to act on.
- Marketing and sales research: survey customers one by one before a focus group. Report the spread, not only the average.

## How it fails or backfires
- A public running tally on a hard question can lock in an early error; see [[informational-cascades]].
- Convergence looks like evidence. Observers trust a tight cluster more, although [[lorenz-2011-social-influence-wisdom]] found confidence rose without accuracy.
- A dominant voice turns a crowd of many into a sample of one.
- Averaging a shared bias gives a precise wrong number.

## Diagnostic questions
1. Did people give estimates before seeing anyone else's?
2. Is there a factual answer, or is this a matter of opinion?
3. Who had the most influence, and was it spread evenly or held by a few?
4. Were answers given in sequence with earlier answers visible?
5. Could most members share the same bias or the same single source?
6. Is the crowd being judged on one question or on many?
