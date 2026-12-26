---
id: crowds-follow-shared-identity-and-norms
type: claim
claim: Crowds act on shared identity and group norms, not mindlessness
grade: contested
supporting: [reicher-1984-st-pauls, postmes-1998-deindividuation, mcphail-1991-madding-crowd, schweingruber-2005-crowd-myths, adang-2015-project-x-haren]
opposing: [adang-2015-project-x-haren, tiratelli-2021-riot-patterns]
status: verified
author_agent: skeptic
reviewer_agent: librarian
last_checked: 2026-12-26
librarian_countersign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read; one changed passage at the end of the follow-up paragraph. Against the paez-2015 note (Method; Key findings): four studies of folkloric marches and protest demonstrations, two correlational, one semi-longitudinal, one experimental, participation went with stronger collective identity and identity fusion, abstract only with no sample sizes, self-report: match. Against the pizarro-2022 note (Method; Key findings): 50 studies, r = 0.52 for group identity in demonstrations; author field shows Paez, Rime, Basabe, Zumeta and Wlodarczyk on both papers, so calling it the same group is right. The narrowed absence line (no field study from outside the network that measures shared identity at an event and tests whether it guides conduct) is scoped to the library and carries its search; no note read here contradicts it. Lists: 6 distinct slugs exist, all verified true (adang-2015 sits on both lists). paez-2015 and pizarro-2022 in neither list is fair. Units: supporting 5, opposing 2. Grade contested follows. History rows for solid and contested on 2026-12-13 present. wording_check offline cross: 0 prose hits.", verdict: pass}
grade_history:
  - {date: 2026-12-13, grade: solid, reason: "seed grade from the build brief"}
  - {date: 2026-12-13, grade: contested, reason: "The negative half (not mindless) has independent support. The positive half (shared identity is the guide) rests on one research network, with no independent replication, meta-analysis or preregistered test, and the one independent large-N study reports limits to identity."}
skeptic_fix_p8:
  date: 2026-12-20
  agent: skeptic
  triage:
  - 'absence-triage-T3: T3-16 (A1065)'
  opened:
  - 'library/bench/paez-2015-perceived-emotional-synchrony.md, read in full (verified: true; note status draft).'
  - 'https://api.openalex.org/works/doi:10.1037/pspi0000014 (200): abstract rebuilt; 4 studies (2 correlational, 1 semilongitudinal, 1 experimental), folkloric marches and protest demonstrations, collective identity and identity fusion strengthened; no sample sizes; is_retracted false.'
  - 'library/frontier-2020s/pizarro-2022-collective-effervescence-meta.md, read in full (verified: true, status verified, group paez-rime-effervescence): 50 studies, demonstrations r = 0.52 for group identity; figure taken from the note, abstract not re-opened today.'
  - 'Notes liebst-2019-sources-effervescence and yudkin-2022-transformative-mass-gatherings: Method and Key findings read; neither measures group identity. newson-2018-football-warriors: Method to Replication and critique read; fusion and reported violence in a one-time fan survey, outside the network.'
  changes:
  - 'Follow-up search paragraph, last sentence: the universal absence line is replaced by what the outside field work shows (identity as an outcome of taking part, self-reported), followed by a narrower absence line on conduct with its search.'
  lists: 'unchanged. paez-2015 and pizarro-2022 are in neither list: they show identity rising with participation, not identity guiding what a crowd does.'
  grade_effect: 'none; contested stands. The positive half still has no independent replication or preregistered test of conduct; postmes-1998 is the only meta-analysis in supporting and comes from proponents.'
  twins: 'python3 tools/twins.py --slug paez-2015-perceived-emotional-synchrony: the ledger copies in collective-effervescence-bonds-ritual-crowds and parasocial-crowds-synchronize-like-physical-ones describe the four studies the same way. map/1-foundations-history/modern-turn/social-identity-model-of-crowds.md line 64 is scoped to conduct and holds.'
  status_change: verified to draft; reviewer_agent cleared; needs the librarian countersign.
---
## Why this grade

The claim has a negative half and a positive half. They stand on different ground.

