---
id: pilgrimage-crowds
type: model-card
title: Pilgrimage crowds
branch: 8
grade: contested
sources: [clingingsmith-2009-impact-hajj, tewari-2012-mass-gatherings-wellbeing, khan-2016-collective-participation-identity, hopkins-2015-explaining-effervescence, alnabulsi-2014-hajj-density-safety, eade-1991-contesting-the-sacred, helbing-2007-crowd-disasters, durkheim-1912-elementary-forms, pizarro-2022-collective-effervescence-meta, paez-2015-perceived-emotional-synchrony, rennung-2016-synchrony-prosociality-meta, atwood-2022-expectancy-synchrony, ma-2013-crowd-quakes, gu-2025-collective-oscillations, saudi-moh-2015-mina-statements, mehrvarz-2021-mina-trauma-management, salamati-2016-mina-stampede-intervention]
related: [collective-effervescence, social-identity-theory, self-categorization-theory, ingroup-and-outgroup, shared-fate, identity-fusion, collective-resilience, crowd-crush, crowd-density-and-flow, crowd-safety-engineering, festival-crowds, sport-crowds]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-30
redteam_fix_r2: {date: 2026-12-30, changed: "Best counter-evidence, Mina 2015 bullet: the origin of each later toll given, news agency tallies for the letter and no named issuer for the clinical paper, instead of resting the dispute on the authors' country; grade untouched"}
skeptic_redteam_r2: {date: 2026-12-30, checked: "Mina 2015 bullet against the Salamati letter's full text, saved copy (its references 3 and 4 are an AP and a Reuters count), and the OpenAlex abstract of the clinical paper, opened today: match. Fixed in place: the word official credited to the abstract, the only part read", verdict: minor}
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 and 884960f read in full. Stale line cured. Compared with the rennung-2016 note (verified): attitudes g = 0.31 blinded against 0.60, behaviour 0.07 (-0.19 to 0.33) in nine blinded experiments; the card now agrees with collective-effervescence and festival-crowds. The lottery search was repeated: 10 library notes mention a lottery, clingingsmith-2009 is the one on a pilgrimage. Grade contested kept, capped by collective-effervescence-bonds-ritual-crowds. wording_check --offline --cross: 0 prose hits.", verdict: pass}
carryback_p8: {date: 2026-12-27, added: [pizarro-2022-collective-effervescence-meta, paez-2015-perceived-emotional-synchrony, rennung-2016-synchrony-prosociality-meta, atwood-2022-expectancy-synchrony, ma-2013-crowd-quakes, gu-2025-collective-oscillations, saudi-moh-2015-mina-statements, mehrvarz-2021-mina-trauma-management, salamati-2016-mina-stampede-intervention], thin_lines_changed: 0, r2_sign58: {date: 2026-12-27, added: [], thin_lines_changed: 1, changed: "step 2 bullet now carries the blinded results of the synchrony meta-analysis: feelings hold at a smaller size, behaviour does not; lottery search repeated today with the same result; grade untouched"}}
skeptic_recheck_p8: {date: 2026-12-26, checked: "git diff ebc3b01: one body sentence changed (Best counter-evidence): the universal about a second lottery study is scoped to the library and carries its search. Search rerun today: library grep for lottery gives 10 notes; only clingingsmith-2009-impact-hajj concerns a pilgrimage. Count and result equal the line. Grade labels beside links equal the linked grades (validate.py: no label warning). wording_check --offline --cross: 1 prose hit, line 63, a plain description of the Magh Mela shared with a sister study of the same event, classed generic in work/cross-triage-rest.md.", verdict: pass}
glossary:
  pilgrimage crowd: A mass gathering of people who travel to a sacred site for a shared rite.
  communitas: Victor Turner's term for a spontaneous unity among pilgrims that suspends rank and status.
  visa lottery design: A natural experiment that compares applicants who won a random draw with those who lost.
  reported safety: How safe a person says they feel, as distinct from measured physical risk.
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Opened all eight source notes; all are verified: true and the three new ones passed review today. Re-fetched the abstracts of Clingingsmith 2009, Tewari 2012 and Alnabulsi 2014: the lottery design and findings, 416 pilgrims and 127 controls one month before and after, and 1,194 pilgrims in 2012 all match. 12 January 2006 matches the Helbing 2007 note."
    - "Grade contested stands. One natural experiment without a second lottery, one field project counted once, one cross-sectional survey from a connected lab; the ledger claim collective-effervescence-bonds-ritual-crowds is contested. Durkheim and Turner are framed as history."
    - "No retraction flags on OpenAlex. Counter-evidence fair, and the card admits the Eade and Sallnow book was not opened. Five rival explanations, ten sections, usable diagnostic questions. No text close to source wording."
  fixes:
    - "How to use it: the forecasting line said not to expect tolerance toward groups never met; the Hajj abstract reports more belief in harmony across religions, so the line was unfair to the cited source. Reworded to low confidence on one study."
    - "Real example: removed 'on a riverbank' and changed 'comparable villagers' to 'people who did not attend'; neither detail is in an opened page."
