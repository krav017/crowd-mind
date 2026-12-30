---
id: social-identity-model-of-crowds
type: model-card
title: Social identity model of crowd behaviour (SIM)
branch: 1
grade: contested
sources: [reicher-1984-st-pauls, vanzomeren-2008-simca, agostini-2021-collective-action-meta, templeton-2018-walking-together, adang-2015-project-x-haren, tiratelli-2021-riot-patterns, newburn-2021-urban-riot, waddington-2008-madness-mob, postmes-1998-deindividuation, mcphail-1991-madding-crowd, schweingruber-2005-crowd-myths, simon-1998-collective-identification, sturmer-2004-collective-identification-panel, newson-2018-football-warriors, huang-2016-anonymity-conformity-meta, chu-2026-anonymity-cyber-aggression, da-costa-2023-collective-behavior-review, stott-2018-normative-dimensions-riot, drury-2020-riot-diffusion, baudains-2013-target-choice-london-riots, nassauer-2019-situational-breakdowns]
related: [self-categorization-theory, social-identity-theory, elaborated-social-identity-model, mcphail-critique, deindividuation-and-side, le-bon-group-mind, riot-escalation, shared-fate, collective-effervescence]
status: verified
author_agent: theorist
reviewer_agent: skeptic
skeptic_twin_r5: {date: 2026-12-27, checked: "git diff HEAD: the da-costa-2023 bullet against its note and against the abstract and full text (PMC10162496, sections 3.10 to 3.12, Tables 5 and 7): 0.44, 0.36, 0.34 in the abstract, 0.41 in the body, which gives identity the greatest strength. Fixed: emotions (r = 0.35) also stand above 0.34 in the abstract and were left out of the ranking. Grade unchanged; sources verified and cited; carryback.py at score 5 read. wording_check --cross: 0 prose hits.", verdict: minor}
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 and 0345544 read in full. Compared with the notes: stott-2018 (41 accounts), drury-2020 (68 interviews, three places), huang-2016, chu-2026, da-costa-2023 (identity .34 behind .44 and .36), baudains-2013, nassauer-2019. The absence line on physical crowds was tried over the typed notes in library/ and holds. carryback.py at score 3 read. Wording check: 0 prose hits.", verdict: pass}
last_checked: 2026-12-30
redteam_fix_r2: {date: 2026-12-30, changed: "Rival explanations, multi-level bullet: the comparative protest study described as a comparison of factors that its abstract does not rank"}
skeptic_redteam_r2: {date: 2026-12-30, checked: "multi-level bullet against the Nassauer note: two countries, factors compared, no ranking in the abstract: match", verdict: pass}
skeptic_recheck_p8: {date: 2026-12-26, checked: "git diff ebc3b01: one body bullet changed (Rival explanations, multi-level accounts), now two sentences; listed in work/fix-theorist-4-handoffs.md as a departure from the triage text. Compared with the Method and Key findings of the waddington-2008-madness-mob note (verified): a multivariate account in place of any single psychological cause; a loose version of the Flashpoints Model of Public Disorder. Both points, the word multivariate and the link are kept; no number in the sentence. Grade labels: no mislabelled link. wording_check --offline --cross --paths: 0 prose hits in this file.", verdict: pass}
glossary:
  physical crowd: "People who share a space without sharing an identity."
  psychological crowd: "People who define themselves as members of one category and act on its norms."
  limits of crowd action: "The pattern of who joins and what the crowd does and does not do; the model's main evidence."
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "each cited source note opened; abstracts of the load-bearing sources re-fetched at OpenAlex; numbers traced; grade checked against the ledger claims"
    - "red-team re-audit 2026-12-13, verdict minor: all eight notes opened; all eight abstracts re-fetched at OpenAlex; 280, 182, 1,235, 403, 123,707 and 414 trace. Three wording fixes: the Reicher abstract speaks of limits of crowd action, not targets; the Newburn abstract does not name the identity models; the Waddington abstract does not list the levels the card gave"
    - "second red-team pass 2026-12-13: mechanism labelled as the model's proposal, because steps 4 and 5 were not read on an opened page and no cited study measures them; glossary entry for limits of crowd action aligned with the Reicher abstract"
theorist_fix_p8:
  date: '2026-12-26'
  agent: theorist
  triage:
  - 'work/cross-triage-rest.md (item R5, copied wording): social-identity-model-of-crowds, 1 row (reword)'
  opened:
  - 'Note waddington-2008-madness-mob read (Method; Key findings): multivariate account in place of a single psychological cause; loose version of the Flashpoints Model.'
  changes:
  - 'Rival explanations, multi-level bullet: reworded in my own words. Meaning, numbers, names, hedges and links unchanged.'
  run_check: 'python3 tools/wording_check.py --offline --cross on this file after the edit: no prose hit on a changed line.'
  status_change: 'verified to draft, reviewer_agent cleared; needs the skeptic recheck.'
