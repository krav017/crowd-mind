---
id: collective-resilience
type: model-card
title: Collective resilience in emergencies
branch: 8
grade: contested
sources: [drury-2009-london-bombings, drury-2015-chile-earthquake, dezecache-2021-mass-shooting, bauer-2016-war-cooperation, kaniasty-1993-support-deterioration, ntontis-2020-emergent-groups, elinder-2012-maritime-disasters, mawson-2005-mass-panic, grimm-2013-european-disasters, sieben-2023-love-parade-eyewitnesses, johnson-1987-who-concert, drury-2009-everyone-for-themselves, bartolucci-2021-costa-concordia, drury-2018-emergency-identity, frey-2010-titanic-lusitania, aguirre-2011-station-fire, london-assembly-2006-7-july-review]
related: [panic-myth, shared-fate, self-categorization-theory, social-identity-model-of-crowds, bystander-intervention, crowd-crush, crowd-safety-engineering, descriptive-and-injunctive-norms]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-27
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7: every changed or added sentence compared with its note, the nine added sources included; the 25 and 30 minute figures traced to the London Assembly report as cited in the london-bombings-2005 case; Hager 2019, Norris and Kaniasty 1996 and Guevara Beltran 2024 match the bauer-2016, kaniasty-1993 and drury-2015 notes that record them. carryback.py at score 3, the critique sections of all cited notes and the sources of the sibling card and ledger claim read for missing items; garcia-2019 and da-costa-2023 opened and judged not to bear on people present at the event. Grade label equals the linked grade. wording_check --offline --cross: 0 prose hits.", verdict: pass}
carryback_p8: {date: 2026-12-27, added: [grimm-2013-european-disasters, sieben-2023-love-parade-eyewitnesses, johnson-1987-who-concert, drury-2009-everyone-for-themselves, bartolucci-2021-costa-concordia, drury-2018-emergency-identity, frey-2010-titanic-lusitania, aguirre-2011-station-fire, london-assembly-2006-7-july-review], thin_lines_changed: 0}
glossary:
  collective resilience: Mutual help and self-organisation among people caught in the same emergency, without outside direction.
  common fate: The perception that a threat hits everyone present in the same way.
  emergent group: A group that did not exist before the event and forms during it.
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Opened all eight source notes; each is verified: true. Re-fetched the abstracts of Drury 2009 (London), Drury 2015/2016 (Chile), Dezecache 2021 and Ntontis 2020: the card's statements and numbers (over 90 survivors and 56 witnesses, 1240 adults, 32 survivors, 19 residents at 15 months, 18 wrecks and over 15,000 people, 222 older adults) match."
    - "Grade contested stands. Bauer 2016 is now typed meta-analysis, but it measures war exposure years later, not emergency conduct; the emergency evidence is one lab plus one independent interview study; the ledger claim mass-panic-in-disasters-is-rare is contested and the card may not out-grade it."
    - "No retraction flags on OpenAlex for the key studies. Counter-evidence (maritime survival gaps, support deterioration, survivor-only samples) is stated fairly. Four rival explanations, ten sections, usable diagnostic questions. No text close to source wording."
  fixes:
    - "Citation drury-2016-chile-earthquake repointed to drury-2015-chile-earthquake in sources and body: same DOI, and the 2015 note is the verified one."
    - "Mechanism step 5: 'a route that does not need identity' goes beyond the Chile abstract, which reports that identification moderated the link; reworded."
    - "Evidence: Bauer bullet and the grade sentence updated after the source note was retyped as meta-analysis; pooled estimate added from the note."
    - "How to use it: 'decay within months' was not traceable; replaced with the 15-month interval in the flood study."
---
## Claim

A threat that hits everyone present tends to turn strangers into a temporary group whose members help and coordinate with each other, and that group weakens once the threat stops being shared.

## Mechanism

1. A sudden danger strikes a set of people who had no prior bond: commuters, concert-goers, neighbours.
2. They see that the danger is the same for all of them. This is common fate. See [[shared-fate]].
3. Common fate shifts self-definition from "me" to "us", as [[self-categorization-theory]] describes.
4. People now treat other survivors as in-group members. They give help, expect help and feel able to act together.
5. Visible helping is copied. Seeing others give support goes with giving more oneself. In the Chile survey this link held alongside identification, and its strength varied with identification [[drury-2015-chile-earthquake]].
6. Coordination appears without leaders or officials: queues, shared information, carrying of the injured.
7. When the threat ends, or when aid looks unfair, the sense of common fate fades and the group dissolves.

## Boundary conditions

- Strongest in the acute phase, while the danger is present and shared.
- Physical layout matters. In the Bataclan attack, support was reported more when people could not escape, had little cover and felt close to others [[dezecache-2021-mass-shooting]].
- It decays. Emergent flood groups declined when common fate was no longer felt, identities shifted and treatment looked unequal [[ntontis-2020-emergent-groups]].
- It is parochial. War exposure raises cooperation mainly toward the in-group, and the authors flag even that as tentative [[bauer-2016-war-cooperation]].

## Evidence

