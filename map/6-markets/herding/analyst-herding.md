---
id: analyst-herding
type: model-card
title: Analyst herding
branch: 6
grade: contested
sources: [trueman-1994-analyst-forecasts-herding, hong-2000-analysts-career-concerns, welch-2000-herding-security-analysts, jegadeesh-2010-do-analysts-herd, clement-2005-analyst-herding, bernhardt-2006-who-herds, chen-2006-analysts-weighting, kim-2023-do-analysts-herd, roider-2016-reputational-herding-lab, scharfstein-1990-herd-behavior-investment, chevalier-1999-career-concerns-fund-managers, sec-2003-global-research-settlement]
related: [reputational-herding, informational-cascades, institutional-herding, source-credibility, informational-conformity, wisdom-of-crowds, forecasting-and-calibration, status-seeking, prestige-bias]
status: draft
author_agent: theorist
reviewer_agent:
last_checked: 2026-12-27
carryback_p8: {date: 2026-12-27, added: [roider-2016-reputational-herding-lab, scharfstein-1990-herd-behavior-investment, chevalier-1999-career-concerns-fund-managers, sec-2003-global-research-settlement], thin_lines_changed: 1}
skeptic_recheck_p8: {date: 2026-12-26, checked: "git diff ebc3b01: one body sentence changed (Evidence, Clement bullet, the accuracy sentence). Compared with the Key findings of the clement-2005-analyst-herding note (verified): bold forecasts land closer to actual earnings than herding forecasts; the card says herding forecasts are less accurate than bold ones, the same comparison, with no size (the note holds none). Grade labels beside links equal the linked grades (validate.py: no label warning). No buy or sell instruction under How to use it. wording_check --offline --cross: 0 prose hits.", verdict: pass}
glossary:
  consensus forecast: The average of the outstanding analyst forecasts for a firm.
  bold forecast: A revision that moves away from both the consensus and the analyst's own prior forecast.
  anti-herding: Deliberately overshooting the consensus in the direction of one's private information.
  forecast dispersion: The spread of analyst forecasts for the same firm and period.
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Grade contested stands and matches ledger claim analysts-herd-for-career-reasons. Recommendation herding has two independent teams but no replication; earnings-forecast evidence points both ways."
    - "Abstracts re-fetched: Trueman 1994, Kim 2023 and Jegadeesh 2010 (OpenAlex). The card gives no effect sizes, correctly."
    - "Fix: Jegadeesh 2010 ties herding to stocks with less dispersed recommendations, not to brokerages with less dispersion. Boundary line corrected."
    - "Fix: the commission payoff for bold forecasts was stated as fact with no opened source. Softened and flagged."
    - "Caution kept: the Bernhardt 2006 line rests on the 2002 working paper abstract, and the card says so. Kim 2023 is flagged as little cited and unreplicated."
theorist_fix_p8:
  date: '2026-12-26'
  agent: theorist
  triage:
  - 'work/cross-triage-rest.md (item R5, copied wording): analyst-herding, 1 row (reword)'
  opened:
  - 'Note clement-2005-analyst-herding read (Method; Key findings): bold forecasts land closer to actual earnings.'
  changes:
  - 'Evidence, Clement bullet: the accuracy sentence reworded in my own words. Meaning, numbers, names, hedges and links unchanged.'
  run_check: 'python3 tools/wording_check.py --offline --cross on this file after the edit: no prose hit on a changed line.'
  status_change: 'verified to draft, reviewer_agent cleared; needs the skeptic recheck.'
---
## Claim
Sell-side analysts pull their stock recommendations toward what other analysts have just said, but in earnings forecasts the average analyst leans away from the consensus, so "analysts herd" holds for one task and not the other.

## Mechanism
1. An analyst holds private information and sees the calls already published by peers.
2. Clients and employers cannot observe ability. They infer it from outcomes and from whether the analyst agreed with the others.
3. Reputation model: an analyst who cares how able he looks shades toward prior expectations and toward earlier forecasts, beyond what his information justifies (see [[reputational-herding]]).
4. Cascade model: recent revisions by others carry information. Following them is reasonable even without career motives (see [[informational-cascades]]).
5. Counter-force: a forecast that stands out and proves right may win attention and business. That would reward overshooting the consensus. The anti-herding papers call the bias strategic; the payoff itself was not read on an opened page.
6. Which force wins depends on the task.
7. Result: the published consensus understates the spread of what analysts know. Prices react more to calls that leave the pack.