carryback_p8: {date: 2026-12-26, added: [postmes-1998-deindividuation, mcphail-1991-madding-crowd, schweingruber-2005-crowd-myths, simon-1998-collective-identification, sturmer-2004-collective-identification-panel, newson-2018-football-warriors], thin_lines_changed: 1, r2_sign: {date: 2026-12-27, added: [huang-2016-anonymity-conformity-meta, chu-2026-anonymity-cyber-aggression, da-costa-2023-collective-behavior-review, stott-2018-normative-dimensions-riot, drury-2020-riot-diffusion, baudains-2013-target-choice-london-riots, nassauer-2019-situational-breakdowns], thin_lines_changed: 1, changed: "two later poolings of anonymity added, one that agrees and one that does not; outside review of reviews, outside riot target data, outside protest comparison and the network's own later riot studies added; absence line dated and narrowed to physical crowds; grade untouched"}, late_twins: {date: 2026-12-27, added: [], thin_lines_changed: 0, changed: "da-costa-2023 line: both identity figures given, abstract 0.34 and body 0.41, with the rank each one implies; grade untouched"}}
---
## Claim
People in a crowd shift from personal to shared social identity, and that identity sets who joins, what the crowd does and where it stops.

## Mechanism
These steps are the model as its authors propose it. Steps 4 and 5 were not read on an opened page, and no cited study measures them.

1. People gather. At first they may be a physical crowd only.
2. A shared category becomes salient, often through contrast with an out-group such as police or rival fans.
3. Members define themselves by that category. See [[self-categorization-theory]].
4. The situation is new, so there is no written norm. Members infer what fits the identity from what typical members do.
5. Acts that fit the identity spread. Acts that do not fit are ignored or stopped by other members.
6. The result is bounded action: some targets, not others; some participants, not others.

The model replaces loss of self with change of self. It answers [[le-bon-group-mind]] and [[deindividuation-and-side]].

## Boundary conditions
- It needs a shared identity. Shoppers or commuters in one place are outside the model.
- It explains the pattern of collective action better than who commits the violence.
- It is strongest on onset. It says little about how events end.
- It is static. For norm change during an event see [[elaborated-social-identity-model]].
- In the meta-analytic evidence on mobilization, identity is the one motive constrained by culture.

## Evidence
Conduct inside a crowd:
- [[reicher-1984-st-pauls]]: case study of the disturbances in St Pauls, Bristol, in April 1980. Participation and crowd action were both bounded in a socially meaningful way. One author, one event, qualitative. Data sources are not verified. The same network has since read later riots the same way, from interviews with participants in 2011 ([[stott-2018-normative-dimensions-riot]], 41 accounts from Haringey; [[drury-2020-riot-diffusion]], 68 participants in three places). That extends the model and does not confirm it independently.
- [[templeton-2018-walking-together]]: 280 tracked trajectories. An identity-primed group walked slower, further and closer together than ordinary pedestrians. One study, two conditions, no random assignment, no effect sizes in the abstract.
- [[postmes-1998-deindividuation]]: meta-analysis of 60 studies. Anonymous, immersed group members moved toward the norm of the situation, not toward lawlessness. Its authors are proponents of the model, and its studies are mostly laboratory experiments, not crowds. The one held outside pool that checks it, [[huang-2016-anonymity-conformity-meta]], covers 13 articles on online groups (23 correlations, 2,042 participants). It finds a small effect in the same direction, r = 0.16, and no clear effect for two of three kinds of anonymity.
- The negative half, that crowds are not mindless, also has support from a separate school: [[mcphail-1991-madding-crowd]] and the textbook audit [[schweingruber-2005-crowd-myths]]. That school explains coordination by individual purposes, so it does not back the identity mechanism.

Who joins:
- [[vanzomeren-2008-simca]]: three meta-analyses, 182 effects. Identity, injustice and efficacy each had a medium effect on collective action. Identity also fed the other two.
- [[agostini-2021-collective-action-meta]]: 1,235 effects from 403 samples, N = 123,707. Identity, injustice, efficacy and morality each had unique medium-sized effects.
- A German lab outside the crowd network agrees. [[simon-1998-collective-identification]]: in two studies, identification as an activist and cost-benefit motives each predicted willingness to take part. [[sturmer-2004-collective-identification-panel]]: in a panel, identification with the organisation predicted later self-reported participation. One lab, so the two count once. The ledger grades the narrow claim [[identification-predicts-collective-action-participation]] solid.

The two meta-analyses share an author. They measure intentions and reported participation. They show that identity predicts who mobilizes. They do not test whether identity sets the limits of conduct. That rests on case studies from one research network.

