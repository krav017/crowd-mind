---
id: tell-herding-from-common-information
type: playbook
title: "Tell herding from common information"
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-27
skeptic_r6_p8: {date: 2026-12-27, checked: "Second check after the fail of the same day. git diff e38ced7 read whole again with the Second pass of work/r6-mind-f.md, then the whole file. The three corrections against their sources: step 12 against the roider-2016 note (Replication and critique) and the abstract of the 2025 field comparison (doi 10.1287/stsc.2023.0116, opened today at OpenAlex and at the repository record of its accepted version; the manuscript file returned 403 and was not read); the two no-replication wordings against the roider-2016 and kim-2023 notes; the merger design against the kim-2023 note (Method) and its abstract (OpenAlex). All three cured. The owner's fourth change, the last sentence of the weights paragraph, holds against the kim-2023 note; a library grep for brokerage mergers finds that note alone. Whole file again: 22 links, 12 grade labels equal today's grades; step 7 against the drehmann-2005 note; step 9 against the informational-cascades card; step 10 against the network claim and synthesis link 5; the earnings-forecast lines and the da-2020 lines against the analyst-herding card and the note; the tenure line against the hong-2000 note; every thinness and absence line by grep over library, map, ledger/claims, cases and frontier (the one laboratory test, the one merger study, no replication or meta-analysis of analyst herding, no note for the 2012 and 2025 studies: all kept); tools/carryback.py, 2 candidates, neither bears on a sentence here; no contradiction with synthesis/unified-model.md as signed; wording_check 0 prose hits; validate 0 errors.", verdict: minor, fixed: ["Step 12, the 2025 field comparison: the sentence gave less herding at higher reputation as a measured result. The abstract states it as the prediction of the author's model and reports the award comparison as consistent with the mechanism overall. Reworded to that; the wording asked for in the first check was the skeptic's own and too strong. No grade, link, number or weight changed."], advisory: ["The same too-strong wording stands in the roider-2016 note, the cards analyst-herding and reputational-herding and the claim analysts-herd-for-career-reasons; and analyst-herding, Real example, still says merged brokers lose a forecaster for reasons unrelated to the firm, which the kim-2023 note and abstract do not say. Named to their owners."]}
r6_p8: {date: 2026-12-27, changed: "Step 7: the price limit on copying is marked as not absolute, with the 2012 priced experiment that the drehmann-2005 note records; step 10: the contested grade of the network claim rests on two reasons, the method and the assigned-roommate studies that disagree; Common errors and worked example: the earnings-forecast line follows the card (most held tests show a lean away from the consensus, the merger study reads the opposite), with the open-platform test of seeing others' numbers and the laboratory test of the reputational motive; source notes linked; weights for earnings forecasts held loosely; the merger design is stated with its result; second pass after the skeptic's fail: the laboratory test of the reputational motive is paired with the 2025 field comparison of award-winning analysts that the roider-2016 note records, with no weight; the missing replication is worded as the note's search result, for the laboratory study and for the merger study; the merger design is described as the kim-2023 note gives it, a natural experiment that changes how many analysts cover a firm"}
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "every grade next to a link checked against the linked card or claim file; all match"
    - "worked-example statements traced to informational-cascades, analyst-herding and analysts-herd-for-career-reasons; no numbers beyond 'next two analysts', which is in both cards"
---
# Tell herding from common information

## When to use

Use this whenever many people did the same thing at about the same time and someone says "they copied each other". Similar behaviour has at least four causes.

- **Influence.** People acted because they saw others act.
- **Common information.** People acted independently on the same signal.
- **Selection.** Similar people were already grouped together.
- **Common constraint.** Rules, deadlines or mandates forced the same act.

This is the core test behind [[04-rival-explanations]]. Run it before you use any influence mechanism.

## Inputs needed

- Individual-level actions with timestamps, or the best proxy available.
- What each actor could observe about others' actions, and when.
- The public signals available, with times.
- Constraints: mandates, risk limits, benchmarks, deadlines.
- How the group formed: who joined, who left, on what basis.

## Steps

