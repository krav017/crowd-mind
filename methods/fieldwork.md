---
id: fieldwork
type: note
title: "Fieldwork: how crowds are studied on the ground"
status: verified
author_agent: modeler
reviewer_agent: skeptic
last_checked: 2026-12-30
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "every stated grade compared with the linked card or claim; all match"
    - "every number traced to the linked source note or claim file"
  fixes:
    - "section 1: 'field and archival work' removed from the mcphail-1983 description; the red-team pass removed that phrase from the source note because the abstract does not support it"
    - "section 4: stott-1998 and reicher-1984 were implied to be ethnography; their notes record no data sources, now stated"
    - "section 6: vanumu-2020 was listed as a press-report database; its note says sources are mostly reports, now worded so"
modeler_fix_r6:
  date: 2026-12-20
  agent: modeler
  location: "section 6, paragraph on databases"
  old: "All four databases, Yang 2024 included, were said to be built from press reports."
  new: "One sentence split into four. Feliciani 2023 and Hsieh 2009 stay press-based. Yang 2024 is described as mostly news: 246 of 293 incidents from the Factiva search, 47 from Wikipedia and a crowd-safety website. Vanumu 2020 keeps its own wording and is no longer under the press-report heading. The figures 215 events 1980 to 2007 (Hsieh) and 293 disasters 1989 to 2021 (Yang) are unchanged and match their notes."
  note_location: "library/frontier-2020s/yang-2024-crowd-disaster-database.md, Method, Sources paragraph (paper sections 4.1, pp. 5 to 6); Hsieh figures in library/bench/hsieh-2009-human-stampedes-epidemiology.md, Key findings"
recheck_r6:
  date: 2026-12-20
  agent: skeptic
  verdict: minor
  checked:
    - "Section 6, database paragraph (line 123), all four changed sentences. Feliciani: press and media reports (note Thesis, Method). Hsieh: LexisNexis then English-language news sites, 215 events from 1980 to 2007 (note Method, Key findings). Yang: 293 disasters, 1 January 1989 to 31 December 2021; 246 from the Factiva search and 47 from Wikipedia and a crowd-safety website (note Method, Definition and Sources). 246 + 47 = 293."
    - "Cited notes feliciani, hsieh, yang and vanumu are verified: true and status: verified."
    - "Own words: no run of 7 or more words shared with the Yang paper text on pp. 5 to 6 or the Vanumu paper."
  fixed_in_place:
    - "Vanumu sentence. Before: 'is a compilation drawn mostly from reports.' After: 'is a compilation drawn from reports, journal papers and web searches.' The Vanumu note (Method) lists those three sources and its 2026-12-13 red-team entry removed the earlier 'mostly reports'; the paper (section 2) names reports, journal publications and search engines with no share for any. A cut that narrows to the note's wording; no figure changed."
  opened:
    - "https://publikationen.bibliothek.kit.edu/1000172908/154187255 (HTTP 200, 5,574,416 bytes): PDF p. 6, section 4.1, gives 293 in all, 246 from the Factiva keyword search (47 of them only from Chinese news) and 47 more from the supplementary sources, Wikipedia and a crowd-safety website."
    - "https://collective-dynamics.eu/index.php/cod/article/download/A83/102 (HTTP 200, 854,366 bytes): section 2 lists the data sources as reports, journal publications and search engines."
    - "https://api.openalex.org/works/doi:10.17815/cd.2020.83 (HTTP 200): abstract re-read."
  not_changed: "The older review.fixes entry for section 6 still says the Vanumu note says 'mostly reports'. It is a dated history line and was left as written; this block supersedes it."
