---
id: sport-crowds
type: model-card
title: Sport crowds
branch: 8
grade: contested
sources: [cialdini-1976-basking-reflected-glory, sigelman-1986-birg-replication, kwon-2022-team-identification-meta-analysis, leitner-2022-ghost-games-home-advantage, card-2011-family-violence-football, ivandic-2024-football-alcohol-domestic-abuse, newson-2018-football-warriors, stott-2008-tackling-hooliganism, stott-1998-how-conflict-escalates, edmans-2007-sports-sentiment, hillsborough-independent-panel-2012-report]
related: [social-identity-theory, identity-fusion, fandoms, collective-effervescence, elaborated-social-identity-model, policing-legitimacy, riot-escalation, normative-conformity, loss-aversion-model, crowd-crush, festival-crowds, pilgrimage-crowds]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-30
redteam_fix_r2: {date: 2026-12-30, changed: "Best counter-evidence, Euro 2004 bullet: a design role given as not confirmed, with the co-authorship and funder that the note does record; grade untouched"}
skeptic_redteam_r2: {date: 2026-12-30, checked: "Euro 2004 bullet against the Stott 2008 note, Replication and critique: design role unconfirmed, Stott and Adang on both guideline papers, Home Office one of two funders: match", verdict: pass}
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7: every changed or added sentence compared with its note. The red-team fail is cured: the boundary line, the Cialdini bullet and the yard-sign bullet equal the sigelman-1986 and cialdini-1976 notes as they stand today (one null, two teams with the effect, the 2016 re-creation for clothing and not pronouns). The two other pooled estimates match kwon-2022, the World Cup study matches card-2011, and the policing design role is attributed to the stott-2008 note. carryback.py at score 3 and the critique sections of all cited notes read for missing items. Two ledger labels equal the linked grades. No buy or sell instruction. wording_check --offline --cross: 0 prose hits.", verdict: pass}
carryback_p8: {date: 2026-12-27, added: [stott-1998-how-conflict-escalates, edmans-2007-sports-sentiment, hillsborough-independent-panel-2012-report], thin_lines_changed: 1, note: "red-team C2 fail fixed from the sigelman-1986 and kwon-2022 notes as they stand today; edmans-2007 and the 2012 panel report were already linked in the body and are now in sources", r2_handon: {date: 2026-12-27, added: [], thin_lines_changed: 0, changed: "2016 re-creation of the football studies added from the cialdini-1976 note (clothing yes, pronouns no)"}}
glossary:
  basking in reflected glory: Showing off a tie to a winning group that one did nothing to help win.
  team identification: How far a fan treats the team as part of the self.
  ghost game: A professional match played in an empty stadium during the COVID-19 restrictions.
  home advantage: The tendency of the home side to win more often than the visiting side.
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Opened all eight source notes plus the two cited only in the body (edmans-2007-sports-sentiment, hillsborough-independent-panel-2012-report); all are verified: true and the three new ones passed review today. Re-fetched the abstracts of Card and Dahl 2011, Ivandic 2024, Leitner 2022 and Kwon 2022: 10% after upset losses, eight years of Greater Manchester calls, 26 studies, 0.39 over 13 studies and 0.42 over 9 studies all match. 465 fans matches the Newson note."
    - "Grade contested stands. Each link rests on one study, one lab or one narrative review; the only replication on file (Sigelman) is a failed conceptual one; Card and Dahl is directly challenged by Ivandic; the ledger claims collective-effervescence-bonds-ritual-crowds and indiscriminate-policing-escalates-crowd-conflict are contested."
    - "No retraction flags on OpenAlex. Counter-evidence is stated fairly, including the conflict of interest at Euro 2004. Five rival explanations, ten sections, usable diagnostic questions. The market line describes a mechanism and gives no instruction. No text close to source wording."
  fixes:
    - "Real example: removed 'under the same rules' and 'same teams'; no opened page supports them."
    - "Boundary conditions: 'Disorder needs' softened to 'is more likely with'; the cited studies are correlational."
---
## Claim
A sport crowd is a recurring ritual crowd in which fans treat the team's result as their own, and that shared identity shapes display, spending, the match and behaviour after it, though each link rests on thin or disputed evidence.

## Mechanism
1. A fan comes to see the team as part of the self. See [[social-identity-theory]] and [[fandoms]].
2. Match day gathers thousands of people with the same identity in one place, on a fixed calendar, facing a rival group.
3. Seeing that others share the identity makes strangers feel close. Chants and colours make the group visible. See [[collective-effervescence]].
4. A win raises the value of the group, so fans display the tie. A loss is felt as a personal loss.
5. The crowd's noise reaches referees and players. It adds social pressure on decisions. See [[normative-conformity]].
6. Emotion and alcohol leave the stadium with the fans. Costs can appear hours later and far from the ground.
7. Relations with rivals and with police decide whether the day stays peaceful. See [[elaborated-social-identity-model]].

## Boundary conditions
- Display after wins was first shown in sport. Beyond sport it is contested, not absent. The tests on file are political signs. One found nothing. Two other teams found that signs for the winning side stayed up more. See Best counter-evidence.
- Effects scale with how strongly the fan identifies. Casual viewers show less.
- The crowd's effect on results varies by country.
- Disorder is more likely with a rival, a sense of standing threat, or policing that treats all fans as dangerous.

