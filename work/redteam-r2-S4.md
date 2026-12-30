# Red-team round 2, part S4

Date: 2026-12-28. Auditor: skeptic. Round: 2. Seed and sample: as set in `work/redteam-r2-parts.md`, heading "S4 (2)". Both units are cases under procedure 2. No repo file was edited.

## Counts

- Units: 2
- Pass: 0
- Minor: 0
- Fail: 2 (2 firm; each also carries one JC finding)
- Fail rate: 2 of 2 = 100%
- Could not audit: 0

## Table

| # | unit | verdict | class | firmness | finding |
|---|---|---|---|---|---|
| 1 | `cases/physical/mina-hajj-crush-2015.md` | fail | rule 9 / W53 (a held source's own row on this event is left out) | firm | Two sources in the case's own `sources` hold a row on this event and are in no `searched:` list: Vanumu 2020 table 1 row 13 codes it "Narrow Passage" with 2,431 deaths; the Feliciani Zenodo list row 236 gives 24 September 2015, coordinates, 2,431 deaths, 934 injured. Line 86 "Each toll comes from a party to a dispute" is contradicted by the Salamati letter's own references (AP and Reuters tallies). |
| 2 | `cases/physical/the-who-cincinnati-1979.md` | fail | attribution (procedure 2, rule 2) / dropped hedge / W53 | firm | Line 63 says the promoter's local manager "made the first recorded decision" to keep the doors shut; the reprint (PDF p. 90, a page the case lists as read) has him deny any control over the doors and says no one stated who had the authority. Line 101 says Johnson's interviews report no inward effort; the abstract speaks of "their rush to enter" and says only "most" competition was to escape. |

## Method used on both units

1. Case read in full. Every cited note opened; `verified: true` confirmed on all 18 notes.
2. Every Timeline bullet and every who-moved-first claim opened at its cited location (list below). Not a sample.
3. `python3 tools/carryback.py --unit <slug> --min-score 3` run for both.
4. Replication and critique section of every cited note read.
5. Sibling cards and ledger claims read; grade labels compared with the linked files today (all match: six plus five cards, two claims).
6. Every absence line tried against its `searched:` list and against the other entries in `sources`.
7. `python3 tools/wording_check.py --offline --cross --paths <both files>`: 0 prose hits, 0 long quotes.

Pages opened today:

- Saudi ministry: `https://www.moh.gov.sa/en/Ministry/MediaCenter/News/Pages/news-2015-09-24-007.aspx` and `.../News-2015-09-24-009.aspx` (both 200, full text read).
- OpenAlex abstracts by DOI: Mehrvarz, the Iranian editorial (10.5812/traumamon.43253), Salamati, Vakili, Helbing 2007, Alnabulsi, Ma 2013, Hsieh, de Almeida, Feliciani, Vanumu, Barr, Johnson, Henein, Ammon; OpenAlex W573524067 (Chertkoff contents). None flagged retracted.
- Europe PMC full text: PMC5292036 (the editorial), PMC5038153 (the Salamati letter), PMC11798876 (Gu 2025).
- Vanumu 2020 full text: `https://collective-dynamics.eu/index.php/cod/article/download/A83/102` (3 pages).
- Feliciani list: `https://zenodo.org/api/records/7523480`, files `accident_data_raw.csv`, `accident_data_numeric.csv`, `references.zip`.
- NBS report: `https://nvlpubs.nist.gov/nistpubs/Legacy/IR/nbsir81-2361.pdf` (164 pages). Printed pp. 1, 2, 5, 6, 14, 15, 16, 29 read from the text layer; Fruin paper PDF pp. 61-62, 68-72, 74-75 read from the text layer; reprint PDF pp. 86-90 read from page images rendered at 300 dpi, because the text layer is garbled.
- Henein thesis full text: `https://repository.library.carleton.ca/downloads/5t34sk02q` (218 pages; sections 2.2.3, 2.3, 8.5 and conclusions 13-14 read).

## Blocks

### 1. mina-hajj-crush-2015: FAIL, firm

**What holds.** All 9 Timeline bullets and all 4 who-moved-first claims say what their locations say. Minister's statement: para 1 (took place today, possible violation of the movement plans by pilgrims, quick probe, results to the public), para 2 (no conclusive count, Civil Defense to give the final number), para 3 (emergency declared at 9 am). Obituary notice: para 1 (700 dead, over 860 injured, subject to change), para 2 (over 500 doctors, nurses and paramedics), para 3 (more than 100 medical teams). Mehrvarz abstract: 25 September, 2,431, 427, 464, 1,633, 567, 403, 362 (89.8%), 41, 13, 12, dehydration then heat exhaustion then contusion. Editorial abstract: 24 September, 2,431, 427, 465, blocked street of Mina leading up to the Jamaraat. Salamati: more than two thousand, about 30 countries, eight tolls from 3 to 1,426. Vakili: 24 reports. Helbing: 12 January 2006, stop-and-go then turbulent, safe Hajj in 1427H. Alnabulsi: 1,194 pilgrims, 2012. Hsieh: 215 events, 1980 to 2007. Vanumu: 137 incidents, 1883 to 2017, rumours 21%. Gu 2025 full text: the Duisburg crowd quakes are called periodic, not turbulent. 164 of 567 is 28.9%. Grade labels match. The counter-account (the minister's same-day statement) is located and fair.

