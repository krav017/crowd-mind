---
id: forecasting-and-calibration
type: model-card
title: "Forecasting and calibration"
branch: 5
grade: contested
sources: [brier-1950-verification-probability-forecasts, mellers-2015-superforecasters, chang-2016-forecasting-training, katsagounos-2021-superforecasting-reality-check, mandel-2014-strategic-intelligence-forecasts, grossmann-2023-societal-change-forecasts, hauenstein-2024-teams-training, moore-2008-trouble-with-overconfidence, mellers-2014-forecasting-tournament, himmelstein-2021-forecasting-forecaster-accuracy, martinovici-2026-forecasting-collaborative-reproduction, benjamin-2023-hybrid-forecasting, tetlock-2015-superforecasting, karger-2025-forecastbench]
related: [wisdom-of-crowds, heuristics-and-biases, dual-process-thinking, epistemic-vigilance, informational-cascades, analyst-herding, sentiment-measures, source-credibility, groupthink, agent-based-models]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-27
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 and 884960f. Sign-5 fail cured. Abstracts of Mandel 2014, Chang 2016 and Himmelstein 2021 opened today at OpenAlex: seniority, ability, practice and past-record lines match. The four Grossmann correlates and the ForecastBench figures (0.096 for 39 superforecasters, 0.121 for 500 members of the public, 200 questions, members conferred, some questions with 3 forecasts) match their notes. The Claim no longer calls credentials uninformative and the links are marked correlational. Claims forecasting-skill-is-real-and-trainable (contested) and forecasting-accuracy-differences-persist (solid) read; labels match. wording_check --offline --cross: 0 prose hits.", verdict: pass}
skeptic_recheck_p8: {date: 2026-12-26, checked: "git diff ebc3b01: frontmatter records only (skeptic_fix_r7, Chang entry, old and why; second_key_r7, Edit 2 and out_of_unit): stored source wording replaced by pointers. No body line is in the diff. The pointer text keeps the facts of the record (under one hour, 6 to 11% against control, four-year series) and adds none. Grade labels beside links equal the linked grades (validate.py: no label warning). wording_check --offline --cross: 1 prose hit, line 117 (the Hauenstein bullet), a date phrase naming two tournament years, classed generic in work/cross-triage-rest.md; not a restatement.", verdict: pass}
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "re-fetched abstracts: Mellers 2015, Chang 2016, Hauenstein 2024, Mandel 2014, Grossmann 2023, Moore 2008, Katsagounos 2021 (Europe PMC); all numbers trace"
    - "Mellers: '2 further years' changed to '2 years in a row', the abstract's meaning"
    - "Grossmann: 'preregistered tournaments' changed to 'tournaments with preregistered forecasts'"
    - "Moore: 'does not reverse with task difficulty' softened to what the abstract states"
    - "Mechanism steps 4 and 6 softened: no cited source measures them"
    - "grade contested kept: equal to the ledger claim forecasting-skill-is-real-and-trainable"
    - "red-team re-audit 2026-12-13, verdict minor: all eight notes opened; seven abstracts re-fetched (OpenAlex, Europe PMC for Katsagounos); every number traces. Three fixes: the question-difficulty limit is no longer attributed to the unread 1950 Brier text; Canadian removed as a stated fact about the Mandel reports (not in the abstract, inferred from affiliations); Mechanism step 5 marked as untested advice"
    - "second red-team pass 2026-12-13: step 3 said scores split into two parts with no source, now worded as the two properties measured in mandel-2014; added the full-text limits of the outside replication (195 engaged experts, 14 questions, 2 forecasters in the top 2% band, no significance test) from the verified katsagounos note"
glossary:
  calibration: "The match between stated probabilities and observed frequencies: events given 70% should happen about 70% of the time."
  resolution: "The ability to give different probabilities to events that happen and events that do not; also called discrimination."
  Brier score: "The average squared gap between a stated probability and the outcome coded 1 or 0; lower is better."
  overprecision: "Being too sure that a belief is right: ranges too narrow, probabilities too extreme."
  base rate: "How often events of the same kind happened in the past."
