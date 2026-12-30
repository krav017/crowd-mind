# Red-team round 2, part S3: 2 cases

Date: 2026-12-28. Agent: skeptic. Round: 2. No repo file edited except this one.

## Counts

- Units: 2. Pass: 0. Minor: 1. Fail: 1. Fail rate: 50% (1 of 2).
- Fails by class: W54 (copied run of 7 words) 1, firm. The same unit also carries two JC items (a held third crowd estimate left out; an order word its location does not hold).
- Firm: 1. JC: 0 as the deciding ground (2 JC items sit inside the firm fail).
- Could not audit: none. Parts not re-opened are listed at the end.

Both cases were re-audited from scratch under case procedure 2. Earlier review records were not used as evidence. Slugs are written as code spans, not links.

What was opened today:

- Justice Department report PDF at the note's `verified_via` URL (200; pdfinfo: 48 pages; printed page numbers equal PDF pages). Read pp. 2 to 12 in full. Keyword search of all 48 pages for recruit, applica, volunteer, training, student, Freedom Summer, COFO.
- OpenAlex records with abstracts (all 200, none retracted): McAdam 1986, McAdam and Paulsen 1993, McAdam 1989, Andrews 1997, Opp and Gern 1993, Mateo 2022, Larson and others 2019, Aral and Nicolaides 2017, Cheng and others 2022, Urman and others 2021, Stott and others 2020, Stott and Reicher 1998, Reicher 1996, Bennett and Segerberg 2012. Crossref records of Stott 2020 and of the Purbrick commentary (no update notice on either).
- IPCC report page (200) and four chapter PDFs linked from it: Chapter 1 (6 pages), Chapter 4 (197 pages), Chapter 15 (20 pages), Chapter 16 (19 pages). Read paras 1.14 to 1.18; 4.5 with footnotes 8 and 9, 4.15 with Tables 4-2 and 4-3, 4.16 with Chart 4-1, 4.17 to 4.19, 4.24, 4.26 to 4.28, 4.104, 4.171, 4.208, 4.271, 4.279; 15.1, 15.24 to 15.29, 15.37, 15.40 to 15.43; 16.4, 16.5, 16.10, 16.14, 16.15, 16.17, 16.24, 16.26, 16.37. Keyword searches of Chapters 4 and 16 for tear gas totals and deaths.
- Cheng and others 2022, open publisher PDF (31 pages): printed pp. 630, 639, 640, 642, 644, 646, 648, 649, 651 to 655, plus keyword searches for CHRF, coalition, death and suicide.
- Urman and others 2021, open PLOS PDF (21 pages): pp. 8, 14, 17.
- All 17 source notes, the 14 cards and 3 claims the two cases link, `tools/carryback.py --min-score 3` on both units, the "Replication and critique" section of every cited note, the sibling frontier files and cards, grep of `library/` for Freedom Summer, McAdam, Hong Kong, Nepstad, Purbrick.
- `tools/wording_check.py --offline --cross --paths <file>` on both: 0 prose hits, 0 long quotes. That index does not hold the IPCC chapters or the federal report, so a separate token-run comparison was made against the texts opened today (scratch script, 6 and 7 word runs).

## Table

| # | case | verdict | class | firmness | finding |
|---|---|---|---|---|---|
| 1 | `cases/movements/freedom-summer-1964.md` | minor | P2 rule 4 (absence line with no searched list); strengthened paraphrase | na | All 12 Timeline bullets and 9 located who-moved-first claims hold at their pages and abstracts; every number and clock time traced. Three wording slips: line 103, line 138, line 69. None touches a date, number, order or actor. |
| 2 | `cases/movements/hong-kong-protests-2019.md` | fail | W54; also W49/W30 (held estimate omitted), P2 rule 2 (order word), W44 | firm | Line 89 carries a 7-word run taken unchanged from IPCC para 1.15. All 16 Timeline bullets hold and every number traced; one who-moved-first bullet has an order word its location does not hold; a third set of crowd estimates in a source the case read in full is left out. |

## Blocks

### 1. `cases/movements/freedom-summer-1964.md`: minor

Checked: 12 Timeline bullets, the gap paragraph, 5 who-moved-first bullets (9 located claims) and its absence line, 4 mechanism paragraphs, the counter-account, 4 rivals, 8 absence lines, every number and clock time.