## Boundary conditions
- Holds for buy, hold and sell recommendations.
- Does not hold on average for earnings forecasts, where the measured bias runs away from consensus, at least on the favourable side.
- In recommendations it is stronger at larger brokerages, on stocks where recommendations are less dispersed, and among analysts who revise rarely.
- In earnings forecasts, less experienced analysts sit closer to the consensus.
- The motive is not identified. Career risk and ability predict the same tenure pattern. The one laboratory market that compared settings with and without a reputational motive found that the motive added little herding ([[roider-2016-reputational-herding-lab]]; one unreplicated study). A 2025 field comparison logged in that note, award-winning analysts against runners-up, points the other way. Its author reads it as fitting a reputational motive, because higher reputation went with less herding.

## Evidence
- [[trueman-1994-analyst-forecasts-herding]]: theory, no data. Analysts publish forecasts closer to prior expectations and to earlier forecasts than their information warrants. It applies to analysts the reputation model of [[scharfstein-1990-herd-behavior-investment]], also theory only.
- [[welch-2000-herding-security-analysts]]: sequences of recommendations. One analyst's call pulls the next two the same way. The consensus pulls no harder when it later proves right, which points to imitation on thin information.
- [[jegadeesh-2010-do-analysts-herd]]: a different team and method. Prices react more to recommendations that move away from the consensus than toward it.
- [[hong-2000-analysts-career-concerns]]: analysts with longer tenure forecast earlier and deviate more from the consensus. Mutual fund managers show a like pattern by age: younger ones lose the job more readily after poor results and hold more conventional portfolios ([[chevalier-1999-career-concerns-fund-managers]]). That is a parallel from another profession, not a replication.
- [[clement-2005-analyst-herding]]: bold forecasts are more likely from analysts with experience, good past accuracy and large employers. Forecasts that herd are less accurate than bold ones.
- [[kim-2023-do-analysts-herd]]: brokerage mergers change how many analysts cover a firm. The change in dispersion fits a strategic incentive to herd in earnings forecasts. This opposes the two anti-herding tests below, on the same task and with another method. It identifies an incentive to herd, not a career motive. A recent, little-cited paper with no replication. Hold loosely.

No effect sizes were read in any of these notes, so none is given. Grade: contested. Recommendation herding has two independent supports but no replication or meta-analysis, and the two tasks point in opposite directions. The ledger claim [[analysts-herd-for-career-reasons]] is contested.

## Best counter-evidence
- [[bernhardt-2006-who-herds]]: a test built to allow for shared information and common earnings shocks. Analysts overshoot the consensus in the direction of their private information. The authors call the bias large and strategic. The note rests on the 2002 working paper abstract, not the journal text. It also logs two later papers that apply the test to exchange-rate and housing-starts forecasts; both report anti-herding.
- [[chen-2006-analysts-weighting]]: a different team. Analysts overweight private information on average. The pattern is one-sided: when the forecast is less favourable than consensus they overweight less and may underweight.
- Brokerage size goes with more herding in recommendations and with more boldness in earnings forecasts. A single career story does not predict both.

## Rival explanations
- Independent people responding to the same signal. Analysts covering one firm read the same filings, attend the same calls and hear the same management guidance. Clustered forecasts follow without any imitation. The Bernhardt test exists because simple distance-from-consensus measures cannot rule this out.
- Selection, not influence. Analysts who deviate and fail may leave the profession. Survivors with long tenure then look bolder, and juniors look timid, with no change in any individual's behaviour.
- Ability. Experienced, accurate analysts have better information, so they move first and further.
- Optimism incentives. Holding back unfavourable forecasts protects access to management and banking business. That looks like herding on the downside only. In 2003 ten large firms settled charges that banking interests had swayed their stock research, without admitting or denying them ([[sec-2003-global-research-settlement]]).

## Real example
The brokerage-merger setting in [[kim-2023-do-analysts-herd]]. When two brokerage houses merge, firms covered by both lose a forecaster for reasons unrelated to the firm. The authors track how the spread of I/B/E/S earnings forecasts shifts afterwards and read the shift as evidence of an incentive to herd.

## How to use it
- Trading analysis: a tight recommendation consensus is weak evidence of agreement on fundamentals. A revision that breaks from the pack carries more information per call than one that joins it. This describes information content, not a rule for action.
- Forecasting: do not treat a consensus as independent votes. Discount the count of analysts; look for the ones who moved first (see [[wisdom-of-crowds]]).
- Marketing and sales: expert endorsements persuade through [[source-credibility]]. A list of real, independent endorsements is stronger than a long list of experts who copied each other.

## How it fails or backfires
- Applying the recommendation result to earnings forecasts gets the sign wrong.
- Treating every bold call as informed. Some overshooting is strategic attention-seeking.
- Assuming the career motive. No field study with a note here observes it directly, and the laboratory test above saw little of it.

## Diagnostic questions
1. Is the output a recommendation or an earnings number?
2. Who moved first, and did the others follow within days?
3. Was there public guidance that explains the convergence?
4. Does the consensus pull harder when it has been right, or equally when it has been wrong?
5. Is the dissenter senior with a record, or junior?