**Finding 1 (firm): rule 9, and one sentence contradicted by opened pages.**

Evidence.

- Vanumu 2020, full text, table 1 ("Description of some major stampedes"), proceedings p. 503, row 13: Hajj, 2015, Saudi Arabia, Mina, Mecca; fatalities 2431; injuries 427; type Religious; triggering factor "Narrow Passage". The table names no source per row. The 427 in the injuries column is the figure the two Iranian papers give for the missing. `vanumu-2020-human-stampedes-overview` is in the case's `sources` (added 2026-12-27) and the library note says the full text was opened and that "Table 1 lists one trigger per event".
- The case uses this paper once, at line 84 (rival 2), for the 21% rumour share, to keep the panic rival alive ("threat-started rushes are not rare"). It does not say that the same paper codes this very event as narrow passage, not rumour. Line 89 (rival 7) calls the blocked-route reading "one party's account"; a team in India outside the dispute classes the event the same way.
- Feliciani 2023, Zenodo list (doi 10.5281/zenodo.7523480), `accident_data_raw.csv`, row 236: "September 24, 2015", Saudi Arabia, latitude 21.416528, longitude 39.884694, Religious, fatalities 2431, injured 934, crowd size Unknown, reference file `20150924.txt`. That reference file holds one line: a Wikipedia page on the event. The other Mina rows (1990 to 2006) carry different coordinates (21.413333, 39.893333). `feliciani-2023-crowd-accident-trends` is in the case's `sources`, and the library note describes this file and its latitude, longitude, fatalities and injured columns.
- None of the case's ten `searched:` lists (lines 51, 55, 61, 63, 65, 67, 75, 83, 84, 87) names Vanumu or Feliciani. Line 51 says the sources read do not establish "the exact place within Mina beyond the Iranian description". Procedure 2, rule 9: a relevant source in `sources` missing from the list makes the claim too wide.
- Line 86: "Each toll comes from a party to a dispute." The Salamati letter, full text on Europe PMC (PMC5038153), cites its "more than two thousand deaths" to references 3 and 4: an Associated Press report and a Reuters tally. Those are wire-service tallies, not a party's count. Line 48 calls the letter's figure "also Iranian"; the authors are, the count is not. The same line 48 says the Mehrvarz abstract does not name the issuer of the 2,431, so line 86 also asserts an origin the case has just said it does not know.

Exact correction.

- Line 86, replace "Each toll comes from a party to a dispute." with: "The 700 is the Saudi ministry's day-one figure. The 2,431 is given by two Iranian papers as the last official statistics, with no issuer named. The Salamati letter cites its figure to Associated Press and Reuters tallies (letter references 3 and 4). Two compilations by teams outside the dispute repeat 2,431: Vanumu 2020 (table 1, row 13) and the Feliciani list (row 236), whose only reference for the row is a Wikipedia page."
- Line 48: drop "also Iranian" as a description of the figure, or add that the letter credits it to AP and Reuters tallies.
- Line 84 (rival 2), add: "The same tally codes this event as narrow passage, not rumour (table 1, row 13), with no source named for the row."
- Line 89 (rival 7), add the same row, and say that its origin is not stated, so it may rest on the Iranian papers.
- Line 51 and every other `searched:` list: add `[[vanumu-2020-human-stampedes-overview]], full text, table 1` and `[[feliciani-2023-crowd-accident-trends]], Zenodo list, row 236`. Line 51, add: "The Feliciani list gives coordinates (21.416528, 39.884694) and 934 injured for this event, sourced to a Wikipedia page; that is a pointer, not an established place."
- Line 42 (date): the Feliciani list is a third record that says 24 September.
- Twin to carry (not my unit, W49): `map/8-movements-physical-crowds/ritual-crowds/pilgrimage-crowds.md` line 76, "Both later sources come from Iran ... so the count itself is disputed."