modeler_fix_r6z:
  date: 2026-12-20
  agent: modeler
  reverses: "modeler_fix_r6, which misread Yang 2024 as mostly news with 47 incidents from Wikipedia and a crowd-safety website"
  location: "section 6, paragraph on databases, Yang sentence"
  old: "[[yang-2024-crowd-disaster-database]], with 293 disasters from 1989 to 2021, is mostly news: 246 incidents came from a Factiva news search and 47 from Wikipedia and a crowd-safety website."
  new: "So is [[yang-2024-crowd-disaster-database]], with 293 disasters from 1989 to 2021. Yang found 246 of them through a Factiva news search and 47 through Wikipedia and a crowd-safety website, but every incident had to have been reported by a well-known news publisher, and each was coded from up to three news articles."
  why: "The 47 were found through those websites, not coded from them. Yang inclusion rule II (PDF p. 5) requires news reporting; up to three news articles per disaster were downloaded as the data source (p. 6); section 4.2 (p. 6) codes those articles. So all 293 are coded from news, and the pre-r6 wording 'built from press reports' was right for Yang. Feliciani and Hsieh sentences unchanged. The skeptic's Vanumu wording from recheck_r6 ('reports, journal papers and web searches') is kept as is."
  opened:
    - "https://publikationen.bibliothek.kit.edu/1000172908/154187255 (HTTP 200, 5,574,416 bytes): p. 5 section 4.1 and rule II read; p. 6 supplementary sources, three-article rule, 246 identified through Factiva and 47 identified through supplementary sources, start of section 4.2 read."
  status_change: "verified to draft; reviewer_agent cleared pending a new review"
recheck_r6z:
  date: 2026-12-20
  agent: skeptic
  verdict: pass
  scope: "Skeptic recheck of modeler_fix_r6z (section 6, database paragraph, Yang sentences)."
  opened:
    - "https://publikationen.bibliothek.kit.edu/1000172908/154187255 (HTTP 200, 5,574,416 bytes, 15 pages; characters counted per page, p. 7 at 1,977 read by eye as an image): rule II (p. 5); supplemental sources, same rules, up to three news articles per disaster as the data source, 246 through Factiva and 47 through the supplemental sources (p. 6); section 4.2 codes the news articles (p. 6); Fig. 3 (p. 7). Read with line breaks removed, then searched with spaces and hyphens removed."
    - "Notes feliciani-2023-crowd-accident-trends, hsieh-2009-human-stampedes-epidemiology and yang-2024-crowd-disaster-database (signed verified today, review_r6sign4) and vanumu-2020-human-stampedes-overview (verified)."
  checked:
    - "'So is [[yang-2024-crowd-disaster-database]]' (built from press reports, like Feliciani and Hsieh): Yang rule II (p. 5) and coded news articles (p. 6). 293 disasters, 1989 to 2021 (Yang note, Definition and Key findings). 246 through a Factiva news search and 47 through Wikipedia and a crowd-safety website (p. 6); well-known news publisher (p. 5); up to three news articles each, coded (p. 6, section 4.2). Hsieh 215 events, 1980 to 2007, and the Vanumu sentence unchanged and match their notes."
    - "The earlier recheck_r6 lines that passed 'mostly news' are superseded history; this block replaces them."
    - "All 55 body wikilinks resolve to status verified files after today's signing. Wording agrees with the other six r6z files. 7-word check of the body and the r6z block against the Yang full text and the three abstracts: no shared run."
  fixes: []
