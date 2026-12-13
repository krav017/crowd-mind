---
id: simulation
type: note
title: "Simulation: what agent-based models can and cannot show"
status: verified
author_agent: modeler
reviewer_agent: skeptic
last_checked: 2026-12-13
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "the Bruch and Mare simulation result was stated without its published dispute in section 2; a pointer to section 4 was added"
    - "the guide said simulations/ holds three folders; a fourth, forecast_scoring, exists and is now named as tests only"
    - "all stated grades and numbers traced to the linked claim, card or source note; no other change"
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
- **That people follow the rule.** In one study, high segregation in the simulation needed threshold-shaped preferences. Survey vignettes showed smooth preferences ([[bruch-2006-neighborhood-choice]]). The simulation half of that study was later disputed; see section 4.
- **Effect sizes in the world.** Every number in a run comes from the parameters. If the parameters are assumed, so is the output.
- **Truth by repetition.** A model reproduced many times in simulation has confirmed its logic, not its fit to people. See [[bounded-confidence-models]], contested. The one human experiment in the library did not find the model's defining assumption ([[chacoma-2015-opinion-experiments]]).

Modellers have no agreed way to validate these models against data ([[windrum-2007-empirical-validation-abm]]). A review by modellers reports many theory papers and little empirical work ([[flache-2017-models-social-influence]]).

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
- **Functional form.** Swap a step rule for a smooth one ([[bruch-2006-neighborhood-choice]]).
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
| 3 | micro test | the agent rule was measured on people | [[bruch-2006-neighborhood-choice]] |
| 4 | prediction | the model forecast an outcome that was then observed | [[andreoni-2021-social-tipping]] |

Notes on the levels.

- Level 0 is about code, not the world.
- Level 2 is weak alone. The voter model with noise and commuting matches the geography of United States county vote shares. No study shows that individuals change votes by copying ([[fernandez-gracia-2014-voter-model-voters]]). It has a partial macro test and no micro test.
- Level 4 so far holds in built settings. A threshold model predicted whether groups abandoned a harmful norm in 96% of instances, in a laboratory where the experimenters set the payoffs ([[andreoni-2021-social-tipping]]). No study has measured individual thresholds in a real crowd beforehand ([[threshold-models]]).
- Models reproduce unevenly. A published comment reports that a rebuilt version of one segregation model gave the reverse result for strong preferences ([[agent-based-models]]).

The method earns most trust where physics limits behaviour, such as bodies at a bottleneck. Even there the tests are mixed. A pushed-particle model predicts that more rush gives slower exit ([[helbing-2000-escape-panic]]). One controlled experiment with 114 people never saw that ([[haghani-2019-push-shove]]). Another did ([[garcimartin-2014-faster-is-slower]]).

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

- **Treating a run as evidence.** A simulation result is a statement about the rules, not about people. In the ledger, [[watts-2007-influentials]] is listed against [[influencers-start-cascades]] and marked as simulation only. It shows that cascades without special people are possible. Field data must show the rest.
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
