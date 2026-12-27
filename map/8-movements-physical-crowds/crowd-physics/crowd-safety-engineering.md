---
id: crowd-safety-engineering
type: model-card
title: Crowd safety engineering
branch: 8
grade: contested
sources: [helbing-2005-self-organized-pedestrian, haghani-2023-swiss-cheese-crowd-safety, shiwakoti-2019-obstacle-near-exit, hillsborough-independent-panel-2012-report, de-almeida-2019-human-stampedes, feliciani-2023-crowd-accident-trends, chattaraj-2009-fundamental-diagram-cultures, helbing-2007-crowd-disasters, chowhan-2026-stampede-prevention-review, pretorius-2013-love-parade-modelling, zhao-2020-love-parade-simulation, gerlach-2021-loveparade-ursachen, ma-2013-crowd-quakes, edelmann-2026-stadium-crushes, jones-2017-hillsborough-families]
related: [crowd-density-and-flow, crowd-crush, panic-myth, collective-resilience, policing-legitimacy, agent-based-models, elaborated-social-identity-model, sport-crowds, festival-crowds, pilgrimage-crowds]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-27
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7: every changed or added sentence compared with its note (chowhan-2026, pretorius-2013, zhao-2020, gerlach-2021, ma-2013, edelmann-2026, jones-2017, feliciani-2023, haghani-2023). carryback.py at score 3, the critique sections of all cited notes and the sources of the ledger claim on crushes read for missing items. The two absence lines were tried by grep over library/ and hold. One slip fixed: the de-almeida-2019 bullet said the 2026 review found a few studies since, most of low quality; the chowhan-2026 note gives 13 studies from 2010 on, 3 high, 4 moderate and 6 low. Grade label equals the linked grade. wording_check --offline --cross: 0 prose hits.", verdict: minor}
carryback_p8: {date: 2026-12-27, added: [chowhan-2026-stampede-prevention-review, pretorius-2013-love-parade-modelling, zhao-2020-love-parade-simulation, gerlach-2021-loveparade-ursachen, ma-2013-crowd-quakes, edelmann-2026-stadium-crushes, jones-2017-hillsborough-families], thin_lines_changed: 1, note: "the Feliciani line narrowed to gatherings that ended in an accident, as the note says"}
glossary:
  Swiss cheese model: Safety as several imperfect layers, where an accident needs the holes in all layers to line up.
  egress route: The path people take to leave a space.
  capacity planning: Sizing routes and spaces from expected numbers and measured flow rates.
  Vision Zero: A target of no deaths or severe injuries, borrowed from road safety.
  systemic failure: Harm caused by several small faults that combine, with no single decisive error.
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "all numbers traced: 20 authors, five layers, 64 publications, 96 deaths, 1900 to 2019 (Feliciani abstract re-opened on OpenAlex)"
    - "grade contested confirmed: no outcome evaluation of any measure exists in the library, and the card cannot out-grade crowd-crushes-come-from-density-not-panic"
---
## Claim
Crowd deaths can be reduced by changing venues, schedules and management instead of trying to change the crowd, but no opened study has measured how much any single measure lowers deaths.

## Mechanism
1. Treat the crowd as a flow with a capacity. Find the narrowest points. See [[crowd-density-and-flow]].
2. Size routes and holding areas so that expected arrivals stay below what each point can pass.
3. Shape the space. Separate opposing streams, widen exits, remove dead ends and places where pressure can build.
4. Control inflow in time: tickets, schedules, staged entry, the power to close a gate upstream.
5. Monitor live. Watch for stop-and-go waves and rising density, and act before turbulence. See [[crowd-crush]].
6. Stack the layers. Regulation, planning, operational control, public preparedness and incident response each have holes. Harm needs the holes to line up.
7. Tell people what is happening. Informed crowds tend to cooperate. See [[collective-resilience]].

## Boundary conditions
- Works best where an organiser controls the site and the entry: stadiums, festivals, stations, pilgrimage routes.
- Weak for spontaneous gatherings in streets with no organiser and no gate.
- Design values measured on one population may not transfer to another.
- Depends on someone holding authority to stop inflow, and using it in time.

