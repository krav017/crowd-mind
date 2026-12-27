---
id: crowd-crushes-come-from-density-not-panic
type: claim
claim: Crowd disasters come from density and design failures, not from stampeding panic
grade: contested
supporting: [helbing-2007-crowd-disasters, helbing-2012-love-parade, sieben-2023-love-parade-eyewitnesses, de-almeida-2019-human-stampedes, hillsborough-independent-panel-2012-report, johnson-1987-who-concert, fahy-2012-panic-fire, mawson-2005-mass-panic, haghani-2019-panic-irrationality-herding, drury-2018-emergency-identity, gerlach-2021-loveparade-ursachen, edelmann-2026-stadium-crushes, jones-2017-hillsborough-families, su-2024-itaewon-preventable, cocking-2013-talking-hillsborough, elliott-1993-football-stadia-disasters, ventre-1981-crowd-ingress, choi-2025-itaewon-bystander-cpr, barr-2023-bethnal-green]
opposing: [helbing-2000-escape-panic, liang-2024-seoul-crowd-crush, haghani-2019-push-shove, pastor-2015-faster-is-slower]
status: verified
author_agent: skeptic
reviewer_agent: librarian
last_checked: 2026-12-27
grade_history:
  - {date: 2026-12-13, grade: solid, reason: "seed grade from the build brief"}
  - {date: 2026-12-13, grade: contested, reason: "No supporting source is a replication, meta-analysis or large preregistered study, so the solid rule is not met. The evidence is case studies of a few events, one structured review and one archival report. The absolute 'not panic' wording is also stronger than the eyewitness study supports."}
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "red-team 2026-12-13, minor: the text still said the Seoul study was not in the library although its note exists; reworded, and the note added to the opposing list because it names panic as a primary cause"
    - "red-team 2026-12-13, minor: 'no opened source shows panic as the main cause' tightened, since the Seoul abstract does name panic among the primary causes"
skeptic_fix_r6y:
  date: 2026-12-20
  agent: skeptic
  location: "Why this grade, paragraph starting Follow-up search, 2026-12-13 (body line 48 before this block was added)"
  before: "Three press-based databases from other teams now have notes: [[hsieh-2009-human-stampedes-epidemiology]] with 215 events, [[vanumu-2020-human-stampedes-overview]] with 137 and [[yang-2024-crowd-disaster-database]] with 293."
  after: "Three event databases from other teams now have notes. Hsieh has 215 events from a LexisNexis search and English-language news sites. Vanumu has 137, drawn from reports, journal papers and web searches. Yang has 293: 246 from a Factiva news search and 47 from Wikipedia and a crowd-safety website."
  reason: "Press-based held for Hsieh only. The Vanumu note (Method) lists reports, journal papers and web searches; the Yang note (Method, Sources) gives 246 Factiva and 47 Wikipedia or crowd-safety website."
  checked:
    - "Hsieh note, Method and Key findings: LexisNexis then English-language news sites; 215 events."
    - "Vanumu note, Method: 137 incidents; reports, journal papers, web searches. Paper section 2 opened at https://collective-dynamics.eu/index.php/cod/article/download/A83/102 (HTTP 200): same three source types, no shares."
    - "Yang note, Method, Sources: 293 = 246 + 47. Paper PDF p. 6 opened at https://publikationen.bibliothek.kit.edu/1000172908/154187255 (HTTP 200): same figures."
    - "Rest of the sentence pair unchanged: Vanumu shares 27%, 23%, 21% match its note's Key findings."
  grade_check: "Contested still holds. The change only describes where each database's events came from. None of the three rates density against behaviour from primary records, so the bar for solid in What would change the grade is unmet; nothing in the edit adds or removes support. No grade_history row, since the grade did not change."
  countersign: "Status set to draft and reviewer_agent cleared for the librarian to countersign."
