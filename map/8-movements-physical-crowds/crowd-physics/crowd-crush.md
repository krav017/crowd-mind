---
id: crowd-crush
type: model-card
title: Crowd crush
branch: 8
grade: contested
sources: [helbing-2007-crowd-disasters, helbing-2012-love-parade, sieben-2023-love-parade-eyewitnesses, gu-2025-collective-oscillations, ma-2013-crowd-quakes, hillsborough-independent-panel-2012-report, de-almeida-2019-human-stampedes, haghani-2019-push-shove, liang-2024-seoul-crowd-crush, gerlach-2021-loveparade-ursachen, jones-2017-hillsborough-families, johnson-1987-who-concert, barr-2023-bethnal-green, edelmann-2026-stadium-crushes, pastor-2015-faster-is-slower, su-2024-itaewon-preventable, vanumu-2020-human-stampedes-overview, helbing-2000-escape-panic, ventre-1981-crowd-ingress, choi-2025-itaewon-bystander-cpr]
related: [crowd-density-and-flow, crowd-safety-engineering, panic-myth, collective-resilience, collective-fear, feedback-loops, le-bon-group-mind, sport-crowds, festival-crowds, pilgrimage-crowds]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-27
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 and 884960f read in full. Failed line cured and not overdrawn. The workshop report was opened again (nvlpubs.nist.gov, nbsir81-2361, 164 pages): PDF p. 90, the reprinted magazine report gives the coroner's office two causes, suffocation from compression and a mob stampede; PDF p. 70 (paper p. 10), the engineer calls asphyxia more typical than trampling. Compared with the choi-2025, pastor-2015 (95 volunteers) and haghani-2019 (114 people, no aggressive shoving, faster) notes: match. The case the-who-cincinnati-1979 agrees. Absence line now limited to causes of crush deaths and holds. Grade contested kept, capped by the two ledger claims. wording_check --offline --cross: 0 prose hits.", verdict: pass}
carryback_p8: {date: 2026-12-27, added: [gerlach-2021-loveparade-ursachen, jones-2017-hillsborough-families, johnson-1987-who-concert, barr-2023-bethnal-green, edelmann-2026-stadium-crushes, pastor-2015-faster-is-slower, su-2024-itaewon-preventable, vanumu-2020-human-stampedes-overview, helbing-2000-escape-panic], thin_lines_changed: 0, note: "claim sentence narrowed: fear or flight is usually, not at most, a late contributor, because the trigger tally in vanumu-2020 gives rumours 21% of deaths", r2_sign58: {date: 2026-12-27, added: [ventre-1981-crowd-ingress, choi-2025-itaewon-bystander-cpr], thin_lines_changed: 2, changed: "the line that no source covers the cause of death was false and is replaced by the coroner report, one expert and one hospital team, with their limits; the two door experiments now stand against each other; the no meta-analysis line limited to causes of crush deaths; grade untouched"}, r7_twins: {date: 2026-12-27, added: [], thin_lines_changed: 1, changed: "Cause-of-death bullet: the recorded causes for the 96 Hillsborough dead added; San Fermin bullet: 'from density alone' narrowed and the Duisburg waves toward the exits added; step 6 now says mostly; grade untouched"}}
skeptic_twin_r7: {date: 2026-12-27, checked: "Duisburg sentence against the court expert report, printed p. 27 (light mast, container, stairs); 96 deaths and the pathology against the 2012 panel report; step 6 follows its evidence. Contested stands. Sources, links and grade labels by script; wording_check offline: 0 prose hits", verdict: pass}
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
Most deadly crowd disasters are crushes that start when density in a confined space passes the point where people control their own movement, and fear or flight is usually a late contributor.