- [[drury-2009-london-bombings]]: qualitative coding of accounts of the 7 July 2005 bombings, from over 90 survivors and from 56 people who saw them. Selfish acts were rare, mutual help was more common, and reported unity went with helping.
- [[drury-2015-chile-earthquake]]: cross-sectional survey of 1240 adults after the 2010 Chile earthquake. Exposure predicted identification with other survivors through common fate. Identification and observed support predicted support given.
- [[dezecache-2021-mass-shooting]]: interviews with 32 Bataclan survivors by a French team outside the Sussex group. Supportive acts were frequently reported and stated motives were mostly cooperative.
- [[bauer-2016-war-cooperation]]: synthesis of nearly 20 studies from more than 40 countries, with a meta-analysis of 16 of them. War exposure goes with more local cooperation, by 0.07 to 0.08 standard deviations on a summary index in the working-paper version. The exposure is war measured years later, not a sudden civilian emergency, and the pooled studies are observational. A study outside the pool points the other way: after the 2010 Osh riot in Kyrgyzstan, victimised neighbourhoods behaved less prosocially (Hager and colleagues 2019, recorded in the Bauer note; no source note).
- Three more teams outside the Sussex group report helping. [[grimm-2013-european-disasters]] interviewed survivors of five kinds of disaster in seven countries; adaptive, non-selfish responses were the most common. [[sieben-2023-love-parade-eyewitnesses]] coded 136 police statements from the Duisburg crush; helping was named most often. [[johnson-1987-who-concert]] read interviews from the 1979 Cincinnati crush; people tried to help those beside them. All rest on testimony, and none gives a rate.

The first two share one lab and count as one line. The same lab's interviews about 11 emergencies, with 21 survivors ([[drury-2009-everyone-for-themselves]]), its study of the Costa Concordia wreck ([[bartolucci-2021-costa-concordia]]) and its review ([[drury-2018-emergency-identity]]) lengthen that line without adding a second one. The only meta-analysis is on war exposure, which tests the mechanism at a distance and not conduct in emergencies. No source on emergencies is a replication, a meta-analysis or a large preregistered study. The ledger claim [[mass-panic-in-disasters-is-rare]] is graded contested, and this card may not out-grade it. Grade: contested.

## Best counter-evidence

- [[elinder-2012-maritime-disasters]]: archival records of 18 shipwrecks and more than 15,000 people. Crew survived at higher rates than passengers, and women at lower rates than men. This is an outcome, not observed conduct, but it sits badly with universal solidarity. [[frey-2010-titanic-lusitania]] reads a self-saving pattern in who survived the Lusitania, which sank in 18 minutes, and a norm-following one on the slower Titanic. Two ships only, and the 18-wreck study found no link between sinking time and norms.
- [[kaniasty-1993-support-deterioration]]: a prospective panel of 222 older adults interviewed before and after a flood. Flood exposure was followed by falls in social embeddedness and perceived non-kin support, and those falls carried the effect on depression. The decline is not inevitable: in two hurricane samples from the same lab, support received afterwards offset part of it (Norris and Kaniasty 1996, recorded in the Kaniasty note; no source note).
- Most supporting data are retrospective accounts from survivors. The dead are not interviewed, and tellers may flatter themselves.
- The survey is one time point, so causal order is assumed. An outside team did follow 1,006 people over 14 waves in 2020. Those who felt more interdependent kept a steadier stated willingness to cooperate, though the average fell (Guevara Beltran and colleagues 2024, recorded in the Chile note; no source note). That is a pandemic and stated intent, not a sudden disaster.

## Rival explanations

- **Independent people responding to the same signal.** Each person may help because the need is obvious, with no shared identity involved. The Bataclan link between layout and helping fits this.
- **Selection, not influence.** Survivors who agree to interviews may be the ones who helped or were helped. Selfish actors, and those who died, are missing from the sample.
- **Prior attachment.** People move toward familiar persons and places under threat [[mawson-2005-mass-panic]]. Cooperation then comes from existing bonds, not from a group born in the event. In a nightclub fire that killed 100, casualties followed the ties and distances inside 179 groups, and staff kept to their work roles [[aguirre-2011-station-fire]].
- **Norms and roles.** Everyday rules of conduct and job roles carry over into the emergency. See [[descriptive-and-injunctive-norms]].

## Real example

On 7 July 2005, bombs exploded on London Underground trains and a bus. In accounts collected by the Sussex team, survivors said they believed they could still die, and mutual help was more common than selfish acts [[drury-2009-london-bombings]]. The city assembly's review took separate testimony. Behind the first carriage of the Piccadilly Line train, passengers waited in the dark, by the report's account, between 25 and 30 minutes. They calmed one another, passed messages along the train, took charge and tried to force the doors. The same testimony records fear of fire, so help and distress sat side by side [[london-assembly-2006-7-july-review]] (paras 4.4 to 4.7). Both sets of accounts come from people who chose to speak.

## How to use it

- **Emergency planning.** Treat the public as a resource. Give full, fast information. Address the crowd as one group. See [[crowd-safety-engineering]].
- **Recovery work.** Expect solidarity to decay after the acute phase. The flood study found decline by 15 months. Commemorations, continued support and visibly fair aid help it last [[ntontis-2020-emergent-groups]].
- **Marketing and communication in a crisis.** Messages that name a real shared problem and show real acts of help can draw on the copying of visible helping. Inventing a common threat or faking helpers is out of scope.
- **Trading.** Little relevance. Post-shock solidarity is local and short-lived.

## How it fails or backfires

- Planners who count on self-help may under-resource the response.
- Staying with one's group can delay escape. In the nightclub fire above, close ties stopped protecting people.
- In-group cohesion can exclude outsiders, such as late arrivals or people seen as different.
- Unequal aid turns the "us" into rival camps.

## Diagnostic questions

1. Is the threat the same for everyone present, and do people perceive it that way?
2. Are strangers helping strangers, or only people they already knew?
3. Does helping rise after someone is seen to help?
4. What do exits, cover and density allow people to do?
5. Is the evidence from survivors only, and collected how long after the event?
6. Has the danger passed, and is aid seen as fair?
