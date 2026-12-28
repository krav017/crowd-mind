---
id: mcphail-critique
type: model-card
title: McPhail's critique of the madding crowd
branch: 1
grade: contested
sources: [mcphail-1991-madding-crowd, mcphail-1983-gatherings, mcphail-1994-dark-side-purpose, couch-1968-collective-behavior-stereotypes, schweingruber-2005-crowd-myths, waddington-2008-madness-mob, templeton-2018-walking-together, reicher-1984-st-pauls, postmes-1998-deindividuation, allport-1924-social-psychology, tiratelli-2021-riot-patterns, huang-2016-anonymity-conformity-meta, chu-2026-anonymity-cyber-aggression, da-costa-2023-collective-behavior-review, baudains-2013-target-choice-london-riots, nassauer-2019-situational-breakdowns, bonnasse-gahot-2018-french-riots-contagion]
related: [le-bon-group-mind, what-died-and-why, social-identity-model-of-crowds, elaborated-social-identity-model, deindividuation-and-side, panic-myth, riot-escalation, crowd-density-and-flow]
status: verified
author_agent: theorist
reviewer_agent: skeptic
r6t_p8: {date: 2026-12-28, changed: "Evidence, the 1983 review: described as a review of research on behaviour inside gatherings, with the statement that the abstract names no kinds of study and that the full text was not read; the numbers line limited to the abstract (OpenAlex abstract re-opened)"}
skeptic_r6t_p8: {date: 2026-12-28, checked: "git diff HEAD read: one Evidence line. OpenAlex record and abstract of 10.1146/annurev.so.09.080183.003051 opened: the authors review the past 15 years of research on behaviour in the middle phase of gatherings; the abstract names no kinds of study and gives no numbers, and it does list elementary forms that recur across gatherings, demonstrations and riots. The line matches the abstract and the mcphail-1983 note (Method). Both copies of the lead are cured; a repo grep finds the old phrase only in fix records. Grade unchanged. Own 7-word run test against the abstract: 0 hits. wording_check --offline --cross: 0 prose hits.", verdict: pass}
skeptic_twin_r5: {date: 2026-12-27, checked: "git diff HEAD: both changed lines against the da-costa-2023 note and the full text (PMC10162496): the text is open, and the review averages earlier meta-analyses weighted by N, with one small calculation of its own on four studies, so mostly is the right word. Grade unchanged; sources verified and cited; carryback.py at score 5 read. wording_check --cross: 0 prose hits.", verdict: pass}
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 and 0345544 read in full. Compared with the notes: huang-2016 (r = .16, 13 articles, no publication-bias test), chu-2026 (.463, 80 studies, 57,725 people), da-costa-2023 (16 reviews, two gatherings in ten violent), baudains-2013, nassauer-2019, bonnasse-gahot-2018. The absence line on tests of perception control was tried by grep over library/ and holds. carryback.py at score 3 read. Wording check: 0 prose hits.", verdict: pass}
last_checked: 2026-12-28
glossary:
  gathering: "Two or more people in one place at one time; McPhail's neutral replacement for 'the crowd'."
  perception control theory: "McPhail's account of the purposive actor: people act to bring what they perceive into line with goals they hold."
  illusion of unanimity: "Reading a gathering as one actor when only some people do any given thing at any given moment."
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "each cited source note opened; abstracts of the load-bearing sources re-fetched at OpenAlex; numbers traced; grade checked against the ledger claims"
    - "removed 'moved as a unit' from the Templeton result; the abstract reports slower, further and closer walking only"
