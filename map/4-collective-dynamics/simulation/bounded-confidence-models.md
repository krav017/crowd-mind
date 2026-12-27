---
id: bounded-confidence-models
type: model-card
title: Bounded-confidence models
branch: 4
grade: contested
sources: [deffuant-2000-mixing-beliefs, hegselmann-2002-bounded-confidence, chacoma-2015-opinion-experiments, flache-2017-models-social-influence, sobkowicz-2009-opinion-physics-reality, windrum-2007-empirical-validation-abm, bail-2018-opposing-views-polarization, macy-2019-opinion-cascades, levy-2021-social-media-news-polarization, jayles-2017-social-information, guess-2020-counter-attitudinal-backlash, nyhan-2023-like-minded-sources, fernandez-gracia-2014-voter-model-voters]
related: [agent-based-models, voter-model, group-polarization, echo-chambers, homophily, affective-polarization, source-credibility, informational-conformity]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-27
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 and 0345544 against the notes: chacoma-2015, jayles-2017, deffuant-2000, hegselmann-2002, flache-2017 (abstracts of all five opened), bail-2018, levy-2021, guess-2020, nyhan-2023 (23,377 users, eight outcomes; Guess is an author of both), fernandez-gracia-2014, and Carpentras 2022 as recorded in the Chacoma note. The claim now states that both held laboratory tests go against the cut-off, and repulsion is one contested finding. Library grep for opinion distance: no further held human test. Replication and critique sections and carryback at score 3 read; labels of the two linked claims hold. wording_check --offline --cross: 0 prose hits.", verdict: pass}
carryback_p8: {date: 2026-12-26, added: [levy-2021-social-media-news-polarization], thin_lines_changed: 0, r2_sign34: {date: 2026-12-27, added: [jayles-2017-social-information, guess-2020-counter-attitudinal-backlash, nyhan-2023-like-minded-sources, fernandez-gracia-2014-voter-model-voters], thin_lines_changed: 3, changed: "the one human experiment is now two, and both go against the distance cut-off"}}
glossary: {bounded confidence: "the assumption that a person is moved only by opinions within a fixed distance of their own", confidence bound: "the largest opinion gap across which influence still happens", opinion cluster: "a group of agents that end with the same opinion and no longer influence outsiders", fragmentation: "an end state with many separate opinion clusters"}
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Grade contested stands. The founding sources are simulations with no human data; the one laboratory test in the library cuts against the distance rule. No ledger claim exists."
    - "Abstracts of Deffuant 2000 and Chacoma 2015 (OpenAlex) and Hegselmann and Krause 2002 (jasss.org) re-fetched; 85 subjects and 20 questions match. The Bail 2018 statements match its verified note."
    - "Fix: 'the experiment above' in How to use it pointed at the wrong study; it now names chacoma-2015-opinion-experiments."
    - "Caution: the library holds no test that favours a distance effect. Carpentras 2022 (less change among people with extreme opinions) is recorded only inside the Chacoma note. The card says so honestly."
---
## Claim
If people shift only toward opinions already close to their own, a population can freeze into separate opinion camps with no hostility between them, but neither laboratory test in the library supports that rule: one found no effect of distance, and the other found influence rising with it.

## Mechanism
1. Each agent holds an opinion as a number on a line.
2. Each agent has a confidence bound. It is the largest gap across which another opinion still counts.
3. Agents meet. In the pairwise version two agents meet at random ([[deffuant-2000-mixing-beliefs]]). In the averaging version every agent looks at all opinions at once ([[hegselmann-2002-bounded-confidence]]).
4. If the gap is inside the bound, the agent moves toward the other opinion or toward the local average. If the gap is outside, nothing happens.
5. Nearby opinions pull together into clusters.
6. Once two clusters are further apart than the bound, they stop influencing each other for good.
7. A wide bound gives one consensus. A narrow bound gives two camps or many fragments.

The model produces camps from tolerance limits alone. Nobody dislikes anybody. Nobody moves away from a rival.

## Boundary conditions
- Everything rests on the cut-off in step 4. Without a distance effect the model reduces to plain averaging and predicts consensus.
- Opinions must lie on one dimension that people can compare.
- The basic versions contain no repulsion. They cannot produce camps that move apart, only camps that stop converging.
- The founding papers give simulations and mathematics. They contain no human data.

## Evidence
- [[deffuant-2000-mixing-beliefs]]: simulation. A high threshold made opinions converge on an average. A low threshold left several clusters, each uniform inside.
- [[hegselmann-2002-bounded-confidence]]: analysis plus simulation. One framework covers classical consensus models and the bounded-confidence model. The outcomes studied are consensus, polarization and fragmentation. The note records a 2023 survey of convergence results for the model, with no note of its own; that work is mathematical.
- [[flache-2017-models-social-influence]]: a review co-written by an author of the pairwise model. It says the micro assumptions of such models still need empirical testing.

