---
id: simple-versus-complex-contagion
type: model-card
title: Simple versus complex contagion
branch: 4
grade: contested
sources: [centola-2007-complex-contagions, centola-2010-online-network-experiment, eckles-2024-long-ties, ugander-2012-structural-diversity, guilbeault-2018-complex-contagions-review, monsted-2017-twitter-bots, weng-2013-virality-community, state-2015-equal-sign, lee-2025-complex-contagion-field-experiment, wan-2025-reach-reinforcement, st-onge-2023-nonlinear-bias, romero-2011-hashtag-diffusion, beaman-2021-network-targeting, aral-2017-exercise-contagion, shalizi-2011-homophily-contagion]
related: [threshold-models, critical-mass, clustering-and-weak-ties, small-world-networks, network-degree-and-hubs, homophily, social-proof, diffusion-of-innovations, structural-virality, virality-drivers, networked-protest, synthetic-consensus, informational-cascades]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-30
skeptic_redteam_r2: {date: 2026-12-30, checked: "what the card says about the bot study, against the note monsted-2017-twitter-bots as corrected and the PLOS ONE full text, opened today (39 bots; all bots followed any account that followed one back; attempted, not actual, exposures; retweets as outcome). Fixed in place, two places: the Evidence bullet no longer says the bots controlled the number of sources; the selection rival now names the one experiment that assigned that number. Nothing else re-audited; grade contested untouched", verdict: minor}
r6t_p8: {date: 2026-12-27, changed: "Claim: the network half stated as one experiment from one lab with no replication in the library, as the Evidence section has it; Evidence, the 2010 experiment: sample, paired trials, the free one-off sign-up, reach in each network type and what was randomized taken from the note as extended on 2026-12-27; grade untouched"}
skeptic_r6t_p8: {date: 2026-12-27, checked: "git diff HEAD read: the Claim and the 2010 Evidence bullet. Claim against the card's Evidence, the ledger claim complex-contagion and a library grep for clustered against random or lattice networks (8 notes; the 2010 experiment is the only one that tests the network step on people; lee-2025 and beaman-2021 do not compare network types): match. Evidence bullet against the centola-2010 note and the author's submitted manuscript (Penn repository, 31 pages, opened on 2026-12-28 UTC): 1,528 participants; six trials, each a matched pair; registering for a health forum, free of charge, a binary and irreversible one-time event; 53.77% against 38.26%; faster in the clustered networks; random assignment to network condition, with signal counts set by the neighbours' adoption: all match. The published Science text was not opened and the bullet says so. The bullet goes beyond the lead and is right. Grade and ledger label contested. wording_check --offline --cross: 0 prose hits; own 7-word run test against abstract and manuscript: 0.", verdict: pass}
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7: the added text on romero-2011, beaman-2021, aral-2017 (1.1 million runners, 5 years, count of friends turns negative once structural diversity is controlled) and shalizi-2011, each compared with its note. Red-team part C1 finding 9 is cured. The line on one experiment from one lab for the network step was tried against centola-2018, lee-2025 and alexander-2022 and holds: none compares clustered with random networks. Ledger grade label matches. Sources verified and cited; wording_check 0 prose hits.", verdict: pass}
carryback_p8: {date: 2026-12-26, added: [romero-2011-hashtag-diffusion, beaman-2021-network-targeting, aral-2017-exercise-contagion, shalizi-2011-homophily-contagion], thin_lines_changed: 0}
skeptic_recheck_p8: {date: 2026-12-26, checked: "git diff ebc3b01: one clause added in Boundary conditions (Wan), one Evidence bullet added (Lee), one Best counter-evidence bullet added (Wan), Rival explanations changed (two experiments now three; a measurement-artefact rival added), first sentence of the Real example reworded; three sources added. Lee bullet compared with the lee-2025-complex-contagion-field-experiment note (verified; full text read by the librarian) and with the abstract re-fetched at OpenAlex (doi 10.15195/v12.a28, 200): randomized peer encouragement design, one or two encouraged friends, a coupon for mobile data, independent cascades rejected; about 4 million focal people is from the note's full-text reading. Wan bullet compared with its note and the abstract re-fetched at OpenAlex (doi 10.1073/pnas.2422892122, 200): random networks as far or farther in most cases; clustered ahead by a 5% margin in 22% of the parameter space under the most favourable conditions; shared authors with the Lee paper (Riedl, Lazer). St-Onge bullet compared with the st-onge-2023-nonlinear-bias note (verified; critique): ignored differences in transmission rates make a simple contagion look complex; a model, not a reanalysis. The three experiments are Centola 2010, Monsted 2017 and Lee 2025, all in Evidence. Real example compared with the state-2015-equal-sign note and the abstract re-fetched at OpenAlex (doi 10.1145/2675133.2675290, 200): March 2013, 3 million users. Ledger label contested matches today; the card keeps the network step at one experiment from one lab. wording_check --offline --cross --paths: 0 prose hits in this file.", verdict: pass}
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "grade contested confirmed: equals the ledger claim complex-contagion; reinforcement has several teams, the clustered-versus-random result has one experiment from one lab and no replication"
    - "re-fetched abstracts of centola-2010 (OpenAlex) and eckles-2024 (PubMed); statements match; the 3 million figure matches state-2015-equal-sign"
    - "no failed replication or retraction of centola-2010 found; the strongest challenge, eckles-2024, is stated fairly"
    - "detection guidance on coordinated fake accounts is defensive only"