theorist_fix_r7:
  date: '2026-12-20'
  agent: theorist
  changed:
    - "Best counter-evidence, training bullet (old line 61). Old gist: the only outside support for training is a 20-minute session whose authors call the result preliminary, read as a positive training effect on identifying superforecasters. New gist: random allocation to two training arms on 14 geopolitical questions (sections 3, 3.1); not preregistered; arms lost members unevenly, 86 against 109 (Fig. 3 caption); 1 superforecaster per arm; 9 against 7 in the 10% band and 24 against 14 in the 25% band, not significant on all four scores (section 4.3, Fig. 3); only the whole score distribution favours the trained arm, by stochastic dominance (section 4.3, Fig. 5); training evidence judged sufficient only at that level (end of section 4). Note location: katsagounos-2021-superforecasting-reality-check, redteam_r7 block (reasons, Key findings second bullet), which records the full-text reading; the note body is being corrected by the librarian. Numbers also checked by the theorist on the full text, https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7333631 (opened 2026-12-20): random allocation, Fig. 3 counts, not-significant statement, Fig. 5 stochastic dominance and the RQ2 sentence all found. The section 4.3 text gives 89 for the first arm; the Fig. 3 and Fig. 4 captions give 86; the card uses the caption figure and names it."
    - "Consistency: matches ledger/claims/forecasting-skill-is-real-and-trainable.md, Why this grade, half two and the 2026-12-13 paragraph (random allocation, not preregistered, uneven arms, null count, distribution-level result). The card has no sentence saying that no outside randomized training trial exists (searched the card for random, randomized and outside); none to correct."
skeptic_fix_r7:
  date: '2026-12-20'
  agent: skeptic
  verdict: minor
  second_key_needed: theorist
  status_note: 'Status kept draft: the skeptic edited the body, so a second key from another agent is needed before verified (two-key rule; recheck brief 2026-12-20). Also needs katsagounos-2021 and chang-2016 at verified; chang-2016 is verified, katsagounos-2021 awaits its second key.'
  scope: theorist_fix_r7 (Best counter-evidence, training bullet) and twin agreement
  opened:
  - 'https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7333631 (200): sections 3, 3.1, 4.3 with Fig. 3 to Fig. 5, and 5.'
  - 'https://api.openalex.org/works/doi:10.1017/s1930297500004599 (200): Chang abstract.'
  checked:
  - 'Training bullet: random assignment and 14 questions (sections 3, 3.1); no preregistration stated; 86 against 109 by the Fig. 3 caption; 1 superforecaster per arm; 9 against 7 and 24 against 14, not significant on all four metrics (section 4.3, Fig. 3); stochastic dominance (Fig. 5); sufficient only at the distribution level (end of section 4.3). Match. Agrees with katsagounos-2021, chang-2016, mellers-2014, exam Q99 and the ledger claim.'
  - 'Every source in sources is verified: true; all at status verified except katsagounos-2021 (draft, second key pending).'
  - 'Copied-run check, body against the Katsagounos full text and the Chang abstract, after the edits: no shared run of 7 words.'
  - 'Strict YAML loader: no duplicate keys.'
  changed:
  - location: Best counter-evidence, training bullet
    old: The one result for training is that the trained arm's whole score distribution
    new: The one tested result for training is that the trained arm's whole score distribution
    why: Fig. 4 and the bin counts also favour the trained arm, untested or not significant; same fix as the katsagounos note.
  - location: Evidence, chang-2016 bullet
    old: '(old wording removed 2026-12-26; see git history)'
    new: gave Brier scores 6 to 11% better than control across 4 years.
    why: Shared a 7-token run with the Chang abstract (pre-existing).
