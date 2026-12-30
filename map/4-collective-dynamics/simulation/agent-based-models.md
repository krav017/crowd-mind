---
id: agent-based-models
type: model-card
title: Agent-based models
branch: 4
grade: contested
sources: [schelling-1971-dynamic-models-segregation, schelling-1978-micromotives, bruch-2006-neighborhood-choice, windrum-2007-empirical-validation-abm, flache-2017-models-social-influence, helbing-2000-escape-panic, haghani-2019-push-shove, garcimartin-2014-faster-is-slower, granovetter-1978-threshold, sobkowicz-2009-opinion-physics-reality, pastor-2015-faster-is-slower, card-2008-tipping-segregation, easterly-2009-racial-tipping-point, chacoma-2015-opinion-experiments, jayles-2017-social-information]
related: [schelling-tipping, threshold-models, critical-mass, voter-model, bounded-confidence-models, feedback-loops, crowd-density-and-flow, panic-myth, informational-cascades]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-30
redteam_fix_r2: {date: 2026-12-30, changed: "Boundary conditions, second bullet: the rule for opinions is said to be seldom measured, and the two held experiments that measured it on estimation questions are added with their results on distance and their limit (both abstracts opened at OpenAlex); both notes added to sources; grade untouched"}
skeptic_redteam_r2: {date: 2026-12-30, checked: "Opinion bullet against the OpenAlex abstracts of 10.1371/journal.pone.0140406 (no effect of initial difference; data set the model's parameters) and 10.1073/pnas.1703695114 (sensitivity grows with the difference; model calibrated on the data), and the flache-2017 note. Both added sources are verified. Two single laboratory studies, so grade contested holds", verdict: pass}
r6t_p8: {date: 2026-12-28, changed: "Best counter-evidence: the commenters' report on smooth against step rules now carries its condition, strong preferences, with the authors' answer that both rules end highly segregated and the smooth one only gets there faster (comment abstract at arXiv and the reply at PubMed Central opened); the 2015 exit paper is said to report the effect again, with the statement that no opened page shows its human runs to be separate from the 2014 ones (2015 preprint opened; 2014 full text not opened)"}
skeptic_r6t_p8: {date: 2026-12-28, checked: "git diff HEAD read: two bullets of Best counter-evidence. Comment abstract opened at export.arxiv.org/abs/0801.0719v1: more segregation with linear than with threshold preferences when preferences are strong enough. Reply opened in full at PubMed Central (PMC4214614, eutils): with strong preferences both functions end highly segregated, the continuous one sooner, and the commenters' result is put down to too few time steps. arXiv PDF 1507.05110v1 opened: 95 volunteers, three instructed levels of competitiveness, the 2014 paper cited as preliminary tests; nothing on whether the human runs are shared. The card says exactly that and counts the two papers as one lab. Both advisories applied; the 2014 full text stays unopened and the line says so. The Mechanism line on mild and strong preferences still agrees. Grade unchanged. Own 7-word run test against the reply and the preprint: 0 hits. wording_check --offline --cross: 0 prose hits.", verdict: pass}
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7: the rewritten Bruch and Mare text against the bruch-2006 note and the authors' 2009 reply (PMC4214614, opened today), and the added text on helbing-2000, sobkowicz-2009, pastor-2015 (95 volunteers), card-2008 and easterly-2009 against their notes. Fixed in place: the card said a rebuild by others was needed to show the error; the reply says the authors found it while preparing the code for release. Known-line twin cured. Ledger grade label matches. Sources verified and cited; wording_check 0 prose hits.", verdict: minor}
carryback_p8: {date: 2026-12-26, added: [sobkowicz-2009-opinion-physics-reality, pastor-2015-faster-is-slower, card-2008-tipping-segregation, easterly-2009-racial-tipping-point], thin_lines_changed: 0}
glossary: {agent-based model: "a computer simulation in which many simple agents follow local rules and the group pattern is read off the run", micro rule: "the rule one agent follows when it reacts to its surroundings", proof of possibility: "a demonstration that a rule set is sufficient for a pattern, not that it caused it", calibration: "setting a model's parameters from measured data instead of by assumption", equifinality: "different rule sets producing the same aggregate pattern"}
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Grade contested stands. The sources are theory, single studies and methodological critiques; no replication, meta-analysis or large preregistered study. No ledger claim exists for the method."
    - "Abstracts of Bruch and Mare 2006 (OpenAlex) and Windrum 2007 (jasss.org) re-fetched; the comment by van de Rijt, Siegel and Macy opened on arXiv (0801.0719v1). All statements match. The 114-person figure is in the haghani-2019-push-shove note."
    - "Fix: the faster-is-slower bullet cited only the experiment that found no slowing. Added the experiment that did find it (garcimartin-2014-faster-is-slower) and added that note to sources."