Holds on the opened federal report: COFO, the summer of 1964 and the Freedom Summer label (p. 5); the Meridian center and the routine Klan talk of killing the organizer, approved several weeks before (p. 5); the 16 June meeting, the search for white civil rights workers, the beating and the later arson, the after-the-fact speculation (p. 6); the Ohio training program and arrival by 20 June (p. 6); the stop at about 3 p.m. by a deputy who was a Klan member (p. 6); about 6 p.m. at the Meridian restaurant (p. 7); release at about 10:30 p.m., chase, shooting, earthen dam (pp. 7-8); departure between about 1:00 and 1:30 a.m. on 22 June and the car set on fire in a swamp (p. 8); the COFO call with no hour given, and the FBI questioning on 22 June (pp. 8-9); car recovered 23 June, about 1,000 interviews (p. 9); late-July tip, warrant 3 August, bodies 4 August, no state or local charges in the 1960s (p. 10); pre-existing surveillance plans learned from sources (p. 11); eight convicted in the 1967 case (pp. 3-4); 22 charged (p. 4, note 3: 8 convicted, 8 acquitted, 3 mistrials, 3 charged and not tried); 2005 manslaughter conviction (p. 4). Holds in the abstracts: 720 and 241 "no shows", the three distinguishing factors (1986); applied, accepted, did not take part, 1983-84, 212 and 118, more activity, fewer marriages, lower incomes (1989); the three faults (1993); early 1960s to early 1980s, four outcomes, central though complex (1997); Leipzig, Belarus and Paris lines (Opp, Mateo, Larson). Grade labels equal the linked files today (four cards, three rival cards, two claims). The line "No independent critique or re-analysis of the Freedom Summer data is in the library" was tried by grep over `library/` and holds. No copied run of 7 or more words against the report or the abstracts.

Minor 1 (P2 rule 4). Line 103, counter-account: "It says nothing about recruitment, so it neither supports nor contradicts the ties reading."
- Evidence: an absence claim about the whole report with no `(searched: ...)` list, while the case says it read pp. 2 to 12 of 48. The fact is right: a keyword search of all 48 pages today finds recruiting only of Klansmen (pp. 7, 17, 47) and nothing on how volunteers applied or were chosen.
- Correction: "It says nothing about how volunteers were recruited, so it neither supports nor contradicts the ties reading (searched: `us-doj-2016-neshoba-murders-report`, pp. 2-12 read; keyword search of all 48 pages for recruit, applica, volunteer, training, student: the only recruiting described is of Klansmen, pp. 7, 17, 47)."

Minor 2 (strengthened paraphrase). Line 138, What stayed unpredictable: "The state's political path. Opponents' moves shaped it (`andrews-1997-movements-political-process`, abstract)."
- Evidence: the abstract says the strategies whites used against the movement are critical pieces of the analysis. It reports no separate result for them. Line 124 of the same case words this correctly ("treats white counter-strategies as critical").
- Correction: "The state's political path. The Andrews abstract treats white counter-strategies as critical to its analysis and reports no separate result for them (`andrews-1997-movements-political-process`, abstract)."

Minor 3 (wording). Line 69, Timeline: "Local spokespeople claim the three vanished on purpose to draw attention."
- Evidence: p. 9 says local spokespersons speculated. Line 107 of the case already says "speculated".
- Correction: "Local spokespeople speculate that the three vanished on purpose to draw attention."

### 2. `cases/movements/hong-kong-protests-2019.md`: fail (firm)

Checked: 16 Timeline bullets and the totals paragraph, 5 who-moved-first bullets, 5 mechanism paragraphs, the counter-account (3 disagreements, 5 agreements, the limit), 5 rivals, 3 searched absence lines, every number and clock time.