second_key_r7:
  date: '2026-12-20'
  agent: theorist
  verdict: pass
  scope: skeptic_fix_r7 (two edits)
  opened:
  - 'https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7333631 (200, 120,192 bytes), re-fetched 2026-12-20: section 4.3 with Fig. 3, Fig. 4 and Fig. 5.'
  - 'https://api.openalex.org/works/doi:10.1017/s1930297500004599 (200): Chang abstract rebuilt from the inverted index.'
  checked:
  - 'Edit 1, "the one tested result": section 4.3 gives the Fig. 4 boxplot (median -0.437 against -0.252, better for group B) as preliminary evidence with no test attached, and says the bin gaps are not statistically significant on all four metrics. The only test favouring group B is the bootstrap stochastic-dominance set (Fig. 5). The wording holds and matches the katsagounos-2021 note (Key findings, training bullet, "only tested result"), now verified after the librarian second key of 2026-12-20, and the ledger claim forecasting-skill-is-real-and-trainable (distribution-level result).'
  - 'Edit 2, Chang bullet: checked against the Chang abstract (training under one hour; Brier gain of 6 to 11% against control; four-year series). "Gave Brier scores 6 to 11% better than control across 4 years" keeps that meaning (lower Brier is better). Agrees with the chang-2016 note (Key findings) and the collective-intelligence theme (6 to 11% better Brier scores).'
  - 'Copied-run check, body (frontmatter and quoted spans excluded) against the Katsagounos full text and the Chang abstract, lower-case letter-and-digit tokens: no shared run of 7 words, and none of 6.'
  - 'Every slug in sources is verified: true and status verified on 2026-12-20, katsagounos-2021 included.'
  out_of_unit: 'ledger/claims/forecasting-skill-is-real-and-trainable.md, Why this grade, half two, still had, on 2026-12-20, the old wording of this bullet with the 7-token run this edit removed from the card (wording not stored here). Skeptic-owned; not edited.'
  status_change: 'draft to verified, reviewer_agent skeptic: the skeptic recheck passed and this is the second key from another agent.'
theorist_fix_p8:
  date: '2026-12-26'
  agent: theorist
  triage:
  - 'work/cross-triage-rest.md (item R5, copied wording): forecasting-and-calibration, 2 frontmatter rows (reword by pointer; the line 105 row is generic, no action)'
  opened:
  - 'Frontmatter records skeptic_fix_r7 and second_key_r7 read. No body line changed, so no note was re-read.'
  changes:
  - 'Frontmatter only: the stored old wording in skeptic_fix_r7 (changed, Chang bullet: old and why) and second_key_r7 (checked, Edit 2; out_of_unit) replaced by pointers. The rest of each record is kept. Body unchanged.'
  run_check: 'python3 tools/wording_check.py --offline --cross on this file after the edit: no prose hit on a changed line.'
  status_change: 'verified to draft, reviewer_agent cleared; needs the skeptic recheck.'
carryback_p8: {date: 2026-12-26, added: [mellers-2014-forecasting-tournament, himmelstein-2021-forecasting-forecaster-accuracy, martinovici-2026-forecasting-collaborative-reproduction, benjamin-2023-hybrid-forecasting, tetlock-2015-superforecasting], thin_lines_changed: 3, r2_sign5: {date: 2026-12-27, added: [karger-2025-forecastbench], thin_lines_changed: 0, changed: "Claim no longer says flatly that credentials predict nothing; the predictors that did work (domain expertise, seniority, tested ability, practice) added from the notes already cited and marked correlational; a later superforecaster comparison added"}, r7_twins: {date: 2026-12-27, added: [], thin_lines_changed: 1, changed: "Mellers 2014 bullet: random assignment and the gain from seeing others' forecasts added from the team's 2012 report, as the mellers-2014 note records it, without weight; grade untouched"}}
skeptic_twin_r7: {date: 2026-12-27, checked: "Changed bullet against the mellers-2014 note and the first-year report (Ungar and colleagues 2012, pp. 37 to 42): assignment by chance, gain from seeing the spread, no test printed. Marked as without weight. Contested stands. Sources, links and grade labels by script; wording_check offline: 0 prose hits", verdict: pass}
---
## Claim
Forecast accuracy can be measured with a scoring rule, some people score well year after year, and being an expert in the field is not enough on average to mark them out, although narrow domain expertise, seniority and tested ability each went with better forecasts in at least one study; whether short training causes the skill is disputed.

## Mechanism
1. A forecaster states a probability and a date for a checkable event.
2. When the event resolves, a scoring rule compares the probability with the outcome. The Brier score squares the gap, so a confident miss costs far more than a cautious one.
3. Scores over many questions are read for two properties, the two measured in [[mandel-2014-strategic-intelligence-forecasts]]. Calibration asks whether stated odds match observed frequencies. Resolution asks whether the forecaster separates events that happen from events that do not.
4. Feedback from scores gives a forecaster the means to see and correct overprecision. No source here measures how much it helps.
5. Common advice is to start from a base rate or a simple trend, adjust for the specific case, and update in small steps. The tournament training taught reference classes and the averaging of estimates [[mellers-2014-forecasting-tournament]], so the training results below are the nearest test. No source here isolates that advice.
6. Pooling several independent forecasts cancels part of the personal error; see [[wisdom-of-crowds]].