countersign_r6d:
  date: 2026-12-20
  agent: librarian
  answers: "skeptic_fix_r6y (three event databases, sourcing per database)"
  opened:
    - "library/bench/hsieh-2009-human-stampedes-epidemiology.md, Method and Key findings; library/frontier-2020s/vanumu-2020-human-stampedes-overview.md, Method and Key findings; library/frontier-2020s/yang-2024-crowd-disaster-database.md, Method (Sources) and Key findings."
    - "OpenAlex records by DOI for all 20 linked notes with a DOI (HTTP 200, 2026-12-20); none marked retracted. Abstracts served for 18; helbing-2000 taken from PubMed efetch (PMID 11028994); hillsborough-independent-panel-2012-report has no DOI and was not checked."
  checked:
    - "Hsieh: 215 events from a LexisNexis search followed by English-language news sites, as the note's Method says; the OpenAlex abstract describes the same two steps. Match."
    - "Vanumu: 137 incidents from reports, journal papers and web searches (note, Method, from the full text). Shares 27%, 23% and 21% match Key findings. Match."
    - "Yang: 293 = 246 from the Factiva search + 47 from Wikipedia and a crowd-safety website (note, Method, Sources, section 4.1, pp. 5 to 6); the abstract names Factiva as main source with supplemental internet sources. Match. 'Factiva news search' is fair: the note records Factiva as a news archive."
    - "'Event databases' fits all three; 'press-based' would have been wrong for Vanumu and only partly right for Yang."
    - "Grade contested holds. The edit changes only the description of where events came from. No database rates density against behaviour from primary records, supporting and opposing lists are unchanged, and the bar in What would change the grade is still unmet."
    - "7-token check of the whole file against all abstracts above: 0 shared runs."
    - "Frontmatter loads under a strict loader with no duplicate keys."
  advisory: "Not blocking. The hsieh-2009 and yang-2024 notes are status draft today, awaiting review of their own librarian_fix_r6y wording. The facts this claim takes from them (Hsieh Method; Yang Sources paragraph, which the skeptic checked at PDF p. 6 in review_r6sign) were not touched by that fix, and neither note is in supporting or opposing."
  verdict: "signed; status verified"
skeptic_fix_r6z:
  date: 2026-12-20
  agent: skeptic
  location: "Why this grade, paragraph starting Follow-up search, 2026-12-13; the database sentences that skeptic_fix_r6y wrote"
  before: "Three event databases from other teams now have notes. Hsieh has 215 events from a LexisNexis search and English-language news sites. Vanumu has 137, drawn from reports, journal papers and web searches. Yang has 293: 246 from a Factiva news search and 47 from Wikipedia and a crowd-safety website."
  after: "Three event databases from other teams now have notes. Two are built from news reports. Hsieh has 215 events from a LexisNexis search and English-language news sites. Yang has 293. It found 246 through a Factiva news search and 47 through Wikipedia and a crowd-safety website, but it coded all 293 from news articles. Vanumu has 137, drawn from reports, journal papers and web searches."
  reason: "skeptic_fix_r6y read the 47 as sourced from the websites. The websites only located those incidents. Every incident had to pass rule II, coverage by a well-known news publisher, and the coded data for each is up to three news articles. So Yang, like Hsieh, is built from news reports. Vanumu wording unchanged."
  checked:
    - "Yang PDF re-opened at https://publikationen.bibliothek.kit.edu/1000172908/154187255 (HTTP 200, 5,574,416 bytes), text extracted per page. p. 5, section 4.1: Factiva named the main data source; inclusion rule II requires that a major news publisher covered the incident, in English or Chinese. p. 6, section 4.1: incidents from Wikipedia and the crowd-safety website were filtered by the same inclusion rules, and up to three news articles per disaster were downloaded as the data source; 293 total, 246 through Factiva (47 of them only in Chinese news), 47 more through the supplemental sources. p. 6, section 4.2: the content of the news articles is what was coded."
    - "Small correction to the brief: the three-articles sentence sits at the end of section 4.1 on p. 6, not in 4.2; section 4.2 on the same page states that the news articles' content was coded. Substance agrees with the brief."
    - "Hsieh: OpenAlex abstract re-opened at https://api.openalex.org/works/doi:10.1097/dmp.0b013e3181c5b4ba (HTTP 200): LexisNexis search then Internet English-language news agencies; 215 events. 'Built from news reports' fits."
    - "Yang note (library/frontier-2020s/yang-2024-crowd-disaster-database.md, Method, Sources) already says up to three news articles per incident were the data source; the new wording agrees with it."
    - "The countersign_r6d line that matched the r6y Yang wording is superseded by this fix; it is kept as history."
    - "Copy check: no run of 7 or more words shared with pp. 5 to 6 of the PDF or the Hsieh abstract."
  grade_check: "Contested still holds. The fix corrects a description of sources only. None of the three databases codes density against behaviour from primary records. Supporting and opposing lists unchanged; no grade_history row."
  countersign: "Status set to draft and reviewer_agent cleared for the librarian to countersign."