r6_p8: {date: 2026-12-27, changed: "opening line scoped to riots and crushes, since the guide itself lists tests with volunteers and drills; section 2: self-selection added to the survivors bias, the held survey-sponsor study added to the setting bias with its design, direction, condition and the null its note records, the panic claim's gloss set to the reasons its file gives and the nearest held video dataset named; section 3: the two camera studies marked as one team, a paragraph on unannounced drills added from two held notes; section 4: a fourth study, an embedded ethnography with police co-authors, added, the Euro 2004 design line set to the hedge the claim file gives, the fire study's three record sources given in full, police records and event counts added as outside methods with their limits; section 5: the safe-limit absence line carries its search, the pressure indicator is marked as tested after the event only, a held simulation of alarms added; section 6: the opening line says an inquiry's reach depends on its powers, the 1989 inquiry, the quashed first inquests and the 2016 inquests added, the Duisburg court expert report and the Hong Kong watchdog added with their limits, a fifth database added, the English-language tilt added, the can-show line gives counts of recorded accidents and says the lists hold no safe gatherings; table and checklist follow; no grade label changed"}
skeptic_r6_p8: {date: 2026-12-27, checked: "git diff e38ced7 read in full (38 lines added, 22 removed) and the whole body. Every changed or added sentence compared with the note, claim or card it rests on: tannenberg-2021, proulx-1991, forssberg-2019, stott-2025, baudains-2013, ball-2012, castro-2022, steinert-threlkeld-2021, kim-2026, jones-2017, gerlach-2021, ipcc-2020, edelmann-2026, drury-2009-london-bombings, van-der-wal-2021, philpot-2020, liebst-2019, stott-2008, aguirre-2011, ma-2013, hillsborough-independent-panel-2012-report, hsieh-2009, feliciani-2023, de-almeida-2019; the claims mass-panic-in-disasters-is-rare, bystander-apathy and indiscriminate-policing-escalates-crowd-conflict; the cards crowd-safety-engineering, elaborated-social-identity-model, sport-crowds and preference-falsification. Abstracts opened again at OpenAlex for nine of the newly linked studies (Kim, Tannenberg, Edelmann, Stott 2025, Baudains, Forssberg, Castro, Steinert-Threlkeld, Proulx, the last also on the IAFSS page): design, counts and direction match. The unchanged figures re-read in 18 more notes. All 68 body links resolve to verified files; every grade label equals the linked grade; no linked card, claim or note changed after e38ced7. Both leads in r6-o3-leads are cured; the file has no section in r6-leads and was not in the M1 sample. Absence and thinness lines tried by grep over library, map, ledger claims, cases and frontier: no held note states a safe density limit (the per-square-metre figures are in five notes, all single events or tests); no held prospective test of a warning indicator (the 2026 CCTV note is a record only); the camera count has no independent replication; seven solid claims, one on dense crowds. carryback.py at score 3: 29 candidates read, none contradicts a sentence here. wording_check --offline --cross: 0 hits. validate: 0 errors.", fixed_in_place: ["section 4: 'Two outside teams count events' now reads 'Two outside studies measure protest': the Chile study has one author and the image study estimates crowd size and violence per city and day, not a count of events", "section 4: the Chile panel figures marked as read in the preprint, as the castro-2022 note says"], advisories: ["section 6, Duisburg bullet: the held note landgericht-duisburg-2020-loveparade-einstellung says the court relied on the expert's written opinion when it ended the trial; 'never tested in a judgment' stays true and equals both notes", "section 4: the can-show line now sits under the paragraphs on archives and event counts, which do give frequencies"], verdict: minor}
r6t_p8: {date: 2026-12-28, changed: "section 4: the design role of the Euro 2004 evaluators is given as not confirmed, with what the corrected stott-2008 note does record (two authors shared with both guideline papers, Euro 2004 used as an example in the later one), checked against the 2008 and 2007 abstracts at OpenAlex (opened 2026-12-28); the McPhail lead needed no change; no grade label changed"}
skeptic_r6t_p8: {date: 2026-12-28, checked: "git diff HEAD read (one bullet in section 4 rewritten). Compared with the note stott-2008 as it stands (Replication and critique: design role not confirmed, abstract silent, full text not opened, Stott and Adang on both guideline papers, the 2007 one uses Euro 2004 as an example) and with the author lists of the notes reicher-2004 and reicher-2007. Abstracts re-fetched at OpenAlex: 10.1037/a0013419 (no design role stated) and 10.1093/police/pam067 (names Euro 2004 as an example of its guidelines applied); both 200, not retracted. The claim indiscriminate-policing-escalates-crowd-conflict does treat the design role as unconfirmed. McPhail lead: already cured here; the 1983 abstract (OpenAlex, 200) says 15 years of research and names no study types, and a grep of map, mind, exams, synthesis, cases, frontier, ledger and applications finds no live copy of the old phrase. No grade label changed. wording_check --offline --cross --paths: 0 prose hits.", verdict: pass}
redteam_fix_r2: {date: 2026-12-30, changed: "section 3: the metro drills are no longer called unannounced, and what the paper does and does not say about forewarning is stated; the same fact followed in the opening paragraph and the section 7 table row"}
skeptic_redteam_r2: {date: 2026-12-30, checked: "commit diff read whole. Section 3, the opening paragraph and the section 7 row against the notes proulx-1991 (Method: silent on forewarning, the two staff of drill 2 knew; five drills, 12 cameras, one run each) and forssberg-2019 (unannounced drills, six kinds of premises, 2,486 times): match; no other line in methods/ calls the metro drills unannounced. wording_check --offline --cross: 1 prose hit of 7 tokens, in untouched text", verdict: pass}
---
# Fieldwork: how crowds are studied on the ground