## Boundary conditions
- Holds for questions with a clear outcome and a resolution date, scored over many questions.
- A mean Brier score depends on how hard the questions were. Scores from different question sets cannot be compared directly. This follows from the formula and is the standard account of the score that began with [[brier-1950-verification-probability-forecasts]]; the 1950 text was not opened.
- The evidence covers geopolitical and societal questions over months to about a year.
- Fails on vague forecasts and on one-off judgments with no feedback.

## Evidence
- [[mellers-2015-superforecasters]]: in tournaments sponsored by the United States intelligence community, the top forecasters were selected each year. They kept high accuracy 2 years in a row across hundreds of questions. Sample size not verified.
- [[mellers-2014-forecasting-tournament]]: the same project's field experiment over 2 tournament years. Probability training, team work and grouping the top 2% each went with better calibration and resolution. The abstract gives no effect sizes. A first-year report by the same team says that chance decided each person's training and way of working, and that people shown the spread of others' forecasts did better than people who worked blind; it prints no test for that contrast, has no source note and carries no weight here (Ungar and colleagues 2012, recorded in the same note, Key findings).
- [[himmelstein-2021-forecasting-forecaster-accuracy]]: a later tournament with new forecasters and new questions. Accuracy on the first half of a season's questions predicted accuracy on the second half: correlations of 0.29 to 0.41 among 326 volunteers on 188 questions in 2018, and 0.49 to 0.66 among 547 paid forecasters in 2019. Skill persists, and rankings still move a lot. Intelligence tests taken beforehand also predicted accuracy, and past scores predicted it better once enough of them had built up. One author worked on the earlier project and the funder is the same; the two periods are halves of one season, not separate years.
- [[katsagounos-2021-superforecasting-reality-check]]: an outside team started with 314 experts and identified consistently accurate forecasters within 9 months. A conceptual replication; no accuracy scores in the abstract. The full text, as recorded in the source note, is thinner than the headline: 195 experts stayed engaged, there were 14 questions, 2 forecasters were confirmed in the top 2% band and 38 in the top 25% band, and no significance test of persistence was found.
- [[mandel-2014-strategic-intelligence-forecasts]]: 1,514 forecasts taken from real strategic intelligence reports. The abstract does not name the country; both authors worked at Canadian government bodies. Discrimination and calibration were both very good, and senior analysts discriminated better than junior ones. The main error was underconfidence.
- [[chang-2016-forecasting-training]]: a module under one hour gave Brier scores 6 to 11% better than control across 4 years. Cognitive ability and practice each went with better accuracy too, mostly apart from the training. Same project as the Mellers paper, so not independent.
- [[grossmann-2023-societal-change-forecasts]]: two tournaments with preregistered forecasts, 86 and 120 teams of social scientists, monthly forecasts for one year. On average the teams were no more accurate than simple statistical benchmarks or the pooled forecasts of 802 lay people. Some teams did better than others: those that knew the specific domain, mixed disciplines, kept their models simple or built on past data. No effect sizes are in the abstract. A 2026 reproduction report could not rerun the authors' public code within its time budget; the authors reply that every analysis runs when the instructions are followed. The dispute is about code and neither confirms nor refutes the finding [[martinovici-2026-forecasting-collaborative-reproduction]].
- [[karger-2025-forecastbench]]: a benchmark that asks only about events not yet known, by a team that includes an author of the first project. On 200 questions, the median of 39 superforecasters had a Brier score of 0.096, against 0.121 for the median of 500 members of the public (lower is better). The superforecasters could discuss their answers, and some questions rest on 3 forecasts, so skill and setting are mixed again.
- [[moore-2008-trouble-with-overconfidence]]: theory with experiments. Overprecision is the most persistent form of overconfidence. The abstract reports reversals with task type only for the other two forms.

