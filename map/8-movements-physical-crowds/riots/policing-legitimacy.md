---
id: policing-legitimacy
type: model-card
title: Policing legitimacy
branch: 8
grade: contested
sources: [sunshine-2003-procedural-justice-legitimacy, mazerolle-2013-procedural-justice-review, nagin-2017-procedural-justice-compliance, stott-2008-tackling-hooliganism, reicher-2004-integrated-approach, reicher-2007-knowledge-based-policing, gorringe-2012-facilitating-ineffective-protest, castro-2022-deterrence-or-defiance, steinert-threlkeld-2021-state-protester-violence, siddiqui-2025-bangladesh-repression-backfire, stott-2025-columbus-dialogue-policing, stott-1998-how-conflict-escalates, reicher-1996-battle-westminster, nassauer-2019-situational-breakdowns, adang-2015-project-x-haren, ipcc-2020-thematic-study-public-order-events]
related: [riot-escalation, elaborated-social-identity-model, social-identity-model-of-crowds, obedience-to-authority, engaged-followership, source-credibility, descriptive-and-injunctive-norms, ingroup-and-outgroup, sport-crowds, crowd-safety-engineering]
status: verified
author_agent: theorist
reviewer_agent: skeptic
skeptic_twin_r6: {date: 2026-12-27, checked: "git diff HEAD: the added sentence against the castro-2022 note (preprint, pages 22 to 25) and the abstract opened at OpenAlex: all four police tactics, targeted ones included, were followed within days by more protest in the same municipality: match. In step with the ledger claim indiscriminate-policing-escalates-crowd-conflict. Grade contested unchanged. All 15 sources verified and cited, 11 units. carryback.py at score 3 read. wording_check offline cross: 0 prose hits.", verdict: pass}
last_checked: 2026-12-27
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7: every changed or added sentence compared with its note, the eight added sources included; the survey arm of castro-2022 (pages 31 to 33, print December 2025) and the Scottish trial, the panel study and the Chicago study with its correction match the mazerolle-2013, sunshine-2003 and nagin-2017 notes that record them. The red-team line on no independent test is cured: step 5 now names the outside tests and only steps 6 and 7 are said to lack one, which a grep over library/ for self-policing confirms. carryback.py at score 3, critique sections and the ledger claim lists read for missing items. Grade label equals the linked grade. wording_check --offline --cross: 0 prose hits.", verdict: pass}
carryback_p8: {date: 2026-12-27, added: [castro-2022-deterrence-or-defiance, steinert-threlkeld-2021-state-protester-violence, siddiqui-2025-bangladesh-repression-backfire, stott-2025-columbus-dialogue-policing, stott-1998-how-conflict-escalates, reicher-1996-battle-westminster, nassauer-2019-situational-breakdowns, adang-2015-project-x-haren], thin_lines_changed: 1, r3_twins: {date: 2026-12-27, added: [], thin_lines_changed: 0, changed: "castro-2022 bullet: the main result on later protest stated before the survey arm"}, r7_twins: {date: 2026-12-27, added: [ipcc-2020-thematic-study-public-order-events], thin_lines_changed: 0, changed: "Evidence: the Hong Kong trust series added from the ipcc-2020 note, with its limits; grade untouched"}}
skeptic_twin_r7: {date: 2026-12-27, checked: "Hong Kong bullet against the watchdog report, paras 15.37, 15.41 and 16.15: 5.6, 2.6, 2.85 and 67.5%, with its limits. Units 11 stand; contested stands. Advisory: stott-2020-patterns-disorder-hong-kong is held and reads the same events the other way; riot-escalation carries both. Sources, links and grade labels by script; wording_check offline: 0 prose hits", verdict: pass}
glossary:
  legitimacy: The belief that an authority has the right to give orders and deserves to be obeyed.
  procedural justice: Fair process in an encounter, meaning a chance to speak, neutral decisions, trustworthy motives and respect.
  self-policing: Crowd members restraining violent people in their own ranks.
  differentiated policing: Acting on the individuals who break the law while helping the lawful majority pursue its aims.
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Opened all seven source notes; each is verified: true, the three new ones after passing review today. Re-fetched the abstracts of Sunshine and Tyler 2003, Nagin and Telep 2017 and Stott et al. 2008 on OpenAlex, and confirmed the Mazerolle findings on the Campbell version of the same review: the card's statements match. The card carries no effect sizes or sample sizes."
    - "Grade contested stands. The meta-analysis is independent of the Tyler group, but its pooled effect on legitimacy is not significant, a randomised replication attempt in Scotland found no gain, a panel study found no within-person effect, and the crowd extension rests on one network. The related ledger claim is contested. No ledger claim covers procedural justice directly."
    - "No retraction flags. Four rival explanations, ten sections, usable diagnostic questions. No text close to source wording. Market bullet names a mechanism only."
  fixes:
    - "Evidence: the meta-analysis pools interventions, so it supports the dialogue-to-cooperation link, not 'the perception links'; reworded."
    - "Best counter-evidence: added that the Scottish trial also lowered trust in the stopping officers (abstract opened via CORE), and added the panel-study critique now recorded in the Sunshine note."
