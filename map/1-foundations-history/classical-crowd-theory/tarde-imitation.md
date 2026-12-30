---
id: tarde-imitation
type: model-card
title: "Tarde: imitation"
branch: 1
grade: contested
sources: [tarde-1890-laws-of-imitation, katz-2006-rediscovering-tarde, cracco-2018-automatic-imitation, shalizi-2011-homophily-contagion, van-den-bulte-2001-medical-innovation-revisited, muthukrishna-2016-conformist-transmission, acerbi-2016-conformity-signatures, jimenez-2019-prestige-bias-review, morgan-2012-social-learning, efferson-2008-conformists-mavericks, atkisson-2012-prestige-arrowheads, brand-2020-prestige-online, brand-2021-domain-specific-prestige, van-den-bulte-2004-contagion-income-heterogeneity, eriksson-2007-conformist-critique, chellappoo-2020-rethinking-prestige, st-onge-2023-nonlinear-bias, aral-2009-influence-homophily, centola-2010-online-network-experiment, lee-2025-complex-contagion-field-experiment, aral-2012-influential-susceptible, deffner-2020-dynamic-social-learning, toyokawa-2019-wisdom-madness-crowds, sultan-1990-meta-analysis-diffusion-models, van-den-bulte-1997-bass-estimation-bias, brohmer-2021-goal-contagion-meta, corcoran-2020-goal-contagion-null]
related: [le-bon-group-mind, mcdougall-group-emotion, freud-leader-identification, diffusion-of-innovations, conformist-transmission, prestige-bias, homophily, simple-versus-complex-contagion, informational-cascades, mimetic-desire, what-died-and-why]
status: verified
author_agent: theorist
reviewer_agent: skeptic
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 and 0345544 read in full. Compared with the notes: aral-2009, centola-2010, lee-2025, aral-2012, deffner-2020, toyokawa-2019, sultan-1990, van-den-bulte-1997, brohmer-2021, corcoran-2020, the Watson 2021 null in the atkisson and brand-2021 notes, and the author lists of the five conformity studies. Three direct prestige tests and four meta-analyses recounted. Fixed in place, two slips: aral-2012 found that influence as well as susceptibility differs by age, sex and marital status (its sex result is about influence); the five conformity studies fall into two author clusters that do not overlap each other. carryback.py at score 3 read. Wording check: 0 prose hits.", verdict: minor}
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "grade contested confirmed: one meta-analysis, on motor copying only; no ledger claim is out-graded"
    - "re-fetched abstracts of cracco-2018 and van-den-bulte-2001; numbers match"
    - "fix: removed 'four towns' and '1950s' from the real example, not in any opened page"
    - "fix: softened the marketing sentence to match the abstract, which says marketing may have played an important role"
last_checked: 2026-12-30
redteam_fix_r2: {date: 2026-12-30, changed: "Evidence, goal-contagion bullet: the null on goal pursuit tied to the one experiment of three that tested it"}
skeptic_redteam_r2: {date: 2026-12-30, checked: "goal-contagion bullet against the Corcoran note, Method and Key findings: two inference studies, one pursuit study, 840 in all, null on pursuit: match. Grade untouched", verdict: pass}
glossary:
  somnambulism: "Tarde's word for the hypnotic state, which he took as the model of everyday influence."
  extra-logical laws: "Tarde's rules for copying that depend on who the model is, not on the merit of the idea."
  automatic imitation: "The laboratory finding that watching a movement speeds up making the same movement."
carryback_p8: {date: 2026-12-26, added: [morgan-2012-social-learning, efferson-2008-conformists-mavericks, atkisson-2012-prestige-arrowheads, brand-2020-prestige-online, brand-2021-domain-specific-prestige, van-den-bulte-2004-contagion-income-heterogeneity, eriksson-2007-conformist-critique, chellappoo-2020-rethinking-prestige, st-onge-2023-nonlinear-bias], thin_lines_changed: 2, r2_sign: {date: 2026-12-27, added: [aral-2009-influence-homophily, centola-2010-online-network-experiment, lee-2025-complex-contagion-field-experiment, aral-2012-influential-susceptible, deffner-2020-dynamic-social-learning, toyokawa-2019-wisdom-madness-crowds, sultan-1990-meta-analysis-diffusion-models, van-den-bulte-1997-bass-estimation-bias, brohmer-2021-goal-contagion-meta, corcoran-2020-goal-contagion-null], thin_lines_changed: 1, changed: "movements in the motor-copying pool cut (not in the abstract); held randomised adoption tests, the 1990 diffusion pool, the goal-contagion pool and the recorded prestige null added; meta-analysis count restated; grade untouched"}}
---
## Claim
Tarde claimed in 1890 that social life consists of a few inventions copied from person to person, mostly downward from higher-status and nearer models; the questions survived into diffusion research, the hypnosis analogy did not, and the general law remains unproven.

