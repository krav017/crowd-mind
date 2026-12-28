---
id: simulation
type: note
title: "Simulation: what agent-based models can and cannot show"
status: verified
author_agent: modeler
reviewer_agent: skeptic
last_checked: 2026-12-28
skeptic_r6_p8: {date: 2026-12-27, checked: "git diff e38ced7 read; every changed sentence compared with its note or card (bruch-2006, chacoma-2015, jayles-2017, sobkowicz-2009, fernandez-gracia-2014, efferson-2008, andreoni-2021, beaman-2021, card-2008, easterly-2009, helbing-2000, haghani-2019, garcimartin-2014, pastor-2015; cards agent-based-models, voter-model, bounded-confidence-models, threshold-models, schelling-tipping, critical-mass, small-world-networks; claims influencers-start-cascades, the-3-5-percent-rule). Opened today: the authors' 2009 reply (PMC4214614, eutils XML), the comment's preprint abstract (arXiv 0801.0719v1), the Jayles and Garcimartin abstracts (OpenAlex), the Pastor preprint (arXiv 1507.05110v1: 95 volunteers, 69 cm door) and the Windrum paper (jasss.org/10/2/8.html: different models can fit the same data). All 11 grade labels equal today's grades. Five leads cured; no M1 or O3 item names the guide. Absence lines tried by grep over library, map, claims, cases and frontier: opinion-distance tests (two held), voter rule on individuals (6 notes, none), measured thresholds (none), agent models with a forecast made in advance on field data (none; kim-2026, bonnasse-gahot-2018, weng-2012, zhao-2020, henein-2008, banerjee-2013, centola-2018 read). Section 5 checked against the folders; 85 tests pass. wording_check --offline --cross: 0 prose hits. Three wording fixes in place: the open point in the segregation exchange is scoped to strong preferences, as the comment's abstract has it; the Malawi sentence says many farmers, as the note does; the 2015 exit paper is said to report the effect again, since no opened page shows whether its runs are separate from the 2014 ones.", verdict: minor}
r6_p8: {date: 2026-12-27, changed: "section 2: the 2006 segregation simulation claim is given as withdrawn by its authors in 2009 and the vignette result as standing; two held laboratory tests of opinion distance are named for bounded confidence; an earlier critique of opinion models is linked. Step 5: the corrected step-against-smooth result is stated. Section 4: level 3 example limited to the vignettes; voter-model and threshold absence lines scoped to the library with searches and the nearest held studies; the rebuilt segregation model bullet rewritten from the authors' reply; census-tract field tests added; exit experiments carry the pushing condition, the same-lab repeat and the 2024 re-examination recorded in the note. Section 6: the influencer claim's grade is stated"}
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "the Bruch and Mare simulation result was stated without its published dispute in section 2; a pointer to section 4 was added"
    - "the guide said simulations/ holds three folders; a fourth, forecast_scoring, exists and is now named as tests only"
    - "all stated grades and numbers traced to the linked claim, card or source note; no other change"
r6t_p8: {date: 2026-12-28, changed: "section 4, level 4: the laboratory test is given as 23 of 24 groups in four conditions, with the penalty chosen by the participants in one of them and the fitted curve resting on parameters estimated from the same experiment, from the full text at Europe PMC (opened 2026-12-28); no grade label changed"}
skeptic_r6t_p8: {date: 2026-12-28, checked: "git diff HEAD read (one bullet in section 4). Europe PMC full text of PMC8072257 opened again today (200): 23 of the 24 societies, 96% of instances (Results and Figure 4 legend); the first four conditions vary the tipping threshold, with benefit and penalty set by the design in TT-43, TT-30 and TT-23 and the penalty chosen by participants in TT-Endo, where the mean threshold was 40% and five of six societies kept the norm; the predicted curve uses mu = 1.73 and sigma = 1.91 estimated from the data; a similar fit is reported when part of the conditions supplies the parameters (SI Appendix, Fig. S5, not opened). The note andreoni-2021 agrees on the participant-set cost. Lead cured and not over-corrected: the setting is still called built. The table row for level 4 is left as it is, since the bullet under it carries the hedge; that is an advisory. No grade label changed. wording_check --offline --cross --paths: 0 prose hits.", verdict: pass}
---
# Simulation: what agent-based models can and cannot show

An agent-based model is a computer program. Many simple agents follow local rules. The group pattern is read off the run. This guide says what such a run is worth, how to build one, how to check one, and how to read the three models in `simulations/`.

The parent card is [[agent-based-models]], graded contested.

## 1. What a model can show

- **Sufficiency.** A run can prove that a rule set is enough to produce a pattern. Movement by mild preference can produce more separation than any individual asks for ([[schelling-1971-dynamic-models-segregation]]). This is a proof of possibility.
- **The micro-macro gap.** The group outcome does not mirror individual motives. Two groups with nearly the same average preferences can end in very different outcomes ([[granovetter-1978-threshold]]). Card: [[threshold-models]], contested.
- **Which assumption carries the result.** Change one rule and rerun. If the result flips, that rule is the one to measure in the field.

## 2. What a model cannot show