The links with domain expertise, seniority, ability and practice are correlational. None of these studies shows that adding one of them would improve a given forecaster.

The ledger grades [[forecasting-skill-is-real-and-trainable]] as contested, and a card may not out-grade it. The persistence half has its own, narrower ledger claim, [[forecasting-accuracy-differences-persist]], graded solid. The trainable half is not.

## Best counter-evidence
- [[hauenstein-2024-teams-training]] reanalysed data from the tournament's opening 2 years with item response models. Once extraneous variables were controlled, the training and teaming effects shrank, vanished or reversed. Traits tied to strategic responding also separated superforecasters from others, so what the skill consists of is unclear. No reply from the original authors was found.
- Two tests of training from outside the first project are held, and neither settles the question. The first is weak, and its headline count is null. In [[katsagounos-2021-superforecasting-reality-check]], experts were assigned at random to the standard training or to the standard training plus a 20-minute session, on 14 geopolitical questions (full text PMC7333631, sections 3 and 3.1). It was not preregistered, and the arms lost members unevenly from an equal split, 86 against 109 by the Fig. 3 caption. Each arm produced 1 superforecaster. The trained arm had more forecasters in the top 10% band (9 against 7) and the top 25% band (24 against 14), but the authors find these gaps not significant on all four of their scores (section 4.3, Fig. 3). The one tested result for training is that the trained arm's whole score distribution stochastically dominated the other's (section 4.3, Fig. 5), and the authors judge the training evidence sufficient only at that level (end of section 4). The abstract reads more favourably than the body. The ledger claim [[forecasting-skill-is-real-and-trainable]] gives the same reading.
- The second favours training but is one paragraph. In a 2019 tournament run by a different team for the same funder, forecasters were assigned at random to one training session of about 30 minutes or to reading popular articles about forecasting. The trained group was more accurate afterwards, d = 0.56 (arXiv full text of [[benjamin-2023-hybrid-forecasting]], section 5.5, opened 2026-12-26). The passage gives no group sizes and no test statistic, and one author also wrote for the first project.
- In the original project the best forecasters were also moved into elite teams. Person and setting are confounded.

## Rival explanations
- Selection, not influence. Training and teams may not make forecasters better. Tournaments may simply find able, motivated people and keep them, while others drop out.
- Regression to the mean and luck. Any top list after one year contains lucky scorers. Persistence into a later period is the test. It has one project, one conceptual replication and one later tournament behind it ([[himmelstein-2021-forecasting-forecaster-accuracy]]).
- Independent people responding to the same signal. Forecasters who agree, and are right together, may each have read the same public trend. A simple extrapolation would score as well, which is what Grossmann and colleagues found for expert teams.

## Real example
The forecasting tournaments sponsored by the United States intelligence community. Top performers were culled each year and grouped as superforecasters ([[mellers-2015-superforecasters]]). The abstract of [[katsagounos-2021-superforecasting-reality-check]] describes the project as having more than 5,000 participants and 260 superforecasters. The project's own book-length account is [[tetlock-2015-superforecasting]]; it comes from the same group and adds no independent evidence.

## How to use it
- Any forecast in this repository: write a probability, a date and a resolution rule. Score it. State the question set with every score.
- Start from a benchmark. Compute the historical mean, a random walk and a linear trend first. A judgment must beat them to earn trust.
- Trading: treat analyst and pundit confidence as weak evidence of accuracy. Ask for a scored record. This is a way to weigh forecasts, not a signal to act on.
- Marketing and sales: forecast launch and pipeline outcomes as probabilities, then check the hit rate per probability band.

## How it fails or backfires
- Hedging toward 50% protects a score and tells the reader nothing.
- Easy questions inflate scores. Rare, important events barely move the average.
- Forecasters who see each other's numbers converge; see [[analyst-herding]] and [[informational-cascades]].
- A good record in one domain is taken as licence in another.

## Diagnostic questions
1. Is there a probability, a date and a rule that says who was right?
2. Over how many resolved questions was the record built, and how hard were they?
3. Does the forecaster beat a historical mean or a simple trend on the same questions?
4. Did accuracy persist into a later period, or is this one good year?
5. Was each forecast made before seeing others' forecasts?
6. Are the stated ranges narrow relative to past misses?