The ledger claim [[crowds-follow-shared-identity-and-norms]] is graded contested for the same reason. The related claim [[collective-effervescence-bonds-ritual-crowds]] is also contested.

## Best counter-evidence
- [[chu-2026-anonymity-cyber-aggression]]: a pool of 80 studies and 57,725 participants. Anonymity correlated with cyber aggression at r = .463, which its authors read as support for deindividuation, the account this model set out to replace. It is correlational and online, and its abstract does not say whether group norms were coded, so it does not test the norm reading directly.
- [[da-costa-2023-collective-behavior-review]]: a review of 16 reviews and meta-analyses by a team outside the network. It cuts both ways. Collective identity goes with taking part, but the paper gives two sizes. The abstract has r = 0.34, behind agreement with goals (r = 0.44), collective efficacy (r = 0.36) and emotions (r = 0.35). The body has r = 0.41 and calls identity the strongest factor. The gap is not explained, and the review adds no new studies on identity, so neither figure is new data. The review also finds no unanimity of identification inside collective behaviour, which cuts against a strong reading of shared identity.
- [[adang-2015-project-x-haren]]: in one Dutch riot, groups formed on the spot, which fits the model. But arrested suspects were not a cross-section. A minority fitted a profile over-represented in collective violence.
- [[tiratelli-2021-riot-patterns]]: an independent catalogue of 414 British riots from 1800 to 1939. It finds feedback between action and identity. It also concludes that identity explains less than commonly assumed, and that its weight changes by period.
- [[newburn-2021-urban-riot]]: riot research over-focuses on causes and neglects how riots spread, end and what follows. The review does not single out the identity models in its abstract; applying the point to them is this card's reading.
- No replication, preregistered test or independent meta-analysis of conduct inside physical crowds is in the library (searched 2026-12-27: library notes typed meta-analysis, replication or large-preregistered that name crowd, riot, deindividuation or anonymity; the Huang and Chu pools are online). The nearest outside test that measures a group bond is [[newson-2018-football-warriors]]: among 465 Brazilian football fans, fusion with the group plus felt threat from rivals went with reported violence, and maladjustment did not. It measures identity fusion, a different construct, by self-report at one time point.
- Retrospective accounts may present targets as selective to justify what was done.

## Rival explanations
- Individual purpose: people with similar goals coordinate without a shared self. See [[mcphail-critique]]. Bounded targets do not need a shared identity: in police records of the 2011 London riots, target areas were far from random, and offenders tended to act near home and near transport hubs ([[baudains-2013-target-choice-london-riots]]).
- Independent people responding to the same signal: a police action or a provocation gives many people the same reason to act at the same moment.
- Selection, not influence: people who already hold the same grievance and norms are the ones who come out. The crowd's limits then reflect who attended.
- Predisposition: a violence-prone minority does most of the damage.
- Multi-level accounts: [[waddington-2008-madness-mob]] rejects any single psychological cause of riots. It argues for a multivariate analysis and uses the Flashpoints Model of Public Disorder as a loose guide. [[nassauer-2019-situational-breakdowns]] studies protests in two countries and compares how the situation unfolds with motives, strategies and other factors. Its abstract says that situations can override motives and strategies; it does not rank them.
- Thresholds: people join when enough others have. See [[threshold-models]].

## Real example
St Pauls, Bristol, April 1980. [[reicher-1984-st-pauls]] reports that not everyone present took part, and that what the crowd did and did not do followed a pattern. The author reads both limits as the mark of a shared identity. No counts are verified.

## How to use it
- Forecasting: ask what identity a crowd holds and what that identity permits. Then add who is present. Use both.
- Safety and event planning: plan differently for psychological and physical crowds. See [[collective-resilience]].
- Marketing: fans and members act on what "people like us" do. Show true conduct of real members. See [[fandoms]] and [[descriptive-and-injunctive-norms]].
- Trading: an online investor community can act as a psychological crowd, with norms about holding and selling. This raises the probability of coordinated behaviour while the identity lasts. It says nothing about value. See [[meme-stocks]].

## How it fails or backfires
- Circularity: inferring the identity from the behaviour and then explaining the behaviour by the identity.
- Ignoring composition: a few people with violent intent can act outside the crowd's norm.
- Treating a physical crowd as a psychological one. An appeal to "us" finds no audience.
- Extending survey evidence on joining to conduct in the street.

## Diagnostic questions
1. Do people present describe themselves with one shared label?
2. Were the targets selective? What was available and left alone?
3. Did other members restrain acts that did not fit?
4. Was the identity measured before or during the event, or only inferred afterwards?
5. Who was arrested or filmed acting, and are they typical of those present?
6. Would the same people, arriving separately and seeing the same trigger, have done the same?
