---
id: elaborated-social-identity-model
type: model-card
title: Elaborated social identity model (ESIM)
branch: 1
grade: contested
sources: [reicher-1996-battle-westminster, stott-1998-how-conflict-escalates, drury-2000-new-social-identities, stott-2008-tackling-hooliganism, stott-2018-normative-dimensions-riot, nassauer-2019-situational-breakdowns, tiratelli-2021-riot-patterns, gorringe-2012-facilitating-ineffective-protest, stott-2020-patterns-disorder-hong-kong, ipcc-2020-thematic-study-public-order-events, stott-2025-columbus-dialogue-policing, castro-2022-deterrence-or-defiance, steinert-threlkeld-2021-state-protester-violence, siddiqui-2025-bangladesh-repression-backfire, adang-2015-project-x-haren, drury-2020-riot-diffusion, onursal-2026-arrests-delay-protest, demirel-pegg-2018-gezi-escalation]
related: [social-identity-model-of-crowds, self-categorization-theory, riot-escalation, policing-legitimacy, mcphail-critique, feedback-loops, sport-crowds, networked-protest]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-30
redteam_fix_r2: {date: 2026-12-30, changed: "Best counter-evidence, Euro 2004 bullet: the evaluators' part in designing the policing is given as not confirmed, with the shared guideline papers and the Home Office funding that the stott-2008 note records (abstract re-opened at OpenAlex); grade untouched"}
skeptic_redteam_r2: {date: 2026-12-30, checked: "Euro 2004 bullet against the stott-2008 note (Replication and critique), the OpenAlex abstract of 10.1037/a0013419 (silent on design) and its Crossref funder list (two funders, the Home Office one of them). The Evidence, absence and grade lines beside it are not stale", verdict: pass}
r6t_p8: {date: 2026-12-27, changed: "Evidence, outside-studies bullet: the count of studies dropped and the Gezi event-count study added with its limits; Best counter-evidence: the 149-country arrest study added, abstract only; grade paragraph: the search line gives no note count, since the count moves with the dependents sections; grade untouched"}
skeptic_r6t_p8: {date: 2026-12-27, checked: "git diff HEAD read. Gezi sentences against the demirel-pegg-2018 note (Method, Key findings, Replication and critique) and the author manuscript re-opened at the IU repository: 1,416 hand-coded events from one newspaper, the policing phase read by the author as backlash, decline once targeted arrests began, no model: match. Arrest bullet against the OpenAlex abstract of 10.1177/07388942261472915: survival analysis, 149 countries, 1991 to 2020, longer wait after arrests, strongest when demands challenge the government's hold on power, no effect size: match, and abstract-only is stated. Both new sources are verified and in sources. riot-escalation does set these studies side by side. Search line rerun on 2026-12-28 UTC: library grep for elaborated social identity and ESIM gives 10 notes, none typed replication, meta-analysis or large-preregistered; none of the 18 card sources is so typed either. Both ledger labels (contested) match. Lead cured: no count left. wording_check --offline --cross: 0 prose hits; own 7-word run test against both abstracts and the manuscript: 0.", verdict: pass}
skeptic_recheck_p8: {date: 2026-12-26, checked: "git diff ebc3b01: one body sentence changed (grade paragraph, the absence line scoped from exists to the library). Search rerun today: library grep for elaborated social identity and ESIM gives 14 notes (10 primary studies, 2 theory, 1 review, 1 book), none typed replication, meta-analysis or large-preregistered, and none records a preregistered test (drury-2000 says none was found); the three card sources outside that grep (nassauer-2019, tiratelli-2021, gorringe-2012) are a book and two primary studies. No note contradicts the line. Both ledger labels (contested) match today. wording_check --offline --cross --paths: 0 prose hits in this file.", fix: "The absence line did not end with its search; the search bracket was added in the body from my own rerun. No claim changed.", verdict: minor}
glossary:
  indiscriminate policing: "Treating every member of a crowd as dangerous, whatever each person is doing."
  empowerment: "The sense, built by acting together with success, that the group can enforce its own view of what is right."
  self-policing: "Crowd members restraining or isolating those who seek conflict."
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "each cited source note opened; abstracts of the load-bearing sources re-fetched at OpenAlex; numbers traced; grade checked against the ledger claims"
theorist_fix_p8:
  date: '2026-12-20'
  agent: theorist
  triage:
  - 'absence-triage-T3: T3-10 (A3325)'
  opened:
  - 'Library grep for elaborated social identity and ESIM, 2026-12-20: 14 notes, none typed replication, meta-analysis or large-preregistered.'
  changes:
  - 'Grade paragraph: the universal "exists" scoped to the library. Grade unchanged.'
  run_check: 'Wording-only scope change; no sentence taken from a source.'
  status_change: 'verified to draft, reviewer_agent cleared; needs the skeptic recheck.'
