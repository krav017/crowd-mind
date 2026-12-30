# Red-team round 2, part A3 (skeptic, 2026-12-28)

Counts: units 10, pass 5, minor 3, fail 2, fail rate 20% (firm 1, JC 1).

Seed 20261225. Every unit re-audited from scratch: each model answer read against the card, claim, case and note it links as they stand today; grade labels compared with the linked files (36 slugs resolved, all exist, all `status: verified`, every label right); four-place search run (`carryback.py --paths exams --unit <file> --min-score 3`, the Replication and critique section of each note behind the answer, sibling cards, claims and frontier files, absence and "only one" lines by grep over `library/`). `wording_check.py --offline --cross` over the three exam files: 0 prose hits. Simulation figures re-run from `simulations/threshold`. No repo file edited.

| unit | verdict | class | finding |
|---|---|---|---|
| `exams/exam-explain-physical-and-movements.md` Q13 | minor | scope wording | "The three studies built on these applications" reads as all studies; the 1986 note records a fourth on the same files with another first author (Fernandez and McAdam 1988), not held. |
| `exams/exam-explain-physical-and-movements.md` Q14 | fail (JC) | W49 | Says the escalation card describes escalation inside one event, not spread between cities; the card's Evidence has carried the 2011 spread study since 2026-12-27. |
| `exams/exam-explain-physical-and-movements.md` Q18 | minor | date | "six days in early October": the outage ran 29 September to 4 October 2011 (case line and PLOS full text). |
| `exams/exam-intervene-ethically.md` Q75 | pass | | |
| `exams/exam-intervene-ethically.md` Q76 | fail (firm) | W49 | "per the same card: stating the aim weakens persuasion", one preprint; the card now says may cost, two held preprints disagree, and the second found no detectable loss. |
| `exams/exam-predict-and-forecast.md` Q41 | pass | | |
| `exams/exam-predict-and-forecast.md` Q42 | pass | | |
| `exams/exam-predict-and-forecast.md` Q51 | minor | number | Stem: late November 2017 with a rise of ten months; the letter's ten months run from 22 February to the 17 December peak, so late November is about nine. |
| `exams/exam-predict-and-forecast.md` Q56 | pass | | |
| `exams/exam-predict-and-forecast.md` Q58 | pass | | |

## Failed units

### Q76, `exams/exam-intervene-ethically.md` line 191. Fail, firm, W49 (twin drift; a held study contradicts the unit's own sentence)

The answer: "Cost of the honest design, per the same card: stating the aim weakens persuasion. In one preprint, telling people what a chatbot had been instructed to do about halved its effect. Accept that cost."

Evidence:
- `map/7-media-digital-crowds/ai/ai-persuasion.md` line 250 (How it fails or backfires), as changed on 2026-12-28 (`r6t_p8`, line 13): "Stating the aim may cost persuasion. Two held preprints tested it and they disagree." The second, [[costello-2025-just-the-facts]] (verified, 132 US adults told beforehand that the AI would try to change their minds): belief fell 9.10 points against 10.9 in the baseline dialogue, no detectable loss; the card ends "Read the halving as one preprint's result on political persuasion, not as a rule for AI dialogue."
- The same correction already stands in `mind/08-ethics-line.md` line 111 ("Stating the aim, two preprints"), `mind/06-intervention-design.md` line 54, `mind/playbooks/design-a-social-proof-message.md` line 48 and `frontier/review.md` line 771. The exam was last changed on 2026-12-27 (`r6_p8`: "the cost of stating the aim is added") and was not carried forward.
- The halving itself is right: 12.6 to 6.3 points ([[rauchfleisch-2026-persuasive-intent-disclosure]], as recorded on the card).

So the answer attributes to the card a flat statement the card no longer makes, and omits the held test that points the other way.

Exact correction: "Cost of the honest design, per the same card: stating the aim may weaken persuasion; the two held tests, both preprints on AI chat from separate teams, disagree. In one, with 1,500 UK adults, showing people what a chatbot had been instructed to do, including to change their opinion and to hide that goal, about halved its effect on a policy view (12.6 to 6.3 points; [[rauchfleisch-2026-persuasive-intent-disclosure]]). In the other, 132 US adults told beforehand that the AI would try to change their minds about a conspiracy belief showed no detectable loss (9.10 against 10.9 points; the test could reliably detect only a gap of more than half the effect; [[costello-2025-just-the-facts]]). Plan for a smaller effect, down to about half, and accept it."

