---
id: analysts-herd-for-career-reasons
type: claim
claim: Security analysts herd toward consensus for career reasons
grade: contested
supporting: [hong-2000-analysts-career-concerns, clement-2005-analyst-herding, welch-2000-herding-security-analysts, jegadeesh-2010-do-analysts-herd, scharfstein-1990-herd-behavior-investment, kim-2023-do-analysts-herd, trueman-1994-analyst-forecasts-herding]
opposing: [bernhardt-2006-who-herds, chen-2006-analysts-weighting, da-2020-harnessing-wisdom-crowds, roider-2016-reputational-herding-lab]
status: verified
author_agent: skeptic
reviewer_agent: librarian
last_checked: 2026-12-27
librarian_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 read. All 12 cited notes opened, with their Replication and critique sections, and bikhchandani-2000. da-2020 figures (0.424, 0.150, 30,429, 0.113) match the note; share of sell-side users (6.42%) read in the open full text. kim-2023 as the one held test for herding in earnings forecasts: tried by library grep, holds; its Kims and Woojin Kim of jegadeesh-2010 are different people. Units: recommendations 2, career pattern 2, one incentive test, two models; against 4. Contested stands. Cards analyst-herding and reputational-herding agree. wording_check --offline --cross: 0 prose hits.", verdict: pass}
grade_history:
  - {date: 2026-12-13, grade: contested, reason: "seed grade from the build brief"}
carryback_p8: {date: 2026-12-27, added: [kim-2023-do-analysts-herd, trueman-1994-analyst-forecasts-herding, da-2020-harnessing-wisdom-crowds, roider-2016-reputational-herding-lab, chevalier-1999-career-concerns-fund-managers], thin_lines_changed: 2}
---
## Why this grade

The claim has two halves: analysts herd, and the reason is career risk. The first half holds for one task and, on most tests, fails for another. The second half is not isolated by any field study of analysts here, and the one laboratory test of it is close to a null.

Herding in stock recommendations has two independent supports:

- [[welch-2000-herding-security-analysts]] found that a recommendation pulls the next two analysts' recommendations the same way. The consensus pulls no harder when it later proves right.
- [[jegadeesh-2010-do-analysts-herd]] found that prices react more to recommendations that move away from the consensus.

Neither tests motive.

The career half rests on:

- [[scharfstein-1990-herd-behavior-investment]], a model with no data, and [[trueman-1994-analyst-forecasts-herding]], which applies it to analysts, also without data.
- [[hong-2000-analysts-career-concerns]]: less experienced analysts forecast later and stay closer to the consensus.
- [[clement-2005-analyst-herding]]: boldness rises with experience, past accuracy and brokerage size.

Experience and accuracy also mark ability. Both papers fit an ability reading as well as a career reading. Fund managers show a like age pattern ([[chevalier-1999-career-concerns-fund-managers]]). That is a parallel from another profession, not a repeat.

[[kim-2023-do-analysts-herd]] is the one held test that finds herding in earnings forecasts. When brokerages merge, the change in the spread of forecasts fits a strategic incentive to herd. It identifies an incentive, not a career motive. The note found no replication and holds no effect sizes.

Against:

- [[bernhardt-2006-who-herds]] built a test that allows for shared information. In earnings forecasts it found the opposite bias: analysts overshoot the consensus in the direction of their private information. The skeptic read this in the 2002 working paper abstract, not the journal text.
- [[chen-2006-analysts-weighting]], a different team, found analysts overweight private information on average. The pattern is one-sided: when the forecast is less favourable than the consensus they overweight less and may underweight. The authors read the pattern as driven by incentives more than by bias. So this source cuts against average herding, not against an incentive story.
- [[da-2020-harnessing-wisdom-crowds]] runs the same kind of test on users of an open forecasting platform, few of them sell-side analysts, and finds the same average sign: too much weight on private information. Users who had seen the public numbers showed a smaller tilt, not a reversed one: a slope of 0.150 against 0.424 over 30,429 forecasts. Users chose whether to look; where the page was hidden at random the gap was 0.113 (note, Key findings).
- [[roider-2016-reputational-herding-lab]] is the most direct held test of the motive. In a laboratory market, adding a reputational incentive did not appear to add much herding. The subjects were not analysts, and the study is unreplicated. Its note records a 2025 field study of award-winning analysts that points the other way: higher reputation went with less herding, which its author reads as consistent with a reputational motive. That study has no note of its own and carries no weight here.

One more strain: Jegadeesh and Kim find analysts at larger brokerages herd more in recommendations. Clement and Tse find them bolder in earnings forecasts. The tasks differ, but a single career story does not predict both.

Why not solid: no replication or meta-analysis, the two tasks point in opposite directions on most tests, and within earnings forecasts the evidence is split by method. Why not dead: herding in recommendations is supported twice, and the tenure pattern is real.

## What would change the grade

Up to solid: a study that observes career outcomes directly, for example job loss or demotion after bold wrong forecasts against herding wrong forecasts, and is replicated by a second team. The link between bold forecasts and job loss is often credited to the Hong paper. It was not read on an opened page.

Down to dead: a replication of the anti-herding test on recommendations, not only earnings forecasts, that also finds analysts lean away from the consensus.
