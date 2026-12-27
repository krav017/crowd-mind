# R6 owner report: `methods/fieldwork.md`

Modeler, 2026-12-27. Base for "has the linked file changed": 81371a7. One file edited. No git writes, no `build_index.py`.

Result: **changed**. `status: draft`, `reviewer_agent` cleared, `last_checked: 2026-12-27`, one record `r6_p8`. No grade label changed. 38 lines added, 22 removed against e38ced7. The body now holds 68 distinct links (55 before).

## 1. Audit findings (`work/redteam-r1-M1.md`)

The guide was not in the round 1 sample, so M1 holds no failed unit for it. Four M1 items were tried against it.

| M1 item | result |
|---|---|
| Observation: methods guides link source notes whose status is `draft` | Not present. All 67 linked cards, claims and notes are `status: verified`, the notes `verified: true` (script). The one draft link is the sibling guide `evidence-literacy`, in its own R6 pass today. |
| Forecasting guide F2: a copied run inside a frontmatter record | Checked here. `wording_check.py --offline --cross --paths methods/fieldwork.md`: 0 prose hits, 0 long quotes, before and after. The new record quotes no source. |
| CSS guide F1 (W48): an "untested" line that held notes answer | Same class found twice here and fixed: "it can compel documents" (section 6) and "base rates" (sections 6 and 7). See section 4. |
| CSS guide F5 (W52): "the only" without scope | Same class found once: "Only the Drury note below confirms that method". A second held ethnography exists. Rewritten. |

## 2. Leads

`work/r6-leads.md`: no section for this file.

`work/r6-o3-leads.md`, 2 lines, 1 point (lines 32 and 111):