1. **Define the behaviour and the group.** Who did what, in what window?
2. **Check observability.** Could actors see others' choices before choosing? If not, influence is ruled out. A cascade needs sequential choice, visible actions and hidden reasons ([[informational-cascades]], `contested`).
3. **Check order and timing.** Influence produces sequence: later actors follow earlier ones, with lags that match how fast they could observe. Common information produces a burst after the signal. People also act in the order they notice news, which looks like copying.
4. **Look for the signal.** Search for a public event just before the behaviour.
5. **Test the unexposed.** Find actors who got the signal but could not see the others. If they did the same thing, common information is enough.
6. **Test the exposed without signal.** Find actors who saw others act but lacked the signal. If they still followed, influence is at work.
7. **Check against private information.** In theory, rational people can copy and ignore their own evidence ([[rational-herding-and-fragile-cascades]], `contested`). In laboratories cascades do form, but subjects follow less often than would pay ([[lab-cascades-form-but-subjects-under-follow]], `solid`). Expect less copying than theory allows, and little where a price moves with the order flow. That second limit is not absolute: the [[drehmann-2005-herding-contrarian-internet]] note records a 2012 experiment, with no note of its own, in which some kinds of information still produced herding in a laboratory market with prices.
8. **Check accuracy.** Does the consensus pull harder when it later proves right? If not, that points to copying on thin information.
9. **Check fragility, weakly.** Theory says a cascade breaks on a small public signal. The [[informational-cascades]] card records a direct test in which long cascades were sturdier than theory says.
10. **Check selection.** How did these actors come to be together? Like ties to like ([[homophily]], `contested`). Separating spread from sorting is hard. That is one reason [[network-contagion-of-obesity-and-happiness]] is `contested`. The other is that the held studies that assigned the tie disagree: among college roommates, weight moved with the roommate's in one study and against it in two, and the one study of happiness found no spread. Roommates are an assigned tie, not chosen friends.
11. **Check constraints and payoff links.** Do actors share a mandate, a benchmark or a lender? Does each person's payoff rise when others act ([[threshold-models]], `contested`)?
12. **Check reward for agreement.** Would a wrong call made alone cost more than a wrong call made with everyone ([[reputational-herding]], `contested`)? Is deviation punished by the group ([[normative-conformity]], `contested`)? Then people may match without changing belief.
13. **Assign weights.** Give each of the four causes a share. State confidence and the observation that would shift it.

## Checks

- A dated search for a common signal was done and recorded.
- At least one of the comparisons in steps 5 and 6 was attempted, or marked unavailable.
- Aggregate data was not treated as proof of influence. The measures in [[retail-herding]] (`contested`) show correlated trading; none observes one investor copying another.

## Common errors

- **Treating correlation as contagion.** The most common error in the field. See [[07-failure-modes]].
- **Ignoring constraint.** Funds with the same style or benchmark trade the same names ([[institutional-herding]], `contested`).
- **One story for every task.** Analysts pull toward each other in recommendations. In earnings forecasts two of the three held tests of direction show them leaning away from the consensus, and the third reads the opposite ([[analyst-herding]], `contested`).

## Worked example

United States security analysts and their buy, hold and sell calls, as described in [[informational-cascades]] and [[analyst-herding]].

Step 2: recommendations are published, so influence is possible.

Step 3: one study of recommendation sequences found that one analyst's revision pulled the next two analysts' calls the same way ([[welch-2000-herding-security-analysts]]).

Step 8: the consensus pulled no harder when it later proved right. That fits copying on thin information.

Steps 4 and 5, common information: analysts who cover one firm read the same filings, attend the same calls and hear the same guidance. Clustered calls need no imitation. A second team found that prices react more to calls that move away from the consensus, which implies analysts shade toward it ([[jegadeesh-2010-do-analysts-herd]]). Neither study observes motive.

Step 10, selection: analysts who deviate and fail may leave the profession. Survivors then look bolder with no change in any one person.

Step 12, reward for agreement: less experienced analysts stay closer to the consensus, which fits career risk. Ability predicts the same pattern, and the ledger holds [[analysts-herd-for-career-reasons]] as `contested`. The one laboratory test of the motive found that a reputational incentive did not appear to add much herding; its subjects were not analysts, and its note found no replication ([[roider-2016-reputational-herding-lab]]). The same note records a 2025 field comparison of award-winning sell-side analysts with runners-up, with no note of its own, that points the other way: its author reports results consistent with a reputational motive. The abstract gives less herding at higher reputation as the model's prediction and does not state the measured direction. No effect size was read, and it carries no weight here.

The counter-case matters. A test built to allow for shared information found the opposite bias in earnings forecasts: analysts overshoot the consensus in the direction of their own information ([[bernhardt-2006-who-herds]]). A different team found the same average sign, strongest for forecasts above the consensus ([[chen-2006-analysts-weighting]]). An open forecasting platform ran a version of step 5: for part of the study it hid other users' numbers at random. Users who could see the numbers leaned away from the consensus less, but still leaned away ([[da-2020-harnessing-wisdom-crowds]]; platform users, few of them sell-side analysts). One later study reads the opposite for sell-side earnings forecasts. It uses brokerage mergers as a natural experiment that changes how many analysts cover a firm, and takes the change in the spread of forecasts as a sign of an incentive to herd ([[kim-2023-do-analysts-herd]]; abstract only, no effect sizes, no replication found).

Weights: for recommendations, influence takes a real share and common information takes a share at least as large. For earnings forecasts, two of the three held tests of direction give influence little and the third reads an incentive to herd, so hold that weight loosely. Confidence is low to moderate, because no replication or meta-analysis of analyst herding is in the library. The merger design is the kind that could sharpen the split. For the one held study that uses it, the note found no replication, and the dispute over method is open.