---
## Claim

People, alone or in crowds, cooperate with police they see as legitimate, and they judge legitimacy mostly by how fairly police treat them; the perception link is well supported, the causal effect of police conduct is not.

## Mechanism

1. People watch how police act: do they listen, explain, decide neutrally, show respect?
2. From this they judge whether the police are fair.
3. Fair treatment signals that the person belongs to the group the police serve. The person rates the police as legitimate.
4. Legitimacy produces voluntary cooperation. People comply without being watched or threatened.
5. In a crowd, the judgment is collective. Force aimed at everyone tells the lawful majority that police see them as the enemy. Legitimacy falls for the whole crowd at once.
6. Low legitimacy raises the standing of those who argue for confrontation. See [[riot-escalation]].
7. High legitimacy does the reverse. The majority isolates the violent few and may restrain them.

Steps 1 to 4 are the process-based model of policing. Steps 5 to 7 are its crowd extension, taken from the [[elaborated-social-identity-model]].

## Boundary conditions

- It holds best where people expect fair treatment and identify with the wider community.
- It weakens where a group has long experience of hostile policing.
- The general studies concern residents and drivers, not crowds. The crowd steps rest on a different, thinner body of work.

## Evidence

- [[sunshine-2003-procedural-justice-legitimacy]]: two surveys of New York City residents. Legitimacy predicted self-reported compliance, cooperation and support for police powers. Fair procedure predicted legitimacy better than risk of being caught or police performance. Correlational.
- [[mazerolle-2013-procedural-justice-review]]: a systematic review with random effects meta-analysis of police interventions using fair dialogue. All pooled effects were positive. They were significant for satisfaction, confidence, compliance, cooperation and perceived procedural justice. The pooled effect on legitimacy itself was not significant.
- [[stott-2008-tackling-hooliganism]]: structured observation and a fan survey at Euro 2004 in Portugal. Disorder among England fans was largely absent. The authors credit low-profile policing, a non-violent fan identity and the sidelining of fans who wanted violence. Observational, no random assignment, no numbers in the abstract.
- [[reicher-2004-integrated-approach]] and [[reicher-2007-knowledge-based-policing]]: theory papers that state the crowd steps and the self-policing prediction. No new data. They build on two case studies from the same network, a 1988 student march and England fans in 1990 [[reicher-1996-battle-westminster]] [[stott-1998-how-conflict-escalates]].
- [[castro-2022-deterrence-or-defiance]]: Chile, October to December 2019, 346 municipalities over 74 days, by an author outside that network. Its main result concerns protest itself: all four police tactics studied, targeted beatings and arrests included, were followed within days by more protest in the same municipality (preprint, pages 22 to 25). In its survey arm, living where police used tear gas or water cannon was the only exposure that moved both perceived police abuse and the view that protest is justified. Beatings and arrests moved neither. Rubber bullets moved the second, and only over seven days. This is a related test of step 5: the tactic that hits everyone is the one that costs legitimacy. It compares towns, not people inside one crowd. (Pages 31 to 33 of the preprint; the paper came out in Mobilization in December 2025.)
- [[siddiqui-2025-bangladesh-repression-backfire]]: Bangladesh, summer 2024, a preprint. Deaths in a division were followed by more protest events there the next day. It measures protest, not legitimacy, and covers only 8 divisions.
- [[ipcc-2020-thematic-study-public-order-events]]: Hong Kong, 2019, repeated polls of residents. Average trust in the police, scored out of 10, fell from 5.6 in May to 2.6 in October and stood at 2.85 in November and December (para 15.37). That fits step 5 for a whole city, but it is a series with no control group. In the last round, 67.5% of those who faulted the police for too much force had neither seen nor met such force themselves (para 15.41). The watchdog that published the polls thinks that news and social media may have formed these views, but the polls did not ask (para 16.15).
- [[stott-2025-columbus-dialogue-policing]]: a later account from the social identity network of a dialogue model in a U.S. police department, across more than sixty events. Three of the five authors belong to the department, and the abstract gives no counted outcome. It shows the approach can be run. It does not show its effect.