countersign_r6z:
  date: 2026-12-20
  agent: librarian
  answers: "skeptic_fix_r6z (Yang coded from news articles; two of three databases built from news reports)"
  supersedes: "countersign_r6d, checked line 4 ('Yang: 293 = 246 ... Match') and line 5 (''press-based' ... only partly right for Yang'). Both agreed with the r6y reading that the 47 were sourced from the websites. That reading was wrong: the websites only located those incidents, which were then coded from news articles. The rest of countersign_r6d stands; it is kept as history."
  opened:
    - "Yang PDF at https://publikationen.bibliothek.kit.edu/1000172908/154187255 (HTTP 200, 5,574,416 bytes, 15 pages by pdfinfo), pp. 5 and 6 extracted and read."
    - "OpenAlex records by DOI for hsieh-2009, yang-2024 and vanumu-2020 (HTTP 200, 2026-12-20); none marked retracted."
    - "Vanumu full text at https://collective-dynamics.eu/index.php/cod/article/download/A83/102 (HTTP 200), section 2."
    - "library/bench/hsieh-2009-human-stampedes-epidemiology.md (Method, Key findings); library/frontier-2020s/yang-2024-crowd-disaster-database.md (Method, Sources; What it changes in the map); library/frontier-2020s/vanumu-2020-human-stampedes-overview.md (Method, Key findings)."
  checked:
    - "Yang, PDF p. 5, section 4.1: Factiva, an online news database, is the main source; inclusion rule II requires a report by a well-known news publisher in Chinese or English. p. 6, section 4.1: Wikipedia and the 'working with crowds' site are supplements; their incidents pass the same rules; up to three news articles per disaster were downloaded as the data source; 293 in total, 246 through Factiva (47 of those only in Chinese news) and 47 more through the supplements. p. 6, section 4.2: the news articles' content was coded. The claim's 246, 47, 293 and 'coded all 293 from news articles' all match. Yang note Sources paragraph says the same. Match."
    - "Hsieh: 215 events; LexisNexis search, then Internet English-language news agencies (OpenAlex abstract). Note Method says the same. 'Built from news reports' fits. Match."
    - "Vanumu: 137 stampedes from reports, journal publications and search engines (full text, section 2). Note Method says reports, journal papers and web searches. Not called news-based in the claim. Match. Shares 27%, 23%, 21% match the note's Key findings."
    - "'Two are built from news reports' is right: Hsieh and Yang. Vanumu is correctly left out."
    - "Minor, not blocking: the r6z checked line paraphrases rule II as 'a major news publisher'; the PDF says well-known. The body text does not use either word."
    - "Grade contested holds. The fix changes only how sourcing is described. No database rates density against behaviour from primary records; Yang calls an official report the ideal source but used news articles in its place (p. 5). [Corrected 2026-12-20 by librarian: this line first said Yang states no official report was used; p. 5 does not say that.] Supporting and opposing lists unchanged; the bar in What would change the grade is unmet."
    - "7-word check of the whole file against the Yang PDF (all 15 pages and pp. 5 to 6 separately), the Vanumu full text, OpenAlex abstracts for all 18 linked DOIs that serve one, and the helbing-2000 abstract from PubMed (PMID 11028994): 0 shared runs."
    - "Frontmatter loads under a strict YAML loader with no duplicate keys."
  advisory: "Not blocking. The hsieh-2009 and yang-2024 notes are status draft while their own corrections are signed. The facts this claim takes from them match the opened PDF and abstract directly, and neither note is in supporting or opposing."
  verdict: "signed; status verified"