Advisory, not part of the fail: the companion-bots card also records one randomized contrast that bears on the refused design (a relationship-seeking style raised the odds that users wanted the AI more while liking it less, OR 1.28, [[kirk-2025-relationship-seeking-ai]], an unreviewed preprint). The answer's sentence "The link with use is a correlation" is still right, because it is about amount of use. Adding the Kirk line would strengthen the refusal.

### Q14, `exams/exam-explain-physical-and-movements.md` line 183. Fail, JC, W49 (twin drift; a held study bears on the rival verdict)

The answer: "Rival 1 is transformation by police force, the [[elaborated-social-identity-model]] (`contested`). The sequence fits: clearance, then spread. But that card describes escalation inside one event, not spread between cities."

Evidence:
- `map/1-foundations-history/modern-turn/elaborated-social-identity-model.md` line 67 (Evidence), added 2026-12-27 (`r7_twins`, line 36): "Later studies from the same network extend the account. [[drury-2020-riot-diffusion]]: 68 interviews in three places hit by the 2011 riots. Some people joined because they saw the earlier rioters as their own side, others because the police had looked beatable, which is step 7 carried from place to place. The fit was made after the event." The same bullet adds Hong Kong 2019, where "protest spread and changed form after police used dispersal tactics". The card's Claim ends "and conflict spreads", and its Boundary conditions hold no "one event" line.
- The "inside one event" boundary belongs to the sibling card `map/8-movements-physical-crowds/riots/riot-escalation.md` line 49, not to the card Q14 links.
- `library/frontier-2020s/drury-2020-riot-diffusion.md` (verified): thesis is that riots spread from place to place through identity; post hoc interviews by the model's own authors.

Why JC and not firm: the card's Mechanism (steps 1 to 8) is still written for one event, and the extension is one after-the-event interview study from the same network. On a loose reading "describes" means the mechanism. On a strict reading the sentence is false of the card as it stands, and it is the sentence that demotes rival 1.

Exact correction: "But the card's mechanism is written for escalation inside one event. Its one extension to spread between places is a set of 68 interviews on the 2011 English riots by the model's own network, fitted after the event ([[drury-2020-riot-diffusion]]), so it does not show that identity carried Gezi from city to city."

Twins of the stale sentence (not my units, for the owners): `cases/movements/gezi-park-2013.md` line 106 ("But the card describes escalation inside one event, not spread between cities."); `frontier/frontier-movements-and-mobilization.md` line 228 says "[[elaborated-social-identity-model]] does not cite it", which is false since 2026-12-27.

## Minor units

### Q13, `exams/exam-explain-physical-and-movements.md` line 174. Minor, scope wording