The survey and the meta-analysis come from different groups, which meets the letter of the solid rule for the link from fair dialogue to satisfaction and cooperation. The card is still graded contested, for three reasons. The meta-analysis found no significant effect on legitimacy, the variable in the title. The self-policing steps, 6 and 7, have no independent test in the library. Step 5 has related tests by outside teams at the level of towns and days, not crowds, and they do not all agree. The related ledger claim [[indiscriminate-policing-escalates-crowd-conflict]] is graded contested. No ledger claim yet covers procedural justice and legitimacy directly.

## Best counter-evidence

- [[nagin-2017-procedural-justice-compliance]]: a review by outside authors. Perceived fairness, perceived legitimacy and reported compliance go together. No body of evidence shows that changing what officers actually do then changes legitimacy and compliance.
- [[gorringe-2012-facilitating-ineffective-protest]]: at the 2009 Edinburgh NATO protests, a force that opened with negotiators often returned to containment. Legitimacy-based policing is hard to sustain under pressure. The protests were small, and the authors doubt the approach would have worked with bigger crowds.
- [[steinert-threlkeld-2021-state-protester-violence]]: protest images from five countries. Mild state violence was followed by larger protest the next day, severe violence by smaller. So losing legitimacy does not always bring more people out. The horizon is one day, and few of the observed days were severe.
- [[nassauer-2019-situational-breakdowns]]: a comparison of protests in the United States and Germany, from another tradition. Events on the day can override the plans of both sides, police strategy included.
- The note [[mazerolle-2013-procedural-justice-review]] records a Scottish randomised trial in which scripted fair treatment lowered trust in the stopping officers and left legitimacy unchanged. That trial has no source note yet.
- The note [[sunshine-2003-procedural-justice-legitimacy]] records a panel study in which earlier perceived fairness rarely predicted later legitimacy within the same person. That study has no source note yet.
- The note [[nagin-2017-procedural-justice-compliance]] records a Chicago training study whose first result shrank. In 2020 it reported fewer complaints and less force. After a statistical correction, its authors find suggestive evidence of less force and no significant drop in complaints (Wood, Tyler and Papachristos 2020; no source note).

## Rival explanations

1. **Selection, not influence.** People who already trust police rate encounters as fair and also obey the law. A third cause, such as prior attitudes, produces both. Peaceful crowds may be peaceful because of who came. In the Haren riot in the Netherlands, arrested suspects were not a cross-section of young people [[adang-2015-project-x-haren]].
2. **Independent people responding to the same signal.** Each fan at a calm tournament faces the same low threat and the same incentives. Each behaves well alone. No shared judgment of legitimacy is needed.
3. **Deterrence.** People comply because they expect to be caught, not because they grant the police a right to command.
4. **Shared-method bias.** Fairness, legitimacy and compliance come from one survey, which inflates their correlation.

## Real example

At the 2004 European football championship in Portugal, police in the match cities used a low-profile, non-paramilitary style. Disorder among England fans was largely absent, and fans who sought violence were pushed to the margin of the fan group [[stott-2008-tackling-hooliganism]]. The design cannot rule out the rivals above.

## How to use it

- **Stewarding and venue security.** Explain rules, give people a way to be heard, act on individuals. Expect better cooperation and satisfaction. Do not promise less disorder; that link is unproven.
- **Platforms and communities.** Moderation works like policing. Stated rules, reasons for decisions and an appeal route are the fair-process elements. Compare [[source-credibility]].
- **Sales and service.** Customers plausibly accept an unwelcome decision more readily after a visibly fair process.
- **Markets.** Rule changes by a regulator plausibly meet less resistance when the process looks neutral. A mechanism, not a signal.

## How it fails or backfires

- Scripted courtesy can read as fake and lower trust.
- One visible unfair act can undo many fair ones, because the crowd judges together.
- Leaders may adopt the language and keep the old tactics.

## Diagnostic questions

1. Do crowd members describe the police as fair, and was that asked before the outcome was known?
2. Did police act on individuals or on the whole crowd?
3. Did the majority isolate or restrain troublemakers, or shield them?
4. Is cooperation voluntary, or does it stop when police leave?
5. Was the fair treatment a real change in conduct or a script?
