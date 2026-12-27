---
id: arendt-mass-atomization
type: model-card
title: "Arendt: atomized masses and totalitarian movements"
branch: 1
grade: contested
sources: [arendt-1951-origins-totalitarianism, satyanath-2017-bowling-for-fascism, mcadam-1986-high-risk-activism, pfundmair-2022-exclusion-radicalism, wolfowicz-2021-radicalization-risk-factors, ernst-2022-loneliness-meta-analysis, desmet-2022-psychology-totalitarianism, borch-2012-politics-of-crowds, mcadam-1993-social-ties-activism, opp-1993-dissident-groups-networks, sun-2023-mental-health-134-cohorts, da-silva-2023-significance-quest-meta]
related: [hoffer-true-believer, ellul-total-propaganda, canetti-crowd-types, le-bon-group-mind, need-to-belong, significance-quest, uncertainty-identity, clustering-and-weak-ties, resource-mobilization, preference-falsification, pluralistic-ignorance, networked-protest, what-died-and-why]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-27
skeptic_recheck_p8: {date: 2026-12-26, checked: "git diff ebc3b01: one body bullet changed (Best counter-evidence, Satyanath), two sentences reworded. Compared with the Method and Key findings of the satyanath-2017-bowling-for-fascism note (verified, re-signed 2026-12-20): newly collected association data, 229 towns and cities, interwar Germany; no link where a state's government was more stable. Numbers, the 15 percent figure, the correlation caveat, the 2025 critique lines and the link are as before; nothing added. Grade labels: validate.py reports no mislabelled link. wording_check --offline --cross --paths: 0 prose hits in this file.", verdict: pass}
glossary:
  atomization: "The loss of class, club and neighbourhood ties that leaves a person socially alone."
  mass (Arendt): "People who belong to no class or organized interest group and so have no settled political home."
  social capital: "The density of clubs, associations and personal ties in a place."
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Opened all eight source notes; all verified: true. Re-fetched the Open Library record for Arendt and the abstracts of Satyanath 2017, McAdam 1986, Pfundmair 2022 and Wolfowicz 2021: 229 towns, 15 percent, the stable-government exception, 720 and 241, 127 studies and 1,302 effect sizes match. Ernst (19 studies, 0.27) matches its verified note."
    - "Grade contested stands, not dead: the main counter-study is disputed in print (Hoffman and Guinnane 2025; reply by the authors 2022), McAdam is a different kind of movement, and exclusion experiments give some support. Not solid on either side: no replication or meta-analysis tests atomization. No ledger claim covers it; mass-formation-psychosis (dead) is cited only as a warning."
    - "Arendt framed as history; the Desmet reuse is flagged dead. Three rivals, ten sections, five diagnostic questions. \"Never exploit loneliness\" keeps the use section inside the ethics rule. No trade instructions."
  red_team:
    - "2026-12-13, verdict minor, fixed in place. Opened all eight source notes; re-fetched the abstracts of Satyanath 2017, McAdam 1986 and Hoffman and Guinnane 2025 on OpenAlex. All numbers match. Fixes: Claim and Boundary conditions no longer state the disputed recruitment evidence as settled, and the Claim no longer rests on the unverified product-of-rule reading; \"accepted applicants\" and \"1920s to 1933\" were not on any opened page and are removed; the critique sentence is reworded away from the abstract and now says the abstract does not name the paper and that the reply (2022) predates the 2025 publication; the trading and marketing lines are marked as untested analogy."
    - "2026-12-13, second red-team pass, verdict minor, fixed in place. Opened all eight source notes; re-fetched the Open Library description and the encyclopedia article for Arendt and the OpenAlex abstracts of Satyanath 2017, Hoffman and Guinnane 2025, McAdam 1986, Pfundmair 2022, Wolfowicz 2021 and Ernst 2022. All numbers match; no retraction flags. Fixes: Mechanism step 4 said the movement offers a complete world, which is on no opened page, now reduced to what the article supports; Boundary conditions stated the exclusion effect as settled although the review calls its evidence initial, now worded as initial evidence."
  fixes:
    - "Mechanism step 1: \"war, inflation and unemployment\" was not on any opened page; removed."
    - "Mechanism step 6: marked the \"product of rule\" half as not verified."
    - "Wolfowicz bullet: \"no single class of factors predicts strongly\" is not what the abstract says; reworded."
    - "Real example: removed \"sports and singing societies\"; not in the abstract."
