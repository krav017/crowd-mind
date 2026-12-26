---
id: crowd-crush
type: model-card
title: Crowd crush
branch: 8
grade: contested
sources: [helbing-2007-crowd-disasters, helbing-2012-love-parade, sieben-2023-love-parade-eyewitnesses, gu-2025-collective-oscillations, ma-2013-crowd-quakes, hillsborough-independent-panel-2012-report, de-almeida-2019-human-stampedes, haghani-2019-push-shove, liang-2024-seoul-crowd-crush]
related: [crowd-density-and-flow, crowd-safety-engineering, panic-myth, collective-resilience, collective-fear, feedback-loops, le-bon-group-mind, sport-crowds, festival-crowds, pilgrimage-crowds]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-26
skeptic_recheck_p8: {date: 2026-12-26, checked: "git diff ebc3b01: one body sentence changed (Evidence, grade bullet): the universal about meta-analyses and large preregistered studies is scoped to the library. Search rerun today: library notes that mention a crowd crush, crowd disaster, crowd quake, crowd turbulence, stampede or pedestrians and are typed meta-analysis, large-preregistered or replication: one note, ma-2013-crowd-quakes (replication), already cited in the same bullet. The line holds. Ledger labels match (dense-crowds-move-collectively-without-intent solid; crowd-crushes-come-from-density-not-panic and mass-panic-in-disasters-is-rare contested). wording_check --offline --cross: 0 prose hits.", verdict: pass}
glossary:
  crowd crush: Death or injury caused by pressure inside a packed crowd, not by people running over others.
  crowd turbulence: Irregular, involuntary mass motion in a very dense crowd, also called a crowd quake.
  stop-and-go flow: Dense flow that moves in waves, with people halting and starting in turn.
  crowd pressure: A warning measure built from local density and the variation of velocity.
  stampede: Press word for a crush that wrongly implies people fleeing and trampling.
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "corrected 'None of these is a replication': ma-2013-crowd-quakes is filed as a conceptual replication, which supports only the narrow physical claim dense-crowds-move-collectively-without-intent (solid)"
    - "replaced the uncited mention of the 2024 Seoul study with a link to liang-2024-seoul-crowd-crush, now a verified note, and added it to sources"
    - "real example: removed 'on one ramp', not traceable to an opened page; kept counterflow, which ma-2013-crowd-quakes reports"
    - "grade contested confirmed: the card cannot out-grade crowd-crushes-come-from-density-not-panic"
theorist_fix_p8:
  date: '2026-12-20'
  agent: theorist
  triage:
  - 'absence-triage-T3: T3-10 (A3603)'
  opened:
  - 'Library grep for crowd crush, crowd disaster, stampede and crowd quake, 2026-12-20: among the hits, five reviews and one replication (ma-2013-crowd-quakes, already cited); none typed meta-analysis or large-preregistered.'
  changes:
  - 'Evidence, grade bullet: the universal "exists" scoped to the library. Grade unchanged.'
  run_check: 'Wording-only scope change; no sentence taken from a source.'
  status_change: 'verified to draft, reviewer_agent cleared; needs the skeptic recheck.'
---
## Claim
Most deadly crowd disasters are crushes that start when density in a confined space passes the point where people control their own movement, and fear or flight is at most a late contributor.

## Mechanism
1. More people arrive at a confined space than can leave it. Density rises. See [[crowd-density-and-flow]].
2. People at the back cannot see the front. They keep moving forward.
3. Bodies touch on all sides. Forces pass from person to person without anyone pushing on purpose.
4. Flow turns stop-and-go, then turbulent. Pressure is released in sudden bursts.
5. Someone falls. The fall opens a hole. Pressure pushes neighbours into it. Bodies pile up and wedge.
6. People are hurt by sustained pressure and in the pile. No source read covers the medical cause of death, so none is stated.
7. Fear arrives when people grasp the danger. It responds to the crush, though some people then fight for the few exits.

## Boundary conditions
- Needs confinement: walls, fences, a tunnel, a ramp or a slope. Open ground lets pressure escape.
- Needs inflow that nobody can stop or that nobody is watching.
- High density held briefly and released does not by itself injure people.
- Flight from a real or imagined threat may still start some surges.