**Finding 2 (JC, W53): the editorial is cited five times at abstract depth; its open full text is one page and bears on three absence lines.**

Europe PMC PMC5292036 (Ganjeh and Einollahi 2016, doi 10.5812/traumamon.43253), full text read today. It says: Iranian physicians held heat stroke to be the main cause of death among pilgrims trapped in a dead-end street, at about 45 degrees C; that a Saudi health ministry page of 29 September 2015 gave 4,173 dead and was removed within three hours (the authors' claim, no source opened); that a crowd-safety academic read the event as a progressive crowd collapse, not a stampede; and that the authors could find no medical paper on the injured. Its figure 1 is a photograph, so "Neither gives a map" (line 49) holds. It bears on line 87 ("Deaths by cause are not in the sources read"; the editorial is not in that list at any depth), line 51 ("any final Saudi toll") and line 84. These are one party's statements and the case's lines are scoped to the abstract, so no sentence is false. The editorial still has no library note (grep over `library/`: it is named only inside the Mehrvarz note); the librarian request has been open since 2026-12-13.

Correction: librarian writes the note from the full text; analyst then adds the heat-stroke statement to rival 5 as the Iranian medical team's view, the 4,173 claim to "Later counts" as an unverified Iranian report, and changes the locators from `abstract` to `full text`.

**Minor, same unit.** Line 84 locator "section Key findings and critique of the note" points at the library note, not at the source. The 137, 1883 to 2017 and 21% are in the abstract; "no coding rules given" is from the full text. Correct locator: `abstract; full text, section 2`.

### 2. the-who-cincinnati-1979: FAIL, firm

**What holds.** All 13 Timeline bullets say what their locations say. Report p. 1 (3 December 1979, eleven dead, about as many injured, entering the coliseum for a rock concert), p. 2 (six months, over one hundred recommendations), p. 29 ref. 1 (8 July 1980), p. 5 (egress criteria of 1935), p. 6 (4 May 1981 at NBS), p. 14 (no systematic guidance, unwritten lore), pp. 15-16 table 2 (door times, public address, undue concentration, bulk queues). Fruin paper p. 1 (Port Authority research engineer), pp. 9-10 (group craze, choice seating coupled with limited ingress capacity, asphyxia more typical than trampling, bent steel railing), p. 11 (bottlenecks, time and space management, metering); his appendix contents page lists the Cincinnati clipping as A4. Reprint, read from images: PDF p. 86 (24 January 1980; "supposedly" 3,578 reserved and 14,770 general admission), p. 87 (large crowd at about 1:30; two banks of eight glass doors; about 6:30, about 8,000, the lieutenant's request and the answer; doors scheduled for seven; sound check; the June 1976 letter and its four addressees), p. 88 (crush around 6:15; helped to his feet; rear chant; slow squeeze, no group panic; trampled shout to a policeman; officially opened at 7:05; four of sixteen), p. 89 (eighteen-inch turnstile; second-hand report of people going over bodies, told after 8:20; fire marshal and asphyxiation; mayor's decision; TV crews; sixteen, nine to eleven, three, never more than four and mostly two), p. 90 (6 August 1976 memo; 13 August 1976 mayor; three of seven seats, no recommendation; fully reserved show a month earlier; victim who went back in; local commentators; coroner's office on compression and "accidental mob stampede", toxicology awaited). Johnson, Henein, Ammon and Chertkoff lines fit the abstracts and the contents record. Absence line 58 holds on the pages listed: no victim ages, no autopsy findings, lawsuits filed but none decided. Grade labels match. The counter-account (Fruin) is located and fair.

**Finding 1 (firm): who-moved-first claim 2 asserts a decision-maker the source does not name, and omits his denial on a page the case lists as read.**

Evidence.

- Line 63: "The promoter's local manager then made the first recorded decision about the doors: to keep them shut."
- PDF p. 87 holds only this: the lieutenant later said he told the promoter's local manager and the venue's operations director to open some doors; the promoter's manager told him the doors could not be opened until the sound check was over; the lieutenant "was also told" there were too few ticket takers; the venue's director had no comment. The page does not say who decided.
- PDF p. 90, same article: the promoter's local manager contended he had had no control over the opening of doors or the number of guards. Asked whether he could have had the authority to order the front doors opened, he answered no, and said the promoter's only responsibility was to get the group on stage and pay for staffing. The article adds that after the concert no one said who could have had the authority to open the doors.
- The case's hedge ("one officer's later account as reported by one magazine") covers the officer's reliability. It does not cover the denial, and the lead sentence states the attribution as fact. Lesson 4 ("Ask who held the doors") rests on it. Procedure 2 verdict rule: an untraceable attribution is a fail.

Exact correction. Line 63, replace the lead sentence with: "The first recorded exchange about the doors came at about 6:30, and it kept them shut." Keep the located detail. Add: "Per the same reprint, the promoter's local manager later contended that he had no control over the opening of doors and no authority to order them opened, and the magazine says no one stated who had that authority ([[ventre-1981-crowd-ingress]], appendix C, PDF p. 90). Who decided to keep the doors shut is not established in the pages read (searched: [[ventre-1981-crowd-ingress]], appendix C PDF pp. 86-90)."

**Finding 2 (firm): a dropped hedge and an unlocated direction word.**

Evidence.

- Line 101 (rival 1): the popular account "predicts running over the fallen and effort directed inward. Johnson's interviews report neither ([[johnson-1987-who-concert]], abstract)."
- The abstract (OpenAlex, re-opened) says people did not stampede over others "in their rush to enter the Coliseum", and that "most competition that did occur" reflected efforts to escape the crush rather than to enter. So the abstract itself reports a rush to enter, and limits the escape finding to "most". "Report neither" is wrong for the second prong.
- Line 123 (lesson 1): "Outward effort points to a crush, not a rush." Lines 102 and 104 call it "Johnson's direction-of-effort finding". The abstract gives a motive (escape, not entry). It gives no direction. The 2026-12-13 audit removed "struggled outward" from the crowd-crush paragraph for this reason; these three lines were left.
- A held source says the direction was forward. Henein 2008 is in the case's `sources`; its full text is open. Section 2.2.3 (thesis pp. 22-24), summarising Johnson's paper: people nearer the front were "surging forward to reach safety", not to get good seats; about 25 people fell near the doors and further ranks fell on them or were forced over them; people about 10 feet back did not know and kept pushing.

Exact correction.

- Line 101: "It predicts running over the fallen and competition to get in. Johnson's abstract says people did not stampede over others in their rush to enter, and that most of the competition that did occur was an effort to escape the crush, not to enter."
- Lines 102 and 104: "direction-of-effort finding" becomes "finding on motive (escape, not entry)".
- Line 123: "Ask what people were competing for. Effort to escape the pressure points to a crush, not a rush." Drop "Outward".
- Twin to carry (not my unit): `library/bench/johnson-1987-who-concert.md`, "which way people were pushing".

**Finding 3 (JC, W53): the Henein thesis is cited at abstract depth; its open full text holds the event-specific result and event facts that differ from the reprint.**

Line 72 says the thesis abstract "reports no result specific to" the reconstruction, and line 133 says "abstract only". Both are true. The full text (Carleton repository, 218 pages, opened today) holds:

- The reconstruction result (section 8.5, pp. 161-168; conclusions 13 and 14): in the rebuilt plaza the injury hot spot forms where force from the ramp crosses a second, perpendicular force, set back from the doors; front-to-back communication cut injuries in this scenario; the model's spread of injuries onto the plaza was not reported in the event, which the author lists as a discrepancy. This is not the "few rear pushers" result the case borrows from the abstract for rival 5.
- Event facts credited to Johnson's paper and to Chertkoff and Kushigian (section 2.2.3, pp. 22-24): roughly 21,000 tickets, 85% general admission (the reprint: 14,770 plus 3,578, with "supposedly"); a police estimate of 8,000 by 7:20 pm (the reprint: about 6:30); fewer than 16 doors opened at about 7:30 pm (the reprint: officially 7:05); about 25 people fell; a pile 3 to 5 people deep and 10 to 12 feet across; police became aware at 7:54 pm (the reprint: first body found at 7:54, PDF p. 89); density above seven people per square metre as an inference from Fruin's service norms, not a measurement; a group at the rear shoving in concert, which is a second source for the rear push the case credits to one patron's story.
- Rule 3 of procedure 2 asks for both figures, each named, when two reports differ on a time or count. The absence lines at 58, 68 and 72 list Henein at `abstract`, so no line is false today.

Correction: librarian extends the Henein note from the full text (W30: then grep every citer); analyst adds the thesis times and ticket count beside the reprint's, each named, and replaces the borrowed general result in the crowd-crush paragraph and rival 5 with the reconstruction's own result.

**Notes on the same unit, not counted.**

- Line 72, "No density measure is in the pages read": true for the event. Fruin's paper (PDF pp. 64 and 66) gives general density thresholds in square feet per person. Clearer: "no density measure for this crowd".
- The reprint holds more warnings than the Timeline lists: an usher's warning at the opening on 9 September 1975 and a fire captain's statement to local media in August 1976 (PDF p. 89, text layer only), and a deposition by a former employee of the promoter about crushes at door opening in another city (PDF p. 88 sidebar). The case makes no "earliest warning" claim, so this is completeness only.
- The reprint also records, at about 1:30, the promoter's manager asking the venue's operations director to post guards at the ramp entrances and suggesting police on the plaza; sixteen officers arrived at three and twenty-five by four (PDF p. 87). These precede the 6:30 exchange and belong under "Who moved first".

## Not re-opened

- Mehrvarz 2021 full text: the journal host named in Crossref redirected to an unrelated host that the proxy could not reach. Abstract only.
- Johnson 1987 full text (closed; abstract only). The number of interviews, and the wording behind Henein's summary of it, were not seen at source.
- Chertkoff and Kushigian 1999, chapter text (contents record only).
- Ammon and Fried 1999 full text (abstract only).
- Cincinnati Task Force report, 8 July 1980 (no copy found; no note).
- Full texts of Helbing 2007, Alnabulsi 2014, Ma 2013, Hsieh 2009, de Almeida 2019, Barr 2023 and the Feliciani article PDF (abstracts only; for Feliciani the Zenodo files were opened).
- NBS report pages outside those cited (printed pp. iii-v, 3-4, 7-13, 17-28; appendices A, B, D, E; Fruin paper PDF pp. 63-67 skimmed for density and flow figures only).
- Reprint PDF p. 87 upper right (photographs and captions) and PDF p. 89 right-hand columns (history of the building) were read from the text layer only.

## Outside finds (no library note; never fails)

1. Ganjeh and Einollahi 2016, "Mass Fatalities in Hajj in 2015", Trauma Monthly 21(5), e43253, doi 10.5812/traumamon.43253, open on Europe PMC (PMC5292036). Read in full today. Cited by DOI in the Mina case; note requested 2026-12-13 and still missing.
2. Alaska and colleagues, "The impact of crowd control measures on the occurrence of stampedes during mass gatherings: the Hajj experience", doi 10.1016/j.tmaid.2016.09.002 (OpenAlex search result opened; not read). Reference 4 of Vanumu 2020.
3. Hoseinpourfard and colleagues 2016, "The Emergence of Hajj Stampedes ...", Trauma Monthly, doi 10.5812/traumamon.39455 (OpenAlex search result opened; not read). Reference 6 of Vanumu 2020, the likely origin of its 2,431 and 427.
4. "Recurrent Human Tragedy During Hajj", 2017, doi 10.15171/ijtmgh.2017.07 (OpenAlex search result opened; not read).
5. Henein and White 2009, "Front-to-Back Communication in a Microscopic Crowd Model", doi 10.1007/978-3-642-04504-2_28 (OpenAlex record opened; no abstract there). Named inside the Henein note; no note of its own.
6. The Associated Press and Reuters tallies of the Mina dead that the Salamati letter cites (references 3 and 4; URLs not opened).

## Requests

- Librarian: note for the editorial (item 1); extend `henein-2008-crowds-made-of-people` and `salamati-2016-mina-stampede-intervention` from their open full texts; add the Mina 2015 row to `vanumu-2020-human-stampedes-overview` and `feliciani-2023-crowd-accident-trends`.
- Analyst: the corrections above. Theorist: the twin at `pilgrimage-crowds` line 76.
