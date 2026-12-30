---
id: panic-myth
type: model-card
title: The panic myth
branch: 8
grade: contested
sources: [quarantelli-1954-panic, dezecache-2021-mass-shooting, fahy-2012-panic-fire, aguirre-2011-station-fire, drury-2013-disaster-myths, alkalai-tavori-2026-disaster-myths-responders, haghani-2019-panic-irrationality-herding, fletcher-2024-understanding-mass-panic, cocking-2013-talking-hillsborough, proulx-1991-underground-evacuation-messages, johnson-1987-who-concert, averill-2005-wtc-occupant-behavior, sheppard-2006-panic-prone-public, drury-2009-everyone-for-themselves, drury-2018-emergency-identity, grimm-2013-european-disasters, van-der-wal-2021-incident-videos, dezecache-2015-contagion-limits, elinder-2012-maritime-disasters, frey-2010-titanic-lusitania, helbing-2000-escape-panic]
related: [collective-resilience, le-bon-group-mind, what-died-and-why, crowd-crush, crowd-density-and-flow, crowd-safety-engineering, threshold-models, collective-fear, emotional-contagion-mimicry]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-30
redteam_fix_r2: {date: 2026-12-30, changed: "Mechanism step 7: what the metro paper does and does not say about forewarning stated; grade untouched"}
skeptic_redteam_r2: {date: 2026-12-30, checked: "mechanism step 7 against the Proulx note, Method and table: forewarning not stated, staff in drill 2 knew, all times: match. Fixed in place: opening sentence of the Real example reworded to clear the one wording hit; second scan clean", verdict: minor}
r6t_p8: {date: 2026-12-28, changed: "Mechanism step 7: the 60 to 90 seconds is limited to the two directive control-room announcements, and the short announcement and the staff drill are given with their own start times (Table 1 of the open PDF re-opened)"}
skeptic_r6t_p8: {date: 2026-12-28, checked: "git diff HEAD read. The open PDF (publications.iafss.org, fss_3-843.pdf) opened: the list of five procedures, Table 1 and the results text. Every time in step 7 matches Table 1: bell only 8:15 and 9:00; staff with a local announcement 2:15 and 3:00; short announcement 1:15 and 7:40; the two directive control-room drills 1:15 and 1:30, and 1:30 and 1:00. The lead is cured. Fixed in place: one of the two directive drills also had two staff on the station (procedure 4), and the line now says so. Twins read against the same table: collective-fear and the intervention exam speak of the announcement that named the fire and are exact. Own 7-word run test against the paper's text: 0 hits. wording_check --offline --cross: 0 prose hits.", verdict: minor}
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7: every changed or added sentence compared with its note, the 13 added sources included; drill times (proulx-1991), video shares of 48% and 35% (van-der-wal-2021), 803 interviews (averill-2005) and the shared author Proulx on three notes all match. carryback.py at score 3, the critique sections of all cited notes and the lists of the ledger claim read for missing items; moussaid-2016 (avatars crowding under induced stress) opened and left as an advisory. Absence lines on a replication and on a panic frequency tried by grep over library/ and hold. Three ledger labels equal the linked grades. wording_check --offline --cross: 1 hit, the name of the nightclub, exempt.", verdict: pass}
carryback_p8: {date: 2026-12-27, added: [cocking-2013-talking-hillsborough, proulx-1991-underground-evacuation-messages, johnson-1987-who-concert, averill-2005-wtc-occupant-behavior, sheppard-2006-panic-prone-public, drury-2009-everyone-for-themselves, drury-2018-emergency-identity, grimm-2013-european-disasters, van-der-wal-2021-incident-videos, dezecache-2015-contagion-limits, elinder-2012-maritime-disasters, frey-2010-titanic-lusitania, helbing-2000-escape-panic], thin_lines_changed: 1}
glossary:
  panic flight: Flight driven by sharp fear and loss of self-control that ignores other people and reason.
  disaster myths: Expectations of mass panic, civil disorder and helplessness that incident evidence does not support.
  role extension: Carrying an everyday role, such as an employee's, into conduct during an emergency.
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Opened all eight source notes; each is verified: true and status verified after this batch. Re-fetched the abstracts of Quarantelli 1954, Aguirre 2011, Drury 2013 and Alkalai Tavori 2026: the three conditions, 100 dead and nearly 200 injured, 179 groups, role extension, and 21 of 859 sources all match."
    - "Grade contested is justified and equals the ledger claim mass-panic-in-disasters-is-rare. No source is a replication, meta-analysis or large preregistered study, and none gives a panic rate. Quarantelli is framed as a founding analysis with a definition, not as settled fact."
    - "No retraction flags on OpenAlex for the key studies. The definitional critique (Haghani 2019) and the pro-panic paper (Fletcher 2024) are stated fairly. Four rival explanations, ten sections, usable diagnostic questions. No trading instruction; the marketing line forbids manufactured scarcity."
  fixes:
    - "Mechanism step 7 stated a self-renewing causal loop as fact with no source; softened and marked as inference."