Negative half: crowds are not mindless. Two separate schools agree. The British social identity school offers [[reicher-1984-st-pauls]], a case study of one riot where targets and participation were bounded. The American collective-behaviour school offers [[mcphail-1991-madding-crowd]] and [[schweingruber-2005-crowd-myths]]. The second coded 20 textbooks for seven crowd myths that specialists have rejected. This half is well supported, though the independent sources are a book and a textbook audit, not tests.

Positive half: shared identity and group norms do the guiding. Here independence fails. [[postmes-1998-deindividuation]] is a meta-analysis of 60 studies. It found that anonymity moves people toward situation-specific norms, not toward lawlessness. But its authors are proponents of the model it supports, and its studies are mostly lab experiments, not crowds. Reicher 1984 is one author's reading of one event. McPhail explains coordination by individual purposes, not by a common identity. So the independent school does not back this half.

The semi-independent and independent tests are mixed. [[adang-2015-project-x-haren]] saw spontaneous group identification in one Dutch riot. It also found that arrestees were not a cross-section: a minority fit a violence-prone profile. Its first author has co-written with the identity group. [[tiratelli-2021-riot-patterns]] is fully independent and uses 414 British riots. It finds a loop between action and identity. It also finds that identity explains less than assumed and that its weight changes by period.

One network, no independent replication, mixed outside tests. That is contested.

Follow-up search, 2026-12-13. The grade stays contested. One narrow part now stands alone: stronger identification with a group predicts joining its collective action. Two meta-analyses, [[vanzomeren-2008-simca]] and [[agostini-2021-collective-action-meta]], and an independent German lab, [[simon-1998-collective-identification]] and [[sturmer-2004-collective-identification-panel]], agree on it. That is about who joins, not about what guides conduct inside a crowd, so the positive half of this claim is no better supported than before. [[newson-2018-football-warriors]] is a partial outside test: among 465 Brazilian fans, group bonding plus felt threat went with reported violence and maladjustment did not. It measures identity fusion, a different construct, at one time point. A second narrow version, that anonymity moves people toward the group norm, was considered and not granted. [[huang-2016-anonymity-conformity-meta]] is the only independent check on [[postmes-1998-deindividuation]]. Its full text (https://ijoc.org/index.php/ijoc/article/download/4037/1544) pools 23 effects from 2,042 people, with single effects from -0.41 to 0.76, no test for publication bias, and no clear effect for two of three kinds of anonymity. [[chu-2026-anonymity-cyber-aggression]] pools surveys and finds anonymity goes with more online aggression. Outside the network, the library does hold field work that measured identity around crowd events. [[paez-2015-perceived-emotional-synchrony]] reports four studies of folkloric marches and protest demonstrations, two correlational, one semi-longitudinal and one experimental. Taking part went with stronger collective identity and identity fusion (note, Method; Key findings; abstract only, no sample sizes). The same group's meta-analysis pools 50 studies and gives r = 0.52 between effervescence and group identity in demonstrations ([[pizarro-2022-collective-effervescence-meta]], Key findings). Both treat identity as a result of taking part, measured by self-report. The 2015 abstract does not say when identity was measured, and neither source records what people did. So no field study from outside the network in the library measures shared identity at a crowd event and tests whether it guides conduct there. The nearest is the fan survey above, which ties fusion to reported past violence at one time point (searched: library grep 2026-12-20 for identity, identification and fusion crossed with march, demonstration, riot, festival, pilgrimage, football and gathering; outside-network empirical notes opened: [[paez-2015-perceived-emotional-synchrony]], [[pizarro-2022-collective-effervescence-meta]], [[newson-2018-football-warriors]], liebst-2019-sources-effervescence and yudkin-2022-transformative-mass-gatherings).

Narrow version graded solid: [[identification-predicts-collective-action-participation]]

## What would change the grade

Up to solid:
- A study by a team outside the Reicher, Drury, Stott and Spears network that measures shared identity before or during a crowd event and predicts who acts and what they target.
- An updated, independent meta-analysis of the deindividuation literature with bias correction.
- A preregistered test that pits identity against McPhail's individual-purpose account and against predisposition.

Down further: large-N event data showing that who is in the crowd predicts violence as well as identity measures do.

The claim could also be split. "Crowd action is patterned, not random" would grade higher than the identity mechanism.