| lead | result | written from |
|---|---|---|
| Section 2, bias 3: one example only; add the held survey example on who the respondent thinks is asking | **Applied.** Design (existing Afrobarometer surveys, observational, belief not assigned), sample (over 228,000 people, 37 countries, marked as the abstract's counts because Figure 6 of the supplement shows 36 panels), direction (biased answers on trust, approval and perceived corruption), condition (more autocratic countries, not more democratic ones), the author's reading (self-censorship), and the eight-country null the note records (abstract only, no source note). The count of four biases stays. | tannenberg-2021-autocratic-bias note: Method, Key findings, Replication and critique. Wording checked against the card preference-falsification (lines 61, 67, 80) and the claim preference-falsification-and-sudden-cascades (line 48): same hedges. |
| Table may add the perceived asker | **Applied** in the interviews row and as checklist item 6. | same note, What it changes in the map |

## 3. The file against the repo today

Grade labels. `python3 tools/validate.py | grep -i labelled` returns nothing. By eye: le-bon-group-mind dead; the-group-mind dead; mcphail-critique contested; bystander-apathy contested; mass-panic-in-disasters-is-rare contested; social-identity-model-of-crowds, elaborated-social-identity-model, riot-escalation contested; crowds-follow-shared-identity-and-norms and indiscriminate-policing-escalates-crowd-conflict contested; crowd-density-and-flow, crowd-crush, crowd-safety-engineering contested; dense-crowds-move-collectively-without-intent solid; crowd-crushes-come-from-density-not-panic contested. All equal the files' `grade` fields. The one `ledger/changelog.md` row dated 2026-12-27 (mental-effort-lowers-later-self-control) does not touch this guide.

Linked files changed since 81371a7 (32 of 55). Diffs read: every body change for the files a sentence here depends on. For six files the guide only labels or points to (le-bon-group-mind, the-group-mind, what-died-and-why, policing-legitimacy, sport-crowds, social-identity-model-of-crowds) the added lines were read, long ones cut at 900 characters.

- Claims (7): bystander-apathy, crowd-crushes-come-from-density-not-panic, crowds-follow-shared-identity-and-norms, dense-crowds-move-collectively-without-intent, indiscriminate-policing-escalates-crowd-conflict, mass-panic-in-disasters-is-rare, the-group-mind.
- Cards (13): collective-resilience, crowd-crush, crowd-density-and-flow, crowd-safety-engineering, elaborated-social-identity-model, le-bon-group-mind, mcphail-critique, panic-myth, policing-legitimacy, riot-escalation, social-identity-model-of-crowds, sport-crowds, what-died-and-why.
- Notes (11): drury-2000, fruin-1971, gu-2025, haghani-2019-push-shove, helbing-2007, helbing-2012, hillsborough-independent-panel-2012-report, mcphail-1991, reicher-1984, stott-1998, tiratelli-2021.
- Guide: evidence-literacy (pointer only; no sentence here depends on it).

Unchanged since the base (23), read all the same (Method, Key findings, Replication and critique): aguirre-2011, alnabulsi-2014, chattaraj-2009, de-almeida-2019, dezecache-2021, drury-2009-everyone, drury-2009-london, feliciani-2023, hsieh-2009, lebon-1895 (Method), liang-2024, liebst-2019, ma-2013, mcphail-1983, nassauer-2019, philpot-2020, seyfried-2005, sieben-2023, stott-2008, templeton-2018, van-der-wal-2021, vanumu-2020, yang-2024.

Notes newly linked, each read before use (all `verified: true`, `status: verified`): tannenberg-2021-autocratic-bias, proulx-1991-underground-evacuation-messages, forssberg-2019-pre-movement-time, stott-2025-columbus-dialogue-policing, baudains-2013-target-choice-london-riots, ball-2012-representing-riots, castro-2022-deterrence-or-defiance, steinert-threlkeld-2021-state-protester-violence, kim-2026-itaewon-early-warning-index, jones-2017-hillsborough-families, gerlach-2021-loveparade-ursachen, ipcc-2020-thematic-study-public-order-events, edelmann-2026-stadium-crushes.

Sentences changed because a linked line changed or a held item bears on them:

| place | change | rests on |
|---|---|---|
| Opening line | "A physical crowd cannot be brought into a laboratory" scoped to riots and crushes; the guide itself lists tests with volunteers and drills | seyfried-2005 (laboratory experiment), haghani-2019 (114 people), proulx-1991 |
| Section 2, bias 2 | self-selection added | drury-2009-london-bombings note, Replication and critique ("retrospective and self-selected") |
| Section 2, bias 3 | the survey-sponsor study | see section 2 above |
| Section 2, can and cannot | "This is why ... contested" replaced by the reasons the claim file gives; the claim's requested dataset given in full (pre-set definition of panic flight); the nearest held dataset named with its gap | claim mass-panic-in-disasters-is-rare, Why not solid and What would change the grade (line 40); van-der-wal-2021 note, Key findings (no panic code, helping not coded) |
| Section 3, CCTV bullets | the two camera studies are one team; no independent replication of the per-event count | claim bystander-apathy (changed line 34); philpot and liebst notes (same `independence_group`) |
| Section 3, new paragraph | unannounced drills as a method, with limits | proulx-1991 note (five drills, one station, 12 CCTV cameras, half of a waiting crowd, one run per condition, no test, 19 of 29 interviewed thought the bell-only drill not real); forssberg-2019 note (six kinds of premises, 2,486 pre-movement times). The panic-myth card and the panic claim now lean on the drills. |
| Section 4, list | fourth bullet: an embedded ethnography; "Only the Drury note" rewritten to two of four | stott-2025-columbus note (Method, Replication and critique); card elaborated-social-identity-model (new line) |
| Section 4, method reasons | "one event per study" limited to the first three; network line now covers all four; the Euro 2004 line given with the hedge the claim file carries | claim indiscriminate-policing-escalates-crowd-conflict (line 21); cards sport-crowds (line 61) and elaborated-social-identity-model (line 78); stott-2008 note |
| Section 4, outside checks | the fire study's three record sources in full (a newspaper was missing) | aguirre-2011 note, Method |
| Section 4, two new paragraphs | police records with the detected-offender limit; event counts by place and day with their outcome limit | baudains-2013 and ball-2012 notes; castro-2022 note (346 municipalities, 74 days, press-based catalogue, complaint records); steinert-threlkeld-2021 note (6,303 images, 24 cities); cards le-bon-group-mind, social-identity-model-of-crowds, riot-escalation and the two claims, which all carry these studies since the base |
| Section 5, safe limits | search scope added to the absence line; the pressure indicator marked as read after the event, with the card's no-prospective-test line; the Seoul alarm simulation | crowd-safety-engineering card (new ma-2013 bullet); ma-2013 note; kim-2026 note (AUC 0.92 and 0.74, abstract only, one event, no real sensor data) |
| Section 6, opening | reach depends on powers | ipcc-2020 note line 57 (no investigatory powers, no powers of compulsion); hillsborough note (documents "disclosed") |
| Section 6, Hillsborough bullet | the 1989 inquiry's finding; first inquests, quashing, 2016 inquests | hillsborough note, Key findings (Taylor, pp. 42 to 43, added to the note today); jones-2017 note, Key findings |
| Section 6, two new bullets | court expert reconstruction, never tested in a judgment; a watchdog without powers | gerlach-2021 note (Method, Replication and critique); ipcc-2020 note |
| Section 6, databases | fifth database; English-language tilt; lists hold only accidents | edelmann-2026 note (Method, Replication and critique); hsieh-2009 note (Replication and critique); feliciani-2023 note (Key findings; Replication and critique, Table 3); crowd-safety-engineering card (changed Feliciani line) |
| Section 6 and table | "base rates" replaced by counts of recorded accidents; "risk per gathering" added to what is not shown | same |
| Section 7 | Duisburg sentence gains the court expert's reconstruction; table gains rows for drills and for police records and event counts | gerlach-2021 note |
| Section 8 | items 6 and 7 | tannenberg-2021, ipcc-2020, gerlach-2021 notes |

Read against changed files and left as written: section 1 (rule, four steps, the two McPhail notes; "a perfect count of acts still gives no forecast" equals card line 83); section 2 examples (more than 90 survivors and 56 witnesses; 32; 136 of about 900; 1,194); section 3 figures (219, three countries, 9 of 10; 764 and 81; 126 videos, 20% subset, 91%; Mina 12 January 2006; "a different lab"); section 4 (414 riots, 1800 to 1939 from the title; two countries); section 5 (1 to 5 persons per square metre; a different curve in India; 8 plus or minus 1; 7.57 and 9.95 as model outputs; 8 to 9 for short periods; fruin catalogue only; the one solid claim); section 6 (96 deaths, no evidence on alcohol; 215 events 1980 to 2007; 293, 246 and 47; Vanumu's three source types).

Methods-only check. The guide holds no command and no tool output. Every number in a touched sentence was re-read in its note.

## 4. Absence and thinness lines tried

| line | tried | result |
|---|---|---|
| "Classic theory had no field method" | lebon-1895 note, Method; claim the-group-mind (McDougall: no systematic observation; Freud: no data) | kept |
| mcphail-1983: "abstract does not say what kinds of studies it covers" | note, Method | kept |
| mcphail-1991: "its text was not opened" | note, Method; card mcphail-critique | kept |
| "Only the Drury note below confirms that method" | grep `library/` for ethnograph and participant observation: 11 notes; stott-2025-columbus is an ethnography of crowd policing from the same network | **rewritten** |
| reicher-1984: "abstract does not list the data sources" | note, Method; card social-identity-model-of-crowds ("Data sources are not verified"); case st-pauls-riot-1980 and the reicher-1985 note give none either | kept |
| stott-1998: "data sources are not recorded" | note, Method | kept |
| "One event per study" | stott-2025 covers more than sixty events | **narrowed** to the first three |
| "One research network wrote most of them" | `independence_group` of the four notes; claim line 21; card line "All of these ... one research network" | **rewritten** to all four |
| "No verified source note in the library states a safe density limit" | grep `library/`, `map/`, `cases/`, `frontier/`, `ledger/claims/` for density limit, density threshold, critical density, level of service, per square metre, m2: only event and test figures (liang, haghani, seyfried, gu, kim-2026) | kept, search scope added |
| fruin: "only its catalogue record was checked" | note, Method and Key findings | kept |
| "The one solid claim nearby is narrow" | the 7 solid claims in `ledger/claims/`: the only other crowd one is identification-predicts-collective-action-participation, about who joins | kept |
| "An inquiry ... can compel documents" | grep for compel, power, statutory: the ipcc-2020 note says no powers of compulsion; the london-assembly-2006 note had "no powers to compel" removed as not found and calls itself no substitute for a statutory inquiry; no held note says the Hillsborough panel compelled anything | **rewritten** |
| "base rates" (section 6, table) | feliciani note: only gatherings that ended in an accident are listed; edelmann note: severity among disasters, not the risk of one | **rewritten** |
| "news reports are often the only source" | de-almeida note, Key findings; edelmann and gerlach use richer records for some events, which "often" allows | kept |
| "It found no evidence that alcohol played any part" | hillsborough note, Key findings | kept |
| "with no harm" (egress trial) | haghani note ("no one was in danger"); claim crowd-crushes line | kept |
| "Those are model outputs, not measurements" | liang note, Method | kept |
| "No single method settles a crowd question" | judgement line; the Duisburg example still ends in a contested claim | kept |
| New: "records no prospective test in the library" | attributed to the card; grep `library/` for prospective, real-time, deployed, field test with crowd terms: none for a warning indicator | holds |
| New: "no independent replication of the per-event count" | attributed to the claim; philpot note says none found | holds |

`python3 tools/carryback.py --unit fieldwork --min-score 3`: 27 candidates, 2 inline, 1 thin line (the de Almeida line, kept). Carried: edelmann-2026 and gerlach-2021 (notes opened). Not carried, because the candidate line adds no field method or limit to the guide's own statements: waddington-2008, bauer-2016, couch-1968, fischer-2011, postmes-1998, reicher-1985 (note opened: accounts differ by teller, abstract only, same author and event), salamati-2016, schweingruber-2005, scraton-2013, vanzomeren-2008 and the 15 at score 3 not named above. For these the tool's candidate line was read, not the whole note.

## 5. Declined

None. No audit finding or lead for this file was declined.

## 6. Twins for other owners

- `map/1-foundations-history/modern-turn/mcphail-critique.md:45`: "narrative review of about 15 years of field and archival work". The mcphail-1983 note says the abstract does not say what kinds of studies were covered; the phrase was cut from the note in an earlier red-team pass (theorist).
- `library/bench/stott-2008-tackling-hooliganism.md:43`: says flat that the authors helped design the policing they evaluate. The claim indiscriminate-policing-escalates-crowd-conflict and the cards sport-crowds and elaborated-social-identity-model say the abstract does not state this. The note needs its source for the line, or the hedge (librarian). Line 49, the dependents line, still names topics only.
- `library/bench/hillsborough-independent-panel-2012-report.md:53`: "Later inquest proceedings were not checked for this note". The held note jones-2017-hillsborough-families gives the 2016 outcome; a pointer would close it (librarian).
- `library/bench/mcphail-1983-gatherings.md:48`: dependents line names topics only (librarian).
- `methods/forecasting.md:95`: the crowd-accident lists are offered as sources of counts. They hold only gatherings that ended in an accident, so they give no rate per gathering (feliciani-2023 note, Key findings; edelmann-2026 note, Replication and critique). edelmann-2026 is a fifth held list (the forecasting pass).
- `library/frontier-2020s/kim-2026-itaewon-early-warning-index.md:54`: "matched the observed maximum density (9.48 plus or minus 0.59 agents per square metre)" does not say whether the figure is the observed value or the model's. Advisory (librarian).
- Dependents lines of the 13 newly linked notes do not list `methods/fieldwork.md` yet (end-of-batch refresh).

## 7. Outside finds

None used. One fact known from outside and deliberately not written: no held note says what powers the Hillsborough panel had, so the guide says only that its documents were disclosed.

## 8. Not settled

- Whether the Euro 2004 authors helped design the policing. The note says so, its abstract does not, and no full text was opened. The guide now carries the claim file's hedge.
- Country count in the survey-sponsor study: 37 in the abstract, 36 panels in the supplement's Figure 6. Given as the abstract's count.
- The number of drills behind forssberg-2019: the text says forty, Table 3 sums to 46 (note, Key findings). The guide gives no drill count.
- `wording_check --offline --cross` holds 21 source texts. The new sentences were written from the notes; they were not compared with every abstract.
- Scope. The paragraphs on drills, police records and event counts are additions, not corrections. They follow from the guide's own first line ("the field methods behind the cards in branch 1 and branch 8"), since those cards now rest on these methods. If the second key judges them beyond R6, they can be cut without touching the corrections.

## 9. Final check

```
$ python3 tools/validate.py | grep -E "^ERR|error\(s\)|labelled"
validate: 0 error(s), 0 warning(s)
$ python3 tools/wording_check.py --offline --cross --paths methods/fieldwork.md | tail -1
cross-source mode: files scanned 1; source texts in the index 21; files with prose hits 0; prose hits 0; long quotes 0
```