A riot or a crush cannot be staged in a laboratory. It must be watched, filmed, measured or asked about. Volunteers can be walked through a test (section 5), and a drill can be run on real passengers (section 3). This guide lists the field methods behind the cards in branch 1 and branch 8, and what each can and cannot show. It follows [[evidence-literacy]].

Classic theory had no field method. [[lebon-1895-crowd]] argued from anecdotes. The card [[le-bon-group-mind]] and the claim [[the-group-mind]] are graded dead; see [[what-died-and-why]].

## 1. Systematic observation

The rule comes from [[mcphail-critique]], graded contested: describe and count before you explain.

1. **Change the unit.** Do not record "the crowd". Record the gathering and the separate acts inside it.
2. **Follow the life cycle.** People assemble, act together and apart, then disperse.
3. **Count.** For each act, record what share of people did it and for how long.
4. **Explain last.**

[[mcphail-1983-gatherings]] reviews about 15 years of research on behaviour inside gatherings and reports recurring elementary forms of behaviour across gatherings, demonstrations and riots. Its abstract does not say what kinds of studies it covers. [[mcphail-1991-madding-crowd]] is the book-length version; its text was not opened.

Other examples of structured observation:

- [[stott-2008-tackling-hooliganism]] combined a structured observation of police and fans at Euro 2004 with a fan survey. See [[policing-legitimacy]] and [[sport-crowds]].
- [[templeton-2018-walking-together]] tracked 280 walking trajectories.

**Can show:** what people did, in what share, in what order. **Cannot show:** why. A perfect count of acts still gives no forecast. Counting needs video or trained observers.

## 2. Interviews and surveys

Interviews are the main source for what crowd members thought they were doing.

- [[drury-2009-london-bombings]] coded accounts from more than 90 survivors and 56 witnesses of the 7 July 2005 bombings.
- [[dezecache-2021-mass-shooting]] interviewed 32 survivors of the Bataclan attack.
- [[sieben-2023-love-parade-eyewitnesses]] coded 136 police witness statements, sampled at random from about 900.
- [[alnabulsi-2014-hajj-density-safety]] surveyed 1,194 pilgrims in Mecca.

Four biases come with the method.

