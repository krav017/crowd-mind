# Red-team round 1, part S2 (4 cases)

Auditor: skeptic. Date: 2026-12-26. Each case was audited from scratch under case procedure 2. No repo file other than this one was edited.

## Counts

| | units | pass | minor | fail | fail rate |
|---|---|---|---|---|---|
| Firm findings only | 4 | 0 | 3 | 1 | 25% |
| With judgement calls (J) counted | 4 | 0 | 0 | 4 | 100% |

Fails by class, firm: W48 1 (Hillsborough; the same unit also carries one W53 line). Added by judgement calls: W50 2 (BLM, London), W53 2 (Hong Kong, London), W44 1 (London, same unit as its W50 and W53).

Every J item is marked "J" below. A unit marked "minor; fail if J" is minor on firm evidence alone.

Across the four cases, 51 Timeline bullets and every who-moved-first claim were opened at the cited place. All 51 hold their numbers, times and order. The defects are of one kind: something the same report or a held note says, which the case does not carry.

## Table

| path | verdict | class | one-line finding |
|---|---|---|---|
| `cases/physical/hillsborough-1989.md` | fail | W48, W53 | The panic-myth line says the pages read do not show officials using the word panic. The same panel report, pp. 326-327, paras 2.11.83-2.11.90, records "panic" removed from nine officers' statements. Part 1 is called pp. 27-36; it runs to p. 58, and its p. 38 gives "twice their capacity" beside the case's 50 percent. |
| `cases/movements/hong-kong-protests-2019.md` | minor; fail if J | W53 (J) | All 14 Timeline bullets and 11 who-moved-first claims trace. Firm slips are two wordings. J: Chapter 16, listed as read in full, holds survey figures (paras 16.14-16.15) that measure what two mechanism paragraphs say is unmeasured. |
| `cases/physical/london-bombings-2005.md` | minor; fail if J | W53 (J), W50 (J), W44 (J) | All 10 Timeline bullets and 7 who-moved-first claims trace. Firm slip: one locator. J: the counter-account leaves out the screaming, the false train alarm and the "mass exodus" its two official sources print; the maritime counter-evidence held in three of its own source notes is absent; "only when" misstates the bystander card. |
| `cases/movements/black-lives-matter-2020.md` | minor; fail if J | W50 (J) | All 12 Timeline bullets and every who-moved-first claim trace. Firm slip: "shares" for an abstract that gives no numeric share. J: the Reny note holds a counter-finding on opinion sorting that the foreseeability line omits. |

## Blocks

### 1. `cases/physical/hillsborough-1989.md` : fail

