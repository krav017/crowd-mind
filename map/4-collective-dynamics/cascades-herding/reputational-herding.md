---
id: reputational-herding
type: model-card
title: Reputational herding
branch: 4
grade: contested
sources: [scharfstein-1990-herd-behavior-investment, hong-2000-analysts-career-concerns, chevalier-1999-career-concerns-fund-managers, clement-2005-analyst-herding, roider-2016-reputational-herding-lab, bernhardt-2006-who-herds, chen-2006-analysts-weighting, jegadeesh-2010-do-analysts-herd, welch-2000-herding-security-analysts, kim-2023-do-analysts-herd]
related: [informational-cascades, analyst-herding, institutional-herding, normative-conformity, status-seeking, positioning-and-crowding, groupthink, limits-to-arbitrage, preference-falsification]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-27
r6t_p8: {date: 2026-12-27, changed: "Best counter-evidence, the 2025 award study: less herding at higher reputation given as the model's prediction, the data as consistent with the mechanism overall, measured direction not stated in the abstract; grade untouched"}
skeptic_r6t_p8: {date: 2026-12-27, checked: "git diff HEAD read: one passage in Best counter-evidence. Against the OpenAlex abstract of 10.1287/stsc.2023.0116 opened on 2026-12-28 UTC: the model shows less herding at high reputation; the test is a difference-in-differences comparison of award-winning sell-side analysts with runners-up; for the data the abstract says only that overall results are consistent with the mechanism, with no measured direction and no effect size: match, and the roider-2016 note says the same. The unheld study is given no weight. Neighbours (the correlational line, the trend-following rival, two ledger labels, both contested) are not made stale. Lead cured, not over-corrected. wording_check --offline --cross: 0 prose hits; own 7-word run test: 0.", verdict: pass}
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7: the added sentences on kim-2023, scharfstein-1990, welch-2000 and roider-2016, each compared with its note. Fixed in place: the line that all field evidence is correlational is narrowed to the evidence above it, because the card itself reports a natural experiment (kim-2023) and later field evidence recorded in the roider-2016 note. Two ledger grade labels match. Sources verified and cited; wording_check 0 prose hits.", verdict: minor}
carryback_p8: {date: 2026-12-26, added: [welch-2000-herding-security-analysts, kim-2023-do-analysts-herd], thin_lines_changed: 1}
glossary: {reputational herding: "copying peers because being wrong alone damages a career more than being wrong together", career concerns: "the effect of expected future pay and job security on present decisions", anti-herding: "shading a forecast away from the consensus to stand out", bold forecast: "a forecast that moves away from both the consensus and the forecaster's own earlier number"}
---
## Claim
Professionals who are judged against their peers copy each other and discard their own information, because being wrong alone costs more reputation than being wrong with the crowd.

## Mechanism
1. An agent (fund manager, analyst, executive) decides for a principal who cannot see the agent's ability.
2. The principal infers ability from results and from whether the agent acted like the others.
3. Able agents tend to receive similar signals, so agreement looks like ability.
4. An agent who deviates and fails looks weak. An agent who fails with the group shares the blame.
5. So a later mover copies the earlier mover, even against the own signal.
6. Private information is lost. The group's choices look like a consensus but hold few independent views ([[scharfstein-1990-herd-behavior-investment]]).

## Boundary conditions
- It needs career risk, hidden ability and evaluation relative to peers.
- The prediction is strongest for people with little track record. An established name can afford to deviate.
- Incentives can run the other way. Where standing out wins clients or rankings, the same logic rewards exaggeration ([[chen-2006-analysts-weighting]]).
- The task matters. Evidence of herding is better for stock recommendations than for earnings forecasts.

## Evidence
- [[scharfstein-1990-herd-behavior-investment]]: the founding model. Theory only, no data. The note records a published comment arguing that herding for reputation and herding by inference from others' actions are near relatives, and that copying for reputation survives without the model's assumption that able managers' signals are specially correlated. The authors replied in the same issue.
- [[hong-2000-analysts-career-concerns]]: security analysts, with job tenure as the proxy for career concerns. Less experienced analysts forecast later and stay closer to the consensus.
- [[chevalier-1999-career-concerns-fund-managers]]: United States mutual fund managers, 1992 to 1994. Job loss depended more on performance for younger managers. Younger managers took less unsystematic risk and held more conventional portfolios. Sample and effect sizes not verified.
- [[clement-2005-analyst-herding]]: bold forecast revisions were more likely from experienced, previously accurate analysts, and were more accurate than herding revisions.
- [[welch-2000-herding-security-analysts]]: in buy, hold and sell recommendations, one analyst's call pulled the next two analysts' calls the same way. The paper tests for herding, not for career incentives, and fits copying on information at least as well.
- [[jegadeesh-2010-do-analysts-herd]]: prices reacted more to recommendations that moved away from the consensus, which implies analysts shade toward it. The test does not observe motive.