glossary: {simple contagion: "spread in which one contact with one source can be enough", complex contagion: "spread in which a person adopts only after exposure to several sources", wide bridge: "a link between two groups made of many ties, not one", social reinforcement: "the added push from seeing a second, third or fourth source adopt", structural diversity: "the number of separate, unconnected groups among a person's adopting contacts"}
theorist_fix_p8:
  date: '2026-12-20'
  agent: theorist
  triage:
  - 'absence-triage-T1: X0088, X0089; X0195, X0202 (optional method caution)'
  - 'Pass of 2026-12-26 (R5 wording): work/cross-triage-rest.md (item R5, copied wording): simple-versus-complex-contagion, 1 row (reword; twin of the playbook explain-a-viral-event)'
  opened:
  - 'https://api.openalex.org/works/doi:10.1073/pnas.2422892122 (200): Wan abstract.'
  - 'https://api.openalex.org/works/doi:10.15195/v12.a28 (200): Lee abstract.'
  - 'https://api.openalex.org/works/doi:10.1073/pnas.2312202121 (200): St-Onge abstract.'
  - Notes wan-2025-reach-reinforcement and lee-2025-complex-contagion-field-experiment read.
  - 'Pass of 2026-12-26 (R5 wording): Note state-2015-equal-sign read (Method; Key findings): March 2013; 3 million adopters per the abstract.'
  changes:
  - 'Evidence: added the Lee field experiment (about 4 million focal people; two encouraged friends add more than two single exposures; tests reinforcement, not the network step).'
  - 'Best counter-evidence: added the Wan model (random networks reach at least as far in most conditions; clustered lead of 5% or more in 22% of the parameter space under the kindest conditions).'
  - 'Boundary conditions: one clause citing the Wan model beside the Eckles model.'
  - 'Rival explanations: "two experiments" is now "three experiments"; added a measurement-artefact rival for observational exposure curves (St-Onge model).'
  - 'Grade unchanged: contested. The network step still has one experiment from one lab.'
  - 'Pass of 2026-12-26 (R5 wording): Real example: first sentence reworded in my own words, in step with the playbook twin. Meaning, numbers, names, hedges and links unchanged.'
  run_check: 'Copied-run check, new sentences, lower-case letter-and-digit tokens, 7 words, against every abstract or text listed under opened: no shared run.'
  status_change: verified to draft, reviewer_agent cleared; needs the skeptic recheck.
  sources_added:
  - lee-2025-complex-contagion-field-experiment
  - wan-2025-reach-reinforcement
  - st-onge-2023-nonlinear-bias
  run_check_2026_12_26: 'python3 tools/wording_check.py --offline --cross on this file after the edit: no prose hit on a changed line.'
librarian_redteam_r2: {date: 2026-12-30, checked: "The two passages reworded by the skeptic, against the monsted-2017 note (Method: 39 bots, exposure not assigned, grew out of who followed back; Key findings: the complex model fits better), the lee-2025 note (Method: random exposure to one or two encouraged friends) and the 2010 bullet of this card (signal count not assigned): match. No paper re-opened; nothing else re-audited", verdict: pass}
---
## Claim
Information and disease can pass on a single contact, while costly or contested behaviour is said to need several sources, which would make clustered networks better than shortcut-rich ones for spreading it; the first half has support, the network half rests on one experiment from one lab, with no replication in the library.

## Mechanism
1. Simple contagion. One exposure can be enough. Each extra tie is a new chance to pass the item on.
2. Long-range ties therefore speed simple spread. They carry the item into fresh territory ([[small-world-networks]]).
3. Complex contagion. A person holds a threshold above one. Reasons include risk, cost, doubt about legitimacy, and benefits that depend on others joining. See [[threshold-models]].
4. One distant contact delivers one exposure. That is below threshold. A thin bridge carries the news but not the behaviour.
5. In a cluster, a person's contacts know each other. When some adopt, the same person hears it from several of them. Thresholds are met.
6. The behaviour then moves between clusters only over wide bridges: many ties between the same two groups ([[centola-2007-complex-contagions]]).
7. Predicted result: reinforced behaviour spreads further in clustered networks. It also tends to stay inside communities.

## Boundary conditions
- The network prediction needs strict thresholds. If people sometimes adopt after one exposure, even rarely, shortcuts speed spread again ([[eckles-2024-long-ties]]). A later model of probabilistic adoption reaches the same verdict for reach ([[wan-2025-reach-reinforcement]]).
- Content matters. Most memes stayed inside their community. The few viral ones crossed communities as a disease would ([[weng-2013-virality-community]]).
- Variety of sources can matter more than their number ([[ugander-2012-structural-diversity]]).

