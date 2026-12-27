---
id: forecasting-accuracy-differences-persist
type: claim
claim: "Some people forecast geopolitical questions more accurately than others, and those who score better on earlier questions tend to score better on later ones"
grade: solid
supporting: [mellers-2015-superforecasters, himmelstein-2021-forecasting-forecaster-accuracy, katsagounos-2021-superforecasting-reality-check, mandel-2014-strategic-intelligence-forecasts, karger-2025-forecastbench]
opposing: [hauenstein-2024-teams-training]
status: verified
author_agent: skeptic
reviewer_agent: librarian
last_checked: 2026-12-27
grade_history:
  - {date: 2026-12-13, grade: solid, reason: "narrow version split from forecasting-skill-is-real-and-trainable: persistence of accuracy differences is reported in two separate tournaments by different first authors and teams, plus an outside conceptual replication; training is excluded"}
carryback_p8: {date: 2026-12-27, added: [karger-2025-forecastbench, grossmann-2023-societal-change-forecasts], thin_lines_changed: 0}
librarian_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7; karger-2025 (39 people, 0.096 against 0.121 for 500, 200 questions, shares Tetlock, forecasters saw each other) and grossmann-2023 match. Units: 5 notes, 4 units (mellers-2015 with karger-2025 one; himmelstein; katsagounos; mandel), 1 against. Solid meets the rule: different teams, and katsagounos-2021 is a replication. Fixed: the grossmann line now carries the disputed 2026 code rerun, from its held note. wording_check --offline --cross: 0 prose hits.", verdict: minor}
---
## Why this grade

Parent claim: [[forecasting-skill-is-real-and-trainable]]

This claim covers persistence only. It says nothing about training.

Three teams with three sets of forecasters agree. [[mellers-2015-superforecasters]] reports that the top forecasters of one tournament kept high accuracy for 2 further years. [[himmelstein-2021-forecasting-forecaster-accuracy]] used a later tournament with new forecasters and new questions. Accuracy on the first half of the questions correlated with accuracy on the second half at 0.29 to 0.41 among 326 volunteers, and at 0.49 to 0.66 among 547 paid forecasters. [[katsagounos-2021-superforecasting-reality-check]] is an outside conceptual replication with 195 engaged experts and 14 questions: 2 forecasters held a top 2% rank and 38 held a top 25% rank from the first 6 questions to the last 8. [[mandel-2014-strategic-intelligence-forecasts]] shows that analysts forecast well as a group. It does not follow individuals. A later round fits. In 2024, 39 people picked for their earlier record, pooled as a median, scored a Brier of 0.096 on 200 new questions, against 0.121 for the median of 500 members of the public ([[karger-2025-forecastbench]]). It shares an author with the first project, the 39 saw each other's forecasts, and it compares two pools and not single people, so it adds no fourth team.

Limits. The stability is moderate. Rankings move a lot and nothing here shows a fixed elite. The first two tournaments share a funder, and one Himmelstein author worked on the earlier project. The replication is small, not preregistered, and reports no significance test of persistence. In the first project the best forecasters were put in elite teams, so person and setting are mixed there.

Strongest counter-evidence: [[hauenstein-2024-teams-training]] reanalysed the first project and found that strategic responding separates top forecasters from others. That questions what the skill is. It does not remove the persistence.

## What would change the grade

Down to contested:
- A reanalysis of either tournament in which between-period correlations fall to near zero once activity, question choice and timing of forecasts are controlled.
- A new tournament of similar size, with forecasters not placed in teams, in which early accuracy does not predict later accuracy.
- Evidence that the persistence comes from strategic responding to the scoring rule and vanishes under a different proper scoring rule.

Would strengthen it: a preregistered test of rank stability across separate years in a tournament with no link to the original funder, and a meta-analysis of test-retest reliability of forecasting accuracy.

The claim must not be stretched to training, to non-geopolitical domains or to a stable top 2%. Those stay under the parent claim. On societal trends, for one, teams of social scientists did on average no better than simple statistical rules ([[grossmann-2023-societal-change-forecasts]]). That study scores the average team and does not test persistence. A 2026 attempt to rerun that paper's code failed; its authors answer that the code runs when their instructions are followed ([[martinovici-2026-forecasting-collaborative-reproduction]]).