Holds on the opened IPCC paragraphs: February 2019, 31 March and 28 April, 12,000 and 130,000 with no estimator named (footnote 9 cites a newspaper), police 5,200 and 22,800 (4.5); 1.03 million and 240,000, 23:07 (4.18); around midnight (4.19); 15:00 deadline, riot declared 15:30, 240 rounds (4.24); 13 June Facebook post and the applied-for procession (4.26); suspension, the fall, the online calls (4.27); 2 million and 338,000, five demands first in writing, one on the 12 June shooting decision (4.28); 4 September and mid-September (4.104); 9,597 rounds and 59.3% (4.171; 9,597 / 0.593 = 16,184, so "about 16,000" holds); 24 November, 85% (4.208); 7,613 arrests, 542 + 1,099 = 1,641 (4.15, 16.26, 16.37); over 590 injured, 61 hospitalised, 19 live rounds in 12 instances, three injured (4.279, 16.24); June 2019 to March 2020 (1.14, 16.5); no investigatory powers, no powers of compulsion (1.17, 1.18); 17,233 at 26 rallies, about 70% to over 90% (15.24, 15.28); 5.6, 2.6, 2.85 (15.37); 67.7 to 71.7%, 32.8 to 41.4%, 67.5% (15.41, 15.42, 16.14); 82.8% to 66.8%, 55.7 to 68.4% (15.43, 16.14); 16.4, 16.10, 16.15, 16.17 as described. Holds in Cheng: 15 March sit-in and nine arrests, CHRF's claimed 12,000 and 130,000, 487 petitions and more than 270,000 signatures, early risers, networks as support not leaders (p. 639); petition starters (p. 640); the banner and the five demands (p. 642); 21,000, 10,000, more than 3,000 to 30 January 2020, citing Stott; 61 to 39.4% (p. 644); be water and the two camps (p. 646); HK$113.15 million, 73% (p. 648); 65% of 120 (p. 649); 717, 79.5%, 91.9% (p. 652); exceptional escape from tactical inertia, threat as a starting point (p. 654); leaderless in passing (p. 630). Urman and Stott abstract lines hold. Grade labels equal the linked files today (8 cards, 1 claim). The line on a total number of deaths holds on the texts searched.

Fail 1 (W54, firm). Line 89, counter-account: "The six incident days show protest tactics changing, followed by some revision of police strategy (para 1.15)."
- Evidence: IPCC Chapter 1, para 1.15, opened today: "They also evidenced the change of protest action and tactics, followed by some revision of Police strategy." The case repeats seven consecutive words, "followed by some revision of police strategy", with no quotation marks. This is exactly at the 7-word threshold. The repo's wording tool cannot see it because the IPCC chapters are not in its index.
- Correction: "On the six incident days the study sees protest tactics change first and police strategy adjust afterwards (para 1.15)."

JC item A (W49/W30: a held estimate left out; P2 rule 3). Lines 40, 44, 109 and 116 treat the size of the two June marches as two counts, CHRF's and the police's.
- Evidence: Cheng and others, p. 642, opened today, and the note `cheng-2022-total-mobilization-from-below`, Key findings, "Turnout (p. 642)": estimates built on large data sets went up to 755,000 for the first big June rally and 1.44 million for the second; note 48 says the second may be an undercount. The case says it read this paper in full and cites p. 642 for another fact.
- Correction: add to the totals paragraph: "Cheng and colleagues report a third set of estimates, built on large data sets: up to 755,000 for the first big June rally and up to 1.44 million for the second, which their source says may undercount the second (`cheng-2022-total-mobilization-from-below`, p. 642 and note 48). That page dates the first rally 6 June; the paper elsewhere has 9 June." Line 109: name three counts for 16 June (2 million, up to 1.44 million, 338,000). Line 116: "Report every crowd count and who made each."

JC item B (P2 rule 2, order word). Line 61, Who moved first: "Later, different Telegram channels led each month ..." cited to the Urman abstract.
- Evidence: the abstract says different actors dominated "each month of the observation" and gives no order against the June events. The open full text, p. 8, opened today, ranks channels in 8 monthly snapshots from May 2019 to December 2019, so the window starts before the first big march. The note's Method section says the same. Line 65 then builds "the later, decentralized phase" on it.
- Correction: "From May to December 2019, the months the study ranked, different Telegram channels led each month, and local community channels outranked the media and civic bodies that led in 2014 (`urman-2021-telegram-hong-kong`, abstract; months at p. 8)." Line 65: "so the card fits the channel network better than the big marches".