theorist_fix_p8:
  date: '2026-12-20'
  agent: theorist
  triage:
  - 'absence-triage-T3: T3-10 (A3636)'
  opened:
  - 'Library grep for lottery, 2026-12-20: 10 notes; only clingingsmith-2009-impact-hajj concerns a pilgrimage (verified true, note status draft).'
  changes:
  - 'Best counter-evidence: the universal "exists" scoped to the library, with a search record. Grade unchanged.'
  run_check: 'Wording-only scope change; no sentence taken from a source.'
  status_change: 'verified to draft, reviewer_agent cleared; needs the skeptic recheck.'
---
## Claim
Taking part in a mass pilgrimage tends to strengthen the pilgrim's religious identity, reported well-being and goodwill toward fellow pilgrims, but the best evidence is one natural experiment and one field project, and the same crowds hold rival groups and fatal densities.

## Mechanism
1. A person commits time, money and effort to travel to a sacred site.
2. At the site the pilgrim joins a very large crowd doing the same rites at the same time.
3. The pilgrim sees the crowd as sharing the same identity. See [[self-categorization-theory]].
4. That perception lets the pilgrim act out a valued identity in public and feel close to strangers. Hardship is read as shared. See [[shared-fate]].
5. The pilgrim mixes with people from other regions, sects and classes who hold the same faith.
6. Identity and practice are stronger after return. Attitudes toward the groups met on the journey may soften.
7. Identification also makes density feel safe. Physical risk does not fall with it.

## Boundary conditions
- Depends on perceiving a shared identity. Low identifiers feel less safe as density rises.
- Mixing across groups appears to matter for attitudes to others.
- Subgroups keep their own boundaries inside the one gathering.
- Follow-up in the Indian project is one month.
- Outcomes are self-reported attitudes and feelings. Behaviour toward outsiders was not observed.

## Evidence
- [[durkheim-1912-elementary-forms]] proposed that religious assembly renews attachment to the group. Victor Turner later described pilgrim unity as communitas. Both are history. Turner is known here only through his critics.
- [[clingingsmith-2009-impact-hajj]]: Pakistan allocated Hajj visas by lottery. Winners, compared with losers, followed global Islamic practice more and local customs less. Belief in harmony among ethnic groups, sects and religions rose. Views on women's education and work became more favourable. Effect sizes were not read.
- [[tewari-2012-mass-gatherings-wellbeing]]: 416 pilgrims at the Magh Mela, a Hindu gathering that runs for a month, and 127 non-attending controls, measured one month before and one month after. Pilgrims reported a rise in well-being relative to controls.
- [[khan-2016-collective-participation-identity]]: the same project. One month later pilgrims identified more strongly as Hindu and prayed more. Controls did not change.
- [[hopkins-2015-explaining-effervescence]]: survey of the 416 pilgrims. Perceived shared identity predicted positive experience through enacting the identity and intimacy with others.
- [[alnabulsi-2014-hajj-density-safety]]: survey of 1,194 pilgrims in Mecca in 2012. High identifiers reported more safety at higher density. Low identifiers reported less.
- Other gatherings point the same way. A meta-analysis of 50 studies links felt effervescence to group identity and well-being [[pizarro-2022-collective-effervescence-meta]]; four studies of folk marches and demonstrations agree [[paez-2015-perceived-emotional-synchrony]]. Both rest mostly on correlations between self-reports, and the author teams overlap.
- Step 2, doing the rites together, has laboratory support only, and only for feelings. In a meta-analysis of 60 experiments, people who moved in time reported warmer feelings toward each other, and still did when the experimenter was blinded (g = 0.31, against 0.60 unblinded). Helpful behaviour is another matter: g = 0.07 in nine blinded experiments, 95% interval -0.19 to 0.33, which cannot be told apart from zero [[rennung-2016-synchrony-prosociality-meta]]. Nearly all were pairs or small groups in laboratories, not pilgrims.
- The three Indian papers are one project and count once. The ledger grades [[collective-effervescence-bonds-ritual-crowds]] as contested.

