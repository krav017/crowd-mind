---
id: design-a-social-proof-message
type: playbook
title: "Design a social-proof message with real evidence"
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-30
redteam_fix_r2: {date: 2026-12-30, changed: "When to use: the comparison of a norm message with a plain request is stated as unsettled, as the social-proof card and step 10 have it"}
skeptic_redteam_r2: {date: 2026-12-30, checked: "git show 1230f89 read: one sentence. It matches the Claim of the social-proof card as it stands today (contested; the hotel towel test says yes, one held replication no, the pooled re-analysis disputed) and step 10 of this file, which it now points to.", verdict: pass}
r6_p8: {date: 2026-12-27, changed: "Step 8: the motive line now follows the source-credibility card and the synthesis (a stated motive to persuade weakens the message; one preregistered preprint on a chatbot, effect about halved and not reversed; no human sender in that test); Step 10: the no-message comparison is scoped to the pooled field experiments, as the claim words it; Common errors, Expecting a large shift: the held evidence on published sizes added without figures (nudge-unit trials against journal trials, the bias-corrected re-analysis for information nudges), neither specific to norm messages"}
skeptic_r6_p8: {date: 2026-12-27, checked: "git diff e38ced7, three changed places. Step 8 against the source-credibility card (Claim; How it fails) and the rauchfleisch-2026 note (preregistered, 1,500 UK adults, 12.6 to 6.3 points, not reversed, a chatbot, preprint); 'the card's one test' tried by grep of library, map, ledger/claims and frontier for a disclosed motive to persuade: no second held test. Step 10 against the claim social-proof-messaging-effects (Boundaries) and the goldstein-2008, bohner-2014 and scheibehenne-2016 notes: norm ahead of the standard sign in the original, not in the German replication, a disputed pooling of seven studies. Common errors against the dellavigna-2022 and maier-2022 notes: nudge-unit trials far below journal trials, evidence against an average effect for information nudges, overall evidence undecided, no figure for norm messages alone. Lead r6-leads lines 121 to 124 cured. Whole file: 10 grade labels equal today's grades (mass-persuasion-is-easy dead); kept lines on dynamic norms, the closer group, high baseline and the approval remedy tried against the cards. Agrees with synthesis section 7 rows 1 and 2. wording_check offline cross: 0 prose hits. Advisory, not a defect of this file: 'often no larger than a plain request' is the social-proof card's Claim sentence and rests on one held replication.", verdict: pass}
r6t_p8: {date: 2026-12-27, changed: "Step 8: the motive line is now worded as open, with the two held chatbot preprints set side by side (the instruction disclosure that about halved a policy effect; the advance notice with no detectable loss in a coarse test whose interval still allows a loss of about half), how the two disclosures differed, the limits both share (no human sender, no norm message), the first study's lower rating of the campaign's methods, and a pointer to the source test of the ethics line"}
skeptic_r6t_p8: {date: 2026-12-27, checked: "git diff HEAD read: step 8 only. Pages opened 2026-12-28 UTC. arXiv HTML 2608.11794v1: preregistered, 1,500 UK adults, the intent arm shows the chatbot's actual instructions with the one to conceal its goal, 12.6 to 6.3 points, not reversed, campaign methods rated less acceptable (b = -0.34), a sponsor-penalty item on untrustworthiness exists, so no trust-not-measured clause is right. arXiv PDF 2611.05572v1: Table 1 (Overt: told beforehand), US adults, Overt n = 132, gap -1.79 (95% CrI -6.11 to 2.48), no detectable weakening, 80% power for 53 to 63% of the baseline effect (main text; 5.76 points or 53% for this arm in Table S7), lower bound of the interval 54 to 56% of the baseline effect, post hoc. Both notes and the source-credibility card read; separate teams; neither tests a human sender or a norm message (notes, Method). Source test of 08-ethics-line read: who is speaking and who paid. Leads: the sell and trust wording is gone (grep); the one-test line and the repo-wide lead are cured, with the second held test set beside the first and no rule left standing; not over-corrected. Neighbours: 10 grade labels unchanged, validator no label warning; the 2026-12-13 review line on no number is a dated record. Fixed in place, wording only: the interval clause now says the loss of half sits at the far end of the interval (just over half), which is what Table S7 and the supplement line say. Advisory for the owner, not required: both notes also hold the authors' post hoc probability of at least .97 that half or more of the effect was kept. wording_check offline cross: 0 prose hits; own 7-word run test of the added lines against both full texts: 0.", verdict: minor}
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