carryback_p8: {date: 2026-12-26, added: [stott-2020-patterns-disorder-hong-kong, ipcc-2020-thematic-study-public-order-events, stott-2025-columbus-dialogue-policing, castro-2022-deterrence-or-defiance, steinert-threlkeld-2021-state-protester-violence, siddiqui-2025-bangladesh-repression-backfire, adang-2015-project-x-haren], thin_lines_changed: 0, twins_14: {date: 2026-12-27, added: [], thin_lines_changed: 1, changed: "Gorringe bullet given its size limit and the tie to Stott"}, r7_twins: {date: 2026-12-27, added: [drury-2020-riot-diffusion], thin_lines_changed: 0, changed: "Evidence, later-studies bullet: the network's interviews on the spread of the 2011 riots added; no new independent unit; grade untouched"}}
skeptic_twin_r7: {date: 2026-12-27, checked: "Changed bullet against the abstract of drury-2020 (68 interviews, three places, opened at OpenAlex) and its note; step 7 and the same-network wording hold. Units recomputed 10 to 9; contested stands. Sources, links and grade labels by script; wording_check offline: 0 prose hits", verdict: pass}
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 against the seven added notes and the reworded Gorringe bullet: stott-2020, ipcc-2020, stott-2025 (more than sixty events, three of five authors with the police department), castro-2022 (crowd control the only exposure that moved both attitudes), steinert-threlkeld-2021 (five countries, sign flips at severe violence), siddiqui-2025 (preprint, break date), adang-2015, gorringe-2012 (about 40 people at the largest counted protest, first two authors have published with Stott). All match; the twin line is cured. Thin line re-run: the notes that name the model include none typed replication, meta-analysis or large-preregistered. carryback.py at min-score 5: only postmes-1998 is left, which tests anonymity and not escalation. Grade contested unchanged. Fixes in place: the sentence that all the studies above come from one network now leaves out the official study named in the same bullet; a pointer to the card that carries the arrest evidence was added. wording_check: 0 prose hits.", verdict: minor}
---
## Claim
Crowd conflict develops through interaction between groups: when a powerful out-group, usually police, treats a mixed crowd as one dangerous mass, crowd members come to see themselves as one group opposed to it, and conflict spreads.

## Mechanism
1. A crowd starts mixed. Most members see themselves as peaceful. A few seek conflict.
2. Police see the whole crowd as a threat.
3. Police have the power to act on that view. They contain, charge or disperse everyone.
4. Members who came peacefully now share a fate with the few. They see the police action as illegitimate.
5. A wider "us" forms. Those who seek conflict gain influence inside it.
6. Resistance comes to seem legitimate to people who had rejected it.
7. Acting together with success builds empowerment. Each success makes the next act more likely.
8. Identity is an outcome as well as an input. Some participants leave with a changed view of themselves.

Reverse path: targeted, low-profile policing keeps the peaceful norm, and the crowd isolates the few.