theorist_fix_r5b:
  date: 2026-12-19
  agent: theorist
  scope: "Theorist fix pass 2, gate 5 (work/gate5/theorist-pass2.md), item 11."
  changes:
    - "Best counter-evidence, wolfowicz bullet: 'The abstract gives no estimate for isolation' replaced with the values the note now records: low integration .20 (attitudes, k = 21), .18 (intentions, k = 9), .11 (behaviour, k = 2, self-reported radical violence); disconnectedness .16, anomia .19 and social support -.12, attitudes only (Table 5); all in the small tier; the authors' conclusion on integration (section 8.2.2); .63 and .35 for comparison (Table 7). Stated as cutting both ways and as cross-sectional group differences from 2003 to 2020 OECD samples, not forecasts."
    - "Evidence: one sentence pointing to that bullet, so the 'no meta-analysis backs atomization as the cause' line stays exact."
    - "Grade unchanged: contested."
theorist_fix_r5c:
  date: 2026-12-19
  agent: theorist
  scope: "Theorist fix pass 3, 2026-12-19: the remaining abstract-era clause."
  changes:
    - "Best counter-evidence, wolfowicz bullet: 'attitudinal and experiential factors are too small for interventions on them to cut risk much' replaced by the range for attitudes (.00 to .43; section 6.3.1, Table 5) and the authors' statement that the data do not show that changing a factor changes the outcome (6.2.7, 7.4.1)."
    - "Grade unchanged: contested."
    - "wolfowicz-2021-radicalization-risk-factors was verified: true and status: verified when this was written; every figure was re-read in the note after the edit."
theorist_fix_r5d:
  date: 2026-12-19
  agent: theorist
  scope: "Theorist fix pass 4, 2026-12-19: comparison within one outcome."
  changes:
    - "Best counter-evidence, wolfowicz bullet: the comparison of attitudes estimates with behaviour estimates replaced by two within-outcome comparisons: behaviour, low integration .11 against .35 (interval .10 to .56) and .63 (k = 2), Table 7; attitudes, low integration .20 against criminal history .29 and a moderate tier up to .43, Table 5 and the note's What it changes in the map."
    - "Grade unchanged: contested."
    - "Removed from the theorist_fix_r5b block the caveat that wolfowicz-2021-radicalization-risk-factors was status: draft when cited; the note is verified: true and status: verified on 2026-12-19 (frontmatter re-read)."
recheck_r5:
  date: 2026-12-19
  agent: skeptic
  verdict: minor
  checked:
    - "Wolfowicz bullet checked in the Europe PMC full text: Table 5 risk estimates for attitudes run from .00 to .43 (dehumanization, k = 2); low integration .20 (k = 21), .18 (k = 9) and .11 (k = 2); disconnectedness .16, anomia .19, social support -.12; criminal history .29 for attitudes; .35 (.10 to .56) and .63 (k = 2) for behaviour; section 8.2.2 on integration; 127 studies published 2003 to 2020 in OECD countries. All match."
    - "The wolfowicz note read status: draft today after a librarian edit (verified: true); accepted after this check. Template sections complete. Grade contested holds. No 7-word run shared with the full text."
  fixes:
    - "Evidence: the absence sentence on replications and meta-analyses scoped to the library and given a searched record (library grep, 10 notes)."
theorist_fix_p8:
  date: '2026-12-26'
  agent: theorist
  triage:
  - 'work/cross-triage-rest.md (item R5, copied wording): arendt-mass-atomization, 2 rows (reword)'
  opened:
  - 'Note satyanath-2017-bowling-for-fascism read (Method; Key findings): 229 towns and cities; no link in states with more stable governments.'
  changes:
  - 'Best counter-evidence, Satyanath bullet: the data sentence and the federal-state sentence reworded in my own words. Meaning, numbers, names, hedges and links unchanged.'
  run_check: 'python3 tools/wording_check.py --offline --cross on this file after the edit: no prose hit on a changed line.'
  status_change: 'verified to draft, reviewer_agent cleared; needs the skeptic recheck.'