Hold the tool loosely. The card [[social-proof]] is `contested`. So is the ledger claim [[social-proof-messaging-effects]]: norm messages move behaviour on average, but not reliably. The usual effect is small, and whether it beats a plain request is not settled (step 10).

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
8. **Choose the sender.** [[source-credibility]] is `contested`: a sender seen as expert and trustworthy adds a modest advantage. Whether a stated motive to persuade costs the message is not settled. Two tests are held, both preprints on AI chatbots, from separate teams, and they lean different ways. In a preregistered experiment with UK adults, people shown the instructions a chatbot had been given to persuade them moved about half as far on a policy issue, and the effect did not reverse ([[rauchfleisch-2026-persuasive-intent-disclosure]]). In the other, US adults who held a conspiracy belief were told beforehand that the AI would try to change their minds, and the drop in belief was not detectably smaller ([[costello-2025-just-the-facts]]). That second test was coarse: it could reliably detect only a weakening by 53% to 63% of the effect or more, and the far end of its interval still reaches a loss of just over half. The disclosures differed too. The first showed the chatbot's instructions, one of which was to hide its aim; the second was one notice in advance. Neither tested a human sender or a norm message. In the first, people who saw the instructions also found the campaign's way of working less acceptable. Name the sender and its interest in any case: the source test in [[08-ethics-line]] asks for it.
9. **Protect the people who already comply.** People who do better than the stated average may drift toward it. Add a line that approves of their conduct. This remedy is itself uncertain, per [[descriptive-and-injunctive-norms]].
10. **Add a plain-request arm.** The pooled field experiments compare norm messages with no treatment, per the claim. Where a norm sign was set against a standard sign, the original hotel study found the norm ahead and a German replication did not; a pooled re-analysis of seven towel studies leans toward the norm, and its method is disputed. Only an arm with the same request and no social content shows whether the social part adds anything.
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
- **Expecting a large shift.** Plan for a small effect. Published sizes run high. Per the claim, trials run at scale by two United States nudge units averaged far less than trials in academic journals, across nudges of many kinds. One re-analysis that corrects the wider nudge literature for publication bias finds evidence against an average effect for information nudges, the class that norm messages belong to; its authors call the overall evidence undecided. Neither result is for norm messages alone. The ledger grades [[mass-persuasion-is-easy]] as `dead`.
- **Skipping rivals.** Consult [[04-rival-explanations]]. Independent people responding to the same signal, such as a deadline or a price change, can mimic an effect. So can selection into the channel.

## Worked example

Illustrative case, not data.

A city library wants overdue books returned sooner.

Step 2: loan records show that a clear majority of borrowers in each branch return on time. Step 3: the norm points the right way. Step 4: the team picks "borrowers at your branch" and adds a second arm with "borrowers in this city", because the card does not say which will work better. Step 5: a short desk survey shows borrowers guess the on-time share is lower than it is.

Draft: "Most borrowers at the Riverside branch returned their books on time last quarter (branch loan records). Yours are due Friday." Step 9 adds, for on-time borrowers: "Thank you for returning on time."

Arms: no message, plain reminder, branch-norm reminder, city-norm reminder, assigned at random. Forecast logged in advance: both reminder types beat no message, and the norm arms beat the plain reminder by little or nothing.

Readings. If all reminder arms beat control equally, the reminder did the work and the simpler message is kept. If the norm arms win only where the perception gap was large, step 5 becomes the screening rule. A null is logged.