1. **Retrospection.** The account is given after the event. The notes on [[drury-2009-everyone-for-themselves]] and [[dezecache-2021-mass-shooting]] list retrospective self-report as a limit.
2. **Survivors only.** The dead are not interviewed. Those who speak also chose to: the note on [[drury-2009-london-bombings]] lists its accounts as self-selected.
3. **The setting shapes the account.** Statements given to police may be shaped by the legal setting ([[sieben-2023-love-parade-eyewitnesses]]). A survey has a setting too. In existing Afrobarometer surveys of over 228,000 people in 37 African countries (the abstract's counts), the belief that the government had ordered the survey went with biased answers on trust, approval and perceived corruption. That held in more autocratic countries and not in more democratic ones ([[tannenberg-2021-autocratic-bias]]). The author reads it as self-censorship in the regime's favour. Nobody assigned the belief, so the study is observational. Its note also records an eight-country study of the same survey programme that found no systematic difference by that belief (abstract only, no source note).
4. **Self-report is not physical fact.** [[alnabulsi-2014-hajj-density-safety]] measured reported safety, not physical safety. High identifiers felt safer at higher density.

**Can show:** perception, motive, felt identity, what people say they saw. **Cannot show:** rates of behaviour across a whole crowd, or cause. This is one reason [[mass-panic-in-disasters-is-rare]] is graded contested: its claim file says the support is case studies, small interview samples and narrative reviews, and that no source gives a frequency of panic. The claim file asks for a multi-event dataset built from video or official records, not from survivor recall, with a definition of panic flight set in advance. The nearest held dataset is the video coding in section 3. It has no code for panic or for helping. See [[panic-myth]] and [[collective-resilience]].

## 3. Video and CCTV coding

Recordings remove recall. Coders watch footage and apply a fixed scheme.

- [[philpot-2020-cctv-intervention]] coded surveillance footage of 219 public conflicts in three countries. In 9 of 10, at least one bystander intervened.
- [[liebst-2019-cctv-bystander]] coded 764 bystanders in 81 violent incidents in Copenhagen. Each individual was less likely to intervene as more bystanders were present. One result is per event, the other per person. Both come from one research team, and the claim file records no independent replication of the per-event count. See [[bystander-apathy]], graded contested.
- [[van-der-wal-2021-incident-videos]] coded 126 public videos of real evacuations. Two coders both coded a 20% subset and agreed on 91% of codes.
- [[helbing-2007-crowd-disasters]] tracked crowd motion in video of the Mina disaster of 12 January 2006. [[ma-2013-crowd-quakes]], a different lab, extracted velocities from video recorded before the Duisburg crush of 2010.

Limits to check in every video study:

- **Unit of count.** In the evacuation videos, running was coded present if at least one person ran. A share of videos is not a rate of people.
- **Selection.** Public videos are the ones somebody filmed and posted.
- **No inner states.** Video shows a fall. It does not show fear. Pair it with statements, as the Duisburg work does with [[sieben-2023-love-parade-eyewitnesses]].

**Drills** put a planned change in front of the cameras, and some are unannounced. [[proulx-1991-underground-evacuation-messages]] ran five drills on real passengers in one metro station, each with a different alarm or announcement. It timed, from 12 CCTV cameras, when half of a waiting crowd began to move. The paper does not say whether passengers were warned beforehand; the two staff in the second drill knew one was coming. Each condition ran once, with no statistical test. [[forssberg-2019-pre-movement-time]] re-coded video from earlier unannounced drills in six kinds of premises and reports 2,486 pre-movement times, the delay between the alarm and a person starting to leave. A drill is not a real threat: after the bell-only metro drill, most of those interviewed said they had not thought it a real emergency.

**Can show:** movement, timing, order of acts, density. **Cannot show:** motive or identity.

## 4. Ethnography in riots and emergencies

The researcher is present and follows events as they unfold. Of the four notes below, the Drury and Columbus notes confirm that method. The other two are case studies whose data sources were not opened.

- [[reicher-1984-st-pauls]] is the founding case study of the St Pauls disturbances of April 1980. Its abstract does not list the data sources.
- [[drury-2000-new-social-identities]] is participant observation at one environmental protest.
- [[stott-1998-how-conflict-escalates]] is a case study of England fans and police across the 1990 World Cup. Its data sources are not recorded.
- [[stott-2025-columbus-dialogue-policing]] is participatory research with embedded ethnography inside one United States police department, across more than sixty events. Three of its five authors are listed with that department. Only the abstract was read, and it gives no counted outcomes.

The first three supply the mechanism in [[social-identity-model-of-crowds]], [[elaborated-social-identity-model]] and [[riot-escalation]]. All three cards are contested, and so are the claims [[crowds-follow-shared-identity-and-norms]] and [[indiscriminate-policing-escalates-crowd-conflict]]. The reasons are method reasons:

- One event per study in the first three. A case generates a hypothesis and does not test it.
- One research network wrote all four.
- Whether the authors of [[stott-2008-tackling-hooliganism]] helped design the policing they evaluated is not confirmed. The abstract does not say so, and the full text was not opened. The note does record that two of them co-wrote both guideline papers of this approach, and that the later one uses Euro 2004 as an example of its guidelines in practice. So the study is an assessment by advocates of the model (note, Replication and critique). The claim file treats the design role as unconfirmed.

Checks from outside the network use other methods. [[tiratelli-2021-riot-patterns]] built an archive of 414 British riots from 1800 to 1939. [[nassauer-2019-situational-breakdowns]] compared protests in two countries step by step. [[aguirre-2011-station-fire]] coded everyone present at one nightclub fire from police records, Attorney General documents and one newspaper, across 179 groups.

Police records are a further outside source. [[baudains-2013-target-choice-london-riots]] modelled, from police data on the 2011 London riots, where offenders chose to act. The data hold only offenders the police detected. [[ball-2012-representing-riots]], a critique from inside the network read as an abstract, argues that arrest figures over-count people the police already know.

Two outside studies measure protest by place and day instead of following one crowd. [[castro-2022-deterrence-or-defiance]] pairs a press-based protest catalogue with records of legal complaints against state agents, across 346 Chilean municipalities over 74 days (figures from the preprint; the journal text was not opened). [[steinert-threlkeld-2021-state-protester-violence]] scores 6,303 geolocated protest images from 24 cities for violence and crowd size with image classifiers. Both are observational, and their outcome is how much protest follows, not what happens inside one crowd.

**Can show:** sequence, meaning, how categories shift during an event. **Cannot show:** frequency, or what would have happened under different policing.

## 5. Measuring density

Density is the number of people per square metre of floor. See [[crowd-density-and-flow]], [[crowd-crush]] and [[crowd-safety-engineering]], all contested.

How it is measured in the library:

- **Controlled experiment.** [[seyfried-2005-fundamental-diagram]] measured speed against density for people walking in single file. Its curve matched earlier curves for movement in a plane between 1 and 5 persons per square metre. [[chattaraj-2009-fundamental-diagram-cultures]] repeated the design in India and got a different curve.
- **Video of real events.** See section 3. [[gu-2025-collective-oscillations]] measured thousands of packed people at a festival and analysed the Duisburg crowd at a density of 8 plus or minus 1 people per square metre.
- **Device counts plus a model.** [[liang-2024-seoul-crowd-crush]] used mobile device data to track numbers in the area. Its simulated density during the crush averaged 7.57 pedestrians per square metre, with a maximum of 9.95. Those are model outputs, not measurements.
- **Egress trials.** In [[haghani-2019-push-shove]], density behind a door reached 8 to 9 persons per square metre for short periods with no harm. A brief peak in a test is not the sustained pressure of a real crush.

**Safe limits.** No verified source note in the library states a safe density limit (searched 2026-12-27: `library/` for density limit, density threshold, critical density, level of service and per square metre). [[fruin-1971-pedestrian-planning]] is the founding handbook of capacity design, but only its catalogue record was checked, so no threshold from it is given here. The figures above describe single events and tests. They are not limits. The one solid claim nearby is narrow: [[dense-crowds-move-collectively-without-intent]]. [[ma-2013-crowd-quakes]] reports that crowd pressure, built from velocity and density, worked as a warning indicator in Duisburg video. That video was analysed after the event, and the card [[crowd-safety-engineering]] records no prospective test in the library. A simulation of the Seoul alley adds a limit: density and pressure alarms scored an AUC of 0.92 in the open streets leading to the alley and 0.74 inside the narrow corridor ([[kim-2026-itaewon-early-warning-index]], abstract only, one event, no real sensor data).

## 6. Official inquiries and databases

An inquiry can reach documents and witnesses that a researcher cannot. How far it reaches depends on its powers, so check them.

- [[hillsborough-independent-panel-2012-report]] reviewed documents disclosed by public bodies. It traced the 96 deaths to overcrowded fenced pens and failures at every level. It found no evidence that alcohol played any part. The report corrected an earlier official and press account that blamed supporters. One inquiry had rejected that account long before: the Taylor inquiry's interim report of August 1989 found that neither drink nor hooliganism was a cause (same note, report pp. 42 to 43). An inquiry can be wrong. Read the latest one. Here the first inquests returned accidental death in 1991. They were quashed in December 2012, after the panel report, and fresh inquests concluded unlawful killing, by majority, in April 2016 ([[jones-2017-hillsborough-families]]).
- [[gerlach-2021-loveparade-ursachen]] is the court expert's reconstruction of the Duisburg crush from video, witness statements and simulations. He had access to all files and evidence. The trial ended before the court finished taking evidence, so the reconstruction was never tested in a judgment.
- Not every inquiry can demand evidence. The Hong Kong police watchdog states that it has no investigatory powers and no powers of compulsion, so its study of the 2019 protests depends on what police and others chose to supply ([[ipcc-2020-thematic-study-public-order-events]]).

Databases give counts across many events. [[feliciani-2023-crowd-accident-trends]] is built from press reports, and so is [[hsieh-2009-human-stampedes-epidemiology]], with 215 events from 1980 to 2007. So is [[yang-2024-crowd-disaster-database]], with 293 disasters from 1989 to 2021. Yang found 246 of them through a Factiva news search and 47 through Wikipedia and a crowd-safety website, but every incident had to have been reported by a well-known news publisher, and each was coded from up to three news articles. [[vanumu-2020-human-stampedes-overview]] is a compilation drawn from reports, journal papers and web searches. [[edelmann-2026-stadium-crushes]] covers 67 fatal stadium crushes from 1979 to 2025. It draws on press reports, eyewitness accounts, video, and police, legal and forensic material, and needs at least two independent reports per incident. One author built it, and it holds fatal events only.

News under-counts old and remote events, and part of any rise over time is better reporting. Searching in English adds a tilt: the Hsieh note flags its English-only sources, and the Feliciani authors say places where English is widely used may be over-represented. [[de-almeida-2019-human-stampedes]] notes that news reports are often the only source. These lists hold only gatherings that ended in an accident. They count accidents and give no rate per gathering ([[feliciani-2023-crowd-accident-trends]], Key findings).

**Can show:** decisions, warnings, layout, timelines, counts of recorded accidents. **Cannot show:** what crowd members felt, unless testimony is included. Databases also cannot show how often a gathering goes wrong, because safe gatherings are not listed.

## 7. What each method can and cannot show

| method | shows | does not show | main bias |
|---|---|---|---|
| systematic observation | acts, shares, sequence | motive, cause | observer position |
| interviews, surveys | perception, motive, identity | behaviour rates, cause | recall, survivors only, who is thought to be asking |
| video coding | movement, timing, density | inner states | which events were filmed |
| drills | start of movement under a set alarm or message | conduct under real danger | few runs per condition, may not be taken as real, may be known in advance |
| ethnography | meaning, shifting categories | frequency, counterfactual | one case, one team |
| police records, event counts | where and when acts were recorded | conduct inside one crowd | who was detected, what was reported |
| density measurement | physical state of the crowd | psychology | population and setting |
| inquiries, databases | decisions, layout, counts of recorded accidents | felt experience, risk per gathering | legal aims and powers, press coverage |

No single method settles a crowd question. Duisburg has video ([[ma-2013-crowd-quakes]]), documents ([[helbing-2012-love-parade]]), witness statements ([[sieben-2023-love-parade-eyewitnesses]]) and a court expert's reconstruction ([[gerlach-2021-loveparade-ursachen]]). Even so, [[crowd-crushes-come-from-density-not-panic]] stays contested.

## 8. Checklist

1. What was the unit: an event, a video, a person?
2. Who is missing from the sample?
3. Is a density figure measured or simulated?
4. Did the authors take part in what they evaluate?
5. Does an independent team with a different method agree?
6. Who did the respondents think was asking?
7. What could the inquiry demand, and was its account tested afterwards?
