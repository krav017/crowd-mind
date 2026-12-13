---
id: agent-based-models
type: model-card
title: Agent-based models
branch: 4
grade: contested
sources: [schelling-1971-dynamic-models-segregation, schelling-1978-micromotives, bruch-2006-neighborhood-choice, windrum-2007-empirical-validation-abm, flache-2017-models-social-influence, helbing-2000-escape-panic, haghani-2019-push-shove, garcimartin-2014-faster-is-slower, granovetter-1978-threshold]
related: [schelling-tipping, threshold-models, critical-mass, voter-model, bounded-confidence-models, feedback-loops, crowd-density-and-flow, panic-myth, informational-cascades]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-13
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
- It works best where physics limits behaviour, such as bodies at a bottleneck. It is weakest for opinions, where the rule is unobserved.
- Results can hinge on one functional form. A step-shaped rule and a smooth rule can give different cities ([[bruch-2006-neighborhood-choice]]).
- Matching one aggregate pattern is weak support. Different rule sets can produce the same output ([[windrum-2007-empirical-validation-abm]]).

## Evidence
- [[schelling-1971-dynamic-models-segregation]]: theory, no field data. Two groups move across a space. Movement produces more separation than any individual preference asks for.
- [[granovetter-1978-threshold]]: formal model. Two groups with nearly the same average preferences can end in very different outcomes.
- [[bruch-2006-neighborhood-choice]]: simulations plus survey vignettes. It is the standard case of testing a micro rule against data. In the authors' runs, high segregation needed threshold-shaped preferences. The vignettes showed smooth preferences.
- [[helbing-2000-escape-panic]]: simulation only. Pedestrians modelled as pushed particles jam at exits.

All four are theory or single studies. No replication, meta-analysis or large preregistered study supports the method's claims about real crowds. The grade is contested. No ledger claim covers agent-based models as a method. The related claim [[crowd-crushes-come-from-density-not-panic]] is graded contested.

## Best counter-evidence
- [[windrum-2007-empirical-validation-abm]]: modellers have no agreed way to validate these models against data. The paper compares three approaches and presents none as settled.
- [[flache-2017-models-social-influence]]: a review by seven modellers. It reports a strong imbalance between many theory papers and little empirical work.
- The Bruch and Mare simulation result was itself challenged. A published comment reports that a rebuilt model gave the reverse result for strong preferences; the authors replied (recorded in [[schelling-1978-micromotives]]). A model can fail to reproduce in other hands.
- [[haghani-2019-push-shove]]: a controlled exit experiment with 114 people. More rush never gave slower egress, against the "faster is slower" prediction credited to the simulation in [[helbing-2000-escape-panic]]. Another experiment did observe slowing ([[garcimartin-2014-faster-is-slower]]), so the tests are mixed.

## Rival explanations
- **Independent people responding to the same signal.** The real pattern may come from a shared outside cause, such as a price change or a policy. The simulated interaction is then unnecessary.
- **Selection, not influence.** Similar people may have gathered before any interaction. A model with an influence rule will still reproduce the clustering.
- **Equifinality.** Another rule set gives the same aggregate curve. The fit does not pick between them.
- **Tuning.** With enough free parameters a model can match almost any pattern after the event.

## Real example
The Schelling model and United States neighbourhoods. The 1971 simulation showed mild preferences could segregate a city ([[schelling-1971-dynamic-models-segregation]]). In 2006 a study fed measured, smooth preferences into the same kind of model and reported that preferences alone did not segregate the simulated city ([[bruch-2006-neighborhood-choice]]). A 2009 comment in the same journal disputed that result. One simulation produced three published readings. See [[schelling-tipping]].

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
