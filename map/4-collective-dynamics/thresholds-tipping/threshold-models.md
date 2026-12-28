---
id: threshold-models
type: model-card
title: Threshold models (Granovetter)
branch: 4
grade: contested
sources: [granovetter-1978-threshold, macy-2020-predictability-paradox, gonzalez-bailon-2011-protest-recruitment, watts-2002-global-cascades, centola-2010-online-network-experiment, andreoni-2021-social-tipping, eckles-2024-long-ties, kuran-1991-now-out-of-never, monsted-2017-twitter-bots, lee-2025-complex-contagion-field-experiment, ugander-2012-structural-diversity, aral-2017-exercise-contagion, shalizi-2011-homophily-contagion, st-onge-2023-nonlinear-bias, beaman-2021-network-targeting, romero-2011-hashtag-diffusion, weng-2013-virality-community]
related: [schelling-tipping, critical-mass, committed-minorities, informational-cascades, simple-versus-complex-contagion, preference-falsification, network-degree-and-hubs, clustering-and-weak-ties, homophily, agent-based-models, riot-escalation, networked-protest]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-28
r6t_p8: {date: 2026-12-28, changed: "Evidence, the laboratory experiment: the 96% is given as 23 of 24 groups in the four conditions that varied the threshold; the threshold is said to follow from the game's payoffs, fixed by the experimenters in three conditions and chosen by the participants in the fourth, with that condition's average threshold and outcome (full text at Europe PMC, PMC8072257, opened)"}
skeptic_r6t_p8: {date: 2026-12-28, checked: "git diff HEAD read: one Evidence bullet. Full text opened at Europe PMC (PMC8072257, fullTextXML), Experimental Conditions and Results: 1,020 people in 54 societies and nine conditions; the first four vary the tipping threshold, which follows from the benefit of change and the miscoordination penalty; three are fixed at 43%, 30% and 23%; in the fourth the subjects choose the penalty, the average threshold is 40% and one society of six changes; the model is right in 23 of the 24 societies, 96%. Every figure and the description of the payoffs match. The lead is cured. The line on built settings further down still holds. Grade unchanged. Own 7-word run test against the full text: 0 hits. wording_check --offline --cross: 0 prose hits.", verdict: pass}
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 and 884960f. Sign-5 fail cured. beaman-2021 (200 villages, results only consistent with several sources, exposures not randomized, no effect size), romero-2011 (political hashtags against idioms) and weng-2013 (few viral memes cross communities) match their notes. The line on no held study measuring individual thresholds beforehand was tried by grep over library, claims, map and frontier. Carryback at score 3 read. wording_check --offline --cross: 0 prose hits.", verdict: pass}
carryback_p8: {date: 2026-12-26, added: [monsted-2017-twitter-bots, lee-2025-complex-contagion-field-experiment, ugander-2012-structural-diversity, aral-2017-exercise-contagion, shalizi-2011-homophily-contagion, st-onge-2023-nonlinear-bias], thin_lines_changed: 0, r2_sign5: {date: 2026-12-27, added: [beaman-2021-network-targeting, romero-2011-hashtag-diffusion, weng-2013-virality-community], thin_lines_changed: 1, changed: "the field evidence no longer stops at cheap acts; content that needs no reinforcement added to the counter-evidence; the absence line narrowed to held studies"}}
glossary: {threshold: "the number or share of others who must already be acting before a given person joins", threshold distribution: "how thresholds are spread across the members of a group", instigator: "a person with a threshold of zero, who acts with nobody else acting", cascade window: "the range of network density in which a small seed can spread to most of a network"}
---
## Claim
Each person joins a collective act only after enough others have joined, so the outcome depends on how these thresholds are spread across the group and not on the group's average attitude.

## Mechanism
1. The choice is binary: riot or not, strike or not, adopt or not.
2. Each person has a threshold. It is the count or share of others who must already be acting before joining pays for that person.
3. People with a threshold of zero act first. They are the instigators.
4. Their action satisfies the people with the next lowest thresholds. Those people join and satisfy the next group.
5. The chain runs until nobody remaining has a threshold at or below the current level of participation. Participation settles there.
6. A gap in the sequence stops the chain. Two groups with almost the same average attitude can therefore end far apart.
7. On a network, each person counts only their own contacts. Spread then depends on local structure as well as on thresholds ([[watts-2002-global-cascades]]).

## Boundary conditions
- The model fits binary, visible acts where the value of acting depends on how many others act.
- The sharp sensitivity to one missing person belongs to the version with exact, fixed thresholds. Random individual behaviour softens it ([[macy-2020-predictability-paradox]]).
- On networks, large cascades need a window of density: not too sparse to connect, not too dense to tip ([[watts-2002-global-cascades]]).