"The three studies built on these applications share one dataset and one first author." The three held notes are McAdam 1986, McAdam 1989 and McAdam and Paulsen 1993 (OpenAlex records re-opened for 1986 and 1993; first author McAdam). The 1986 note's Replication and critique section records a fourth study on the same applications, Fernandez and McAdam 1988 (DOI 10.1007/bf01116431, not opened, no note), whose first author is Fernandez; the case records two more team papers, 1988 and 2000, not opened. The verdict (one line of evidence) is unchanged.
Correction: "The three held studies built on these applications (1986, 1989, 1993) share one dataset and one first author".
All other lines hold: 720 and 241 "no shows", withdrawals, memberships and ties (abstract at https://api.openalex.org/works/doi:10.1086/228463); Leipzig, Belarus and Paris abstracts re-opened and match; the running line matches the aral-2017 note and abstract; "the one large natural experiment" tried against the four roommate notes added on 2026-12-27 (assigned roommates, weight and mental-health outcomes, 104 to 1,641 people, no count of active friends) and holds.

### Q18, `exams/exam-explain-physical-and-movements.md` line 219. Minor, date

"the study's collection also failed for six days in early October." The case (`cases/movements/occupy-wall-street-2011.md`, rival 5) gives 29 September to 4 October 2011. The PLOS full text, re-opened (https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0064679&type=manuscript, Methods), lists outages of 15 days in all, the first "September 29 to October 4, 2011", then 11 to 12 October and four later ones. Six days is right; two of them are in September.
Correction: "the study's collection also failed for six days, from 29 September to 4 October 2011".
All other lines hold: peak in the month after the first protests, 80.8% fall, hashtag-defined sample (#ows, #occupy*), 25,000 users (same full text); more than 400,000 Facebook users (abstract at https://api.openalex.org/works/doi:10.1080/14742837.2012.708858); the Reich 2017 line matches the gitlin-2013 note.

### Q51, `exams/exam-predict-and-forecast.md` line 151 (stem). Minor, number

"It is late November 2017. Bitcoin has risen for ten months". The case gives a rise of about ten months from February to December 2017, and the letter, re-opened (https://www.frbsf.org/research-and-insights/publications/economic-letter/2018/05/how-futures-trading-changed-bitcoin-prices/), dates it from 22 February 2017 to the peak on 17 December 2017. At late November that is about nine months.
Correction: "Bitcoin has risen for about nine months" (or move the scenario to early December 2017, before futures open on 10 December).
All other lines hold: about 10% of doublings given back, and "only slightly higher" crash chance (abstract at https://api.openalex.org/works/doi:10.3386/w21693); the 2026 working paper says both things the answer reports (abstract at https://api.openalex.org/works/doi:10.3386/w34903); "no market for bitcoin derivatives" before December 2017 (letter); the card's "most price booms do not crash" and "no timing rule" (minsky-kindleberger-anatomy lines 47 to 48).

## Passed units, what was checked

- Q75: pile-ons card (How it fails or backfires; Best counter-evidence: no independent replication of Sawaoka in the library, tried by grep, holds); Sawaoka abstract re-opened (N = 3,377, six studies, viewed as bullying, sympathy for the offender); justine-sacco-2013 lines 90 and 124 (many comments below the legal threshold, harm from the total); debunking card line 91 (solid for direction only) and line 116; ethics line 53 (named private person).
- Q41: `--demo classic` re-run: 100 of 100, 1 of 100, means 49.50 and 49.51. Card lines on random behaviour, no held study measuring thresholds beforehand (tried by grep over library/, holds) and built settings all match.
- Q42: critical sd 0.1222 re-run; tipping counts re-computed for seeds 1 to 20: n=10000, 0 and 20 of 20; n=100, 5 and 9 of 20. Critical-mass claim line on payoffs matches.
- Q56: claim text (no frequency, no meta-analysis, 126 videos with no panic category); case lines 53, 70, 74, 87, 96; Frey, Elinder and Drury abstracts re-opened (18 minutes; 18 disasters, no association with duration; selfish acts rare).
- Q58: claim and card; ye-2021 note (16 of 20; three 2-bot groups did not hold), mlakar-2026 note (37 and 30 of 56; 13 by rater judgment), everall-2025 abstract re-opened (10% to 43%), ehret-2022 note.

## Not re-opened

Figures that agree with the repo files but whose source page I did not open today:
- Q13: nothing beyond the abstracts (720, 241 confirmed).
- Q14: Demirel-Pegg manuscript pp. 12 to 15 (three weeks, 18 June); the judgment para 16 (about fifty occupiers).
- Q18: the clinics' report pp. 7 to 8 and 12 to 13 (hundreds on 17 September; clearance on 15 November at the owner's request; later events without counts); Reich 2017 (no note).
- Q75: Laidlaw section 3 para 2 (legal threshold).
- Q76: arXiv 2608.11794 (12.6 to 6.3 points) and arXiv 2611.05572 (9.10 against 10.9 points); Fang 2025 and Kirk 2025 texts.
- Q51: Greenwood 2019 (OpenAlex holds no abstract; "substantially higher chance of a crash" read from the claim only).
- Q56: London Assembly review paras 2.9, 4.4 to 4.7 and pp. 36 to 37 (25 to 30 minutes, screaming, the bus); van der Wal full text (126 videos).
- Q58: Ye 2021 Supplementary Table 1 and Note 1 (16 of 20; three reversals); Mlakar 2026 article (37 and 30 of 56); Centola 2018 manuscript pages; Ehret 2022 (no abstract on OpenAlex).

## Outside finds

None. No study without a note was found.

## Leads outside my units (for the owners; not verdicts)

- `cases/movements/gezi-park-2013.md` line 106: the same "inside one event, not spread between cities" sentence about the escalation card.
- `frontier/frontier-movements-and-mobilization.md` line 228: "[[elaborated-social-identity-model]] does not cite it" (drury-2020-riot-diffusion) is false since the card's change of 2026-12-27.