---
## Claim

In physical emergencies, blind selfish flight is uncommon and people mostly stay social, yet officials and the media keep expecting mass panic and act on that expectation.

## Mechanism

1. Danger appears. People seek information, turn to those near them and move with their group.
2. Conduct follows ties, norms and roles. Staff keep acting as staff. Families regroup before leaving.
3. Narrow panic flight needs three perceptions at once: escape is closing, the group is powerless, and the person is alone [[quarantelli-1954-panic]].
4. Fear, haste and screaming are visible. Observers label them panic, though the behaviour stays coordinated.
5. Survivors and reporters use the same word loosely. The label then passes as evidence [[fahy-2012-panic-fire]]. Four Hillsborough survivors used the word often while describing orderly, cooperative conduct [[cocking-2013-talking-hillsborough]].
6. Managers who expect panic hold back warnings and favour control over information.
7. Late or partial information delays evacuation. In five drills at one metro station, on ordinary station users, waiting crowds stood for over eight minutes when only a bell rang. The two directive announcements from the control room, which told people which way to leave, got both crowds moving within 60 to 90 seconds (in one of the two drills, two staff backed the announcements), and the one that named the fire caused no rush. A short announcement that said only to evacuate moved the concourse crowd in 75 seconds but left the crowd at the foot of the blocked escalator waiting 7 minutes 40 seconds. With two staff and a local announcement the crowds started after 2 minutes 15 seconds and 3 minutes [[proulx-1991-underground-evacuation-messages]] (Table 1). Each condition ran once. The paper does not say whether station users were warned beforehand; the two staff in the second drill knew a drill was coming.
8. The harm that follows a delay may then be blamed on panic, which would renew the belief. This last step is an inference; no cited source tests it.

## Boundary conditions

- The claim is strongest for fires, attacks and sudden physical threats.
- It is weaker for bank runs and panic buying. There, copying others under uncertainty can be a sensible move, and [[threshold-models]] fit [[fletcher-2024-understanding-mass-panic]].
- Quarantelli concedes that flight occurs when escape routes seem to be closing. The Bataclan interviews complicate this: trapped people reported more mutual support, not less.
- The claim is about conduct, not outcomes. Absence of panic does not mean people survive.

## Evidence

- [[quarantelli-1954-panic]]: founding comparative analysis of field data from disaster teams. It defines panic narrowly and names its three conditions.
- [[aguirre-2011-station-fire]]: census of one nightclub fire that killed 100 people. Negative binomial regression across 179 groups. Casualties were predicted by group ties, distance between members, familiarity with the club and route length. Employees extended their work roles.
- [[johnson-1987-who-concert]]: interviews with patrons and police about the 1979 Cincinnati crush. The press called it a stampede. The transcripts show no trampling rush, and people trying to help.
- [[fahy-2012-panic-fire]]: narrative review by fire-safety researchers. Incident data show panic to be very rare in fires. Guylène Proulx is an author of this review, of the metro drills above and of the World Trade Center report below, so the three are not fully separate voices.
- [[averill-2005-wtc-occupant-behavior]]: the federal inquiry into the World Trade Center evacuation, with 803 random telephone interviews. The problem in the towers was delay while people sought information, not flight.
- [[sheppard-2006-panic-prone-public]]: a viewpoint on five terrorist incidents. The public changed its habits roughly in proportion to the risk. The cases were hand-picked.
- [[dezecache-2021-mass-shooting]]: interviews with 32 Bataclan survivors. Supportive acts were frequently reported, even among people who were trapped.
- [[drury-2013-disaster-myths]]: survey of police, safety professionals and stewards. They endorsed the mass panic myth, and that belief went with coercive management styles.
- [[alkalai-tavori-2026-disaster-myths-responders]]: scoping review, 21 sources kept of 859 identified. Myth beliefs push responders toward command and control, with information held back and civic help suppressed.

