---
id: riot-escalation
type: model-card
title: Riot escalation
branch: 8
grade: contested
sources: [stott-1998-how-conflict-escalates, reicher-1996-battle-westminster, drury-2000-new-social-identities, stott-2018-normative-dimensions-riot, tiratelli-2021-riot-patterns, bonnasse-gahot-2018-french-riots-contagion, adang-2015-project-x-haren, nassauer-2019-situational-breakdowns, castro-2022-deterrence-or-defiance, siddiqui-2025-bangladesh-repression-backfire, steinert-threlkeld-2021-state-protester-violence, onursal-2026-arrests-delay-protest, newburn-2021-urban-riot, kishi-2020-acled-summer-demonstrations, nyc-doi-2020-nypd-floyd-protests, pinckney-2016-nonviolent-discipline, stott-2020-patterns-disorder-hong-kong, ipcc-2020-thematic-study-public-order-events, stott-2008-tackling-hooliganism, gorringe-2012-facilitating-ineffective-protest, home-office-2011-disorder-overview, baudains-2013-target-choice-london-riots, newson-2018-football-warriors, drury-2020-riot-diffusion, ball-2012-representing-riots, demirel-pegg-2018-gezi-escalation]
related: [policing-legitimacy, elaborated-social-identity-model, social-identity-model-of-crowds, le-bon-group-mind, mcphail-critique, threshold-models, simple-versus-complex-contagion, feedback-loops, moral-outrage, sport-crowds, networked-protest]
status: verified
author_agent: theorist
reviewer_agent: skeptic
skeptic_twin_r6: {date: 2026-12-27, checked: "git diff HEAD: the added sentence on Gezi Park against the demirel-pegg-2018 note and the abstract opened at OpenAlex: early street policing read by the author as feeding protest, later raids and targeted arrests away from the sites with a lasting fall, counts over time and no causal model: match. In step with the ledger claim indiscriminate-policing-escalates-crowd-conflict. Grade contested unchanged. All 26 sources verified and cited, 20 units. carryback.py at score 3 read. wording_check offline cross: 0 prose hits.", verdict: pass}
last_checked: 2026-12-30
redteam_fix_r2: {date: 2026-12-30, changed: "Evidence, comparative protest study: the role of motives stated as the abstract has it, open to being overridden and not excluded"}
skeptic_redteam_r2: {date: 2026-12-30, checked: "Nassauer bullet against the note (Thesis; Key findings): breakdown of routine interaction, situations can override motives and strategies, no exclusion: match; the second Nassauer line in the card agrees", verdict: pass}
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7: every changed or added sentence compared with its note, the 17 added sources included; Portland 53% to nearly 62% with its three caveats (kishi-2020), pages 39 and 40 of the New York inquiry (nyc-doi-2020), half of recorded crimes acquisitive (home-office-2011), 465 fans (newson-2018) and 68 interviews (drury-2020) match. Both absence lines tried by grep over library/ (43 notes mention riots; no replication or meta-analysis among them is on escalation) and hold. carryback.py at score 3, the critique sections of all cited notes and the ledger claim lists read for missing items. Grade label equals the linked grade. wording_check --offline --cross: 0 prose hits.", verdict: pass}
carryback_p8: {date: 2026-12-27, added: [castro-2022-deterrence-or-defiance, siddiqui-2025-bangladesh-repression-backfire, steinert-threlkeld-2021-state-protester-violence, onursal-2026-arrests-delay-protest, newburn-2021-urban-riot, kishi-2020-acled-summer-demonstrations, nyc-doi-2020-nypd-floyd-protests, pinckney-2016-nonviolent-discipline, stott-2020-patterns-disorder-hong-kong, ipcc-2020-thematic-study-public-order-events, stott-2008-tackling-hooliganism, gorringe-2012-facilitating-ineffective-protest, home-office-2011-disorder-overview, baudains-2013-target-choice-london-riots, newson-2018-football-warriors, drury-2020-riot-diffusion, ball-2012-representing-riots], thin_lines_changed: 0, r3_twins: {date: 2026-12-27, added: [demirel-pegg-2018-gezi-escalation], thin_lines_changed: 0, changed: "boundary line on force and later turnout: the Gezi study added, which separates street policing from targeted arrests"}}
glossary:
  indiscriminate policing: Police action that treats every person in a crowd as an equal threat, whatever each person is doing.
  empowerment loop: A cycle in which one successful collective act, met by a weak response, makes the next act seem possible.
  situational breakdown: The collapse of routine interaction between police and protesters that precedes violence in micro-situational accounts.
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Opened all eight source notes; each is verified: true, including bonnasse-gahot-2018-french-riots-contagion, which passed review today. Re-fetched the abstracts of Stott and Reicher 1998, Stott et al. 2018, Tiratelli 2021, Adang and van Ham 2015 and Bonnasse-Gahot et al. 2018 on OpenAlex: the card's statements and numbers (41 interview accounts, 414 riots, 1800 to 1939) match. None is flagged retracted."
    - "Grade contested stands: the founding studies are single-event case studies from one network, no replication, meta-analysis or preregistered study exists, and the ledger claim indiscriminate-policing-escalates-crowd-conflict is contested."
    - "Le Bon is framed as superseded history. Counter-evidence (Tiratelli's limits on triggers and identity, Haren arrest profile, Nassauer, looting, no randomised tactics) is stated fairly. Four rival explanations, ten sections, usable diagnostic questions. No text close to source wording. Market bullet gives no price signal."
  fixes:
    - "Best counter-evidence: 'people with a violent profile were over-represented' overstated the Haren abstract, which says a minority of suspects matched that profile; reworded."
    - "How it fails: the claim that low-profile policing signals weakness has no source; marked as an untested risk."