## Evidence
- [[cialdini-1976-basking-reflected-glory]]: three field studies of university students. More students wore school clothing after a win. They said "we" more about wins. No effect sizes were read. That note records a 2016 re-creation of the first two studies by an outside team. The clothing result came back and the pronoun result did not (Jensen and colleagues; abstract only, no source note).
- [[kwon-2022-team-identification-meta-analysis]]: meta-analysis. Team identification predicts intention to attend (pooled effect 0.39, 13 studies) and intention to buy merchandise (0.42, 9 studies). These are stated intentions from surveys, not sales. The direction holds across pools and the size does not. An earlier pool by the same first author gave .567 and .403, and an outside team's pool of 52 studies gave .47 for attendance and .49 for merchandise (both recorded in the Kwon note; no source notes).
- [[leitner-2022-ghost-games-home-advantage]]: systematic review of 26 studies of matches without supporters. Home advantage weakened. Two routes are named: less referee bias and lost emotional support. It is a narrative review with no pooled number.
- [[newson-2018-football-warriors]]: survey of 465 Brazilian fans. Fusion with the fan group plus perceived threat from rivals went with reported violence. Personal maladjustment did not.
- [[stott-2008-tackling-hooliganism]]: observation and fan survey at Euro 2004. The authors link the near absence of England fan disorder to low-profile policing. It follows a case study by two of the same network of England fans in 1990, where police treated every fan as a threat and fans who had rejected violence ended up fighting them [[stott-1998-how-conflict-escalates]]. The ledger grades [[indiscriminate-policing-escalates-crowd-conflict]] as contested.
- [[card-2011-family-violence-football]]: police reports matched to American football results. Upset losses raised at-home violence by men against partners by about 10%.

## Best counter-evidence
- [[sigelman-1986-birg-replication]] looked for the basking effect in political yard signs and found none. Later sign studies went the other way. In Flanders, 482 posters and 180 lawn signs were checked before and after a general election, and the better a party did, the more of its houses kept the display (Boen and colleagues 2002). The same team saw this again in 388 houses at local elections in October 2000. Another author found that signs for the winner of the 2008 U.S. presidential election stayed up longer than those for his opponent (Miller 2009). All are recorded in the Sigelman note; none has a source note. The null may reflect low-profile races, for county and state attorney, but that reason was offered afterward (Bernhardt, Calhoun and Creegan 2014, same note). So the effect does travel to some contests, and its limits are not settled.
- [[ivandic-2024-football-alcohol-domestic-abuse]] used eight years of police calls from Greater Manchester. Surprise results changed nothing. Alcohol and early kick-off times drove the rise. This conflicts with the emotional-shock account of Card and Dahl. A study of one English police area over three World Cups found reports up on match days after wins and draws as well as losses, which fits the match day more than the upset (Kirby, Francis and O'Flaherty 2013, recorded in the Card and Dahl note; no source note).
- The ghost-game period also changed travel, fitness and schedules. The crowd was not the only thing removed.
- The Euro 2004 study had no randomised comparison. Whether its authors helped design the policing they assessed is not confirmed: the abstract is silent and the full text was not opened. The note does record that they were not neutral. Two of them co-wrote both guideline papers of this approach, and the UK Home Office is one of the study's two listed funders ([[stott-2008-tackling-hooliganism]], Replication and critique).
- The ledger grades [[collective-effervescence-bonds-ritual-crowds]] as contested. The bonding step is association, not shown cause.

## Rival explanations
- Selection, not influence. People who already love the club, or who already seek a fight, choose to attend. The crowd may reveal them, not make them.
- Independent people responding to the same signal. Every fan sees the same goal and the same scoreline. Matching emotion needs no transmission between fans.
- Alcohol and scheduling. Drinking hours explain post-match harm without any identity process.
- Reference-point loss. Disappointment against an expected result drives the reaction. See [[loss-aversion-model]].
- Predisposition. A violent minority brings its intent along.

## Real example
In 2020 professional football resumed in empty stadiums. The same leagues played in the same grounds, without supporters. A review of 26 studies found that the home side's edge weakened and referee bias toward the home team fell. See [[leitner-2022-ghost-games-home-advantage]]. Its note records later work showing the drop varied by country.

## How to use it
- Marketing: stronger team identification goes with higher intention to attend and to buy licensed goods. Measure identification before forecasting demand. Treat intentions as an upper bound on sales.
- Sales: tie offers to real membership, such as season tickets. Never fake scarcity or fan endorsements.
- Markets: [[edmans-2007-sports-sentiment]] found lower national index returns the day after international football losses. It is a small mood effect, not a rule. A second team reports below-average U.S. returns across World Cup periods, with a different design (Kaplanski and Levy 2010, recorded in the Edmans note; no source note).
- Safety: plan for the hours after the match and for kick-off time, not only for the stadium. Police by behaviour, not by shirt.

## How it fails or backfires
- Sponsors who lean on loyalty can inherit fans' anger after a loss.
- Blaming fans hides design failures. The Hillsborough crush was first blamed on supporters and later traced to crowd management. See [[hillsborough-independent-panel-2012-report]] and [[crowd-crush]].
- Heavy policing of all fans can unite moderates with the violent few. See [[policing-legitimacy]] and [[riot-escalation]].
- Strong identity raises both solidarity and hostility to rivals. See [[identity-fusion]].

## Diagnostic questions
- How strongly do these people identify with the team, and how was that measured?
- Did the behaviour change with the result, or only with the fixture and the drinking hours?
- Would the same people act this way without the crowd present?
- Is there a rival group or a police line that the crowd defines itself against?
- Is the outcome a stated intention, a self-report or a recorded behaviour?