## Boundary conditions
- It needs an out-group with power to impose its view of the crowd.
- It needs a crowd that is mixed at the start. A crowd that arrives united in violent intent is outside the model.
- It covers escalation. It says little on how riots end.
- Composition still matters. See [[social-identity-model-of-crowds]] on the violence-prone minority.

## Evidence
- [[reicher-1996-battle-westminster]]: case study of a student demonstration in London in November 1988. Categories were remade during the exchange with police. It generates hypotheses and does not test them.
- [[stott-1998-how-conflict-escalates]]: case study of England supporters at the 1990 World Cup. Police treated all fans as a threat. Fans who had first rejected violence came into conflict with police.
- [[drury-2000-new-social-identities]]: participant observation at one environmental protest. Some participants showed a radicalized self-concept afterwards.
- [[stott-2008-tackling-hooliganism]]: structured observation and a fan survey at Euro 2004. Disorder among England fans was largely absent under non-paramilitary policing. No numbers are in the abstract. Policing style was not randomly assigned.
- [[stott-2018-normative-dimensions-riot]]: Haringey, 2011, 41 interviews. Targets moved from police to looting. Empowerment is described as a feedback loop.
- Later studies from the same network extend the account. [[drury-2020-riot-diffusion]]: 68 interviews in three places hit by the 2011 riots. Some people joined because they saw the earlier rioters as their own side, others because the police had looked beatable, which is step 7 carried from place to place. The fit was made after the event. [[stott-2020-patterns-disorder-hong-kong]]: in Hong Kong in 2019, protest spread and changed form after police used dispersal tactics; the official study [[ipcc-2020-thematic-study-public-order-events]] gives the opposite reading. [[stott-2025-columbus-dialogue-policing]]: an ethnography of a dialogue-led unit in one United States city across more than sixty events. Three of its five authors are listed with that police department, and the abstract gives no counted outcomes.

All of these, apart from the official study, come from one research network. Independent work:
- [[nassauer-2019-situational-breakdowns]]: protests in Germany and the United States, 1960 to 2010. Violence is produced inside the event when routine interaction breaks down.
- [[tiratelli-2021-riot-patterns]]: 414 British riots, 1800 to 1939. Riots often began with a provocation or a police intervention.
- Outside quantitative studies bear on the step from police force to more protest. None was designed as a test of this model, and all are observational. [[castro-2022-deterrence-or-defiance]], Chile 2019: tear gas and water cannon, the tactics that hit a whole crowd, went with more protest over longer windows, and in the survey arm they were the only exposure that raised both perceived police abuse and the view that protest is justified. Beatings and arrests did not shift attitudes. [[steinert-threlkeld-2021-state-protester-violence]], five countries, from posted images: light state violence went with larger next-day protest and severe violence with smaller. [[siddiqui-2025-bangladesh-repression-backfire]], a preprint on Bangladesh in 2024: deaths were followed by more protest events even in the most lethal phase, a result that depends on the break date chosen. [[demirel-pegg-2018-gezi-escalation]], Turkey 2013, 1,416 events coded by hand from one newspaper: in the first three weeks, counts of protest and of repression moved together. The repression then was street policing with crowd tools such as tear gas and water cannon, and the author reads it as drawing more people in. Protest fell and stayed down once the state added raids on organisers away from the protest sites. The paper plots daily counts and fits no model, and the decline also follows the forced clearing of the park. Arrests are a separate tool from force against a whole crowd; the cross-country study of arrests is under Best counter-evidence, and [[riot-escalation]] sets these studies side by side.

No replication, meta-analysis or preregistered study is in the library (searched: skeptic, 2026-12-26, and again on 2026-12-28, library grep for elaborated social identity and ESIM; no note that matches is typed replication, meta-analysis or large-preregistered). The ledger grades [[indiscriminate-policing-escalates-crowd-conflict]] and [[crowds-follow-shared-identity-and-norms]] as contested.

