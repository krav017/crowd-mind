---
id: analyst-herding
type: model-card
title: Analyst herding
branch: 6
grade: contested
sources: [trueman-1994-analyst-forecasts-herding, hong-2000-analysts-career-concerns, welch-2000-herding-security-analysts, jegadeesh-2010-do-analysts-herd, clement-2005-analyst-herding, bernhardt-2006-who-herds, chen-2006-analysts-weighting, kim-2023-do-analysts-herd, roider-2016-reputational-herding-lab, scharfstein-1990-herd-behavior-investment, chevalier-1999-career-concerns-fund-managers, sec-2003-global-research-settlement, da-2020-harnessing-wisdom-crowds]
related: [reputational-herding, informational-cascades, institutional-herding, source-credibility, informational-conformity, wisdom-of-crowds, forecasting-and-calibration, status-seeking, prestige-bias]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-27
r6t_p8: {date: 2026-12-27, changed: "Boundary conditions, the 2025 award study: less herding at higher reputation given as the model's prediction, measured direction not stated in the abstract; Real example: the merger setting told as the abstract has it, a natural experiment that changes analyst coverage, with the unread detail removed; grade untouched"}
skeptic_r6t_p8: {date: 2026-12-27, checked: "git diff HEAD read: the award-study sentences in Boundary conditions and the Real example. Against the OpenAlex abstracts opened on 2026-12-28 UTC: 10.1287/stsc.2023.0116 (less herding at high reputation is the model's result; for the data, overall results consistent with the mechanism; no measured direction, no effect size) and 10.1080/1226508x.2023.2230984 (dispersion falls as forecasters are added if and only if forecasts are strategic complements; I/B/E/S; brokerage house mergers as the natural-experiment setting; evidence for a herding incentive). The removed detail on losing a forecaster is in neither the abstract nor the note. That mergers change coverage is the kim-2023 note's reading of the abstract, and the card says only the abstract was read. Both leads cured. Neighbours and the ledger label (contested) are not made stale. wording_check --offline --cross: 0 prose hits; own 7-word run test: 0.", verdict: pass}
carryback_p8: {date: 2026-12-27, added: [roider-2016-reputational-herding-lab, scharfstein-1990-herd-behavior-investment, chevalier-1999-career-concerns-fund-managers, sec-2003-global-research-settlement], thin_lines_changed: 1, r2_sign5: {date: 2026-12-27, added: [da-2020-harnessing-wisdom-crowds], thin_lines_changed: 1, changed: "da-2020 carried in from the note and abstract (10.1287/mnsc.2019.3294, opened 2026-12-27), with its direction corrected in the next record; the wrong-sign line limited to sell-side analysts; the career-motive line limited to field studies of analysts"}, r2_sign5_fulltext: {date: 2026-12-27, added: [], thin_lines_changed: 1, opened: "https://www3.nd.edu/~zda/Crowd.pdf (Articles in Advance PDF of 10.1287/mnsc.2019.3294): section 2 p. 4; Table 2 and section 3.1 pp. 7-8; section 4.1 and Table 5 pp. 12-13; notes 3 and 15 pp. 19-20. OpenAlex abstracts of 10.1093/rfs/hhj007 and 10.1287/stsc.2023.0116.", changed: "da-2020 direction and sizes written from the full text in Mechanism 5 and 6, Boundary conditions, Evidence, counter-evidence and failure lines; Claim and boundary line hedged for kim-2023; Mechanism 7 limited to tasks where herding wins; the 2025 award study worded as recorded in the roider-2016 note; two failure lines on bold calls and motive matched to the notes"}}
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 and 884960f, every changed sentence. Da and Huang full text opened (https://www3.nd.edu/~zda/Crowd.pdf, 21 pp.): point system p. 4; sell-side share 6.42%, Table 1 panel E; positive average slope and 0.424 falling by 0.274 to 0.150, 30,429 forecasts, section 3.1 and Table 2; blind arm 0.670 and -0.113, Table 5 panel C; individual accuracy and 62 of 103 releases, section 4.1; notes 3 and 15 (broad sense of herding; slope 0.18 like the Chen value). All match the card, and the wrong-direction point is cured. OpenAlex abstracts of chen-2006, da-2020 and Yan 2025 (one author) opened. The notes for all 13 sources re-read against the card; two of three held direction tests holds after a library grep. carryback.py --min-score 3: no remaining candidate bears on the Claim. Siblings: reputational-herding agrees; the ledger claim is behind and is listed for R3. All sources verified and cited; grade contested unchanged. wording_check --offline --cross: 0 prose hits; no 6-word run shared with the full text. Fix in place: the failure line on the open platform said the same average sign after gets the sign wrong, which could be read backwards; now states the direction.", verdict: minor}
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
Sell-side analysts pull their stock recommendations toward what other analysts have just said, but in earnings forecasts most tests show the average analyst leaning away from the consensus, so "analysts herd" holds for one task and is doubtful for the other.

## Mechanism
1. An analyst holds private information and sees the calls already published by peers.
2. Clients and employers cannot observe ability. They infer it from outcomes and from whether the analyst agreed with the others.
3. Reputation model: an analyst who cares how able he looks shades toward prior expectations and toward earlier forecasts, beyond what his information justifies (see [[reputational-herding]]).
4. Cascade model: recent revisions by others carry information. Following them is reasonable even without career motives (see [[informational-cascades]]).
5. Counter-force: a forecast that stands out and proves right may win attention and business. That would reward overshooting the consensus. The anti-herding papers call the bias strategic or driven by incentives. What sell-side analysts gain from it was not read on an opened page. On the open platform described below, points reward a bold forecast that proves right and punish one that proves wrong ([[da-2020-harnessing-wisdom-crowds]], full text, section 2).
6. Which force wins depends on the task and, in earnings forecasts, on the side: for forecasts below the consensus the lean away from it shrinks and may flip ([[chen-2006-analysts-weighting]]). Seeing others' numbers weakens the lean away; on the open platform of step 5 it did not reverse it.
7. Result where herding wins, as in recommendations: the published calls understate the spread of what analysts know, and prices react more to calls that leave the pack.

## Boundary conditions
- Holds for buy, hold and sell recommendations.
- Does not hold on average for the earnings forecasts of sell-side analysts in two of the three held tests of direction. In those two the bias runs away from the consensus, at least on the favourable side; [[kim-2023-do-analysts-herd]] is the exception. On an open forecasting platform the average user leans the same way, giving private information more than the efficient weight. Users who had opened the page of public numbers showed a smaller tilt, not a reversed one ([[da-2020-harnessing-wisdom-crowds]], full text, section 3.1 and Table 2).
- In recommendations it is stronger at larger brokerages, on stocks where recommendations are less dispersed, and among analysts who revise rarely.
- In earnings forecasts, less experienced analysts sit closer to the consensus.
- The motive is not identified. Career risk and ability predict the same tenure pattern. The one laboratory market that compared settings with and without a reputational motive found that the motive added little herding ([[roider-2016-reputational-herding-lab]]; one unreplicated study). The roider-2016 note records a 2025 field comparison of award-winning analysts with runners-up that points the other way: its author reports overall results consistent with a reputational motive. Less herding at higher reputation is what that paper's model predicts; the abstract does not state the measured direction and gives no effect size. That study has no note of its own and carries no weight here.

## Evidence
- [[trueman-1994-analyst-forecasts-herding]]: theory, no data. Analysts publish forecasts closer to prior expectations and to earlier forecasts than their information warrants. It applies to analysts the reputation model of [[scharfstein-1990-herd-behavior-investment]], also theory only.
- [[welch-2000-herding-security-analysts]]: sequences of recommendations. One analyst's call pulls the next two the same way. The consensus pulls no harder when it later proves right, which points to imitation on thin information.
- [[jegadeesh-2010-do-analysts-herd]]: a different team and method. Prices react more to recommendations that move away from the consensus than toward it.
- [[hong-2000-analysts-career-concerns]]: analysts with longer tenure forecast earlier and deviate more from the consensus. Mutual fund managers show a like pattern by age: younger ones lose the job more readily after poor results and hold more conventional portfolios ([[chevalier-1999-career-concerns-fund-managers]]). That is a parallel from another profession, not a replication.
- [[clement-2005-analyst-herding]]: bold forecasts are more likely from analysts with experience, good past accuracy and large employers. Forecasts that herd are less accurate than bold ones.
- [[kim-2023-do-analysts-herd]]: brokerage mergers change how many analysts cover a firm. The change in dispersion fits a strategic incentive to herd in earnings forecasts. This opposes the two anti-herding tests below, on the same task and with another method. It identifies an incentive to herd, not a career motive. A recent, little-cited paper; the note found no replication. Hold loosely.
- [[da-2020-harnessing-wisdom-crowds]]: Estimize, an open platform where anyone can post company earnings forecasts. These are platform users, not a sell-side sample; about 6% of them were sell-side analysts. The full text runs the same kind of test as [[chen-2006-analysts-weighting]]. It takes the slope of the forecast error on how far the forecast stands from the consensus; above zero, private information gets too much weight. The slope was 0.424 when the user had not viewed the public page and 0.150 when the user had, so the tilt shrank and kept its sign (Table 2, column 1; 30,429 forecasts). That comparison is observational. The randomized blind arm points the same way: 0.670 for blind forecasts, made with other users' numbers hidden, and 0.113 less for matched forecasts by users who could view the page (Table 5, panel C). The authors call this herding in a broad sense: giving others' numbers any positive weight (note 3). Forecasts by users who could view the page were better one by one, but the blind consensus was the more accurate one in 62 of 103 company-quarters (section 4.1). The note found no replication.

No effect sizes were read in the other notes, so none is given for them. Grade: contested. Recommendation herding has two independent supports but no replication or meta-analysis, and on most tests the two tasks point in opposite directions. Within earnings forecasts the evidence is split by method. The ledger claim [[analysts-herd-for-career-reasons]] is contested.

## Best counter-evidence
- [[bernhardt-2006-who-herds]]: a test built to allow for shared information and common earnings shocks. Analysts overshoot the consensus in the direction of their private information. The authors call the bias large and strategic. The note rests on the 2002 working paper abstract, not the journal text. The note also records two later papers that apply the test to exchange-rate and housing-starts forecasts; both report anti-herding.
- [[chen-2006-analysts-weighting]]: a different team. Analysts overweight private information on average. The pattern is one-sided: when the forecast is less favourable than consensus they overweight less and may underweight. The platform study above repeats the test on other forecasters and finds the same average sign; its authors call their overall slope, 0.18, similar to the sell-side value in this paper ([[da-2020-harnessing-wisdom-crowds]], full text, note 15).
- Brokerage size goes with more herding in recommendations and with more boldness in earnings forecasts. A single career story does not predict both.

## Rival explanations
- Independent people responding to the same signal. Analysts covering one firm read the same filings, attend the same calls and hear the same management guidance. Clustered forecasts follow without any imitation. The Bernhardt test exists because simple distance-from-consensus measures cannot rule this out.
- Selection, not influence. Analysts who deviate and fail may leave the profession. Survivors with long tenure then look bolder, and juniors look timid, with no change in any individual's behaviour.
- Ability. Experienced, accurate analysts have better information, so they move first and further.
- Optimism incentives. Holding back unfavourable forecasts protects access to management and banking business. That looks like herding on the downside only. In 2003 ten large firms settled charges that banking interests had swayed their stock research, without admitting or denying them ([[sec-2003-global-research-settlement]]).

## Real example
The brokerage-merger setting in [[kim-2023-do-analysts-herd]]. The authors treat mergers of brokerage houses as a natural experiment that changes how many analysts cover a firm. Their test turns on which way the spread of I/B/E/S earnings forecasts moves with the number of forecasters, and they read the result as evidence of an incentive to herd. Only the abstract was read, so how a merger changes coverage, the sample and the size of the shift are not given here.

## How to use it
- Trading analysis: a tight recommendation consensus is weak evidence of agreement on fundamentals. A revision that breaks from the pack carries more information per call than one that joins it. This describes information content, not a rule for action.
- Forecasting: do not treat a consensus as independent votes. Discount the count of analysts; look for the ones who moved first (see [[wisdom-of-crowds]]).
- Marketing and sales: expert endorsements persuade through [[source-credibility]]. A list of real, independent endorsements is stronger than a long list of experts who copied each other.

## How it fails or backfires
- Applying the recommendation result to sell-side earnings forecasts. By the two anti-herding tests above, that gets the average sign wrong. On an open platform the average user also gave private information too much weight, though less when the others' numbers were in view.
- Treating every bold call as informed. The anti-herding tests find that analysts overshoot what their private information justifies.
- Assuming the career motive. No held field study of analysts observes it directly, and in the laboratory test above it added little herding.

## Diagnostic questions
1. Is the output a recommendation or an earnings number?
2. Who moved first, and did the others follow within days?
3. Was there public guidance that explains the convergence?
4. Does the consensus pull harder when it has been right, or equally when it has been wrong?
5. Is the dissenter senior with a record, or junior?
