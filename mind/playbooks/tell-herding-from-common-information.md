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

This is the core test behind [[04-rival-explanations]]. Run it before using any influence mechanism in an explanation.

## Inputs needed

- Individual-level actions with timestamps, or the best proxy available.
- What each actor could observe about others' actions, and when.
- The public signals available, with times.
- Constraints: mandates, risk limits, benchmarks, deadlines.
- How the group formed: who joined, who left, on what basis.

## Steps

1. **Define the behaviour and the group.** Who did what, in what window?
2. **Check observability.** Could actors see others' choices before choosing? If not, influence is ruled out. Common information or constraint remains.
3. **Check order and timing.** Influence produces sequence: later actors follow earlier ones, with lags that match how fast they could observe. Common information produces a burst right after the signal, with no dependence on who went first.
4. **Look for the signal.** Search for a public event just before the behaviour. Measure whether actors with earlier access to it acted earlier.
5. **Test the unexposed.** Find actors who got the signal but could not see the others. If they did the same thing, common information is enough.
6. **Test the exposed without signal.** Find actors who saw others act but lacked the signal. If they still followed, influence is at work.
7. **Check against private information.** Rational people can herd on thin information, ignoring their own signals (`solid`). Look for actors who acted against what they privately knew or said.
8. **Check fragility.** Information cascades break when a small piece of public information arrives (`solid`). Behaviour grounded in common information does not reverse on a small contrary signal.
9. **Check selection.** How did these actors come to be together? If the group formed around a shared trait, similar acts are expected without influence. Separating contagion from people choosing similar company is hard, and well-known network contagion claims remain `contested` for that reason.
10. **Check constraints.** Do the actors share a mandate, a benchmark or a regulation that dictates the act?
11. **Check reputational motive.** Would a wrong call made alone cost more than a wrong call made with everyone? If yes, herding for safety is plausible even with good private information.
12. **Assign weights.** Give each of the four causes a share. State confidence and the observation that would shift it.

## Checks

- Observability was established from how the venue works, not assumed.
- A dated search for a common signal was done and its result recorded, including "none found".
- At least one of the two natural comparisons, steps 5 and 6, was attempted, or marked unavailable.
- Selection was assessed by asking how the group formed.
- The conclusion gives shares, not a single label.
- Aggregate data alone was not treated as proof of influence. Correlated behaviour in aggregates fits all four causes.

## Common errors

- **Treating correlation as contagion.** The most common error in the field. See [[07-failure-modes]].
- **Ignoring constraint.** Index funds buying an added stock are not imitating anyone.
- **Forgetting that information travels socially.** Hearing news from a friend is common information delivered through a tie, not conformity.
- **Skipping the timing work.** Without timestamps the question usually cannot be settled. Say so.

## Worked example

The run on Silicon Valley Bank, March 2023, in general terms. Depositors withdrew a very large sum within about a day, and the bank was closed by regulators.

Step 4: there was a clear public signal. The bank announced a loss on securities sales and a plan to raise capital. Any depositor could read it.

Step 2 and 3: depositors could also observe each other. Many were technology firms linked through the same investors and the same messaging groups. Reports describe investors advising their portfolio companies to move money. Withdrawals accelerated as that advice circulated.

Step 9, selection: the depositor base was unusually concentrated in one industry and one region, with many balances above the deposit insurance limit. Similar exposure made similar action likely with no influence at all.

Step 10, constraint: an uninsured depositor has a payoff that depends on others. If others withdraw, waiting is costly. Leaving early is individually sensible. That is a coordination incentive, not imitation.

Step 8, fragility: the withdrawals did not stop when reassuring statements were issued. That argues against a thin cascade and for a response grounded in real exposure.

Weights: common information and the coordination incentive carry most of the explanation. Selection explains why this bank's depositors moved together. Influence through tight networks mainly explains the speed. Confidence is moderate. Withdrawal data by time and by network tie would sharpen the split.