---
## Claim
A simulation of many simple agents can prove that a set of individual rules is sufficient to produce a crowd pattern, but it cannot by itself show that those rules produced the pattern in the real world.

## Mechanism
1. The modeller writes a micro rule. Example: move when too few neighbours are like you.
2. The modeller places many agents in a space or a network. Agents may differ from each other.
3. Each agent applies the rule to what it sees locally. Its action changes what others see.
4. The computer repeats the step many times. A group pattern appears or does not.
5. The modeller changes one rule or one parameter and reruns. The difference shows what the pattern depends on.
6. The result is a statement of the form "these rules are enough for this pattern".
7. The step from "enough" to "actual cause" needs outside data: a measured micro rule, a calibrated parameter, or a forecast checked later.

The classic lesson is the micro-macro gap. The group pattern does not mirror individual motives ([[schelling-1978-micromotives]], [[granovetter-1978-threshold]]).

## Boundary conditions
- The method earns trust when the micro rule is measured, not assumed.
- It works best where physics limits behaviour, such as bodies at a bottleneck. It is weakest for opinions, where the rule is seldom measured. Two held experiments did measure it, on estimation questions, and set a model's parameters from the data. Neither supports the rule in [[bounded-confidence-models]] that distant opinions carry less weight: in one, opinion change did not depend on the initial gap ([[chacoma-2015-opinion-experiments]]), and in the other, sensitivity to social influence rose with it ([[jayles-2017-social-information]]). Neither used political opinions.
- Results can hinge on one functional form. In the corrected runs of one study, a step-shaped rule segregated more than a smooth one when preferences were mild; when they were strong, both segregated ([[bruch-2006-neighborhood-choice]], authors' 2009 reply).
- Matching one aggregate pattern is weak support. Different rule sets can produce the same output ([[windrum-2007-empirical-validation-abm]]).

## Evidence
- [[schelling-1971-dynamic-models-segregation]]: theory, no field data. Two groups move across a space. Movement produces more separation than any individual preference asks for.
- [[granovetter-1978-threshold]]: formal model. Two groups with nearly the same average preferences can end in very different outcomes.
- [[bruch-2006-neighborhood-choice]]: simulations plus survey vignettes. It is the standard case of testing a micro rule against data. The vignettes showed smooth preferences, and that finding stands. The 2006 simulation claim, that high segregation needs threshold-shaped preferences, was withdrawn by its authors in 2009 after they found an error in their code.
- [[helbing-2000-escape-panic]]: simulation only. Pedestrians modelled as pushed particles jam at exits. The note records a 2024 re-examination, with no source note: it found claims that the cited references do not support, and assumptions about panic that do not match later evidence.

All four are theory or single studies. No replication, meta-analysis or large preregistered study supports the method's claims about real crowds. The grade is contested. No ledger claim covers agent-based models as a method. The related claim [[crowd-crushes-come-from-density-not-panic]] is graded contested.

## Best counter-evidence
- [[windrum-2007-empirical-validation-abm]]: modellers have no agreed way to validate these models against data. The paper compares three approaches and presents none as settled.
- [[flache-2017-models-social-influence]]: a review by seven modellers. It reports a strong imbalance between many theory papers and little empirical work. An earlier critique says the same of physics-style opinion models ([[sobkowicz-2009-opinion-physics-reality]]).
- The Bruch and Mare simulation result did not survive. A published comment rebuilt the model and reported that the published results for smooth preferences were incorrect. In their reply the authors reported an error in their simulation code, stated that their 2006 results for continuous preference functions were wrong, and accepted that realistic preferences can produce high segregation. The commenters also reported that, when preferences are strong enough, smooth rules end more segregated than step rules. The authors still reject that: in their corrected runs both rules end highly segregated under strong preferences and the smooth rule only gets there faster, and they put the commenters' result down to runs that stopped too early ([[bruch-2006-neighborhood-choice]], Replication and critique; comment abstract and reply re-opened 2026-12-28). A published simulation can be wrong. Here others rebuilt the model and got a different result, and the authors found their error while preparing the code for release.
- [[haghani-2019-push-shove]]: a controlled exit experiment with 114 people. More rush never gave slower egress, against the "faster is slower" prediction credited to the simulation in [[helbing-2000-escape-panic]]. Another experiment did observe slowing ([[garcimartin-2014-faster-is-slower]]), so the tests are mixed. The group behind that experiment reported the effect again, in people, sheep and grains ([[pastor-2015-faster-is-slower]]). Its preprint describes 95 volunteers who followed three instructed levels of competitiveness in a drill, and it refers to the 2014 paper as preliminary tests. No opened page says whether the 2015 human runs are separate drills from the 2014 ones (the 2014 full text was not opened: the publisher and the university repository returned 403 on 2026-12-28). Either way it is one lab's result, not an independent confirmation.

## Rival explanations
- **Independent people responding to the same signal.** The real pattern may come from a shared outside cause, such as a price change or a policy. The simulated interaction is then unnecessary.
- **Selection, not influence.** Similar people may have gathered before any interaction. A model with an influence rule will still reproduce the clustering.
- **Equifinality.** Another rule set gives the same aggregate curve. The fit does not pick between them.
- **Tuning.** With enough free parameters a model can match almost any pattern after the event.

## Real example
The Schelling model and United States neighbourhoods. The 1971 simulation showed mild preferences could segregate a city ([[schelling-1971-dynamic-models-segregation]]). In 2006 a study fed measured, smooth preferences into the same kind of model and reported that preferences alone did not segregate the simulated city ([[bruch-2006-neighborhood-choice]]). A 2009 comment in the same journal rebuilt the model and got a different result. In reply the authors found a code error, withdrew the 2006 simulation finding and accepted that realistic preferences can lead to high segregation. One simulation produced three published readings. Field tests of the model on census tracts also disagree ([[card-2008-tipping-segregation]], [[easterly-2009-racial-tipping-point]]). See [[schelling-tipping]].

## How to use it
- Analysis: use a simulation to list which micro rules are sufficient for an observed pattern. Then seek data that separates them.
- Marketing and sales: simulate adoption under several rules, for example [[threshold-models]] versus simple exposure. Treat the outputs as scenarios, not forecasts.
- Markets: agent simulations describe how feedback between traders can produce bursts and crashes. They show possible mechanisms and rough probabilities under stated assumptions. They give no timing and no direction.
- Safety: pedestrian models help compare venue layouts. Check them against field measurements of density and flow. See [[crowd-density-and-flow]].

## How it fails or backfires
- Treating a vivid animation as evidence about people.
- Quoting a parameter from a toy model as a real-world constant.
- Importing loaded labels. The escape simulation assumed panic instead of showing it; see [[panic-myth]].
- Skipping sensitivity checks. One changed functional form can reverse the result.

## Diagnostic questions
1. Was the micro rule measured in people, or assumed?
2. Which parameters were set from data, and which were tuned to fit?
3. Does a different rule set reproduce the same pattern?
4. Did the model forecast something before it was observed?
5. Has an independent team rebuilt the model and got the same result?
6. Does the result survive a change in the shape of the rule?