carryback_p8: {date: 2026-12-26, added: [mcadam-1993-social-ties-activism, opp-1993-dissident-groups-networks, sun-2023-mental-health-134-cohorts, da-silva-2023-significance-quest-meta], thin_lines_changed: 0}
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 against the four added notes: mcadam-1993 (same applicant files as 1986, one evidence group), opp-1993 (Leipzig survey, a year after), sun-2023 (134 cohorts, 0.11, -0.00 to 0.22; correction notice unread), da-silva-2023 (42 studies, .26 and .15, intentions). All match. carryback.py at min-score 5: no lead left that bears on atomization and joining. No ledger claim is a sibling. Grade contested unchanged. Fix in place: the da-silva bullet gave the network and need figures and left out the highest one in the same pool; r = .34 for the quest is now stated, with a pointer to the card that sets it against the second review. wording_check: 0 prose hits.", verdict: minor}
---
## Claim
Arendt argued in 1951 that totalitarian movements recruit from isolated people left over when class ties collapse; the recruitment data available, themselves disputed, point the other way, toward well-connected joiners, so the recruitment half of the thesis is held loosely and the rest is an untested lens.

## Mechanism
The steps are Arendt's argument in [[arendt-1951-origins-totalitarianism]], as catalogue and encyclopedia descriptions report them. The book was not opened and it measures nothing.

1. Classes, and the parties that spoke for them, break up. The descriptions opened do not list the causes she gives.
2. The people left over form a mass. They share no interest group and no settled loyalties.
3. Isolated people are lonely. Loneliness makes total loyalty attractive.
4. A movement demands the whole person. The encyclopedia article says such regimes aim to control every part of life; nothing more specific was opened.
5. Propaganda is aimed at the world outside the movement. Terror is the core of rule once power is held.
6. In power, the regime destroys the remaining ties between people. Isolation becomes a product of rule as well as a precondition. The opened descriptions state only the precondition half; the product half is a common reading and is not verified here.

Arendt wrote in the shadow of fascism. [[borch-2012-politics-of-crowds]] shows that theories of crowds and masses have tracked the fears of their period.

## Boundary conditions
- As an account of who joins before a movement takes power, it does badly on the available tests. Those tests are few and one is disputed.
- As an account of rule, step 6, it is not tested by any source here. It stays a plausible lens.
- At the level of individual psychology, experiments give initial evidence that brief exclusion raises radical intentions.
- Both can hold: exclusion raises appetite, and networks supply the route.

## Evidence
- [[pfundmair-2022-exclusion-radicalism]]: narrative review of experiments. Being shut out raised stated willingness to fight and die for a cause, approval of extreme parties and willingness to take illegal political action. The authors call the evidence "initial". Outcomes are intentions after a short manipulation.

No replication, meta-analysis or large preregistered study in the library backs atomization as the cause of totalitarian recruitment (searched: skeptic, 2026-12-19, library grep for atomized, atomised and mass society, 10 notes; the one meta-analysis among them is wolfowicz-2021, on radicalization risk factors in OECD samples from 2003 to 2020, and none is typed as a replication or a large preregistered study). That meta-analysis finds low integration and related measures to be small correlates of radical attitudes; it is set out under Best counter-evidence, because it also shows how modest they are.

