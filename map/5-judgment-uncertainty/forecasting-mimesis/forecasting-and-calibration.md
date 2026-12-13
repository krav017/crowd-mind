---
id: forecasting-and-calibration
type: model-card
title: "Forecasting and calibration"
branch: 5
grade: contested
sources: [brier-1950-verification-probability-forecasts, mellers-2015-superforecasters, chang-2016-forecasting-training, katsagounos-2021-superforecasting-reality-check, mandel-2014-strategic-intelligence-forecasts, grossmann-2023-societal-change-forecasts, hauenstein-2024-teams-training, moore-2008-trouble-with-overconfidence]
related: [wisdom-of-crowds, heuristics-and-biases, dual-process-thinking, epistemic-vigilance, informational-cascades, analyst-herding, sentiment-measures, source-credibility, groupthink, agent-based-models]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-13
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
---
## Claim
Forecast accuracy can be measured with a scoring rule, some people score well year after year, and credentials alone do not predict who they are; whether short training causes the skill is disputed.

## Mechanism
1. A forecaster states a probability and a date for a checkable event.
2. When the event resolves, a scoring rule compares the probability with the outcome. The Brier score squares the gap, so a confident miss costs far more than a cautious one.
3. Scores over many questions are read for two properties, the two measured in [[mandel-2014-strategic-intelligence-forecasts]]. Calibration asks whether stated odds match observed frequencies. Resolution asks whether the forecaster separates events that happen from events that do not.
4. Feedback from scores gives a forecaster the means to see and correct overprecision. No source here measures how much it helps.
5. Common advice is to start from a base rate or a simple trend, adjust for the specific case, and update in small steps. No source here tests that advice directly.
6. Pooling several independent forecasts cancels part of the personal error; see [[wisdom-of-crowds]].

## Boundary conditions
- Holds for questions with a clear outcome and a resolution date, scored over many questions.
- A mean Brier score depends on how hard the questions were. Scores from different question sets cannot be compared directly. This follows from the formula and is the standard account of the score that began with [[brier-1950-verification-probability-forecasts]]; the 1950 text was not opened.
- The evidence covers geopolitical and societal questions over months to about a year.
- Fails on vague forecasts and on one-off judgments with no feedback.

## Evidence
- [[mellers-2015-superforecasters]]: in tournaments sponsored by the United States intelligence community, the top forecasters were selected each year. They kept high accuracy 2 years in a row across hundreds of questions. Sample size not verified.
- [[katsagounos-2021-superforecasting-reality-check]]: an outside team started with 314 experts and identified consistently accurate forecasters within 9 months. A conceptual replication; no accuracy scores in the abstract. The full text, as recorded in the source note, is thinner than the headline: 195 experts stayed engaged, there were 14 questions, 2 forecasters were confirmed in the top 2% band and 38 in the top 25% band, and no significance test of persistence was found.
- [[mandel-2014-strategic-intelligence-forecasts]]: 1,514 forecasts taken from real strategic intelligence reports. The abstract does not name the country; both authors worked at Canadian government bodies. Discrimination and calibration were both very good. The main error was underconfidence.
- [[chang-2016-forecasting-training]]: a module under one hour improved Brier scores by 6 to 11% over control across 4 years. Same project as the Mellers paper, so not independent.
- [[grossmann-2023-societal-change-forecasts]]: two tournaments with preregistered forecasts, 86 and 120 teams of social scientists, monthly forecasts for one year. On average the teams were no more accurate than simple statistical benchmarks or the pooled forecasts of 802 lay people.
- [[moore-2008-trouble-with-overconfidence]]: theory with experiments. Overprecision is the most persistent form of overconfidence. The abstract reports reversals with task type only for the other two forms.

The ledger grades [[forecasting-skill-is-real-and-trainable]] as contested, and a card may not out-grade it. The persistent-skill half is close to solid. The trainable half is not.

## Best counter-evidence
- [[hauenstein-2024-teams-training]] reanalysed the first 2 years of the tournament data with item response models. Once extraneous variables were controlled, the training and teaming effects shrank, vanished or reversed. Traits tied to strategic responding also separated superforecasters from others, so what the skill consists of is unclear. No reply from the original authors was found.
- The only outside support for training is a 20-minute session whose authors call the result preliminary.
- In the original project the best forecasters were also moved into elite teams. Person and setting are confounded.

## Rival explanations
- Selection, not influence. Training and teams may not make forecasters better. Tournaments may simply find able, motivated people and keep them, while others drop out.
- Regression to the mean and luck. Any top list after one year contains lucky scorers. Persistence into later years is the test, and it has one project and one conceptual replication behind it.
- Independent people responding to the same signal. Forecasters who agree, and are right together, may each have read the same public trend. A simple extrapolation would score as well, which is what Grossmann and colleagues found for expert teams.

## Real example
The forecasting tournaments sponsored by the United States intelligence community. Top performers were culled each year and grouped as superforecasters ([[mellers-2015-superforecasters]]). The abstract of [[katsagounos-2021-superforecasting-reality-check]] describes the project as having more than 5,000 participants and 260 superforecasters.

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