- **That the rules operated.** "Enough for the pattern" is not "caused the pattern". Different rule sets can give the same output ([[windrum-2007-empirical-validation-abm]]).
- **That people follow the rule.** The rule has to be measured on people. In one study, survey vignettes showed that people respond smoothly to the racial mix of a neighbourhood, not at a threshold ([[bruch-2006-neighborhood-choice]]). That finding stands. The same study's 2006 simulation claim, that high segregation needs threshold-shaped preferences, was withdrawn by its authors in 2009 after they found an error in their code; see section 4.
- **Effect sizes in the world.** Every number in a run comes from the parameters. If the parameters are assumed, so is the output.
- **Truth by repetition.** A model reproduced many times in simulation has confirmed its logic, not its fit to people. See [[bounded-confidence-models]], contested. The model's defining assumption is that distant opinions carry no weight. Neither laboratory test in the library supports it. One found that opinion change did not depend on the gap between the two opinions ([[chacoma-2015-opinion-experiments]]). The other found that people used social information more as the gap between their own estimate and the group's grew ([[jayles-2017-social-information]]). Both asked for estimates of quantities, not political views.

Modellers have no agreed way to validate these models against data ([[windrum-2007-empirical-validation-abm]]). A review by modellers reports many theory papers and little empirical work ([[flache-2017-models-social-influence]]). An earlier critique says physics-style opinion models are weakly tied to observed behaviour ([[sobkowicz-2009-opinion-physics-reality]]).

## 3. The workflow

### Step 1. State the mechanism

Write one sentence. Example: "An agent joins when the share of its contacts already acting reaches its threshold." Link the card. State what pattern would count against the mechanism. Do this before any code.

### Step 2. Write minimal rules

Use the fewest rules that can produce the pattern. Every extra rule is another explanation for the result. List the assumptions in the README.

### Step 3. Seed everything

Pass one seed to one random generator. The same seed must give the same output. Tests assert exact values, or values inside a stated tolerance.

### Step 4. Sweep

One run is one draw. Run many seeds for each parameter setting. Report the spread, not only the mean. Then vary one parameter across its range. Look for jumps. Near a jump the model is least reliable as a forecast.

### Step 5. Test sensitivity

Change the things you assumed were harmless.

- **Noise.** Let agents sometimes break the rule. In simulation, a little random behaviour weakens the knife-edge result of the threshold model ([[macy-2020-predictability-paradox]]).
- **Strictness.** A small chance of adopting below threshold reverses a well-known network conclusion drawn from strict thresholds ([[eckles-2024-long-ties]]).
- **Functional form.** Swap a step rule for a smooth one. In the corrected runs of one segregation study, the step rule segregated more than the smooth rule when preferences were mild. When preferences were strong, both segregated ([[bruch-2006-neighborhood-choice]], Replication and critique).
- **Update order, size, network.** Compare all-at-once with one-at-a-time updating. Double the population. Change the graph.

A result that dies under one change belongs in the README as a limit.

### Step 6. Compare with data

Name the observable the model predicts. Find a verified source that measured it. State the match or the miss. If no data exist, the result is a hypothesis with a proposed test.

## 4. Validation levels

Use these levels to say how far a model has been checked. Report the highest level reached and no higher.

| level | name | what was checked | example |
|---|---|---|---|
| 0 | verification | the code does what the rules say; seeded tests pass | every folder in `simulations/` |
| 1 | face validity | the micro rule is plausible to people who know the setting | most opinion models |
| 2 | pattern match | the output resembles a known aggregate pattern | [[voter-model]] |
| 3 | micro test | the agent rule was measured on people | the survey vignettes in [[bruch-2006-neighborhood-choice]] |
| 4 | prediction | the model forecast an outcome that was then observed | [[andreoni-2021-social-tipping]] |

Notes on the levels.