---
## Claim

A crowd event turns into a riot mainly through the exchange between crowd and police: force applied to everyone unites a mixed crowd against the police, and each success then widens what the crowd will do.

## Mechanism

1. A mixed crowd gathers. Most people intend no violence. A few do.
2. A trigger occurs: a provocation, an arrest, a police advance.
3. Police read the whole crowd as dangerous and act on everyone alike.
4. People who rejected violence now share one experience: being treated as a threat. They see the police action as unfair.
5. The line between "us" and "them" is redrawn. The violent few move from the margin to the centre of the group.
6. Confrontation spreads to people who would not have joined at the start.
7. If police then seem unable to respond, the crowd feels stronger. Targets widen, for example from police lines to shops.

This is the escalation step of the [[elaborated-social-identity-model]]. It replaces the mad crowd of [[le-bon-group-mind]].

## Boundary conditions

- The card covers escalation inside one event. Spread between towns is a different process and may follow other rules.
- It needs a crowd that is mixed at the start. A crowd assembled to fight needs no police error.
- What force does to turnout on later days is a separate question, and the evidence is mixed. More protest followed force in Chile and Bangladesh ([[castro-2022-deterrence-or-defiance]], [[siddiqui-2025-bangladesh-repression-backfire]]). Across five countries the sign flipped once state violence was severe ([[steinert-threlkeld-2021-state-protester-violence]]). Across 149 countries the wait before the next protest was longer after arrests ([[onursal-2026-arrests-delay-protest]]). At Gezi Park in 2013, the author of one study reads the early street policing as feeding the protests, while later raids and targeted arrests away from the sites went with a lasting fall; the data are counts over time and cannot show cause ([[demirel-pegg-2018-gezi-escalation]]).
- The model says how a riot starts and grows. A 2021 review asks for a model that also covers endings and aftermath [[newburn-2021-urban-riot]].

## Evidence

- [[reicher-1996-battle-westminster]]: case study of a 1988 London student demonstration. It traces how students were drawn into conflict with police. One event, no numbers.
- [[stott-1998-how-conflict-escalates]]: case study of England fans at the 1990 World Cup. Police treated all fans as a threat. Fans who first rejected violence later fought police. One event, same research network.
- [[drury-2000-new-social-identities]]: participant observation at one environmental protest. Some protesters held a more radical view of themselves afterward.
- [[stott-2018-normative-dimensions-riot]]: Haringey, London, 2011. Police reports, video and 41 interview accounts. Action moved from attacks on police to looting. The authors describe an empowerment loop.
- [[tiratelli-2021-riot-patterns]]: an archive of 414 British riots, 1800 to 1939, by an author outside the network. Police intervention was a common starting point. Feedback between action and identity chained some riots together. The nearest thing to an independent large check, not a replication.
- [[nassauer-2019-situational-breakdowns]]: protests in Germany and the United States, 1960 to 2010, from a separate tradition. Violence is produced inside the event, when routine interaction between police and protesters breaks down. The abstract says that unfolding situations can override motives and strategies; it does not rule motives out.
- [[stott-2008-tackling-hooliganism]]: the counted study from the founding network. Disorder among England fans at Euro 2004 was largely absent, which the authors put down to low-key policing. No random assignment.
- [[kishi-2020-acled-summer-demonstrations]]: an event dataset, United States, summer 2020. After federal teams were deployed in Portland, the violent share of its demonstrations went from 53% to nearly 62%. The label counts clashes that police may have begun, there is no comparison city, and the counts behind the shares are not given.
- [[nyc-doi-2020-nypd-floyd-protests]]: a city inquiry into the same summer in New York. It finds that force was often used without telling lawful protesters from others, and that the scale of the police response raised tension and set off more violence (p. 40). It also puts the looting down to opportunists with no clear link to the protests (p. 39), which goes against the last step of the model.
- [[pinckney-2016-nonviolent-discipline]]: across thousands of actions in resistance campaigns, repression tended to come before movement violence. So did government concessions. The publisher promotes civil resistance, and no numbers were read.
- Hong Kong, 2019, is read two ways. A case analysis from the founding network ties the spread of disorder to police dispersal tactics [[stott-2020-patterns-disorder-hong-kong]]. The police watchdog concludes that police were answering rising violence [[ipcc-2020-thematic-study-public-order-events]]. The watchdog had no power to investigate, so it relied on what others chose to supply.

