---
id: tell-herding-from-common-information
type: playbook
title: "Tell herding from common information"
status: draft
author_agent: theorist
reviewer_agent:
last_checked: 2026-12-13
---
# Tell herding from common information

## When to use

Use this whenever many people did the same thing at about the same time and someone says "they copied each other". Similar behaviour has at least four causes. The same people can look like a herd under each one.

- **Influence.** People acted because they saw others act.
- **Common information.** People acted independently on the same signal.
- **Selection.** Similar people were already grouped together.
- **Common constraint.** Rules, deadlines or mandates forced the same act.

This is the core test behind [[04-rival-explanations]]. Run it before you use any influence mechanism in an explanation. Nearly every influence card in the map is `contested`, and the usual reason is that this test was not passed cleanly.

## Inputs needed

- Individual-level actions with timestamps, or the best proxy available.
- What each actor could observe about others' actions, and when.
- The public signals available, with times.
- Constraints: mandates, risk limits, benchmarks, deadlines.
- How the group formed: who joined, who left, on what basis.

## Steps

1. **Define the behaviour and the group.** Who did what, in what window?
2. **Check observability.** Could actors see others' choices before choosing? If not, influence is ruled out. A cascade needs sequential choice, visible actions and hidden reasons ([[informational-cascades]], `contested`).
3. **Check order and timing.** Influence produces sequence: later actors follow earlier ones, with lags that match how fast they could observe. Common information produces a burst after the signal. Be careful: people also act in the order they notice news, and that looks like copying.
4. **Look for the signal.** Search for a public event just before the behaviour. Record the result, including "none found".
5. **Test the unexposed.** Find actors who got the signal but could not see the others. If they did the same thing, common information is enough.
6. **Test the exposed without signal.** Find actors who saw others act but lacked the signal. If they still followed, influence is at work.
7. **Check against private information.** In theory, rational people can copy and ignore their own evidence ([[rational-herding-and-fragile-cascades]], `contested`). In laboratories cascades do form, but subjects follow less often than would pay ([[lab-cascades-form-but-subjects-under-follow]], `solid`). So expect less copying than the theory allows. Where a price moves with the order flow, expect little.
8. **Check accuracy.** Does the consensus pull harder when it later proves right? If it pulls the same either way, that points to copying on thin information.
9. **Check fragility, weakly.** Theory says a cascade breaks on a small public signal. The [[informational-cascades]] card records a direct test in which long cascades were sturdier than theory says. Persistence does not rule a cascade out.
10. **Check selection.** How did these actors come to be together? Like ties to like ([[homophily]], `contested`). Separating spread from sorting is hard, which is why [[network-contagion-of-obesity-and-happiness]] is `contested`.
11. **Check constraints and payoff links.** Do actors share a mandate, a benchmark or a lender? Does each person's payoff rise when others act ([[threshold-models]], `contested`)? Neither needs imitation or inference.
12. **Check reward for agreement.** Would a wrong call made alone cost more than a wrong call made with everyone ([[reputational-herding]], `contested`)? Is deviation punished by the group ([[normative-conformity]], `contested`)? Then people may match without changing belief.
13. **Assign weights.** Give each of the four causes a share. State confidence and the observation that would shift it.

## Checks

- Observability was established from how the venue works, not assumed.
- A dated search for a common signal was done and recorded.
- At least one of the comparisons in steps 5 and 6 was attempted, or marked unavailable.
- Selection was assessed by asking how the group formed.
- The conclusion gives shares, not a single label.
- Aggregate data alone was not treated as proof of influence. The [[retail-herding]] card (`contested`) says its measures show correlated trading; no study in it observes one investor copying another.

## Common errors

- **Treating correlation as contagion.** The most common error in the field. See [[07-failure-modes]].
- **Ignoring constraint.** Funds with the same style or benchmark trade the same names ([[institutional-herding]], `contested`). Client flows can force it.
- **Forgetting that information travels socially.** News heard from a friend is common information delivered through a tie.
- **One story for every task.** Analysts pull toward each other in recommendations and lean away from consensus in earnings forecasts ([[analyst-herding]], `contested`).
- **Skipping the timing work.** Without timestamps the question usually cannot be settled. Say so.

## Worked example

United States security analysts and their buy, hold and sell calls, as described in [[informational-cascades]] and [[analyst-herding]].

Step 1: the behaviour is a revised recommendation. The group is the analysts who cover one stock.

Step 2: recommendations are published, so each analyst can see earlier calls. The reasons behind a call are only partly visible. Influence is possible.

Step 3: one study of recommendation sequences found that one analyst's revision pulled the next two analysts' calls the same way.

Step 8: the consensus pulled no harder when it later proved right. Informed agreement should track the truth. This pattern fits copying on thin information.

Steps 4 and 5, common information: analysts who cover one firm read the same filings, attend the same calls and hear the same guidance. Clustered calls follow with no imitation. A second team used a different method and found that prices react more to recommendations that move away from the consensus, which implies analysts shade toward it. Neither study observes motive.

Step 10, selection: analysts who deviate and fail may leave the profession. Survivors then look bolder and juniors look timid, with no change in any one person.

Step 12, reward for agreement: less experienced analysts stay closer to the consensus, which fits career risk. Ability predicts the same pattern, and the ledger holds [[analysts-herd-for-career-reasons]] as `contested`. One laboratory market found that reputational concerns added little beyond plain trend-following. That study is unreplicated.

The counter-case matters. A test built to allow for shared information found the opposite bias in earnings forecasts: analysts overshoot the consensus in the direction of their own information.

Weights: for recommendations, influence takes a real share and common information takes a share at least as large. For earnings forecasts, influence takes little. The motive is not identified. Confidence is low to moderate, because no replication or meta-analysis is in the library. A setting that removes an analyst for reasons unrelated to the firm, such as a brokerage merger, is the kind of evidence that would sharpen the split. One recent study uses it and has not been replicated.
