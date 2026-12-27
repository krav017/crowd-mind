---
id: crowd-density-and-flow
type: model-card
title: Crowd density and flow
branch: 8
grade: contested
sources: [seyfried-2005-fundamental-diagram, chattaraj-2009-fundamental-diagram-cultures, fruin-1971-pedestrian-planning, helbing-2007-crowd-disasters, gu-2025-collective-oscillations, haghani-2019-push-shove, garcimartin-2014-faster-is-slower, pastor-2015-faster-is-slower, templeton-2018-walking-together, ma-2013-crowd-quakes, helbing-2012-love-parade, sieben-2023-love-parade-eyewitnesses, helbing-2000-escape-panic]
related: [crowd-crush, crowd-safety-engineering, panic-myth, collective-resilience, agent-based-models, feedback-loops, pilgrimage-crowds, festival-crowds, sport-crowds, social-identity-model-of-crowds]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-27
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7: every changed or added sentence compared with its note (helbing-2012, sieben-2023, helbing-2000, ma-2013, chattaraj-2009, gu-2025). The two known red-team lines are cured: luggage is dropped and the counterflow sentence is marked as an inference. The conflict over faster-is-slower (garcimartin-2014 and pastor-2015 against haghani-2019) is stated on both sides. carryback.py at score 3 and the critique sections of all cited notes read for missing items. Grade label equals the linked grade. wording_check --offline --cross: 0 prose hits.", verdict: pass}
carryback_p8: {date: 2026-12-27, added: [helbing-2012-love-parade, sieben-2023-love-parade-eyewitnesses, helbing-2000-escape-panic], thin_lines_changed: 0, note: "red-team C2 minor finding fixed from the ma-2013 and chattaraj-2009 notes: luggage dropped, the counterflow sentence marked as an inference"}
skeptic_recheck_p8: {date: 2026-12-26, checked: "git diff ebc3b01: the Mina bullet in Evidence changed, one source added. Compared with the ma-2013-crowd-quakes note (verified, typed replication; Thesis, Key findings, Replication and critique): video from just before the 2010 Love Parade disaster, a congested counterflow, turbulent features in velocities and flow field, crowd pressure as a warning indicator, a team with no author in common with the Mina study, and the dispute recorded from gu-2025 over periodic or turbulent motion. Two events and two teams is what the note supports; the dispute is stated. Grade contested unchanged. Grade labels beside links equal the linked grades (validate.py: no label warning). wording_check --offline --cross: 0 prose hits.", verdict: pass}
glossary:
  density: Number of people per square metre of floor.
  flow: Number of people passing a line per metre of width per second.
  fundamental diagram: The curve that links walking speed or flow to density.
  headway: The free length a walker needs ahead in order to keep moving.
  bottleneck: The narrowest point on a route, which sets the capacity of the whole route.
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "removed 'toward the Jamarat bridge' from the real example: not in the cited note or the opened abstract of helbing-2007-crowd-disasters"
    - "added pastor-2015-faster-is-slower to the faster-is-slower sentence and to sources, so the support side is stated fairly"
    - "grade contested confirmed: the two single-file studies share an author and a lab, and the curve did not transfer"
theorist_fix_p8:
  date: '2026-12-20'
  agent: theorist
  triage:
  - 'absence-triage-T1: X0181 (downstream)'
  opened:
  - 'https://api.openalex.org/works/doi:10.1088/1742-5468/2013/02/p02028 (200): Ma abstract.'
  - Note ma-2013-crowd-quakes read, including the dispute over periodic or turbulent motion.
  changes:
  - 'Evidence, Mina bullet: "This is one event" replaced. A second team measured a second event (Love Parade 2010) and found turbulent features and a usable pressure indicator; the periodic-or-turbulent dispute is stated.'
  run_check: 'Copied-run check, new sentences, lower-case letter-and-digit tokens, 7 words, against every abstract or text listed under opened: no shared run.'
  status_change: verified to draft, reviewer_agent cleared; needs the skeptic recheck.
  sources_added:
  - ma-2013-crowd-quakes
---
## Claim
As a crowd gets denser, each person walks slower, so the number of people a route can carry first rises with density and then falls, but the exact curve differs between populations and settings.

## Mechanism
1. A walker needs free space ahead to take a step. The faster the walk, the longer the space needed.
2. As density rises, that space shrinks. Each person slows down.
3. Flow is density multiplied by speed. At low density, adding people adds flow. Past some point, the loss of speed outweighs the added people, and flow drops.
4. The narrowest point of a route sets its capacity. When inflow is higher than what the bottleneck can pass, a queue forms and density upstream climbs.
5. Dense flow changes state. It goes from smooth to stop-and-go waves, and at extreme density to irregular, turbulent motion. See [[crowd-crush]].
6. The loop feeds itself: less speed, less outflow, more density. See [[feedback-loops]].