No replication, meta-analysis or preregistered study exists in the library. The ledger claim [[indiscriminate-policing-escalates-crowd-conflict]] is graded contested. This card takes the same grade.

## Best counter-evidence

- [[tiratelli-2021-riot-patterns]] concludes that triggers and identity each explain less than is usually assumed. Norms that license violence and the state's capacity for force also do work. Organised force often ended riots.
- [[adang-2015-project-x-haren]] found that arrested suspects were not a cross-section of young people. A minority matched the personality profile of people who are over-represented in collective violence. Who is in the crowd matters. Arrest data over-count people the police already know, a point pressed for the 2011 riots by members of the founding network [[ball-2012-representing-riots]]. A survey of 465 Brazilian fans points the other way: bonds with the group and a sense of threat went with reported violence, and personal maladjustment did not [[newson-2018-football-warriors]].
- [[nassauer-2019-situational-breakdowns]] says unfolding situations can override the strategies of both sides. That weakens the idea that police strategy is the main lever.
- [[gorringe-2012-facilitating-ineffective-protest]]: police in Edinburgh in 2009 opened with negotiators and often slid back to containment. The protests were small, so the case cannot test escalation. It shows that the remedy is hard to keep up.
- Looting is a hard case: personal gain is a plain motive, untested in the Haringey study. In August 2011, half of the crimes recorded by the ten main forces were acquisitive [[home-office-2011-disorder-overview]]. An outside team found that ordinary crime patterns, such as staying near home and near transport hubs, best explained where London rioters went [[baudains-2013-target-choice-london-riots]]. Interviews by another team stress excitement and a feeling of impunity beside alienation (Newburn and colleagues, recorded in the note for the book Mad Mobs and Englishmen; no source note).
- No study randomised police tactics. The founding studies share one network.

## Rival explanations

1. **Selection, not influence.** Violent people choose to attend risky events. Police respond to them. The crowd was never mixed. The Haren arrest data fit part of this.
2. **Independent people responding to the same signal.** Each person sees the same police charge or the same unguarded shop and reacts alone. No shared identity is required. Compare [[threshold-models]].
3. **Contagion by proximity.** [[bonnasse-gahot-2018-french-riots-contagion]] fits the 2005 French riots with an epidemic model using geographic closeness and deprivation. It has no police-interaction term. It covers spread between places, not escalation within one event. The founding network answers with interviews from three places in the 2011 riots, 68 people, and says that local interaction still came between the news and the action [[drury-2020-riot-diffusion]].
4. **Reverse causation.** Police turn to force because the crowd is already turning violent.

## Real example

At the 1990 World Cup in Italy, police treated England supporters as one dangerous group. Over the tournament, supporters who had rejected violence came into conflict with police [[stott-1998-how-conflict-escalates]].

## How to use it

- **Event and venue operators.** Brief security staff to act on the individuals who cause harm, not on the whole stand or queue.
- **Marketing and community management.** The same loop appears online. Blanket bans or mass deletions that hit bystanders can unite a mixed audience against the brand. Compare [[pile-ons]].
- **Markets.** Civil unrest is a risk input. The mechanism supports conditional statements only: the probability that a protest escalates is higher when force is undifferentiated and the crowd is mixed. It gives no price signal.
- **Forecasting.** Combine crowd composition, police posture and local deprivation.

## How it fails or backfires

- Treating every riot as a police error ignores planned violence and excuses offenders.
- Low-profile policing before a committed violent group may signal weakness. This is a plausible risk, not a tested finding.
- Case studies are told after the outcome is known. Escalation stories are easy to build in hindsight.

## Diagnostic questions

1. Was the crowd mixed in intent at the start, and what is the evidence?
2. Which came first on the timeline: collective violence or force against the whole crowd?
3. Did people who opposed violence early take part later, and what do they say changed?
4. Did targets widen after a moment when police could not respond?
5. Who was arrested, and do they differ from the rest of the crowd?