## Mechanism
The steps are Tarde's propositions in [[tarde-1890-laws-of-imitation]]. None was measured by him.

1. A few people invent. An invention is a new idea, want or practice.
2. Others copy it. An unopposed innovation spreads in a geometrical progression.
3. Logical laws: an idea spreads faster when it fits beliefs already held and stalls when it clashes with them.
4. Extra-logical law one: inner before outer. Ideas and aims are copied before outward expressions and means.
5. Extra-logical law two: copying runs from the socially superior to the inferior, and the nearest superior is the one copied.
6. Tarde's stated engine was "somnambulism", the hypnotic state. That part is a period metaphor with no modern support.

## Boundary conditions
- The weak version holds in the laboratory: people copy simple movements without intending to.
- The strong version, imitation as the engine of society, has no direct test.
- Copying is not constant. Linked laboratory studies found it rises with the number of options and with the stakes, and shifts with confidence, difficulty and cost.
- In observational data, copying cannot be told apart from prior similarity or common causes. Claims of imitation need random assignment or a strong natural experiment. The observational route can mislead by a wide margin: in one instant-messaging network with 27.4 million people on it, earlier methods overstated peer influence on adoption by 300% to 700%, though some influence remained ([[aral-2009-influence-homophily]]).

## Evidence
- [[cracco-2018-automatic-imitation]]: meta-analysis of 161 studies containing 226 experiments. Overall effect gz = 0.95, 95% CI 0.88 to 1.02. The tasks are reaction-time tasks. It supports the smallest version of the claim only.
- Randomised tests of adoption from person to person are held, and they show the narrow step: exposure to an adopter can cause adoption. [[centola-2010-online-network-experiment]] set the network itself; people were much more likely to adopt a health behaviour after signals from several neighbours than after one. [[lee-2025-complex-contagion-field-experiment]], by another team with about 4 million focal customers of a mobile carrier, found that two encouraged friends produced more coupon adoption than two separate single exposures predict. [[aral-2012-influential-susceptible]] randomised influence inside Facebook for one product and found that influence and susceptibility differ by age, sex and marital status; its abstract gives no effect sizes. None of the three tests Tarde's direction of copying or his general law.
- [[muthukrishna-2016-conformist-transmission]]: laboratory experiments. Social learning and majority-copying rose with more options, higher stakes and more faithful transmission. No outside replication was found, and an author is a leading proponent of the theory. Related experiments are held. [[morgan-2012-social-learning]]: copying rose with the number of demonstrators and their agreement, and moved with confidence, task difficulty and cost, each time in the direction that pays. [[efferson-2008-conformists-mavericks]]: some social learners copied the majority as the conformity model predicts; the rest ignored how common each choice was. [[deffner-2020-dynamic-social-learning]] (preregistered, 237 participants) found people stayed conformist toward their group, and [[toyokawa-2019-wisdom-madness-crowds]] (699 participants) found more conformity on harder tasks. The five fall into two clusters that share authors, so they are not five independent tests.
- [[jimenez-2019-prestige-bias-review]]: narrative review of copying prestigious people, the modern form of Tarde's superior-to-inferior law. It weighs evidence for and against. No pooled estimate. Three direct tests are held, all from one research group that shares an author with the review. [[atkisson-2012-prestige-arrowheads]]: in a laboratory task, people copied prestigious models and used prestige as much as success information, although prestige was the weaker cue; a predicted rise in prestige use did not appear. [[brand-2020-prestige-online]]: 269 people in an online quiz used the prestige cue when direct success information was missing. [[brand-2021-domain-specific-prestige]]: 397 people preferred prestige earned on the same quiz topic. The Atkisson and Brand 2021 notes also record a null, with no note of its own: Watson and colleagues (2021) found no support for prestige-biased copying in an online social dilemma game, where behaviour fitted payoff bias better. It shares an author with the Brand 2021 study.
- [[katz-2006-rediscovering-tarde]]: historical essay. Tarde's standing recovered because research on networks, interpersonal influence, diffusion and public opinion returned to his unit of analysis.
- [[van-den-bulte-2004-contagion-income-heterogeneity]]: meta-analysis of the ratio of the imitation to the innovation coefficient in published Bass-model fits. Where incomes were more unequal the ratio was higher, which fits differences among adopters, and it varied with culture and with competing standards in ways that fit contagion. Both readings got support. Number of studies not verified. An earlier pool by another team, [[sultan-1990-meta-analysis-diffusion-models]], took 213 applications from 15 articles and tied the fitted values to study design as well as to product and market; its abstract gives no average values. The inputs are biased: [[van-den-bulte-1997-bass-estimation-bias]] shows that short data series can overstate the imitation coefficient by 30%.
- [[brohmer-2021-goal-contagion-meta]] bears on law one, that aims are copied first: 48 effects, 4,751 participants, g = 0.30, but g = 0.15 with an interval that includes zero after correction for publication bias. Members of the same team ran three experiments with 840 students in all. Two measured only whether people inferred the other person's goal. The third tested whether they went on to pursue it, and they did not ([[corcoran-2020-goal-contagion-null]]).
- Grade: contested. The four meta-analyses cited here each cover a piece. One covers motor copying and one covers goal contagion. Two pool aggregate adoption curves, which do not separate copying from differences among adopters. The related ledger claims [[complex-contagion]] and [[network-contagion-of-obesity-and-happiness]] are both graded contested. No ledger claim covers Tarde directly.