## Evidence
- [[helbing-2007-crowd-disasters]]: video of the Mina disaster of 12 January 2006. Flow went from smooth to stop-and-go to turbulent. Pressure bursts displaced people, who fell.
- [[helbing-2012-love-parade]]: videos and planning documents from Duisburg, 24 July 2010. People fell in a domino effect during crowd turbulence. Same first author as the Mina study, so the two count once.
- [[ma-2013-crowd-quakes]]: a different lab measured velocities in video from just before the Duisburg crush. It found turbulence in a jammed counterflow and no deliberate pushing at the start.
- [[sieben-2023-love-parade-eyewitnesses]]: 136 police witness statements sampled from about 900. Witnesses described falls, sideways waves and strong fear, and rejected the idea of mass panic. Helping was named most often.
- [[gu-2025-collective-oscillations]]: thousands of people at the San Fermin festival began to move in large orbits from density alone, with no emergency. Similar motion appeared at the onset of Duisburg.
- [[hillsborough-independent-panel-2012-report]]: an archival review traced the 96 deaths of 1989 to overcrowded fenced pens and failed crowd management.
- [[de-almeida-2019-human-stampedes]]: a structured review of 64 publications reports a shift in the literature from panic to systemic failure.
- [[ma-2013-crowd-quakes]] is filed as a conceptual replication of the Mina finding. It supports the narrow physical claim [[dense-crowds-move-collectively-without-intent]], graded solid. It does not test what causes deaths. No meta-analysis or large preregistered study is in the library. The ledger claims [[crowd-crushes-come-from-density-not-panic]] and [[mass-panic-in-disasters-is-rare]] are both contested. This card cannot grade higher.

## Best counter-evidence
- The Duisburg witnesses also described people reaching the staircase and the pole at the expense of others.
- [[helbing-2012-love-parade]] keeps mass panic as a separate type of disaster.
- The review warns that the case base is narrow. Love Parade and Hillsborough dominate it.
- [[haghani-2019-push-shove]]: in an exit experiment density reached 8 to 9 persons per square metre for short periods with no harm. Density alone, without duration and confinement, does not predict a crush.
- [[liang-2024-seoul-crowd-crush]]: a study of the 2022 Seoul crush lists escalating panic among its causes.

## Rival explanations
- Panic stampede. People flee in fear and trample others. This is the popular account, in the line of [[le-bon-group-mind]]. See [[panic-myth]].
- Independent people responding to the same signal. Gates open, a band starts, a rumour spreads, rain begins. Thousands move at once toward one point without influencing each other. This can explain the inflow in step 1.
- Selection, not influence. Events that draw young, excited or intoxicated crowds may also be the events with poor venues and weak management. The Hillsborough panel rejects that account for its case.
- Deliberate pushing by a few. The Duisburg video analysis did not find it at the start.

## Real example
At the Love Parade in Duisburg on 24 July 2010, streams of visitors moving in opposite directions met in a confined space. Density rose, waves moved through the crowd, and people fell and were wedged. The disaster killed 21 visitors and injured more than 500. See [[festival-crowds]].

## How to use it
- Event operations: watch flow, not mood. Stop-and-go waves are the warning. Stop inflow upstream first.
- Marketing and sales: scarcity launches, doorbuster sales and free giveaways create step 1 by design. Use timed entry, ticketed queues or online allocation.
- Communication: tell people at the back what is happening at the front. They cannot see it.
- Trading: analogy only. This card gives no market evidence.

## How it fails or backfires
- A single density threshold breeds false confidence below it.
- Calling the event a stampede shifts blame to victims and hides the design failure.
- Ignoring behaviour misses the late competition for exits.

## Diagnostic questions
1. Could people at the back see or hear what was happening at the front?
2. Was the space confined, and who could have stopped the inflow?
3. Did the flow show waves or involuntary motion before anyone fell?
4. Did people fall and pile up in one place, or were they hurt while running over a distance?
5. When did fear begin: before the pressure or after it?
6. Who first used the words panic or stampede, and what evidence did they have?