## Best counter-evidence
- [[nassauer-2019-situational-breakdowns]] says unfolding situations can override the strategies of both sides. That cuts against police strategy as the main lever.
- [[tiratelli-2021-riot-patterns]] concludes that identity and triggers explain less than assumed. Organised state force often ended riots.
- [[gorringe-2012-facilitating-ineffective-protest]]: in Edinburgh in 2009, a force committed to facilitation often fell back on containment. The remedy is fragile. It was one operation over several days with small protests, about 40 people at the largest one counted, so it cannot test escalation; two of its authors have also published with Stott.
- Whether the Euro 2004 evaluators helped design the policing is not confirmed: the abstract is silent and the full text was not opened. What the note does record is that they were not neutral. Stott and Adang are co-authors of both guideline papers of this approach, the 2007 paper uses Euro 2004 as an example, and the UK Home Office is one of the study's two listed funders. So the evaluation is by advocates of the model ([[stott-2008-tackling-hooliganism]], Replication and critique).
- [[adang-2015-project-x-haren]]: a Dutch riot. Groups formed on the spot, which fits the model. Arrested suspects were not a cross-section: a minority matched a profile that is over-represented in collective violence. Who is in the crowd matters alongside context. The first author has co-written with the network, and arrests over-sample the most visible offenders.
- Severity may reverse the sign. In the five-country image study above, severe state violence went with smaller next-day protest. The model's own cases are mostly light to moderate force.
- Arrests may deter. A survival analysis of 149 countries from 1991 to 2020 found that the wait before the next protest was longer after arrests, most of all when the protesters' demands put the government's place in power at risk. Only the abstract was read; it gives no effect size, and the outcome is the gap between protest events, not what a crowd does on the day. [[onursal-2026-arrests-delay-protest]] The Gezi study above fits it for one kind of arrest: raids away from the protest sites went with decline, while arrests made on site are counted there as street policing.
- Looting is a hard case. Personal gain is a rival motive, and the Haringey abstract reports no test against it.
- Interviews are retrospective. Blaming the police also excuses the speaker.

## Rival explanations
- Predisposition: violent individuals choose events where conflict is likely, and they do the violence.
- Selection, not influence: police deploy heavy tactics where they expect trouble. Heavy policing and disorder then go together without one causing the other.
- Independent people responding to the same signal: a baton charge gives each person present a private reason to resist or flee. No shared identity is needed for many to react alike.
- Thresholds: people join once enough others have. See [[threshold-models]].

## Real example
England fans at two tournaments. In Italy in 1990, police treated all fans as a threat, and conflict spread to fans who had rejected it. In Portugal in 2004, policing in the match cities was low-profile, disorder among England fans was largely absent, and violent fans were pushed to the margin. See [[stott-1998-how-conflict-escalates]] and [[stott-2008-tackling-hooliganism]]. The events differ in more than policing, so the contrast illustrates and does not prove.

## How to use it
- Event management and moderation: act on what individuals do. Blanket sanctions can unite a community against the moderator. See [[pile-ons]].
- Marketing: a firm that treats all complaining customers as hostile can turn a mixed group into a hostile bloc.
- Forecasting: a powerful actor treating a mixed group as uniform raises the probability of escalation. See [[riot-escalation]] and [[policing-legitimacy]].
- Trading: when authorities or brokers restrict a whole class of retail traders, a mixed group may harden into "us against them". This is not a price forecast. See [[meme-stocks]].

## How it fails or backfires
- Used as blame, it ignores composition and prior intent.
- Facilitation adopted on paper and dropped under pressure.
- Targeting needs good information on who is doing what.
- Any escalation can be retold afterwards as illegitimate out-group action.

## Diagnostic questions
1. Was the crowd mixed in intent at the start?
2. Did the powerful party treat everyone the same, whatever each was doing?
3. Did previously peaceful members change what they called legitimate, and when?
4. Did the crowd restrain its own militants before the intervention?
5. Were tactics chosen because trouble was already expected?
6. What ended the event?