## Evidence
- [[granovetter-1978-threshold]]: the founding paper. It is a formal model with no new data. It shows that small changes in the threshold distribution can produce large changes in the outcome.
- [[watts-2002-global-cascades]]: theory and simulation on random networks. Large cascades occur only in a window of connectivity.
- [[andreoni-2021-social-tipping]]: a laboratory experiment with real payoffs. A threshold model predicted whether groups abandoned a harmful norm in 96% of instances: 23 of 24 groups, in the four conditions that varied the threshold. The threshold there followed from the payoffs of the game, the gain from switching and the penalty for not matching others. In three of those conditions the experimenters fixed the payoffs. In the fourth the participants chose the penalty themselves; they set it high, for an average threshold of 40%, and five of six groups kept the norm (full text, Experimental Conditions and Results, opened 2026-12-28).
- [[centola-2010-online-network-experiment]]: an online experiment. People were much more likely to adopt a health behaviour after signals from several network neighbours than after one. Two field experiments by other groups point the same way for cheap acts. With coordinated bots on Twitter, a model in which several sources reinforce each other fitted sharing better than a one-contact model ([[monsted-2017-twitter-bots]]). At a mobile carrier, two encouraged friends produced more coupon adoption than two separate single exposures would predict ([[lee-2025-complex-contagion-field-experiment]]). For a costly act the support is indirect. In a field experiment on a new farming technique in 200 Malawian villages, the pattern of which first trainees worked fits a process where many farmers adopt only after hearing from more than one person; with poorly chosen trainees, spread can stall ([[beaman-2021-network-targeting]]). Nobody randomized how many people each farmer heard from, so it is not a direct test of a threshold, and the abstract gives no effect size.
- [[gonzalez-bailon-2011-protest-recruitment]]: an observational study of Twitter during the Spanish protests of May 2011. Users tended to post after several accounts they followed had posted.

No replication, meta-analysis or large preregistered study of the threshold model is in the library, and no held study measured individual thresholds in a real crowd beforehand. The grade is contested. No ledger claim covers the model itself. The neighbouring claim [[complex-contagion]] is graded contested.

## Best counter-evidence
- [[macy-2020-predictability-paradox]] shows in simulation that a little random behaviour bridges gaps in the threshold sequence. Outcomes then track the strength of shared interest. The knife-edge result weakens.
- [[eckles-2024-long-ties]] shows that a small chance of adopting below threshold reverses a well-known network conclusion drawn from strict thresholds.
- Two large studies cut against a plain count of adopting contacts. In observational data on the growth of Facebook, the chance of joining tracked how many separate clusters a person's contacts formed; with that held fixed, more contacts usually went with a lower chance ([[ugander-2012-structural-diversity]]). In a natural experiment on about 1.1 million runners, the number of running friends went with influence only when analysed alone; the link disappeared and turned negative once structural diversity was controlled ([[aral-2017-exercise-contagion]]). One reading is that a threshold counts social circles, not people. Neither study randomized the number of exposures.
- Some acts seem to need no second signal. On Twitter, further exposures kept adding to the adoption of political hashtags but added little for idioms ([[romero-2011-hashtag-diffusion]]). Most memes stayed inside one community, as reinforcement predicts, but the few that went viral crossed communities the way a disease does ([[weng-2013-virality-community]]). Both studies are observational.
- The two laboratory and online experiments used built settings. Neither shows that people in a street crowd carry stable thresholds.
- The Twitter study's timing data cannot fully separate influence from shared interests ([[shalizi-2011-homophily-contagion]]). A modelling paper adds that a one-contact contagion can produce the rising exposure curve of a threshold process when transmission rates differ between settings and the analysis ignores it ([[st-onge-2023-nonlinear-bias]]).

## Rival explanations
- **Independent people responding to the same signal.** A verdict, a price rise or a broadcast reaches everyone at once. People act at different speeds. The curve looks like a chain but nobody reacted to anybody.
- **Selection, not influence.** People who share a grievance are already connected to each other. Friends act in sequence because they are alike, as described in [[homophily]].
- **Information, not numbers.** Early actors reveal facts about risk or about the opponent. Later actors update beliefs; their willingness did not change. See [[informational-cascades]].

## Real example
Spain, May 2011. Recruitment to the protests was traced on Twitter by timing each user's first protest message against the activity of accounts that user followed ([[gonzalez-bailon-2011-protest-recruitment]]). The pattern showed social influence and joining after several contacts had joined. Early participants had no typical network position. The study covers online posting, not street turnout.

## How to use it
- Analysis: ask who can act with nobody else acting, and who comes next. Average mood is a weak guide.
- Marketing and sales: adoption that depends on visible use by others needs a first tier of buyers with low thresholds and a second tier that can see them. Show real adoption counts to the people who are close to their threshold. Never invent the counts.
- Markets: positions taken because others hold them can unwind in the same chained way. The model gives no timing, size or direction.
- Forecasting: treat point predictions from threshold stories as low confidence. Give wide probability ranges.

## How it fails or backfires
- Hindsight fitting. After any event, a threshold distribution can be drawn that produces it.
- Seeding the wrong people. Recruiting only zero-threshold enthusiasts leaves a gap before the cautious majority. The chain stalls and the stall is visible.
- A displayed low count tells near-threshold people to stay out.
- Reading [[kuran-1991-now-out-of-never]] as a forecast tool. That account explains surprise after the fact. It does not say when.

## Diagnostic questions
1. Is the act binary and visible, and can people see how many others are doing it?
2. Who acted first, and would they have acted alone?
3. Did participation rise in steps that follow earlier participation, or all at once after a common signal?
4. Was any threshold measured or stated before the event, or only inferred afterwards?
5. Do people join after several of their own contacts join, or after one?