## Best counter-evidence
- [[eade-1991-contesting-the-sacred]] collects ethnographies of Christian shrines, including Lourdes and Jerusalem. Pilgrims, clergy and townspeople bring competing meanings to one site. Unity is not the default. The book was not opened; the note rests on the publisher's description. Two later papers soften the split: one argues that the unity account and the contest account overlap (Coleman 2002), the other that the answer depends on how one views the event's social structure (Di Giovine 2011). Both are recorded in the same note; neither has a source note.
- [[helbing-2007-crowd-disasters]] reads the Mina disaster of 12 January 2006 from video. Flow turned stop-and-go and then turbulent, and people fell. Shared devotion gave no protection. A second team found the same signature in footage of a 2010 festival disaster [[ma-2013-crowd-quakes]]. A third disputes the word turbulent for that festival [[gu-2025-collective-oscillations]].
- Mina, 24 September 2015, was deadlier and is less well documented. On the day the health ministry gave 700 deaths and named pilgrims who did not follow movement plans as a possible cause, before any inquiry [[saudi-moh-2015-mina-statements]]. A later clinical paper cites at least 2,431 deaths [[mehrvarz-2021-mina-trauma-management]], and a letter by two Tehran researchers says more than two thousand [[salamati-2016-mina-stampede-intervention]]. The letter takes its toll from Associated Press and Reuters tallies (its references 3 and 4). The clinical paper's abstract calls its figure official but does not say who issued it. The count itself is still disputed. Both papers are by Iranian teams, and Iran's pilgrims were the largest group of victims.
- No second lottery study of a pilgrimage is in the library (searched: library notes that mention a lottery, 2026-12-27, 10 notes; [[clingingsmith-2009-impact-hajj]] is the only one on a pilgrimage). The Hajj result is one country and one cohort.
- In the Indian project pilgrims chose to attend, so pilgrims and controls may differ in ways the design cannot remove.
- Hajj pilgrims from different regions reported different safety levels. Identification and perceived support accounted for the gap, by the authors' analysis [[alnabulsi-2014-hajj-density-safety]].

## Rival explanations
- Selection, not influence. Devout and healthy people go on pilgrimage. Only the lottery design answers this, and only for attitudes.
- Independent people responding to the same signal. Each pilgrim responds to the same rites, sermons and sacred place. The change may come from the religious content, not from the crowd.
- Effort justification. A costly journey gets rated as worthwhile.
- Intergroup contact. The lottery authors credit mixing with pilgrims from around the world. That is contact between groups, not crowd emotion. See [[ingroup-and-outgroup]].
- Expectancy. Pilgrims expect to return changed and say so. In a preregistered experiment, people who never moved together still predicted the published bonding results [[atwood-2022-expectancy-synchrony]].

## Real example
The Magh Mela in north India is a month-long Hindu gathering. Conditions are crowded and hard. Researchers measured pilgrims and people who did not attend, before and after one festival. Pilgrims came back reporting better well-being and stronger Hindu identity. The comparison group did not.

## How to use it
- Crowd management: reported safety depends on identification and on seeing others as supportive. Communicate to pilgrims as one group. Still set limits by measured density and flow. See [[crowd-safety-engineering]].
- Public health: count well-being gains next to disease and crush risks.
- Marketing: effortful shared journeys with a real common purpose go with attachment. Do not stage unity that is not there.
- Forecasting: expect stronger practice after return. Gains in tolerance rest on one lottery study, so forecast them with low confidence.

## How it fails or backfires
- Felt safety can delay the response to real danger. See [[crowd-crush]] and [[crowd-density-and-flow]].
- Stronger in-group identity can sharpen the line against outsiders. The Hajj study did not find this, but it is one study. See [[identity-fusion]].
- Rival groups contest the site. A unity message can inflame a group that feels left out.

## Diagnostic questions
- Did people choose to attend, or was attendance decided by something like a lottery?
- Which identity do pilgrims name: the whole faith, a sect, a nation, a village?
- Did they mix with other groups, or travel and lodge with their own?
- Is the outcome a feeling, a stated attitude or an observed act, and how long after return?
- What is the density at the narrowest point, and does anyone measure it in real time?
- Who else has a stake in the site, and do they tell the same story?