These lines come from separate fields. Survivor studies by a Sussex group ([[drury-2009-everyone-for-themselves]], [[drury-2018-emergency-identity]]) and by a European team in seven countries ([[grimm-2013-european-disasters]]) agree. None is a replication, a meta-analysis or a large preregistered study, and none reports a frequency of panic across many incidents. The nearest dataset codes 126 videos of 107 incidents: someone runs in 48%, and most people in view are slow to leave in 35% ([[van-der-wal-2021-incident-videos]]). It has no code for panic or for helping. The ledger claim [[mass-panic-in-disasters-is-rare]] is graded contested. [[crowd-crushes-come-from-density-not-panic]] is also contested. The related claim [[war-of-the-worlds-mass-panic]] is dead. Grade: contested.

## Best counter-evidence

- [[haghani-2019-panic-irrationality-herding]]: a systematic review of how the terms are used. Panic has no agreed definition. A statement that an undefined thing is rare is hard to test, and Quarantelli's strict definition makes rarity close to true by construction.
- [[fletcher-2024-understanding-mass-panic]]: a conceptual paper that defends mass panic as real and modellable for runs, hoarding and avoidance. Its premise that behaviour spreads by contagion is itself disputed ([[dezecache-2015-contagion-limits]], an opinion paper).
- Survival records sit badly with general cooperation. Crew outlived passengers and men outlived women across 18 shipwrecks ([[elinder-2012-maritime-disasters]]). On the Lusitania, which sank in 18 minutes, survival fits people saving themselves ([[frey-2010-titanic-lusitania]]). Both count who lived, not what people did. See [[collective-resilience]].
- Most supporting data are survivor accounts collected after the event.

## Rival explanations

- **Independent people responding to the same signal.** Many people run for the same exit because each sees the same smoke. No contagion and no loss of reason is needed.
- **Selection, not influence.** Case studies are picked because someone called the event a panic, or because the authors doubted that label. Neither sample gives a base rate.
- **Definition, not behaviour.** The dispute may be about words. Define panic as fear and it is common. Define it as blind antisocial flight and it is rare.
- **Physics, not psychology.** Crush deaths come from density and layout. The best-known escape model builds panic in as an assumption and has no human data ([[helbing-2000-escape-panic]]). See [[crowd-crush]] and [[crowd-density-and-flow]].

## Real example

In Rhode Island, a fire at a nightclub called The Station killed 100 people and injured nearly 200. Official and press records were coded for everyone present. Who lived and who died followed group ties and escape route length. Close ties stopped being protective in a fire this severe [[aguirre-2011-station-fire]].

## How to use it

- **Crowd management.** Warn early and fully. Withholding information to "avoid panic" removes the time people need. See [[crowd-safety-engineering]].
- **Case analysis.** Treat the word panic in a press or survivor account as a label, not a finding. Recode it as helping, pushing, delay or exit choice.
- **Trading.** "Panic selling" is a description, not a mechanism. Check whether sellers acted on the same news, on forced liquidation or on each other. Each has different dynamics.
- **Marketing and sales.** In a product crisis or shortage, plain and prompt facts keep customers orderly better than reassurance without detail. Never manufacture scarcity fears.

## How it fails or backfires

- "People do not panic" can become complacency. Fear is real and crowding kills without panic.
- Calm, social behaviour delays exit. Waiting for family can cost lives.
- Applied to runs and hoarding, the claim misleads. Early withdrawal can be individually sensible and collectively ruinous.

## Diagnostic questions

1. What exactly did people do: help, push, wait, or choose an exit?
2. Who used the word panic, and what did they observe?
3. Did people see escape closing, feel the group was powerless, and feel alone?
4. Were warnings delayed or softened by officials who feared panic?
5. Did deaths come from density and layout at a bottleneck?
6. Is this a physical emergency or a run on a resource?
