---
id: fieldwork
type: note
title: "Fieldwork: how crowds are studied on the ground"
status: verified
author_agent: modeler
reviewer_agent: skeptic
last_checked: 2026-12-20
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
---
# Fieldwork: how crowds are studied on the ground

A physical crowd cannot be brought into a laboratory. It must be watched, filmed, measured or asked. This guide lists the field methods behind the cards in branch 1 and branch 8, and what each can and cannot show. It follows [[evidence-literacy]].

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
2. **Survivors only.** The dead are not interviewed.
3. **The setting shapes the account.** Statements given to police may be shaped by the legal setting ([[sieben-2023-love-parade-eyewitnesses]]).
4. **Self-report is not physical fact.** [[alnabulsi-2014-hajj-density-safety]] measured reported safety, not physical safety. High identifiers felt safer at higher density.

**Can show:** perception, motive, felt identity, what people say they saw. **Cannot show:** rates of behaviour across a whole crowd, or cause. This is why [[mass-panic-in-disasters-is-rare]] is graded contested. The claim file asks for a multi-event dataset built from video or official records, not from survivor recall. See [[panic-myth]] and [[collective-resilience]].

## 3. Video and CCTV coding

Recordings remove recall. Coders watch footage and apply a fixed scheme.

- [[philpot-2020-cctv-intervention]] coded surveillance footage of 219 public conflicts in three countries. In 9 of 10, at least one bystander intervened.
- [[liebst-2019-cctv-bystander]] coded 764 bystanders in 81 violent incidents in Copenhagen. Each individual was less likely to intervene as more bystanders were present. One result is per event, the other per person. See [[bystander-apathy]], graded contested.
- [[van-der-wal-2021-incident-videos]] coded 126 public videos of real evacuations. Two coders both coded a 20% subset and agreed on 91% of codes.
- [[helbing-2007-crowd-disasters]] tracked crowd motion in video of the Mina disaster of 12 January 2006. [[ma-2013-crowd-quakes]], a different lab, extracted velocities from video recorded before the Duisburg crush of 2010.

Limits to check in every video study:

- **Unit of count.** In the evacuation videos, running was coded present if at least one person ran. A share of videos is not a rate of people.
- **Selection.** Public videos are the ones somebody filmed and posted.
- **No inner states.** Video shows a fall. It does not show fear. Pair it with statements, as the Duisburg work does with [[sieben-2023-love-parade-eyewitnesses]].

**Can show:** movement, timing, order of acts, density. **Cannot show:** motive or identity.

## 4. Ethnography in riots and emergencies

The researcher is present and follows events as they unfold. Only the Drury note below confirms that method. The other two are case studies whose data sources were not opened.

- [[reicher-1984-st-pauls]] is the founding case study of the St Pauls disturbances of April 1980. Its abstract does not list the data sources.
- [[drury-2000-new-social-identities]] is participant observation at one environmental protest.
- [[stott-1998-how-conflict-escalates]] is a case study of England fans and police across the 1990 World Cup. Its data sources are not recorded.

These studies supply the mechanism in [[social-identity-model-of-crowds]], [[elaborated-social-identity-model]] and [[riot-escalation]]. All three cards are contested, and so are the claims [[crowds-follow-shared-identity-and-norms]] and [[indiscriminate-policing-escalates-crowd-conflict]]. The reasons are method reasons:

- One event per study. A case generates a hypothesis and does not test it.
- One research network wrote most of them.
- In [[stott-2008-tackling-hooliganism]] the authors helped design the policing they evaluated.

Checks from outside the network use other methods. [[tiratelli-2021-riot-patterns]] built an archive of 414 British riots from 1800 to 1939. [[nassauer-2019-situational-breakdowns]] compared protests in two countries step by step. [[aguirre-2011-station-fire]] coded everyone present at one nightclub fire from police and legal records, across 179 groups.

**Can show:** sequence, meaning, how categories shift during an event. **Cannot show:** frequency, or what would have happened under different policing.