The model's internal behaviour has been reproduced many times in simulation. That confirms the logic, not the fit to people. Both held laboratory tests of opinion distance go against the cut-off, and no supportive human test of it is in the library. There is no replication, meta-analysis or large preregistered study. The grade is contested. No ledger claim covers bounded confidence. The neighbouring claims [[group-polarization-in-deliberation]] and [[echo-chambers-enclose-most-users]] are both graded contested.

## Best counter-evidence
- [[chacoma-2015-opinion-experiments]]: 85 subjects answered 20 quantitative questions before and after seeing another opinion. Opinion change did not depend on the initial gap. It depended strongly on the subject's own confidence. This cuts against the defining assumption. Limits: a small sample, and estimation questions instead of political attitudes. The note records a later experiment by other authors, with no source note: influence was very weak overall, and people with extreme opinions moved less. Together the two do not support a sharp distance cut-off, and they do not settle the question.
- [[jayles-2017-social-information]]: laboratory experiments in France and Japan, also on estimation. People gave more weight to social information the further it lay from their own estimate, which is the reverse of a confidence bound. The abstract gives no participant numbers, and estimates are not political attitudes.
- [[bail-2018-opposing-views-polarization]]: a field experiment on Twitter. Republicans paid to follow a bot that reposted liberal accounts became substantially more conservative. Distant views were not ignored. They pushed people away. The basic model has no such move. The effect was significant for one party only. A different design points the other way: in a field experiment on Facebook, random exposure to news outlets from the other side lowered negative feelings toward the opposing party ([[levy-2021-social-media-news-polarization]]). The two studies differ in platform, in content and in outcome, so repulsion by distant views is a single finding with no direct replication in the library. Two other papers, which share an author, found none: three survey experiments saw no backlash even where theory favours it ([[guess-2020-counter-attitudinal-backlash]]), and a preregistered trial with 23,377 Facebook users raised exposure to cross-cutting sources with no measurable change on eight attitude outcomes ([[nyhan-2023-like-minded-sources]]).
- [[sobkowicz-2009-opinion-physics-reality]] and [[windrum-2007-empirical-validation-abm]]: opinion simulations are weakly tied to observation, and no agreed validation method exists. A partial answer exists for a neighbouring model, in which agents copy the people they meet: fitted to real population and travel data, it matched how vote shares spread across United States counties ([[fernandez-gracia-2014-voter-model-voters]]). See [[voter-model]].

## Rival explanations
- **Independent people responding to the same signal.** Each camp follows its own leaders and media. Members move together because they hear the same cues, not because they average with each other.
- **Selection, not influence.** People choose like-minded contacts first ([[homophily]]). Clusters then exist without any opinion change.
- **Repulsion.** People move away from disliked groups. See [[affective-polarization]].
- **Persuasive arguments.** Like-minded discussion supplies one-sided arguments and shifts the group further. See [[group-polarization]].
- **Path dependence.** Which camp owns which position can depend on who spoke first ([[macy-2019-opinion-cascades]]).

## Real example
The 2018 Twitter exposure experiment. United States partisans who used Twitter often were paid to follow, for one month, a bot that reposted messages from the other side. A bounded-confidence model predicts no change when the gap is wide. Republicans in the treatment group instead moved further right ([[bail-2018-opposing-views-polarization]]). The event shows what the model leaves out. Other tests found no such backlash.

## How to use it
- Analysis: use the model as a proof of possibility. Stable camps do not require hatred. Then test whether a distance cut-off exists in the case at hand.
- Marketing and sales: the model suggests a message far from the audience's position gets no hearing, and a nearer message gets some. One laboratory experiment did not find this distance effect ([[chacoma-2015-opinion-experiments]]) and another found the opposite ([[jayles-2017-social-information]]), so treat it as a weak hypothesis to test with real audiences and honest claims. Speaker credibility may matter more; see [[source-credibility]].
- Markets: bulls and bears who discount each other entirely can hold separate views for long periods. This describes a possible mechanism only. It gives no direction and no timing.

## How it fails or backfires
- Reading a simulated phase diagram as a fact about people.
- Assuming that exposure to the other side always repels, or never does. It repelled one party in one experiment; other tests found no such effect.
- Fitting a confidence bound after the event. Any cluster count can be matched this way.
- Forgetting that opinions have many dimensions and that confidence, not distance, may set how far people move.

## Diagnostic questions
1. Is there data showing that people ignore opinions beyond some distance?
2. Do the camps stand still, or do they move apart?
3. Did people pick like-minded contacts before their opinions converged?
4. Does each camp follow its own leaders and media?
5. Does opinion change track the listener's confidence or the speaker's credibility better than distance?