carryback_p8: {date: 2026-12-27, added: [gerlach-2021-loveparade-ursachen, edelmann-2026-stadium-crushes, jones-2017-hillsborough-families, su-2024-itaewon-preventable, cocking-2013-talking-hillsborough, elliott-1993-football-stadia-disasters, ventre-1981-crowd-ingress, choi-2025-itaewon-bystander-cpr, haghani-2019-push-shove, barr-2023-bethnal-green, pastor-2015-faster-is-slower, garcimartin-2014-faster-is-slower, scraton-2013-legacy-hillsborough], thin_lines_changed: 1, r5_twins: {date: 2026-12-27, added: [], changed: "Hillsborough causes of death added, with the caveat of para 61 that the library note lacks, and the panel record on the word panic; the line that no autopsies are held replaced; report pp. 14, 38, 326 and 327 opened today; lists and units unchanged at 16 for, 4 against, 2 on both sides, 18 in all by the validator"}}
librarian_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7; changed sentences against 18 notes, page references included. About 14 supporting units by strict author links (Drury, Haghani, Helbing and the Hillsborough panel each count once); the body states no number. Contested right: no supporting note is a replication, a meta-analysis or a large preregistered study. Fruin 1993 has no note, checked by grep. Carryback at 3: the rest are not about causes of crushes.", verdict: pass, r5_twins_sign: {date: 2026-12-27, checked: "Panel report PDF opened (gov.uk, 200): p. 14 paras 61 to 63, p. 38 para 1.84, pp. 326 to 327 paras 2.11.83 to 2.11.90 read. Causes of death, the Coroner's prior view, 28 and 31 with overlap, nine statements losing the word panic, many about senior officers: match. The post-mortem line tried by grep of library/ for asphyxia, suffocation and autopsy: holds. Units 16 for, 4 against, 2 on both sides, 18 in all. Fixed: the clause on the 28 people reworded from para 63, because it did not say what had not been blocked. wording_check offline cross on the whole file and a 7-word run test on the pages opened: 0 prose hits in the new text.", verdict: minor}}
---
## Why this grade

The evidence points one way. It does not meet the rule for solid.

Support from independent teams:

- [[helbing-2007-crowd-disasters]] reads the 2006 Mina disaster from video. Flow turned from smooth to stop-and-go to turbulent, and the turbulence knocked people down. [[helbing-2012-love-parade]] finds the same in Duisburg in 2010. These two share a first author and count once.
- [[sieben-2023-love-parade-eyewitnesses]] analysed 136 police witness statements from Duisburg. Witnesses reported fear and rejected the idea of mass panic. Helping was the most mentioned behaviour. The court-appointed expert blames uncoordinated flow control on a site unfit for the plan ([[gerlach-2021-loveparade-ursachen]]). His report was never tested in a judgment.
- [[hillsborough-independent-panel-2012-report]] traced the 96 deaths to overcrowded pens and failed crowd management. It found no evidence that alcohol played a part. In 2016 a second inquest found unlawful killing by majority, and its jury unanimously cleared supporters of any part in the danger at the turnstiles ([[jones-2017-hillsborough-families]]). [[scraton-2013-legacy-hillsborough]] tells how the crowd was first blamed; its author sat on the panel. In [[cocking-2013-talking-hillsborough]], four survivors used the word panic for fear and blame while describing orderly conduct. An older review traced four football disasters since 1971, Hillsborough among them, to poor management of grounds and crowds ([[elliott-1993-football-stadia-disasters]]).
- [[johnson-1987-who-concert]] found no trampling rush in Cincinnati in 1979.
- [[de-almeida-2019-human-stampedes]] reviewed 64 publications. It reports a shift from panic to systemic failure as the named cause.
- [[edelmann-2026-stadium-crushes]] coded 67 fatal stadium crushes from 1979 to 2025. Poor inflow control was the most common category. One author built and coded the database, and it holds fatal events only.
- [[su-2024-itaewon-preventable]] blames the 2022 Seoul crush on complacent officials and weak prevention. It is a commentary with no new data.
- Cause of death, where a source gives one, is mostly loss of breath under pressure. The fullest record is Hillsborough. After post mortems, most of the 96 deaths were put down to traumatic or crush asphyxia ([[hillsborough-independent-panel-2012-report]], p. 14, paras 61 to 63). The panel says this matched a view the Coroner had formed before the post mortems were done. It doubts that all the deaths ran one quick course: in 28 people the circulation had not been blocked, so asphyxia may have taken longer to kill, and in 31, some of them the same people, the heart and lungs went on working after the crush. For Cincinnati, a press report reprinted in the federal workshop proceedings has the coroner's office naming suffocation from compression, though the same office also said stampede. A crowd engineer there calls asphyxia more typical than trampling ([[ventre-1981-crowd-ingress]], PDF pp. 70 and 90). After Seoul, emergency physicians said a crush can stop people's breathing ([[choi-2025-itaewon-bystander-cpr]]). Of these sources, only the Hillsborough report says that its findings rest on post-mortem records.
- [[fahy-2012-panic-fire]], [[mawson-2005-mass-panic]], [[haghani-2019-panic-irrationality-herding]] and [[drury-2018-emergency-identity]] find panic rare or undefined in emergencies. All four are reviews of emergencies in general, not studies of crushes.

