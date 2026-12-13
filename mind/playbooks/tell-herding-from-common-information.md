---
id: tell-herding-from-common-information
type: playbook
title: "Tell herding from common information"
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-13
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
7. **Check against private information.** In theory, rational people can copy and ignore their own evidence ([[rational-herding-and-fragile-cascades]], `contested`). In laboratories cascades do form, but subjects follow less often than would pay ([[lab-cascades-form-but-subjects-under-follow]], `solid`). Expect less copying than theory allows, and little where a price moves with the order flow.
8. **Check accuracy.** Does the consensus pull harder when it later proves right? If not, that points to copying on thin information.
9. **Check fragility, weakly.** Theory says a cascade breaks on a small public signal. The [[informational-cascades]] card records a direct test in which long cascades were sturdier than theory says.
10. **Check selection.** How did these actors come to be together? Like ties to like ([[homophily]], `contested`). Separating spread from sorting is hard, which is why [[network-contagion-of-obesity-and-happiness]] is `contested`.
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
- **One story for every task.** Analysts pull toward each other in recommendations and lean away from consensus in earnings forecasts ([[analyst-herding]], `contested`).

## Worked example

United States security analysts and their buy, hold and sell calls, as described in [[informational-cascades]] and [[analyst-herding]].

Step 2: recommendations are published, so influence is possible.

Step 3: one study of recommendation sequences found that one analyst's revision pulled the next two analysts' calls the same way.

Step 8: the consensus pulled no harder when it later proved right. That fits copying on thin information.

Steps 4 and 5, common information: analysts who cover one firm read the same filings, attend the same calls and hear the same guidance. Clustered calls need no imitation. A second team found that prices react more to calls that move away from the consensus, which implies analysts shade toward it. Neither study observes motive.

Step 10, selection: analysts who deviate and fail may leave the profession. Survivors then look bolder with no change in any one person.

Step 12, reward for agreement: less experienced analysts stay closer to the consensus, which fits career risk. Ability predicts the same pattern, and the ledger holds [[analysts-herd-for-career-reasons]] as `contested`.

The counter-case matters. A test built to allow for shared information found the opposite bias in earnings forecasts: analysts overshoot the consensus in the direction of their own information.

Weights: for recommendations, influence takes a real share and common information takes a share at least as large. For earnings forecasts, influence takes little. Confidence is low to moderate, because no replication or meta-analysis is in the library. Settings that remove an analyst for reasons unrelated to the firm, such as brokerage mergers, would sharpen the split. One unreplicated study uses them.