## Best counter-evidence
- [[shalizi-2011-homophily-contagion]]: a formal argument. Observational network data cannot in general separate influence from similar people linking up or from each person's own traits. Most field evidence for imitation is of this kind.
- [[van-den-bulte-2001-medical-innovation-revisited]]: a reanalysis of the classic study of doctors adopting a new drug. Once drug-company marketing was controlled, the contagion effect disappeared.
- [[acerbi-2016-conformity-signatures]]: simulation. The S-shaped curve read as a sign of majority-copying also appears when no agent has a conformist bias.
- [[eriksson-2007-conformist-critique]]: two models, a literature review and a vignette study. Copying at random beat conforming unless cultural change was very slow, and the review found no solid backing for a general conformist bias. The laboratory studies above answer part of it.
- [[chellappoo-2020-rethinking-prestige]]: a conceptual critique with no new data. Experiments define prestige unlike the everyday word, and the evidence does not clearly favour a prestige bias over plain goal-directed copying. Its note records a 2024 modelling paper, with no note of its own, that points the same way.
- [[st-onge-2023-nonlinear-bias]]: a modelling paper. When groups differ in transmission rate and the analyst ignores it, a simple contagion looks reinforced. It is a second confound for observed exposure curves, beside homophily. It shows a possible bias, not how often it occurred.
- The Cracco note reports a companion study that found no meaningful correlation between the laboratory effect and mimicry in real interaction. Motor copying, mimicry and diffusion are not one mechanism.

## Rival explanations
- Independent people responding to the same signal: advertising, news or a price change reaches everyone. Adoption curves then look like spread with no copying. The tetracycline reanalysis is the model case.
- Selection, not influence: similar people befriend each other, so their later choices match. See [[homophily]].
- Shared preference: people pick the same option because it is better for people like them.
- Reasoned social learning: people copy when copying is informative, not from a trance. See [[payoff-biased-learning]] and [[epistemic-vigilance]].

## Real example
Tetracycline. A classic study of doctors adopting the drug was long read as proof that doctors adopted the drug by copying colleagues. It became a founding case for person-to-person diffusion. [[van-den-bulte-2001-medical-innovation-revisited]] added advertising data to the original data set. The copying effect vanished. The authors found signs of aggressive marketing and argue that it may have driven adoption: the doctors may each have responded to the same outside push. One drug and one data set do not show that copying never happens. It shows how a common signal can pass for imitation.

## How to use it
- Trading: similar positions across funds are not proof of herding. First rule out a shared signal and shared mandates. See [[institutional-herding]] and [[informational-cascades]].
- Marketing: before crediting word of mouth, subtract the effect of your own advertising and of who your buyers already were. Test referral effects with random assignment. See [[diffusion-of-innovations]] and [[bass-diffusion-model]].
- Sales: real proof from a nearby, respected peer fits Tarde's nearest-superior rule and the modern work on [[prestige-bias]]. Use true customers only. The size of the effect is not established.

## How it fails or backfires
- "Imitation" explains every regularity after the fact.
- Counting matched behaviour among friends as influence overstates what seeding a few people will achieve.
- The trance picture underrates resistance. People reject copied ideas that clash with what they already believe, as Tarde's own logical laws say.

## Diagnostic questions
1. Was exposure to the model randomly assigned, or only observed?
2. Did a common outside signal reach all the adopters before they acted?
3. Were the adopters alike before they were connected?
4. Does adoption follow contact in time, tie by tie, or only in aggregate?
5. Who was copied: a nearer or higher-status person, or simply whoever was visible?
6. Is the thing copied a movement, a purchase or a belief? Evidence for one does not carry to the others.