## Mechanism
1. More people arrive at a confined space than can leave it. Density rises. See [[crowd-density-and-flow]].
2. People at the back cannot see the front. They keep moving forward.
3. Bodies touch on all sides. Forces pass from person to person without anyone pushing on purpose.
4. Flow turns stop-and-go, then turbulent. Pressure is released in sudden bursts.
5. Someone falls. The fall opens a hole. Pressure pushes neighbours into it. Bodies pile up and wedge.
6. People are hurt by sustained pressure and in the pile. Where the sources read give a cause of death, it is mostly loss of breath under pressure (see Evidence).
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
- [[gu-2025-collective-oscillations]]: thousands of people at the San Fermin festival began to move in large orbits once they stood densely enough, with no emergency and no one leading. Similar motion appeared at the onset of Duisburg. The authors call it periodic, not turbulent, so the label is disputed and the motion is not. At Duisburg density was not the only source: by the court expert's account, some waves grew out of people heading for a light mast, a container and the stairs ([[gerlach-2021-loveparade-ursachen]], p. 27).
- [[gerlach-2021-loveparade-ursachen]]: the court expert's reconstruction of Duisburg. He names uncoordinated flow control on an unfit site as the cause. The report was never tested in a judgment.
- [[hillsborough-independent-panel-2012-report]]: an archival review traced the 96 deaths of 1989 to overcrowded fenced pens and failed crowd management. Fresh inquests ended in 2016 with a majority finding of unlawful killing, and the jury cleared supporters of any part in the danger at the turnstiles ([[jones-2017-hillsborough-families]]).
- Two cases once called stampedes were re-read from testimony. [[johnson-1987-who-concert]] found no trampling rush in Cincinnati in 1979. [[barr-2023-bethnal-green]] found norm-guided flight toward a shelter in 1943, then density and a blockage people could not see.
- Cause of death, step 6. For the 1979 Cincinnati deaths the coroner's office named suffocation from compression, as a magazine report reprinted in the federal workshop proceedings tells it. The same office also used the word stampede. In a paper printed in those proceedings a crowd engineer writes that people in crowd disasters more often die of asphyxia than of trampling ([[ventre-1981-crowd-ingress]], appendix C, PDF pp. 70 and 90; pages opened 2026-12-27). After the 2022 Seoul crush, emergency physicians said such an event can stop people's breathing ([[choi-2025-itaewon-bystander-cpr]]). Those are one press report, one expert and one hospital team. The nearest thing to a series of autopsies is the Hillsborough record: most of the 96 deaths were recorded as traumatic or crush asphyxia, though the panel doubts that all of them followed one quick course ([[hillsborough-independent-panel-2012-report]], p. 14, paras 61 to 63).
- [[edelmann-2026-stadium-crushes]]: 67 fatal stadium crushes, 1979 to 2025. Poor inflow control was the most common category. One author, fatal events only.
- [[de-almeida-2019-human-stampedes]]: a structured review of 64 publications reports a shift in the literature from panic to systemic failure.
- [[ma-2013-crowd-quakes]] is filed as a conceptual replication of the Mina finding. It supports the narrow physical claim [[dense-crowds-move-collectively-without-intent]], graded solid. It does not test what causes deaths. The library holds no meta-analysis and no large preregistered study of what causes crush deaths. The ledger claims [[crowd-crushes-come-from-density-not-panic]] and [[mass-panic-in-disasters-is-rare]] are both contested. This card cannot grade higher.

## Best counter-evidence
- The Duisburg witnesses also described people reaching the staircase and the pole at the expense of others.
- [[helbing-2012-love-parade]] keeps mass panic as a separate type of disaster.
- The review warns that the case base is narrow. Love Parade and Hillsborough dominate it.
- [[haghani-2019-push-shove]]: in an exit experiment density reached 8 to 9 persons per square metre for short periods with no harm. Density alone, without duration and confinement, does not predict a crush.
- [[pastor-2015-faster-is-slower]]: 95 volunteers told to push harder got through a door more slowly. The exit experiment in the bullet above found the reverse: 114 people who hurried more, without shoving, got out faster. How people behave at a bottleneck matters. The authors of the second study suggest that hard shoving, crowd size and the door decide which result appears.
- [[liang-2024-seoul-crowd-crush]]: a study of the 2022 Seoul crush lists escalating panic among its causes. The authors infer it from calls to the police; they measured no emotion or flight. A commentary on the same event blames complacent officials and weak prevention ([[su-2024-itaewon-preventable]]).
- [[vanumu-2020-human-stampedes-overview]]: a list of 137 incidents sorted by trigger. Rumours account for 21% of deaths, narrow passages for about 27% and overcrowding for 23%. A perceived threat starts a sizeable share. The list codes what set people moving, not what killed them.

## Rival explanations
- Panic stampede. People flee in fear and trample others. This is the popular account, in the line of [[le-bon-group-mind]]. The best-known exit model, [[helbing-2000-escape-panic]], builds panic in as an assumption; it is simulation only. See [[panic-myth]].
- Independent people responding to the same signal. Gates open, a band starts, a rumour spreads, rain begins. Thousands move at once toward one point without influencing each other. This can explain the inflow in step 1.
- Selection, not influence. Events that draw young, excited or intoxicated crowds may also be the events with poor venues and weak management. The Hillsborough panel rejects that account for its case.
- Deliberate pushing by a few. The Duisburg video analysis did not find it at the start.

## Real example
At the Love Parade in Duisburg on 24 July 2010, streams of visitors moving in opposite directions met in a confined space. Density rose, waves moved through the crowd, and people fell and were wedged. The disaster killed 21 visitors and injured more than 500; the court expert counts at least 652 ([[gerlach-2021-loveparade-ursachen]]). See [[festival-crowds]].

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