## Best counter-evidence
- [[satyanath-2017-bowling-for-fascism]]: newly collected data on associations, covering 229 German towns and cities between the two world wars. One standard deviation more association density went with at least 15 percent faster entry into the Nazi Party. Clubs carried the movement. Where a federal state had a more stable government, the link did not appear. The result is a correlation across towns. A 2025 paper by two economic historians says mistakes in the statistics and in the handling of historical sources undercut two prominent studies of the Nazi rise. Its abstract does not name them; the title of a 2022 reply by two of the authors, which answers an earlier version and was not opened, ties the critique to this one. The dispute is open.
- [[mcadam-1986-high-risk-activism]]: 720 participants in Freedom Summer had more organizational memberships and stronger ties to other volunteers than 241 applicants who did not go. One democratic movement, so transfer is uncertain. The author's later paper on the same applicant files, [[mcadam-1993-social-ties-activism]], faults earlier work on ties, his own included, for not saying why ties matter, which features of a tie matter, or what happens when ties pull in opposite directions; it then fits a fuller model. Same applicant pool, so one evidence group. From a different lab and country, [[opp-1993-dissident-groups-networks]] surveyed Leipzig residents about the 1989 protests against a regime in power: incentives to march were concentrated in networks of friends, the main setting for mobilisation. The survey was taken a year after the events.
- [[wolfowicz-2021-radicalization-risk-factors]]: meta-analysis of 127 studies and 1,302 effect sizes. Risk is spread over more than 100 factors. For radical attitudes the risk estimates run from r = .00 to .43, so none is strong alone (same note, Key findings, section 6.3.1, Table 5), and the authors say the data do not show that changing a factor would change the outcome (Replication and critique, sections 6.2.7 and 7.4.1). The full text does give estimates for isolation and belonging, as pooled correlations (same note, Key findings, Tables 5 to 7), and they cut both ways. Low integration: r = .20 for radical attitudes (k = 21), .18 for intentions (k = 9) and .11 for behaviour, the last from 2 effect sizes of self-reported radical violence. For attitudes only: disconnectedness .16, anomia .19 and social support -.12 (Table 5). So isolation is a real correlate of radical attitudes. It is also a modest one: every one of these estimates sits in the review's small tier. Compared within one outcome: for behaviour, low integration (.11) is well below criminal history (.35, interval .10 to .56) and prior incarceration (.63, k = 2) (Table 7); for attitudes, low integration (.20) is below criminal history (.29) and the moderate tier, which runs up to .43 (Table 5; same note, What it changes in the map). The authors conclude that integration matters but is not among the strongest factors (section 8.2.2). That fits many small causes and does not fit isolation as the master cause. Limits: these are differences between groups in mostly cross-sectional samples, not forecasts; and the studies date from 2003 to 2020 in OECD countries, not from interwar movements (same note, Method and Replication and critique).
- [[ernst-2022-loneliness-meta-analysis]]: pandemic lockdowns were a large natural rise in isolation. Across 19 longitudinal studies loneliness rose by a standardized mean difference of 0.27, a small amount. [[sun-2023-mental-health-134-cohorts]] pooled 134 cohorts and found no clear change in general mental health in the general population (0.11, 95% interval -0.00 to 0.22). A 2025 BMJ correction notice to that paper exists; its text was not read, so the figure is the original's. The ledger grades [[lasting-isolation-residue]] `hypothesis`.
- [[da-silva-2023-significance-quest-meta]]: a meta-analysis of 42 studies by a team outside the theory's home lab. Violent-extremist intentions correlated more with having a radical network (r = .26) than with the need for significance that exclusion is said to feed (r = .15). The same pool puts the quest itself higher than either (r = .34); a second review puts that factor much lower, see [[significance-quest]]. Every outcome was a stated intention, and most designs were cross-sectional.

The counter-evidence is itself disputed and partly from a different kind of movement. That is why the grade is `contested`, not `dead`. No ledger claim covers atomization directly.

## Rival explanations
- Selection, not influence. Movements recruit through existing clubs, churches and friendships. The connected are reached first and join first.
- Independent people responding to the same signal. Economic collapse and a failing government push many people toward radical parties at once, whatever their social ties. The stable-government result in Satyanath fits this.
- Reverse order. Isolation is produced by terror and informers after the takeover. It is a result, not a cause.

## Real example
Interwar Germany. On Arendt's account the Nazi Party should have grown fastest where people were most cut off. [[satyanath-2017-bowling-for-fascism]] counted clubs and associations in 229 towns and cities. Party entry was faster where associational life was denser, and party membership in turn predicted votes. The finding is contested in print, so the fair reading is narrow: the best available town-level data do not show that isolation fed the party.

## How to use it
- Trading: treat "lonely retail crowd" stories about a mania with doubt. By analogy with the recruitment data, coordinated buying is more likely to run through dense ties, such as forums and group chats. No source here tests this in markets. Look for the network. Mechanism only. See [[retail-herding]].
- Marketing: by the same analogy, expect adoption to run through existing groups more than through isolated individuals. Not tested by the sources here. See [[clustering-and-weak-ties]].
- Sales: a referral inside a real association carries trust. Offer real membership and real contact, and never exploit loneliness.
- Detection: beware the modern reuse of the idea. [[desmet-2022-psychology-totalitarianism]] claims isolated, anxious populations fall into a hypnosis-like state. The ledger grades [[mass-formation-psychosis]] `dead`.

## How it fails or backfires
- Treating clubs and community as a vaccine against extremism. Dense networks spread whatever enters them.
- Aiming prevention at the lonely and missing the organized.
- Using "the masses" as a label for opponents. It blocks the search for the recruiting network.
- Inferring a rise in extremism from a rise in loneliness. The measured rise was small, and the ledger grades [[trust-migration-from-institutions-to-in-groups]] `hypothesis`.

## Diagnostic questions
1. Are the joiners less connected than comparable non-joiners, or more?
2. Through which existing organizations did recruitment run?
3. Did isolation come before the movement's rise, or after it took power?
4. Is the evidence about stated intentions in a study or about real membership?
5. Is "atomized" measured, or is it a label applied afterwards?
