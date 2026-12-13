---
id: design-a-social-proof-message
type: playbook
title: "Design a social-proof message with real evidence"
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-13
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "All 10 grades beside links opened and matched (9 contested, mass-persuasion-is-easy dead). Nothing contested is presented as settled; the playbook opens by telling the reader to hold the tool loosely."
    - "Card statements checked against the card text: small effect no larger than a plain request, inconsistent closer-group result, failed direct replication of the dynamic-norm result, weak effect at high baseline, uncertain boomerang remedy, modest source advantage."
    - "No number in the file. Fabricated or rounded-up proof is named as out of scope. Six sections present with content; steps are concrete and ordered. No buy or sell instruction."
---
# Design a social-proof message with real evidence

## When to use

Use this when you want more people to do something that many comparable people already do, and you can prove it.

Do not use it when the behaviour is rare or the proof does not exist. Read [[08-ethics-line]] first. Fabricated or inflated proof is out of scope.

Hold the tool loosely. The card [[social-proof]] is `contested`. So is the ledger claim [[social-proof-messaging-effects]]: norm messages move behaviour on average, but not reliably. The usual effect is small and often no larger than a plain request.

## Inputs needed

- The target behaviour, stated as one observable action.
- A true, current, checkable count or share of people who already do it. Record where the figure comes from and its date.
- The audience segment and the group it identifies with.
- A channel where you can run a control group.
- What the audience currently believes other people do.

## Steps

1. **Write the behaviour as an action.** "Submits the form by Friday" is usable. "Engages more" is not.
2. **Audit the proof.** Open the raw record behind the figure. Confirm the count, the time window and the definition. If you cannot trace it, stop.
3. **Check the direction of the norm.** Use [[descriptive-and-injunctive-norms]] (`contested`). If most people do not perform the behaviour, a descriptive message advertises the wrong norm. Then drop social proof or use a true approval norm. A true growth claim is a weak fallback: [[dynamic-norms]] is `contested`, and its best-known result failed direct replication.
4. **Pick the reference group.** [[self-categorization-theory]] (`contested`) says influence flows mainly from people seen as in-group. The ledger claim [[crowds-follow-shared-identity-and-norms]] is `contested`. Whether a closer group works better is inconsistent across studies, per [[social-proof]]. So choose a true group the reader belongs to, and test it instead of assuming it.
5. **Measure the perception gap.** Ask a sample what they think others do. Under [[pluralistic-ignorance]] (`contested`) the message has room to work only when people underestimate the true rate. Correction moves beliefs more reliably than behaviour.
6. **Check the baseline.** Both norm cards report weak effects when compliance is already high. If nearly everyone already acts, stop.
7. **Draft the message.** One sentence of proof, one sentence of action. State the group, the behaviour, the source and the date.
8. **Choose the sender.** [[source-credibility]] is `contested`: a trusted sender adds a modest advantage. A visible motive to sell cuts it.
9. **Protect the people who already comply.** People who do better than the stated average may drift toward it. Add a line that approves of their conduct. This remedy is itself uncertain, per [[descriptive-and-injunctive-norms]].
10. **Add a plain-request arm.** The support for norm messages compares them with no message. Only an arm with the same request and no social content shows whether the social part adds anything.
11. **Pre-register and forecast.** Write the outcome, the comparison and the stopping rule before launch. Log what you expect with [[write-a-forecast]].
12. **Run with a random control group.** Read the result against the control, not against last month. Log it, including a null.

## Checks

- Every figure in the message has a source record and a date that a stranger could inspect.
- The stated majority is a real majority in the named group.
- A no-message control and a plain-request arm exist, both assigned at random.
- The outcome is a behaviour in a log, not a stated intention.
- People who were already above the norm did not get worse. Check this subgroup separately.

## Common errors

- **Advertising the problem.** "Most people ignore this" teaches people to ignore it.
- **Assuming the closer group wins.** The evidence is inconsistent. Test it.
- **Rounding up.** A share nudged upward to sound like a majority is fabrication.
- **Reading a reminder effect as a social effect.** Without the plain-request arm you cannot tell them apart.
- **Expecting a large shift.** Plan for a small effect. The ledger grades [[mass-persuasion-is-easy]] as `dead`.
- **Skipping rivals.** Consult [[04-rival-explanations]]. Independent people responding to the same signal, such as a deadline or a price change, can mimic an effect. So can selection into the channel.

## Worked example

Illustrative case, not data.

A city library wants overdue books returned sooner.

Step 2: loan records show that a clear majority of borrowers in each branch return on time. Step 3: the norm points the right way. Step 4: the team picks "borrowers at your branch" and adds a second arm with "borrowers in this city", because the card does not say which will work better. Step 5: a short desk survey shows borrowers guess the on-time share is lower than it is.

Draft: "Most borrowers at the Riverside branch returned their books on time last quarter (branch loan records). Yours are due Friday." Step 9 adds, for on-time borrowers: "Thank you for returning on time."

Arms: no message, plain reminder, branch-norm reminder, city-norm reminder, assigned at random. Forecast logged in advance: both reminder types beat no message, and the norm arms beat the plain reminder by little or nothing.

Readings. If all reminder arms beat control equally, the reminder did the work and the simpler message is kept. If the norm arms win only where the perception gap was large, step 5 becomes the screening rule. A null is logged.
