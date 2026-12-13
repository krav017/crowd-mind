---
id: simple-versus-complex-contagion
type: model-card
title: Simple versus complex contagion
branch: 4
grade: contested
sources: [centola-2007-complex-contagions, centola-2010-online-network-experiment, eckles-2024-long-ties, ugander-2012-structural-diversity, guilbeault-2018-complex-contagions-review, monsted-2017-twitter-bots, weng-2013-virality-community, state-2015-equal-sign]
related: [threshold-models, critical-mass, clustering-and-weak-ties, small-world-networks, network-degree-and-hubs, homophily, social-proof, diffusion-of-innovations, structural-virality, virality-drivers, networked-protest, synthetic-consensus, informational-cascades]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-13
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "grade contested confirmed: equals the ledger claim complex-contagion; reinforcement has several teams, the clustered-versus-random result has one experiment from one lab and no replication"
    - "re-fetched abstracts of centola-2010 (OpenAlex) and eckles-2024 (PubMed); statements match; the 3 million figure matches state-2015-equal-sign"
    - "no failed replication or retraction of centola-2010 found; the strongest challenge, eckles-2024, is stated fairly"
    - "detection guidance on coordinated fake accounts is defensive only"
glossary: {simple contagion: "spread in which one contact with one source can be enough", complex contagion: "spread in which a person adopts only after exposure to several sources", wide bridge: "a link between two groups made of many ties, not one", social reinforcement: "the added push from seeing a second, third or fourth source adopt", structural diversity: "the number of separate, unconnected groups among a person's adopting contacts"}
---
## Claim
Information and disease can pass on a single contact, while costly or contested behaviour is said to need several sources, which would make clustered networks better than shortcut-rich ones for spreading it; the first half has support, the network half rests mainly on one lab.

## Mechanism
1. Simple contagion. One exposure can be enough. Each extra tie is a new chance to pass the item on.
2. Long-range ties therefore speed simple spread. They carry the item into fresh territory ([[small-world-networks]]).
3. Complex contagion. A person holds a threshold above one. Reasons include risk, cost, doubt about legitimacy, and benefits that depend on others joining. See [[threshold-models]].
4. One distant contact delivers one exposure. That is below threshold. A thin bridge carries the news but not the behaviour.
5. In a cluster, a person's contacts know each other. When some adopt, the same person hears it from several of them. Thresholds are met.
6. The behaviour then moves between clusters only over wide bridges: many ties between the same two groups ([[centola-2007-complex-contagions]]).
7. Predicted result: reinforced behaviour spreads further in clustered networks. It also tends to stay inside communities.

## Boundary conditions
- The network prediction needs strict thresholds. If people sometimes adopt after one exposure, even rarely, shortcuts speed spread again ([[eckles-2024-long-ties]]).
- Content matters. Most memes stayed inside their community. The few viral ones crossed communities as a disease would ([[weng-2013-virality-community]]).
- Variety of sources can matter more than their number ([[ugander-2012-structural-diversity]]).

## Evidence
- [[centola-2007-complex-contagions]]: model and simulation. No human data. Source of the terms.
- [[centola-2010-online-network-experiment]]: controlled online experiment. People were placed in built communities, either clustered or random, of matching size and degree. A health behaviour spread further and faster in the clustered ones. Adoption was much more likely after several neighbours signalled it. Sample sizes are not verified.
- [[monsted-2017-twitter-bots]]: field experiment by an unrelated group. Coordinated bots controlled how many sources reached a user. A complex contagion model fitted sharing better than a simple one. It tests the reinforcement step, not the network step, and sharing is cheap.
- [[guilbeault-2018-complex-contagions-review]]: narrative review from the originating lab. An index of studies, not independent confirmation.
- The ledger claim [[complex-contagion]] is graded contested. Reinforcement has support from several teams. The clustered-versus-random network result has one experiment from one lab and no replication. This card is contested for the same reason.

## Best counter-evidence
- [[eckles-2024-long-ties]]: mathematical analysis and simulation. A small chance of adopting below threshold is enough for random rewiring to speed a threshold contagion. It offers no new behavioural data.
- [[ugander-2012-structural-diversity]]: observational data on joining Facebook. The chance of joining tracked the number of separate clusters among a person's contacts. With that held fixed, more contacts on the site usually went with a lower chance of joining. That is the opposite of redundancy helping.
- [[weng-2013-virality-community]]: the items that reached the largest audiences were those that did not need reinforcement.

## Rival explanations
- Selection, not influence. Friends are alike. A person with five adopting friends was probably more inclined to adopt before any of them did. Exposure counts in observational data mix [[homophily]] with reinforcement. The two experiments avoid this; the observational studies do not.
- Independent people responding to the same signal. A news event reaches a whole community at once. Members adopt in the same week and appear to reinforce each other.
- Information, not pressure. A signal from a new social circle may simply carry more new evidence. That fits the structural-diversity result.

## Real example
In March 2013 about 3 million Facebook users changed their profile picture to an equals sign in support of same-sex marriage. A study of the platform's data found that most adopters had seen several friends change first, and a model with thresholds that differ between people reproduced the adoption curve ([[state-2015-equal-sign]]). The act was public and mildly costly. The data are observational, so like-minded friends and shared news can produce the same pattern.

## How to use it
- First classify the item. Does one exposure plausibly move a person? Free trials and links: often yes. A switch of bank, a protest, a costly tool that only pays if colleagues use it: probably no.
- Marketing, simple case: seed widely and thinly. Reach matters.
- Marketing, complex case: seed densely inside one community so each person meets several real adopters, then move to the next community over existing group-to-group ties. Use real adopters only. See [[social-proof]].
- Trading: a narrative that requires conviction tends to build inside tight communities before it crosses over. Spread inside one forum says little about spread beyond it.
- Detection: coordinated fake accounts work by faking multiple independent sources. Check whether the "several sources" share an origin. See [[synthetic-consensus]].

## How it fails or backfires
- Treating a simple item as complex wastes reach on one cluster.
- Treating a complex item as simple yields awareness without adoption.
- Dense seeding can trap the behaviour inside the seeded community.
- The whole framework is contested. Do not build a plan that only works if thresholds are strict.

## Diagnostic questions
1. How often do people adopt this after a single exposure?
2. Did adopters hear from several sources, and were those sources independent of each other?
3. Did spread stop at community borders or cross them early?
4. How many ties join the two groups: one or many?
5. Could one outside event explain adoption inside the cluster?
