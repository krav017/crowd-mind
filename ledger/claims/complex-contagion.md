---
id: complex-contagion
type: claim
claim: Costly or risky behaviours need reinforcement from several contacts, so clustered networks spread them better
grade: contested
supporting: [centola-2010-online-network-experiment, monsted-2017-twitter-bots, state-2015-equal-sign, romero-2011-hashtag-diffusion, lee-2025-complex-contagion-field-experiment, alexander-2022-seeding-urban-india, beaman-2021-network-targeting, gonzalez-bailon-2011-protest-recruitment]
opposing: [eckles-2024-long-ties, ugander-2012-structural-diversity, weng-2013-virality-community, aral-2017-exercise-contagion, wan-2025-reach-reinforcement, st-onge-2023-nonlinear-bias, shalizi-2011-homophily-contagion]
status: verified
author_agent: skeptic
reviewer_agent: librarian
last_checked: 2026-12-27
grade_history:
  - {date: 2026-12-13, grade: solid, reason: "seed grade from the build brief"}
  - {date: 2026-12-13, grade: contested, reason: "The reinforcement half has independent support, but the network half (clustered beats random) rests on one unreplicated experiment from one lab and is challenged by a 2024 model. No replication, meta-analysis or large preregistered study exists for the full claim."}
carryback_p8: {date: 2026-12-27, added: [lee-2025-complex-contagion-field-experiment, alexander-2022-seeding-urban-india, beaman-2021-network-targeting, gonzalez-bailon-2011-protest-recruitment, aral-2017-exercise-contagion, wan-2025-reach-reinforcement, st-onge-2023-nonlinear-bias, shalizi-2011-homophily-contagion], thin_lines_changed: 0}
librarian_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7; 17 notes read. Six teams and three exposure experiments counted from author lists, right. 13 units over 15 listed notes (romero and ugander share Kleinberg, lee and wan share Riedl and Lazer). Contested right. Fixed: the Weng note supports the claim for most memes and limits it for the most viral; the sentence gave the second half only.", verdict: minor}
---
## Why this grade

The claim has two halves. They do not stand equally.

Half one: several sources raise adoption more than one does. Six teams report it, the sixth being the carrier experiment described below. [[centola-2010-online-network-experiment]] saw it in built online communities. [[monsted-2017-twitter-bots]], a field experiment by an unrelated group, found a complex contagion model fitted sharing better than a simple one. [[romero-2011-hashtag-diffusion]] found repeated exposure kept mattering for political hashtags. [[state-2015-equal-sign]] found most of 3 million Facebook adopters acted after several friends did. [[gonzalez-bailon-2011-protest-recruitment]] found users joined the Twitter talk about the Spanish protests of May 2011 after several accounts they followed had. The last three are observational, so homophily can mimic reinforcement, and observation alone cannot in general separate the two ([[shalizi-2011-homophily-contagion]]). None of these independent studies tested a clearly costly or risky act. Sharing a hashtag is cheap. Changing a profile picture for a political cause is public and at most mildly costly.

Half two: clustered networks therefore spread such behaviour better. Only [[centola-2010-online-network-experiment]] tested this on people. It comes from the lab that wrote the theory in [[centola-2007-complex-contagions]]. No replication was found. That is a single famous study.

Counter-evidence. [[eckles-2024-long-ties]] shows by model that a small chance of adopting below threshold lets long ties win again. [[ugander-2012-structural-diversity]] found the number of separate friend clusters predicted joining Facebook. With that number held fixed, having more contacts on the site usually went with a lower chance of joining. That is the opposite of redundancy helping. [[weng-2013-virality-community]] cuts both ways: most memes stayed inside one community, as complex contagion predicts, but the most viral ones crossed communities like simple contagions. [[romero-2011-hashtag-diffusion]] found that for idioms, exposures after the first added little.

Solid needs a replication, a meta-analysis or a large preregistered study. None exists for this claim. [[guilbeault-2018-complex-contagions-review]] is a narrative review from the same lab and does not count.

New search, 2026-12-13. The reinforcement half gained randomized support from another unrelated team. [[lee-2025-complex-contagion-field-experiment]], with about 4 million focal people, found that two encouraged friends raised adoption more than two single exposures would predict. But the behaviour was a free data coupon, the paper states no preregistration, and it is not a replication of the 2010 design. Two seeding trials fit reinforcement, but neither randomized the number of sources per person. In 50 Mumbai buildings, two treated friends who knew each other went with more uptake of a fortified salt than two who did not; this is a secondary analysis ([[alexander-2022-seeding-urban-india]]). In 200 Malawian villages, the pattern by which a costly farm technique spread was consistent with many farmers needing more than one source ([[beaman-2021-network-targeting]]). On another costly, repeated behaviour the evidence points the other way. In a natural experiment on about 1.1 million runners, [[aral-2017-exercise-contagion]] found the count-of-friends effect vanished, and turned negative, once structural diversity was controlled. The network half got weaker. [[wan-2025-reach-reinforcement]] is a second model, after [[eckles-2024-long-ties]], in which clustered networks win only in a small part of the parameter space. It shares two authors with the carrier experiment. [[st-onge-2023-nonlinear-bias]] shows that observational exposure curves can make a simple contagion look complex. No human replication of clustered against random networks was found. No narrow version meets the solid rule. The grade stays contested.

## What would change the grade

Up to solid:
- An independent, preregistered replication of the 2010 design: the same behaviour seeded in clustered and in random networks of equal size and degree, with spread measured.
- A direct experimental measurement of how often people adopt a costly behaviour after one exposure. Near zero supports the clustering half. A clear positive rate supports the Eckles model.
- A meta-analysis of exposure-response curves across behaviours of different cost.

A narrower claim is closer to solid now: "for cheap, one-off acts, several sources raise adoption more than one." Three unrelated teams controlled exposure and found it (Centola, Mønsted, Lee). None is typed as a replication, a meta-analysis or a large preregistered study, so it is not split off.

Down to dead: replications in which random networks spread a reinforced, costly behaviour as far and as fast as clustered ones.