carryback_p8: {date: 2026-12-26, added: [postmes-1998-deindividuation, allport-1924-social-psychology, tiratelli-2021-riot-patterns], thin_lines_changed: 1, twins_14: {date: 2026-12-27, added: [], thin_lines_changed: 1, changed: "absence line now allows for the Postmes meta-analysis cited just above it"}, r2_sign: {date: 2026-12-27, added: [huang-2016-anonymity-conformity-meta, chu-2026-anonymity-cyber-aggression, da-costa-2023-collective-behavior-review, baudains-2013-target-choice-london-riots, nassauer-2019-situational-breakdowns, bonnasse-gahot-2018-french-riots-contagion], thin_lines_changed: 1, changed: "two later poolings of anonymity added, one that agrees and one that does not; outside review of reviews, outside riot target data and outside protest comparison added; replication line restated; grade untouched"}, late_twins: {date: 2026-12-27, added: [], thin_lines_changed: 0, changed: "da-costa-2023 lines: the full text has been opened; the review averages earlier meta-analyses; grade untouched"}}
---
## Claim
Classic crowd theories explained a uniform, irrational mass that careful observation does not find: people in gatherings act with purpose, in varied and shifting combinations, so behaviour must be described and counted before it is explained.

## Mechanism
Negative half: the mindless crowd is a myth. Positive half: individual purpose explains coordination. They rest on different evidence.

1. Change the unit. Replace "the crowd" with the gathering and the separate acts inside it.
2. Describe the life cycle. People assemble, do things together and apart, then disperse. Demonstrations and riots differ from ordinary gatherings in the middle phase only.
3. Count. For each act, record what share of people did it and for how long. Uniform action turns out to be partial and brief.
4. Explain last. McPhail's own explanation is individual purpose: each person adjusts action to bring what they perceive into line with a goal.
5. Extend to violence. Riot violence is also goal-directed. Strain and frustration do not sort rioters from non-rioters.

## Boundary conditions
- The negative half holds widely. It is a method rule as much as a finding.
- The positive half is weak where strangers act as one unit without prior ties or instruction. An individual control loop does not say why purposes are shared.
- The approach describes better than it predicts. It gives no rule for which gathering turns violent.

## Evidence
- [[mcphail-1983-gatherings]]: narrative review of about 15 years of research on behaviour inside gatherings. The abstract does not say what kinds of studies it covered, and the full text was not read. It finds recurring elementary forms of behaviour across gatherings, demonstrations and riots. The abstract gives no numbers.
- [[mcphail-1991-madding-crowd]]: the book-length critique of earlier theories, plus a taxonomy of behaviour in gatherings. The text was not opened; no statistics are verified.
- [[mcphail-1994-dark-side-purpose]]: review arguing that strain and the frustration-aggression chain fail as accounts of riot participation. These three are one author's line and count once.
- [[couch-1968-collective-behavior-stereotypes]]: an earlier conceptual critique. Many traits assigned to crowds lack evidence, or apply equally to ordinary organised groups.
- [[schweingruber-2005-crowd-myths]]: content analysis of 20 introductory sociology textbooks, coded for seven crowd myths. Every book contained at least one; the count ran from one to five. This audits textbooks, not crowds.
- [[waddington-2008-madness-mob]]: an independent sociologist argues, from the French riots of 2005, that even destructive crowd violence has a guiding and limiting logic.
- [[postmes-1998-deindividuation]]: the quantitative check on the negative half. A meta-analysis of 60 laboratory studies found little support for the view that being anonymous and absorbed in a group produces norm-breaking; people moved toward the norm of the situation. Its authors belong to the identity school, and its studies are not field gatherings. An outside team points the same way for online groups: [[huang-2016-anonymity-conformity-meta]] pooled 13 articles and found slightly more conformity to the group norm under anonymity (r = 0.16), with no test for publication bias. A third pooling points the other way; see Best counter-evidence.
- [[allport-1924-social-psychology]]: the older individualist critique. Only individuals have minds, and a crowd strengthens responses its members already had. That is argument with small co-working experiments, not crowd data, and its replacement account is contested too.
- [[da-costa-2023-collective-behavior-review]]: a review of 16 systematic reviews and meta-analyses by a team outside both schools. It reports that studies contradict the idea of one mind in a crowd: beliefs, identification and action are not unanimous. About two in ten collective events are violent. The full text was opened.
- [[baudains-2013-target-choice-london-riots]]: police records of detected offenders in the 2011 London riots. The choice of where to riot was far from random. That is independent support for purpose, from data that cover only the people police detected.