## Evidence
- [[centola-2007-complex-contagions]]: model and simulation. No human data. Source of the terms.
- [[centola-2010-online-network-experiment]]: controlled online experiment with 1,528 people in six paired trials. People were placed in built communities, either clustered or random, of matching size and degree. The seeded behaviour was a free, one-off sign-up for a health forum. It reached 53.77% of a clustered network on average against 38.26% of a random one, and it spread faster there. Adoption was much more likely after several neighbours signalled it. The network a person joined was assigned at random; the number of signals a person received was not. The figures come from the author's submitted manuscript, as the note records; the published text was not opened.
- [[monsted-2017-twitter-bots]]: field experiment by an unrelated group. A fixed set of 39 bots pushed new hashtags. How many bots reached a user was not assigned; it followed from who followed the bots back. A complex contagion model fitted sharing better than a simple one. It tests the reinforcement step, not the network step, and sharing is cheap.
- [[lee-2025-complex-contagion-field-experiment]]: randomized field experiment at a mobile carrier, about 4 million focal people, by a group unrelated to the originating lab. People were randomly exposed to one or to two friends who had been encouraged to share a coupon for free mobile data. Two exposed friends produced more adoption than two separate single exposures would predict. It tests the reinforcement step at scale. It does not compare clustered with random networks, and a free coupon is cheap.
- [[romero-2011-hashtag-diffusion]]: observational, hashtag adoption on Twitter, independent of the originating lab. How much later exposures still mattered differed by topic: political hashtags were especially persistent, idioms were not. Open to the confounds listed under Rival explanations.
- [[beaman-2021-network-targeting]]: field experiment across 200 Malawian villages on a costly farm technique. Which seeding rule worked was consistent with many farmers needing to learn from more than one person. The support for reinforcement is indirect: exposures per farmer were not randomized.
- [[guilbeault-2018-complex-contagions-review]]: narrative review from the originating lab. An index of studies, not independent confirmation.
- The ledger claim [[complex-contagion]] is graded contested. Reinforcement has support from several teams for cheap, one-off acts. For a costly, repeated behaviour, the one large natural experiment found that the count of sources did not hold up. The clustered-versus-random network result has one experiment from one lab and no replication. This card is contested for the same reason.

## Best counter-evidence
- [[eckles-2024-long-ties]]: mathematical analysis and simulation. A small chance of adopting below threshold is enough for random rewiring to speed a threshold contagion. It offers no new behavioural data.
- [[wan-2025-reach-reinforcement]]: model and simulation, no human data, from the group behind the Lee field experiment. When adoption is probabilistic, random networks carry a behaviour at least as far as clustered ones in most of the conditions modelled, even with reinforcement. Under the conditions kindest to clustering, clustered networks led by 5% or more in 22% of the parameter space.
- [[ugander-2012-structural-diversity]]: observational data on joining Facebook. The chance of joining tracked the number of separate clusters among a person's contacts. With that held fixed, more contacts on the site usually went with a lower chance of joining. That is the opposite of redundancy helping.
- [[aral-2017-exercise-contagion]]: natural experiment on about 1.1 million runners over 5 years, with local weather as the instrument. Exercise spread between friends. The number of distinct running friends went with influence when analysed alone; the link disappeared and turned negative once structural diversity was controlled. The abstract says complex contagion theory does not explain the effects; the main text calls its evidence mixed. Users of one fitness tracker; no replication found.
- [[weng-2013-virality-community]]: the items that reached the largest audiences were those that did not need reinforcement.

## Rival explanations
- Selection, not influence. Friends are alike. A person with five adopting friends was probably more inclined to adopt before any of them did. Exposure counts in observational data mix [[homophily]] with reinforcement ([[shalizi-2011-homophily-contagion]]). The carrier experiment avoids this, because it assigned the number of sources at random. The 2010 and bot experiments did not assign that number, so they avoid it only in part. The observational studies do not avoid it.
- Independent people responding to the same signal. A news event reaches a whole community at once. Members adopt in the same week and appear to reinforce each other.
- Information, not pressure. A signal from a new social circle may simply carry more new evidence. That fits the structural-diversity result.
- Measurement artefact. A modelling paper shows that when transmission rates differ between settings and the analysis ignores this, a simple contagion produces the rising exposure curve of a complex one ([[st-onge-2023-nonlinear-bias]]). Observational exposure counts are open to that bias; the randomized experiments are not.

## Real example
In March 2013 about 3 million people on Facebook swapped their profile photo for an equals sign to back same-sex marriage. A study of the platform's data found that most adopters had seen several friends change first, and a model with thresholds that differ between people reproduced the adoption curve ([[state-2015-equal-sign]]). The act was public and mildly costly. The data are observational, so like-minded friends and shared news can produce the same pattern.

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