- Level 0 is about code, not the world.
- Level 2 is weak alone. The voter model with noise and commuting matches the geography of United States county vote shares ([[fernandez-gracia-2014-voter-model-voters]]). The fit is to aggregate statistics. The study does not observe anyone copying. No held study tests the copying rule on individuals (searched: library grep for voter model, voter rule, and random, unbiased or proportional copying, 2026-12-27: 6 notes, none a test on individuals). The nearest held laboratory study does not favour the rule: some learners followed the majority more than its share, and the rest ignored how common each choice was ([[efferson-2008-conformists-mavericks]]). So the model has a partial macro test and, in the library, no micro test of its copying rule ([[voter-model]], contested).
- Level 4 is reached only in built settings, among the studies the library holds. A threshold model predicted whether laboratory groups abandoned a harmful norm in 96% of instances, 23 of 24 groups ([[andreoni-2021-social-tipping]]; full text at Europe PMC, Results, opened 2026-12-28). The setting was built, but the experimenters did not fix every payoff. Those 24 groups came from four conditions. In three the experimenters set both the gain from switching and the penalty for not matching others. In the fourth the participants chose the penalty themselves; they set it high, and five of six groups kept the norm. The curve the groups are scored against uses two parameters estimated from the same experiment. The authors report a similar fit when only part of the conditions supplies the parameters (their supplement, not opened). No held study measured individual thresholds in a real crowd beforehand ([[threshold-models]]). Among the held notes on agent models fitted to field data, none reports a forecast made before the outcome (searched: library grep for agent-based, agent model, simulation, fitted model and social force, with forecast, out of sample and in advance, 2026-12-27; the matching lines were read, and six of the notes in full). The nearest field result is indirect. In a seeding experiment in 200 Malawian villages, the pattern of results fits many farmers adopting only after they hear from more than one person. Nobody randomized how many people each farmer heard from ([[beaman-2021-network-targeting]]).
- A published run can be wrong, and a rebuild can find it. A published comment rebuilt one segregation model and reported that its results for smooth preferences were incorrect. In their reply the authors reported an error in their code, said their 2006 results for smooth preference rules were wrong, and accepted that realistic preferences can produce high segregation. One point stays open: the commenters report that, when preferences are strong, smooth rules end more segregated than step rules, and the authors reject that ([[bruch-2006-neighborhood-choice]], Replication and critique; card [[agent-based-models]]).
- Field tests of one model can disagree. Two studies used United States census tracts from 1970 to 2000 to test tipping. One found tipping-like jumps in white population flows in most cities ([[card-2008-tipping-segregation]]). The other concluded that the model mostly fails its tests ([[easterly-2009-racial-tipping-point]]). They test different predictions, and neither settles the question ([[schelling-tipping]], contested).

The method earns most trust where physics limits behaviour, such as bodies at a bottleneck. Even there the tests are mixed. Later work credits a pushed-particle model with the prediction that more rush gives slower exit ([[helbing-2000-escape-panic]]). One controlled experiment with 114 people never saw that, with pushing kept non-aggressive ([[haghani-2019-push-shove]]). Another did ([[garcimartin-2014-faster-is-slower]]). The group behind it reported the effect again, with 95 volunteers told how hard to compete ([[pastor-2015-faster-is-slower]]). That is a follow-up from one lab, not an independent confirmation. The [[helbing-2000-escape-panic]] note records a 2024 re-examination, with no source note: it found that the paper's assumptions about panic do not match later evidence.

## 5. How to read the simulations in this repository

Three models live in `simulations/threshold/`, `simulations/cascade/` and `simulations/contagion/`. Each folder holds a README, one seeded entry point and one test file. A fourth folder, `simulations/forecast_scoring/`, holds only a README and tests for the forecast scoring tool. It is not a crowd model.

| folder | mechanism | cards |
|---|---|---|
| `simulations/threshold/` | agents join once enough others have joined | [[threshold-models]], [[critical-mass]], [[schelling-tipping]] |
| `simulations/cascade/` | agents choose in sequence and see earlier choices, not earlier evidence | [[informational-cascades]] |
| `simulations/contagion/` | spread on a network that needs one source or several | [[simple-versus-complex-contagion]], [[small-world-networks]] |

Read each one in this order.

1. **The model.** Read the rules in the README. Check that you could restate them in three sentences.
2. **Parameters.** Note the defaults. Every reported number depends on them.
3. **How to run.** Run the documented command. Compare your output with the README, digit for digit.
4. **How to test.** Run `python3 -m pytest simulations -q`. Passing tests mean level 0 only.
5. **One surprising result.** Ask what a reader would have predicted, and which rule produces the surprise.
6. **Limits.** Read this section before you quote anything. It lists what the model leaves out.

Then change one parameter and rerun. If the surprise vanishes, you have found its boundary.

All linked cards are graded contested, except [[small-world-networks]], which is solid for short paths only. The simulations illustrate those cards. They do not raise their grades.

## 6. Common abuses

- **Treating a run as evidence.** A simulation result is a statement about the rules, not about people. In the ledger, [[watts-2007-influentials]] is listed against [[influencers-start-cascades]] and marked as simulation only. It shows that cascades without special people are possible. Field data must show the rest. The field studies in the claim point both ways, and the claim is graded contested.
- **Curve fitting.** A model with enough free parameters can match any one curve. Matching one aggregate pattern is weak support ([[windrum-2007-empirical-validation-abm]]). Ask how many parameters were tuned, on what data, and whether the fit was tested on data held back.
- **Tuning until the story appears.** Parameter choices made after seeing output are the modeller's version of selective reporting. Fix the sweep range first. Report the whole sweep.
- **Showing the best seed.** Report the distribution across seeds.
- **Reading numbers off a toy.** Critical shares differ widely between models and experiments ([[critical-mass]]). The claim [[the-3-5-percent-rule]] is graded dead. A threshold from a toy model is not a planning number.
- **Hiding the knife edge.** If a result needs strict rules and no noise, say so.

## 7. Checklist before you cite a simulation

1. Is the mechanism stated in one sentence and linked to a card?
2. Does one command with one seed reproduce the reported output?
3. Was the result swept across seeds and parameters?
4. Which sensitivity checks did it survive?
5. What validation level does it reach?
6. Does the text say "the model shows that these rules are enough", and not "the model shows that crowds do this"?

See also [[evidence-literacy]] for grading studies and [[networks]] for the measures the contagion model uses.