The three poolings above and below cover laboratory and online settings, and the review of reviews mostly averages earlier meta-analyses. Apart from these, no source here is a replication, meta-analysis or preregistered test. The ledger claim [[crowds-follow-shared-identity-and-norms]] is graded contested and makes the same split.

## Best counter-evidence
- [[chu-2026-anonymity-cyber-aggression]] pooled 80 studies with 57,725 participants and found anonymity correlated with cyber aggression at r = .463. Its authors read that as support for deindividuation, the older loss-of-restraint account. It is correlational, online, and does not concern gatherings; aggressive users may seek anonymity. Read as an abstract.
- [[templeton-2018-walking-together]] tracked 280 walking trajectories. A group primed with a shared identity walked slower, further and closer together than ordinary pedestrians. That is hard to derive from individual purposes alone. Limits: one study, no random assignment, authors from the rival school.
- [[reicher-1984-st-pauls]] reads the limits on targets in one riot as the mark of a shared identity. Description of acts does not explain why some targets were left alone.
- [[waddington-2008-madness-mob]] was written because the group-mind idea still had academic defenders in the 2000s. The critique did not end the debate.
- The perception control account of riots has no independent test in the library (searched 2026-12-27: library and ledger for perception control and perceptual control; the only hit is McPhail's own 1994 review).
- [[tiratelli-2021-riot-patterns]] is the independent count of events that the method asks for: 414 British riots from 1800 to 1939. It reports a loop between action and identity, which an account built on individual purpose does not supply.
- [[nassauer-2019-situational-breakdowns]], a comparison of United States and German protests from 1960 to 2010, reports that unfolding situations can override the plans of both sides. Purpose at the start is then a weak guide to what happens.

## Rival explanations
- Shared social identity: people act alike because they define themselves as one category and follow its norms. See [[social-identity-model-of-crowds]].
- Independent people responding to the same signal: a police charge, a goal or a speaker moves many people at once with no coordination among them. McPhail's method is the tool that separates this from joint action.
- Selection, not influence: people with similar goals choose to attend the same gathering. Similar conduct then reflects who came, not what the gathering did to them.
- Multi-level accounts: structural, political, cultural and situational factors combine.

## Real example
The French riots of October to November 2005. Public commentary described a mob out of control, and one academic proposal asked sociologists to look again at the group mind. [[waddington-2008-madness-mob]] answered with a level-by-level reading of the same events and concluded that the violence was directed and restrained. A held model of the same riots gives a rival picture: [[bonnasse-gahot-2018-french-riots-contagion]] reproduces their day-by-day spread as a wave moving out from Paris, with contagion and local deprivation as its terms and nothing for what rioters meant to do.

## How to use it
- Analysis: before writing "the crowd did X", state what share of people did X, for how long, and from what record.
- Trading: "the market panicked" is a crowd-as-one-actor statement. Break it into who sold, in what size and in what order. See [[positioning-and-crowding]].
- Marketing and sales: an audience is a set of small companion groups with their own purposes. Measure what attendees do, not the room's "mood".
- Safety planning: plan for purposive people. See [[panic-myth]].

## How it fails or backfires
- Description without explanation: a perfect count of acts still gives no forecast.
- Over-individualising: treating a gathering as only separate actors misses cases where a shared category does organise conduct.
- "Purposive" can be stretched to fit any act after the fact. Then it explains nothing.
- Counting needs video or trained observers.

## Diagnostic questions
1. What share of those present did the act, and for how long?
2. Is the source a count or a summary impression?
3. Did people arrive alone or with companions, and did they act with those companions?
4. Did a common external signal precede the common act?
5. Which targets or actions were available and left untouched?
6. Would the account survive if "the crowd" were replaced by named subgroups?