## Boundary conditions
- The relation is cleanest for one-way flow on a simple path. That counterflow, crossings and standing people change the curve is an inference. The nearest evidence is one event: a jammed counterflow with people standing still came just before the Duisburg crush ([[ma-2013-crowd-quakes]]).
- The curve is not universal. Culture, body size, age and instructions may all shift it. The two-country comparison could not tell these apart ([[chattaraj-2009-fundamental-diagram-cultures]]).
- At the highest densities contact forces move people, and the walking model stops applying.

## Evidence
- History: [[fruin-1971-pedestrian-planning]] is the founding handbook of capacity design. Only its catalogue record was checked, so no figure from it is used.
- [[seyfried-2005-fundamental-diagram]]: a laboratory experiment with people walking in single file. Speed was linear in the inverse of density. The single-file curve matched earlier curves for movement in a plane between 1 and 5 persons per square metre.
- [[helbing-2007-crowd-disasters]]: video of the 2006 Mina disaster showed two sudden transitions, from smooth to stop-and-go flow and then to turbulent flow. A second team measured a second event: video taken just before the 2010 Love Parade disaster showed turbulent features in a jammed counterflow, and crowd pressure worked as a warning indicator ([[ma-2013-crowd-quakes]]). The Mina team read Duisburg the same way ([[helbing-2012-love-parade]]), and witnesses there described falls and sideways waves ([[sieben-2023-love-parade-eyewitnesses]]). So the pattern rests on two events and two measuring teams. Whether the Love Parade motion was turbulent or periodic is disputed: [[gu-2025-collective-oscillations]] calls it periodic.
- [[gu-2025-collective-oscillations]]: thousands of packed people at the San Fermin festival began to swing in large slow orbits with no leader. A different lab, and no emergency.
- [[templeton-2018-walking-together]]: 280 tracked trajectories. A group primed to share an identity walked slower and closer together than an ordinary crowd.
- No meta-analysis or large preregistered study is in the library. The related ledger claim, [[crowd-crushes-come-from-density-not-panic]], is graded contested. This card takes the same grade.

## Best counter-evidence
- [[chattaraj-2009-fundamental-diagram-cultures]] repeated the single-file design in India. Speed there depended less on density than in the German data, and a statistical test confirmed the difference. Textbook and measured values also disagreed. The study shares an author with the original: the method replicated, the curve did not transfer.
- [[haghani-2019-push-shove]]: 114 people left a room through doors 60 to 120 cm wide. Density behind the door reached 8 to 9 persons per square metre for short periods, and more rush still gave faster exit. This conflicts with [[garcimartin-2014-faster-is-slower]], where harder pushing by students slowed the exit, as the same group found again in [[pastor-2015-faster-is-slower]]. The idea began as a simulation, [[helbing-2000-escape-panic]]. A Chinese team's test with mice at a corner exit found no clear slowing (recorded in the Pastor note; no source note). So no single density number marks the point where flow breaks down.

## Rival explanations
- Independent people responding to the same signal. A slow crowd may be slow because everyone is watching the same stage, sign or closed gate. Density is then a result, not a cause.
- Selection, not influence. Dense places attract slow walkers: families, tourists, older people, people with bags. The speed gap between dense and sparse areas may reflect who is there.
- Psychology, not physics. Shared identity changes spacing and speed by choice. See [[social-identity-model-of-crowds]].

## Real example
At Mina in January 2006, pilgrims moved in a very dense stream. Video analysed afterwards shows the flow turning from smooth to stop-and-go and then to turbulent before people fell. See [[pilgrimage-crowds]].

## How to use it
- Venue and event planning: find the narrowest point on each route. Compare expected arrivals per minute with what it can pass. Measure local crowds instead of importing a handbook curve.
- Marketing and sales: a queue is real social proof, but a packed shop converts worse when people cannot reach shelves or tills. Meter entry so that people can still move.
- Trading: analogy only. Exits in thin markets have a capacity. The card supplies no market evidence.

## How it fails or backfires
- Using one curve for every population gives false comfort or false alarm.
- Average density hides local peaks. Danger sits in the densest few square metres.
- Widening one point moves the queue to the next narrow point.
- Physics alone misses groups that refuse to split.

## Diagnostic questions
1. Where is the narrowest point, and how many people per minute arrive at it?
2. Is flow one-way, or are streams meeting head on or crossing?
3. Is movement smooth, stop-and-go, or are people being moved without stepping?
4. Was the capacity figure measured on this kind of crowd or copied from a handbook?
5. Who is in the crowd, and would they walk slowly even with room?