## 5. Measuring density

Density is the number of people per square metre of floor. See [[crowd-density-and-flow]], [[crowd-crush]] and [[crowd-safety-engineering]], all contested.

How it is measured in the library:

- **Controlled experiment.** [[seyfried-2005-fundamental-diagram]] measured speed against density for people walking in single file. Its curve matched earlier curves for movement in a plane between 1 and 5 persons per square metre. [[chattaraj-2009-fundamental-diagram-cultures]] repeated the design in India and got a different curve.
- **Video of real events.** See section 3. [[gu-2025-collective-oscillations]] measured thousands of packed people at a festival and analysed the Duisburg crowd at a density of 8 plus or minus 1 people per square metre.
- **Device counts plus a model.** [[liang-2024-seoul-crowd-crush]] used mobile device data to track numbers in the area. Its simulated density during the crush averaged 7.57 pedestrians per square metre, with a maximum of 9.95. Those are model outputs, not measurements.
- **Egress trials.** In [[haghani-2019-push-shove]], density behind a door reached 8 to 9 persons per square metre for short periods with no harm. A brief peak in a test is not the sustained pressure of a real crush.

**Safe limits.** No verified source note in the library states a safe density limit. [[fruin-1971-pedestrian-planning]] is the founding handbook of capacity design, but only its catalogue record was checked, so no threshold from it is given here. The figures above describe single events and tests. They are not limits. The one solid claim nearby is narrow: [[dense-crowds-move-collectively-without-intent]]. [[ma-2013-crowd-quakes]] proposes crowd pressure, built from velocity and density, as a warning indicator.

## 6. Official inquiries and databases

An inquiry has powers a researcher lacks: it can compel documents.

- [[hillsborough-independent-panel-2012-report]] reviewed documents disclosed by public bodies. It traced the 96 deaths to overcrowded fenced pens and failures at every level. It found no evidence that alcohol played any part. The report corrected an earlier official and press account that blamed supporters. An inquiry can be wrong. Read the latest one.

Databases give counts across many events. [[feliciani-2023-crowd-accident-trends]] is built from press reports, and so is [[hsieh-2009-human-stampedes-epidemiology]], with 215 events from 1980 to 2007. So is [[yang-2024-crowd-disaster-database]], with 293 disasters from 1989 to 2021. Yang found 246 of them through a Factiva news search and 47 through Wikipedia and a crowd-safety website, but every incident had to have been reported by a well-known news publisher, and each was coded from up to three news articles. [[vanumu-2020-human-stampedes-overview]] is a compilation drawn from reports, journal papers and web searches. News under-counts old and remote events, and part of any rise over time is better reporting. [[de-almeida-2019-human-stampedes]] notes that news reports are often the only source.

**Can show:** decisions, warnings, layout, timelines, base rates. **Cannot show:** what crowd members felt, unless testimony is included.

## 7. What each method can and cannot show

| method | shows | does not show | main bias |
|---|---|---|---|
| systematic observation | acts, shares, sequence | motive, cause | observer position |
| interviews, surveys | perception, motive, identity | behaviour rates, cause | recall, survivors only |
| video coding | movement, timing, density | inner states | which events were filmed |
| ethnography | meaning, shifting categories | frequency, counterfactual | one case, one team |
| density measurement | physical state of the crowd | psychology | population and setting |
| inquiries, databases | decisions, layout, base rates | felt experience | legal aims, press coverage |

No single method settles a crowd question. Duisburg has video ([[ma-2013-crowd-quakes]]), documents ([[helbing-2012-love-parade]]) and witness statements ([[sieben-2023-love-parade-eyewitnesses]]). Even so, [[crowd-crushes-come-from-density-not-panic]] stays contested.

## 8. Checklist

1. What was the unit: an event, a video, a person?
2. Who is missing from the sample?
3. Is a density figure measured or simulated?
4. Did the authors take part in what they evaluate?
5. Does an independent team with a different method agree?