## Evidence
- [[helbing-2005-self-organized-pedestrian]]: video experiments in corridors, at bottlenecks and at intersections, used to calibrate simulations. The paper proposes wider egress routes, obstacles to steady flow, zigzag layouts and use of the stripes that crossing streams form. Much of this rests on simulation.
- [[helbing-2007-crowd-disasters]]: the Mina analysis fed changes to the organisation of the next Hajj, which the authors report passed safely. One season, reported by the advisers themselves, is not an outcome evaluation.
- [[haghani-2023-swiss-cheese-crowd-safety]]: twenty researchers and practitioners set out five layers and a Vision Zero target. They state there is "no panacea solution to the crowd safety problem". No new data, no test of the model. No later test is in the library (searched: every note that links it, 2026-12-27).
- [[chowhan-2026-stampede-prevention-review]]: the newest systematic review of prevention measures, searched to 2025. Only 13 studies qualified, none a randomized trial, and most outcomes were proxies such as density or evacuation time. Optimized management cut peak density by 30% to 40%, but only in simulations. Most of the reports it sought (366 of 391) could not be retrieved.
- Replays of Duisburg 2010. Two modelling teams found management strategies that prevented the crush or cut casualties in the model ([[pretorius-2013-love-parade-modelling]], [[zhao-2020-love-parade-simulation]]). The second removed the police cordons and opened one more exit. The court expert's own simulation still formed a dangerous compression with the cordons gone ([[gerlach-2021-loveparade-ursachen]]).
- [[ma-2013-crowd-quakes]]: crowd pressure worked as a warning sign in Duisburg video examined afterwards. No prospective test is in the library. See [[hypothesis-oscillation-onset-warning]].
- [[hillsborough-independent-panel-2012-report]]: the archival record of 1989 lists failures at every level, from turnstiles to pens to the perimeter fence. Earlier crushing at the ground had shown the risk.
- [[feliciani-2023-crowd-accident-trends]]: a press-based database for 1900 to 2019. Low- and middle-income countries are over-represented. Among gatherings that ended in an accident, larger crowds did not lose a larger share of people. Both fit a design account. Both are correlations, and the list says nothing about how often gatherings go wrong.
- The ledger claim [[crowd-crushes-come-from-density-not-panic]] is graded contested. This card cannot grade higher.

## Best counter-evidence
- [[de-almeida-2019-human-stampedes]]: a structured review of 64 publications found that prevention rests on crowd management and venue design, and that the effectiveness of these has not been studied. The 2026 review above kept 13 studies published from 2010 on, and rated only three of them high quality.
- [[shiwakoti-2019-obstacle-near-exit]]: the obstacle-before-exit idea began as a simulation prediction. The review finds large uncertainty about when it helps and little testing on people. Treat that fix as a hypothesis. A fair test would run matched groups through the same door with and without the obstacle, across several widths and levels of urgency, with outflow and contact pressure as preregistered outcomes.
- [[chattaraj-2009-fundamental-diagram-cultures]]: speed and density curves differ between countries, and handbook values differ from measurements.
- [[edelmann-2026-stadium-crushes]]: across 67 fatal stadium crushes, operational factors such as blocked exits predicted severity in some models and not in others. One author, low power.

## Rival explanations
- Selection, not influence. Organisers who invest in engineering are also richer, better staffed and better regulated. Their safer record may come from those traits and not from any specific design. National income did not predict how deadly a stadium crush was in [[edelmann-2026-stadium-crushes]], but that sample holds only crushes that killed.
- Independent people responding to the same signal. Calm crowds may be calm because the event, the weather and the schedule gave no reason to surge.
- Regression to the mean. Measures are adopted after a disaster. The next years would likely look better with or without them.
- Relationship, not hardware. Crowds that see staff and police as legitimate comply with direction. See [[policing-legitimacy]] and [[elaborated-social-identity-model]].

## Real example
At Hillsborough stadium in 1989, fans entered through a tunnel into two central pens that were already full. There were too few turnstiles, no count of people per pen, and a fence at the front. 96 people died. Early accounts blamed the fans. The 2012 panel traced the deaths to the ground and its management. Fresh inquests reached a finding of unlawful killing in 2016 ([[jones-2017-hillsborough-families]]). See [[sport-crowds]].

## How to use it
- Events and retail launches: plan the queue before the promotion. Name the person who can stop entry. Rehearse the stop.
- Marketing: demand created by a real offer must be matched by capacity. Timed slots and honest stock counts protect customers and the brand.
- Trading: no direct use. Layered defence transfers to risk controls as analogy only.

## How it fails or backfires
- A stop order nobody can hold is no stop. At Duisburg both entries were ordered shut at 15:53 and 15:55. They were reopened after 4 and 7 minutes under pressure from the waiting crowd. The fatal pile formed at 16:45 to 16:49 ([[gerlach-2021-loveparade-ursachen]]).
- A barrier that orders a queue on a normal day becomes a trap on a bad one. The perimeter fence at Hillsborough is the case.
- An obstacle near an exit may narrow it and add risk.
- Stressing public preparedness can move blame from organisers to the crowd.
- Treating people as particles leads managers to withhold information that the crowd would act on well.

## Diagnostic questions
1. Who has the authority to stop inflow, and how long does the order take to reach the gate?
2. Which measures here were tested on people, and which come from a model?
3. Were capacity figures measured on this kind of crowd?
4. If this layer fails, which layer catches the failure?
5. Have near misses happened at this site before, and what changed after them?