The field evidence above is correlational. No replication, meta-analysis or large preregistered study exists in the library. The ledger claim [[analysts-herd-for-career-reasons]] is graded contested, as is [[institutional-herding-is-modest]]. This card is contested.

## Best counter-evidence
- [[roider-2016-reputational-herding-lab]] is the most direct test. A laboratory asset market let reputational incentives arise between subject investors and subject employers. A sizable share of investors followed the trend even without reputation at stake, and reputational concerns added little. It is one unreplicated study with students and small stakes. The note records one later field study that points the other way: a 2025 comparison of award-winning sell-side analysts with runners-up, whose author reports overall results consistent with a reputational mechanism. Less herding at higher reputation is what that paper's model predicts; its abstract does not state the measured direction and gives no effect size. The full text was not opened. The study has no source note and carries no weight here.
- [[bernhardt-2006-who-herds]] built a test that allows for shared information. In earnings forecasts it found the opposite bias: analysts overshoot the consensus in the direction of their own information. This was read in the working paper abstract.
- [[chen-2006-analysts-weighting]], a different team, found that analysts overweight private information on average. The authors attribute the pattern to incentives.
- A later study opposes both of these. Using brokerage mergers as a natural experiment that changes how many analysts cover a firm, it reads the change in the spread of earnings forecasts as a strategic incentive to herd, stronger for firms with few analysts. It identifies an incentive, not the career motive, and no effect sizes were read. The dispute over method is open. [[kim-2023-do-analysts-herd]]
- [[jegadeesh-2010-do-analysts-herd]] found more herding at larger brokerages, while [[clement-2005-analyst-herding]] found more boldness there. One career story does not predict both.

## Rival explanations
- **Independent people responding to the same signal.** Analysts and managers read the same filings, hear the same calls and use similar models. Clustering near the consensus follows without any copying.
- **Selection, not influence.** Young professionals may differ from old ones in skill, fund type or information. Survivors with long tenure may be the better informed, which also makes them earlier and bolder. Tenure then marks ability, not career risk.
- **Informational copying.** The agent believes the others know something, as in [[informational-cascades]]. Beliefs move; reputation plays no part. The evidence in [[jegadeesh-2010-do-analysts-herd]] fits this equally well.
- **Plain trend-following.** The laboratory result suggests people follow trends with no reputational motive.

## Real example
United States mutual funds, 1992 to 1994. [[chevalier-1999-career-concerns-fund-managers]] related manager exits to past performance by age, then compared portfolios. A bad year cost younger managers their posts more often. Their portfolios were more conventional. The study does not show that one caused the other.

## How to use it
- Analysis: when professionals move together, ask whether they are paid to be right or paid to avoid being wrong alone.
- Markets: a consensus among agents with career risk may hold fewer independent views than its head count suggests. A deviation from consensus by such an agent tends to carry more information. This describes a mechanism and gives no direction or timing.
- Sales: a buyer inside an organization often fears blame more than a poor result. Real evidence that comparable firms made the same choice lowers that personal risk. Use only true, checkable references.
- Management: judge forecasters on accuracy over many calls, not on distance from peers.

## How it fails or backfires
- Reading motive from clustering. Closeness to consensus alone cannot separate reputation, shared data and belief.
- Assuming the direction. Some incentive systems pay for standing out, and anti-herding results.
- Applying a forecast-task result to recommendations, or the reverse.

## Diagnostic questions
1. Who evaluates these people, and are they compared with peers or with an absolute result?
2. What happened in the past to people who deviated and were wrong, against those who were wrong with the group?
3. Do the least established members stay closest to the consensus?
4. Did all of them receive the same public information at the same time?
5. Does the clustering survive a test that allows for shared information?
6. Does the reward system pay for standing out?