Minor item C (W44). Lines 73 and 119 call CHRF "an established coalition" and "a formal coalition".
- Evidence: no page opened today uses coalition or established for CHRF (IPCC Chapters 1, 4, 16; Cheng full text). Cheng, p. 639, classes it with the formal organizations that moved early. Twin: `frontier/frontier-movements-and-mobilization.md` line 226 repeats "a formal coalition", citing this case.
- Correction: "a formal organization, CHRF, organized the big marches (IPCC study, para 4.26; Cheng and colleagues, p. 639)"; lesson 4: "A formal organization ran the big marches".

Minor item D (line behind its note). Lines 65 and 131 say the fragility argument of the Tufekci book "was not traced to an opened page" and name only the critical review.
- Evidence: the note `tufekci-2017-twitter-tear-gas` says the publisher description confirms the core claim that fast mobilisation is hard to sustain, and that only the detailed points, tactical freeze among them, were not traced. It also records the author's reply to the review (DOI 10.1007/s10767-019-9317-2).
- Correction: "The Tufekci note confirms the core claim, that fast mobilisation is hard to sustain, on the publisher description only; the tactical-freeze point was not traced to an opened page. The note records a critical review (Kübler 2019) and the author's reply in the same journal; neither text was read."

Observation E (not counted). The note `stott-2020-patterns-disorder-hong-kong` records a commentary on the article in the same issue by a former Hong Kong police officer (Purbrick, DOI 10.1093/police/paaa074, pp. 836-839; record re-opened today on Crossref and OpenAlex, no abstract, text not read). The case rests its identity-model reading on Stott 2020 and does not mention the commentary. Its direction is unknown, so this is not graded. Suggested line in Sources: "A commentary on this article by a former Hong Kong police officer is in the same issue (record opened, text not read)."

## Not re-opened

- Stott and others 2020, full text (paywalled): interview numbers, the three phases. Only the abstract was read today.
- Purbrick 2020 commentary text; Kübler 2019 review and Tufekci's reply; the Tufekci book pages.
- Aral and Nicolaides 2017 full text: Europe PMC returned 500 and the publisher page 503. The abstract confirms that complex contagion theory does not explain the effects. The detail in the Freedom Summer case, line 95, that the link with the number of running friends disappeared and turned negative once structural diversity was controlled, rests on the note.
- Steinert-Threlkeld and others 2021 full text: PubMed Central returned a bot-check page, not worked around. The note says the data include a Hong Kong protest wave and does not give its years; the abstract does not either. If that wave is 2019, the Hong Kong case's line "An independent dated series of dispersals and violence is not among the sources read" (line 67) and lesson 5 need this note. Unconfirmed either way.
- IPCC Chapters 2, 3 and 5 to 14 were not opened. The case cites none of them.
- Federal report pp. 13 to 48 were keyword-searched, not read.

## Outside finds (no note; not fails)

- Nepstad and Smith 1999, "Rethinking Recruitment to High-Risk/Cost Activism: The Case of Nicaragua Exchange", Mobilization 4(1), 25-40, DOI 10.17813/maiq.4.1.8152670287r21558 (OpenAlex abstract opened today). An independent test of McAdam's recruitment model on another high-risk campaign: it confirms relational ties and questions biographical availability and the special role of organizational ties. Already an open librarian request in HANDOFF section 5b. It would answer the line in `mcadam-1993-social-ties-activism` that no replication on a different high-risk campaign was found.
- Gundelach and Toubøl 2019, "High- and Low-Risk Activism: Differential Participation in a Refugee Solidarity Movement", Mobilization, DOI 10.17813/1086-671x-24-2-199 (record seen in an OpenAlex search; abstract not opened).
- Ho 2023, "Relational tactics and trust in high-risk activism: Anonymity, preexisting ties, and bonding in Hong Kong's 2019-2020 protest", International Journal of Comparative Sociology, DOI 10.1177/00207152231220524 (record seen in an OpenAlex search; abstract not opened).
- Purbrick 2020 commentary, as above: record held inline in the Stott note, no note of its own.

## Notes for owners (outside this part's units)

- `library/bench/andrews-1997-movements-political-process.md`, Key findings: "White resistance strategies were a critical part of the outcome." The abstract says they are critical pieces of the analysis. The Freedom Summer case's line 138 follows the note's wording.
- `library/frontier-2020s/steinert-threlkeld-2021-state-protester-violence.md` does not say which years its Hong Kong data cover.