Checked: 15 Timeline bullets, 7 who-moved-first claims, every number and clock time, every absence line, 6 mechanism labels, the counter-account. Opened today: panel report PDF (https://assets.publishing.service.gov.uk/media/5a7c9e4840f0b65b3de0a0ff/0581.pdf, HTTP 200, 389 PDF pages; printed pp. 3, 6-9, 15-17, 25-28, 35-38 read, plus the paragraphs at pp. 94, 134, 169, 190, 192-193, 326-327, 359-360 and a whole-text keyword search); Jones report PDF (HTTP 200, 122 pages; printed pp. 1, 12, 40, 43); OpenAlex abstracts of Cocking and Drury, Scraton, Elliott and Smith, de Almeida and von Schreeb, Haghani and colleagues (none retracted). Six cards read: all `contested`, labels and descriptions agree. All 15 bullets and 7 claims match their paragraphs.

**F1, firm, W48 (rule 9: a listed source contains the thing said to be absent).** Line 73, panic-myth paragraph, last sentence: "the pages read do not show officials using the word panic (searched: panel pp. 3-36 and pp. 94, 134, 169, 190, 192-193, 359-360; ...)". The frontmatter (line 26) says the later pages were found "by keyword search of the whole text", and line 22 records a skeptic re-check with the result "no official use of the word". A whole-text search for "panic" in the same PDF finds Chapter 11, printed pp. 326-327:
- para 2.11.83: officers' references to chaos, fear, panic and confusion were altered or deleted in the review of statements.
- para 2.11.88: references to panic were removed or altered, many of them about panic among the senior officers on duty.
- paras 2.11.89-2.11.90: examples, including an officer's note of a radio voice full of panic, and "panic" changed to "urgency".
- Part 1, p. 38, para 1.84: survivors' description of faces in the pens uses the word too.

The literal scope ("pages read") is true. The claim it carries is false for the source, and the searched list claims a whole-text keyword search that would have found it.

Exact correction, line 73: replace the last clause with: "Police officers did write the word panic in their first statements, mostly about senior officers and radio traffic, not about fans; the force's review of statements removed or altered it ([[hillsborough-independent-panel-2012-report]], pp. 326-327, paras 2.11.83-2.11.90). The public official story blamed drunkenness and violence ([[scraton-2013-legacy-hillsborough]], abstract)." Add pp. 326-327 and p. 38 to the pages read on line 31 and to each searched list. This strengthens the card's point (the label was edited, not observed), so the mechanism stands; the absence line does not.

**F2, firm, W53 (rule 3: two figures differ, one is given).** Line 31 says "Part 1 (pp. 27-36) were read in full". The contents page puts Part 1 at pp. 27-58; ten of its 32 pages were read. The unread p. 38 holds the panel's own account of the inflow: para 1.80 (the command to open the gates), para 1.82 (more than 2,000 fans went down the tunnel into the central pens), para 1.83 ("The central pens soon held twice their capacity"). Line 67 gives only the police estimate "at least 50 percent over capacity" (p. 360, para 2.12.152).

Exact correction: line 31 to "the first ten pages of Part 1 (pp. 27-36; Part 1 runs to p. 58)", or read the rest. Line 67: add "Part 1 of the panel report says the central pens soon held twice their capacity (p. 38, para 1.83); the police headcount gives at least 50 percent over (p. 360, para 2.12.152)."

**J1, judgement call, attribution join.** Line 38, the 2.47pm bullet, joins "Gate C is first opened" (p. 169, para 2.5.78) to "The opening was requested by the officer outside and authorised from the Control Box" (p. 9, paras 22-24). Neither place says the 2.47pm opening was the authorised one. P. 190, para 2.6.58 reports the force's suggestion that a barrier fell at 2.47pm before police had to open the gates, and Taylor's finding of "after 2.52pm" for that barrier, which points to a later authorised opening. Exact correction: split the bullet: "2.47pm. Gate C is first opened (p. 169, para 2.5.78). The pages read give no clock time for the opening that the Control Box authorised (p. 9, paras 22-24) (searched: pp. 3-38, 94, 134, 169, 190)." Line 58 repeats the pair and needs the same split. The Taylor Interim Report, which would settle the time, was not re-opened (see below).

**Minor.** Lines 49, 73 and 77 list the Jones pages searched as "pp. 1, 40, 43, 51". Line 31 and the citation on line 49 show p. 12 was also read. Add p. 12.

### 2. `cases/movements/hong-kong-protests-2019.md` : minor; fail if J

Checked: 14 Timeline bullets, 11 who-moved-first claims, every number and clock time, every absence line, 7 mechanism labels, the counter-account. Opened today: IPCC thematic study, Chapters 1, 4 and 16 as PDFs from https://www.ipcc.gov.hk/doc/en/report/thematic_report/ (all HTTP 200); OpenAlex abstracts of Cheng and colleagues, Urman and colleagues, Stott and colleagues 2020 (none retracted); the Crossref record of the Purbrick commentary (10.1093/police/paaa074, no abstract); the PMC manuscript of Steinert-Threlkeld 2021 (PMC10722884). Every figure matches its paragraph: 4.5, 4.15, 4.17-4.19, 4.24, 4.26-4.28, 4.104, 4.171, 4.208, 4.279, 1.14-1.18, 16.4, 16.5, 16.10, 16.17, 16.24, 16.26, 16.37 and Chart 4-1. Seven cards read: all `contested`, descriptions agree.

Twin check: the held note steinert-threlkeld-2021-state-protester-violence has Hong Kong city-day data. Its Table 2 gives Hong Kong 18 September to 23 December 2014, not 2019. It does not answer the line that no independent dated series is among the sources read. No defect.

**J1, judgement call, W53.** Line 48 lists Chapter 16 as read "in full". Paragraphs 16.14 and 16.15 of that chapter report public opinion surveys run from early August to 13 December 2019: 67.7 to 71.7% thought police used excessive force; 32.8 to 41.4% thought protesters did; 66.8 to 82.8% upheld the peaceful principle; 55.7 to 68.4% expressed understanding or sympathy for protesters' violent acts. Para 16.15 adds the IPCC's own statement that the incidents took a heavy toll on public trust in the Force, and its caveat that the surveys did not examine how the views formed. Two lines in the case say this is unmeasured:
- line 64, policing-legitimacy: "The 1,641 complaints by February 2020 fit the same view but do not measure it".
- line 62, ESIM: the test "people who first opposed confrontation should later accept it" is stated with no measure.

Exact correction: add the four ranges to line 64 as the measure of perceived legitimacy, and the sympathy range to line 62 as partial evidence on acceptance of confrontation, each cited `([[ipcc-2020-thematic-study-public-order-events]], paras 16.14, 16.15)`, with the 16.15 caveat and the note that the surveys start in August, so they show no before-and-after. Add the same figures to "Where it agrees" in the counter-account. Why J: no sentence in the case is false; the case under-uses a chapter it says it read in full.

**Minor 1.** Line 68: "Networks built before 2019 carried the first wave ([[cheng-2022-total-mobilization-from-below]], abstract)". The abstract says abeyant networks were activated by threats. It does not speak of a first wave. Correction: "Networks that had lain dormant were activated by the threat".

**Minor 2.** Line 36: the six incident days are "chosen because complaints clustered around them (para 1.14; para 1.15)". Para 1.15 also names public concern. Correction: "chosen for the complaints and the public concern they drew".

### 3. `cases/physical/london-bombings-2005.md` : minor; fail if J

Checked: 10 Timeline bullets and the absence paragraph under them, 7 who-moved-first claims, every number and clock time, every absence line, 5 mechanism labels, the counter-account, 6 rivals. Opened today: Home Office account PDF (https://assets.publishing.service.gov.uk/media/5a7c7bc840f0b626628ac62e/1087.pdf, HTTP 200, 42 pages; printed pp. 2-8 read, whole text keyword-searched); London Assembly review volume 1 PDF (https://www.london.gov.uk/sites/default/files/gla_migrate_files_destination/archives/assembly-reports-7july-report.pdf, HTTP 200, 157 pages; foreword, paras 1.1, 1.15-1.17, 2.1-2.12, 2.36-2.38, 2.45-2.48, 2.53-2.54, 2.59, 2.69-2.71, 3.10-3.12, 3.38, 4.1-4.10 with p. 60, 5.1, 5.18-5.19, 10.19-10.23, 11.6, and keyword searches of the whole text); OpenAlex abstracts of both Drury 2009 papers, Rubin 2005, the 2007 follow-up, Mawson, Quarantelli, Gigerenzer (none retracted); PubMed abstract of Sheppard and colleagues; Crossref record of Mawson (print June 2005). Every time, count and quote matches: 8.50 am, one minute, two minutes, 9.47 am, 56 and 52, 8/7/27/14 (pp. 5-6) and 7/6/26/13 (para 1.1), 8.55, 9.00, 9.12, 9.18, 9.13, 9.19, 9.57, 25 minutes to half an hour, 10 cm, 4,000, 946, about 100 members, 1010, 31%, 32%, 12 (1%), 1.7, 10%, 574, 11%, 19%. Cards: all five `contested`; [[bystander-apathy]] `contested`.

Known-twin check: the case cites neither novelli-2013 nor either Chile earthquake note. It does not repeat the collective-fear card's stale line that the maritime datasets have no source notes. That line is still on the card (Best counter-evidence, last bullet), which this case links.

**J1, judgement call, W53 and rule 5 (counter-account stated fairly).** The counter-account's "Where it departs" gives three points: need for authority, waiting, and the word "panicking" (para 4.7). The two official sources hold three stronger passages, none in the case:
- Review para 2.9 (inside the range the review block says was read, 2.1 to 2.70): a survivor of the same Piccadilly Line train reports screams from other carriages, passengers screaming that a train was coming towards them, and says the situation would have been a lot calmer with contact. That is a false alarm spreading in the dark, on the train whose half hour the Timeline (line 50) describes only as talking, reassuring, passing messages, taking charge and trying doors.
- Review p. 36, testimony printed at the head of the Tavistock Square section: a passenger on the bus in front reports "a mass exodus" from that bus while debris was still falling; another says he "went into flight mode".
- Home Office account, printed p. 5, 08.50 entry: CCTV at Liverpool Street shows "shock and confusion" on the platform as people head for the exits. It is the only observation of public conduct in the sources that is not self-report. Line 86 says the Home Office account "adds no dissent on behaviour".

None of the three shows selfish acts, so rival 1's verdict stands. They do show flight and a spreading false belief, which the case's account of conduct leaves out. Exact correction: add to line 50 "A survivor of the same train also reports screams and a shouted belief that a train was coming towards them ([[london-assembly-2006-7-july-review]], para 2.9)". Add a fourth "Where it departs" bullet with the three passages and their locators. Change line 86 to "The Home Office account records one piece of conduct, from station CCTV: shock and confusion as people on the Liverpool Street platform made for the exits (p. 5). It reports no selfish acts." Why J: the case states no absence line that these passages contradict; the defect is selection.

**J2, judgement call, W50.** The notes of three sources the case cites record large-N counter-evidence on cooperation: `library/bench/drury-2009-london-bombings.md` ([[elinder-2012-maritime-disasters]] and [[frey-2010-titanic-lusitania]] "sit badly with universal solidarity"), `quarantelli-1954-panic.md` (18 maritime disasters, over 15,000 people, crew survived more than passengers) and `mawson-2005-mass-panic.md` (selfish conduct dominated on the Lusitania). The collective-resilience card (line 62) and the ledger claim mass-panic-in-disasters-is-rare (opposing list) carry the same two notes. The case leans on all three sources for "That passengers would mostly stay social" (line 101) and for lessons 1 and 3, and names neither study. Exact correction: add to rival 5 or to line 101: "Survival records from 18 shipwrecks and from the Titanic and Lusitania go the other way on outcomes: crew outlived passengers, and the fast sinking showed more self-interest ([[elinder-2012-maritime-disasters]], [[frey-2010-titanic-lusitania]]; both measure who lived, not conduct, and both postdate 2005)". Why J: rival 5 already states the layout boundary, and the case marks the general claim `contested` with a link.

**J3, judgement call, W44.** Line 73: "The card says added strangers lower each person's chance of helping only when the event is ambiguous and low in danger." The card says the effect is strongest there and weaker under danger, and its Evidence lists the Copenhagen video study of 81 violent incidents, where each person was still less likely to step in as bystanders rose. "Only" is not on the card, and the next sentence of the case ("Clear danger weakens the effect") contradicts it. Exact correction: "most strongly when the event is ambiguous and low in danger".

**Minor.** Line 103: "though its size is disputed ([[gigerenzer-2004-dread-risk]], abstract)". The abstract does not say that; the dispute (Su and colleagues 2009; the 2012 reply) is in the note's Replication and critique. Correction: cite the abstract for the avoidance finding and "note, Replication and critique" for the dispute.

Observation, no verdict effect: review paras 3.10-3.11 record that the Gold Coordinating Group declined to restrict mobile networks partly because of "the risk of public panic". That is in-event evidence for the half of the panic-myth card the case leaves unsupported (observers expect panic) and for rival 1's premise, which the case rests on the Sheppard abstract alone.

### 4. `cases/movements/black-lives-matter-2020.md` : minor; fail if J

Checked: 12 Timeline bullets, every who-moved-first claim, every number, every absence line, 4 mechanism labels, the counter-account. Opened today: ACLED report page (https://acleddata.com/report/demonstrations-and-political-violence-america-new-data-summer-2020, HTTP 200), read by section and paragraph; NYC DOI report PDF (HTTP 200, 116 PDF pages; printed pp. 1-9 and 23-25); OpenAlex abstracts of Pressman and colleagues and of Reny and Newman (neither retracted). Every figure matches: over 7,750, more than 2,440 locations, over 93%, fewer than 220, over 9% against 3%, over 5% against under 1%, about 8% to nearly 28%, under 17% to over 42%, over 360, nearly 5%, 43; the NYC dates, pages 1-4 and 7-8, about 330 buildings and $82 million. Four cards read: all `contested`. Ledger labels agree. Library grep for Floyd and BLM: three notes, none contradicting an absence line.

**J1, judgement call, W50.** Line 104: "That opinion would sort by prior belief, not convert as a block." The held note `library/*/reny-2021-floyd-protests-opinion.md`, Replication and critique, records Nagel and Nivette 2022 (DOI 10.21428/cb6ab371.3efacf76, no note): after the 1991 Rodney King beating, confidence in police fell broadly, with little difference by ethnic group and none by politics. That is the nearest earlier case and it points against sorting being foreseeable. Exact correction: add to line 104 "One earlier case points the other way: the Reny note records a 2022 analysis in which confidence in police after the 1991 King beating fell across groups (no note; not cited as support), so sorting was likely, not certain." I took the finding from the note and did not re-open the preprint.

**Minor.** Line 46: "the Pressman abstract adds shares and spread but no counts". The abstract gives no numeric share, only "largest subset" and "vast majority". Correction: "adds unquantified proportions and spread, with no counts".

## Not re-opened

- Taylor Interim Report 1989 (hillsborough.independent.gov.uk): connection failed, no file. Needed for the clock time of the authorised Gate C opening (Hillsborough J1).
- Nagel and Nivette 2022 preprint: taken from the Reny note.
- Purbrick commentary on Stott 2020 (10.1093/police/paaa074): record only, no abstract.
- Kübler critique of Tufekci 2017 and the reply; Aguirre 2005 on Mawson; Guillemin on Sheppard: records in notes, texts not read.
- IPCC thematic study chapters other than 1, 4 and 16, including Chapter 15, which para 1.21 says holds the two commissioned surveys.
- London Assembly review volumes 2 and 3 (transcripts); the 2011 coroner's inquests.
- Drury 2009 (IJMED) full text: closed per OpenAlex; abstract only.
- ACLED report graphs: text only.
- Europe PMC XML of PMC10722884 returned HTTP 500; the PMC HTML page was read instead.

## Outside finds (W40, no note, not fails)

- Prager, Beeler Asay, Lee and von Winterfeldt 2011, Risk Analysis, DOI 10.1111/j.1539-6924.2010.01555.x (OpenAlex record opened, not retracted). Abstract: Underground journeys fell by an average of 8.3% for the 4 months after the attacks, 22.5 million journeys. It answers London line 109 ("not counted journeys") and would test the collective-fear paragraph with behaviour instead of intentions. Request to librarian: add a note.
- Hillsborough panel report, Chapter 11, pp. 326-327: worth a line in the panel source note, which still says only the first 30 PDF pages were read.
- IPCC thematic study, Chapter 15 (survey chapter): request to librarian to extend the IPCC note.

## Library hygiene seen on the way (not case defects)

- `library/bench/jones-2017-hillsborough-families.md`, `library/bench/home-office-2006-london-bombings-account.md` and `library/bench/gigerenzer-2004-dread-risk.md` are `status: draft` (all `verified: true`) while verified cases cite them.
- `library/bench/drury-2009-london-bombings.md` links [[drury-2015-chile-earthquake]], one of the two records of the same Chile paper.
- `map/3-emotion-identity/collective-emotion/collective-fear.md`, Best counter-evidence, last bullet: still says the maritime datasets are "without source notes". Both have notes.