Against, or limiting:

- [[helbing-2000-escape-panic]] frames exit crushes as escape panic, with people pushing harder toward the door. It is simulation only, and the jamming it shows is physical.
- The Duisburg witnesses also described people reaching exits at the expense of others. Behaviour added to danger once density was extreme.
- [[helbing-2012-love-parade]] keeps mass panic as a possible type of disaster.
- The word panic does appear in the Hillsborough record. Survivors spoke of panic on the faces around them in the pens, and the police later took the word out of nine officers' statements ([[hillsborough-independent-panel-2012-report]], p. 38, para 1.84; pp. 326 to 327, paras 2.11.83 to 2.11.90). Neither describes a stampede. The people in the pens could not move, and many of the cut lines were about senior officers.
- The review warns that the case base is a few high-profile events.
- [[haghani-2019-panic-irrationality-herding]] cuts both ways. While panic has no agreed definition, the statement that panic is rare cannot be checked either.
- [[liang-2024-seoul-crowd-crush]] studies the 2022 Seoul crush. Its abstract lists escalating panic among the primary causes, with crowd size and two-way flow. The study rests on mobile device data and simulation. Abstract re-opened at https://api.openalex.org/works/doi:10.1371/journal.pone.0306764.
- Density alone does not predict a crush. In [[haghani-2019-push-shove]], 114 people reached 8 to 9 per square metre at a door for short periods with no harm. More hurry without shoving also got them out faster, the reverse of the pushing result below.

Why not solid: every supporting note is a case study, a review, a report or a list of fatal events. None is a replication, a meta-analysis or a large preregistered study. Why not dead: no opened source measures panic as the main cause of a documented crush. The one source that names panic as a primary cause, the Seoul study, infers it from calls to the police.

[[feliciani-2023-crowd-accident-trends]] gives base rates. It does not test the claim.

Follow-up search, 2026-12-13. The grade stays contested. The physical core now stands alone: three labs measured involuntary collective motion in very dense crowds, in [[helbing-2007-crowd-disasters]], [[ma-2013-crowd-quakes]] and [[gu-2025-collective-oscillations]], the last in a festival crowd with no emergency. The broader claim about causes did not gain the pooled coding it needs. Three event databases from other teams now have notes. Two are built from news reports. [[hsieh-2009-human-stampedes-epidemiology]] has 215 events from a LexisNexis search and English-language news sites. [[yang-2024-crowd-disaster-database]] has 293. It found 246 through a Factiva news search and 47 through Wikipedia and a crowd-safety website, but it coded all 293 from news articles. [[vanumu-2020-human-stampedes-overview]] has 137, drawn from reports, journal papers and web searches. Only Vanumu tallies deaths by trigger: narrow passage about 27%, overcrowding 23%, rumours 21%. So layout and density form the largest class, and rushes set off by a perceived threat are common too. In [[liang-2024-seoul-crowd-crush]] the panic cause is inferred from calls to the police; no emotion or flight was measured. [[pastor-2015-faster-is-slower]] shows with 95 volunteers that harder pushing slows flow through a door, so behaviour matters at bottlenecks. The same lab first reported this in [[garcimartin-2014-faster-is-slower]]. Vanumu cuts both ways and is in neither list. [[barr-2023-bethnal-green]] re-reads 85 witness statements from the case most often called a true stampede and finds orderly movement toward shelter plus density and an unseen blockage; its authors belong to the Sussex group. Fruin 1993 and the Ngai 2009 systematic review (doi 10.1097/dmp.0b013e3181c5b494, no abstract on OpenAlex) still have no notes.

Narrow version graded solid: [[dense-crowds-move-collectively-without-intent]]

## What would change the grade

Up to solid: a systematic coding of many crowd disasters, by a team outside the groups cited here, that rates density, venue design and crowd behaviour from primary records and finds design and density dominant. Edelmann 2026 is the nearest held work. It covers stadiums only, has one coder, draws partly on press reports and does not rate density. A pooled analysis of that kind would meet the rule. The repository could also decide that convergent case evidence from independent teams is enough; that is a rule change for the orchestrator, not a grading call.

Down: video or sensor evidence from several disasters showing that flight behaviour began at safe densities and caused the deaths.

Fruin 1993 on causes and prevention has no note. It could not be found on OpenAlex in this search.
