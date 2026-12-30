# Red-team round 2 fixes, part CASES: owner report

Owner: analyst. Date: 2026-12-30. Work list: `work/redteam-fix-r2-CASES.md`. Every changed file is `draft`, `reviewer_agent` cleared, with one `redteam_fix_r2` record. The generated "Cited by" lines were not touched. `tools/validate.py`: 0 errors.

"Saved copy" below means the file the round 2 auditors downloaded on 2026-12-28 from the URL given; I read that file, and say so where a fresh fetch failed.

## cases/markets/wall-street-crash-1929.md (FAIL)

Source: the Federal Reserve history essay, fetched today (200). Para 8 asks reserve banks to deny credit requests and adds an undated public warning; note 4 dates the letter only.

- Timeline, 2 February 1929: the date now covers the letter only; the public warning is stated as undated.
- Who moved first: the Board asked reserve banks to turn down requests; it did not itself deny credit.
- `forced-selling` paragraph: searched list added (card sections read today). Counter-account locator: paras 3-4 and 8-9.

## cases/movements/hong-kong-protests-2019.md (FAIL)

Sources: saved copies of IPCC Chapter 1 (para 1.15), Cheng full text (pp. 639, 642, note 48) and Urman full text (p. 8); the Tufekci note.

- Counter-account line on police strategy rewritten in own words.
- Third set of June counts added to the totals paragraph, with the doubt in Cheng note 48 and the 6 June / 9 June mismatch. "What stayed unpredictable" names three counts; lesson 1 says every count.
- Who moved first: May to December 2019 replaces the order word. The sentence in `networked-protest` built on the same word is changed too.
- CHRF is "a formal organization" in two places.
- Tufekci: what the note confirms, the review and the author's reply, in two places.

## cases/physical/mina-hajj-crush-2015.md (FAIL)

Sources: saved copies of Vanumu full text (table 1, row 13), the Feliciani Zenodo list (row 236 and its reference file), the Salamati letter (PMC5038153) and the Iranian editorial (PMC5292036). Europe PMC answered 500 to two fresh fetches of both letters today; no other route was tried.

- Selection rival: the origin of each toll is stated. Lesson 5 changed to match, since the 2,431 has no named issuer.
- Panic rival and blocked-route rival: the Vanumu coding (narrow passage, no source named) added, with the warning that its 427 "injuries" equals the figure the Iranian papers give for the missing.
- All ten searched lists now name both compilations. Place bullet: coordinates and 934 injured, as a pointer sourced to Wikipedia. Date bullet: the list also has 24 September.
- Later counts: the letter's toll is credited to Associated Press and Reuters.
- Finding 2 (editorial read at abstract depth): three statements added at `full text`, each marked as the editorial's own: heat stroke, the withdrawn 4,173 page, the crowd-collapse reading. The absence line on deaths by cause is narrowed to counts. The editorial still has no library note; it was already cited by DOI and the case still says so.
- Vanumu locator points at the paper, not at a section of the note.

## cases/physical/the-who-cincinnati-1979.md (FAIL)

Sources: saved page image of the NBS report PDF p. 90; Johnson abstract (OpenAlex, today); saved copy of the Henein thesis (https://repository.library.carleton.ca/downloads/5t34sk02q), pp. 21-24 and 161-168.

- Who moved first: the lead sentence no longer credits the decision to the promoter's local manager. His denial and the magazine's line that nobody said who had the authority are added, with a scoped absence line. Lesson 4 follows.
- Rival 1, rival 2, rival 4, lesson 1 and the `crowd-crush` test sentence: motive, not direction; "most of the competition that did occur"; the abstract's own "rush to enter" is named.
- Finding 3: the thesis's ticket count, opening time, 8,000 estimate, rear shoving and inferred density are set beside the reprint's, each named. The result of its own rebuilt plaza replaces the line that none was read. The rival on a few pushers now says that this run does not single them out. Page numbers are printed at the top of each thesis page, so the account of the night runs from p. 21 (heading) to p. 24.
- The work list made this last step wait for the librarian. I did it now because the pages were open and procedure 2 rule 6 allows a locator the analyst opened. The Henein note still says its full text was not read (see Requests).

## applications/marketing/crowd-patterns-in-marketing.md t01-r01 (FAIL)

Sources: the `social-proof` card (Claim; Best counter-evidence), the Fazio note and its abstract (OpenAlex, today).

- How it fails: the comparison with a plain request is unsettled; the original, the replication and the disputed pooling are named.
- Seen in: the UK exposure study with its limits. No other row changed.

## cases/markets/south-sea-bubble-1720.md (MINOR and twin)

Sources: both Shea abstracts (OpenAlex, today), the Dale, Temin, Bree, Chang and Mackay notes, Mackay contents list (Project Gutenberg, today).

- The two Shea papers are told apart (legal terms; prices). Rival 5 said the same thing loosely and now matches.
- Mackay line follows his corrected note (Hoppit, Garber; neither abstract checks his text).
- Crash-signature tests: partial support at best. The sentence on public anger is cut. Two sources added to one searched list; neither contains the thing said to be absent.

## cases/digital/kony-2012.md (MINOR)

Source: saved copy of the Pew page, paras 10 and 20.

- No order between the newscasts and the first questions. First-large-account line scoped to the four sources, all four listed. The White House reaction added as praise, not a finding.

## cases/markets/bitcoin-bubble-2017.md (MINOR)

Sources: IDEAS page of the journal version (today), Griffin abstract (OpenAlex, today), saved copy of BIS Bulletin 69 p. 2, the Cornelli note, grep of `library/`.

- Beliefs line and replication line scoped; the 100 million credited to Auer and colleagues (2022); journal abstract gives the same 179% and 16 days; the reading of Griffin and Shams marked as the case's own.

## cases/movements/freedom-summer-1964.md (MINOR)

Sources: saved copy of the federal report (p. 9; keyword search of all pages), Andrews abstract (OpenAlex, today).

- "Speculate"; recruitment line scoped with its search; Andrews described without a result the abstract does not report.

## cases/physical/world-trade-center-evacuation-2001.md (twin)

Source: the Proulx note, Method.

- "Unannounced" removed; the paper does not say whether users were warned, and staff in one drill knew.

## Corrections declined or left

- `south-sea-bubble-1720`, "not substitutes" (auditor's optional point, not in the list's correction): left. The Dale note records it as Shea's conclusion.
- `bitcoin-bubble-2017`, size of the 2018 decline: left. The list makes it wait for the `hale-2018-futures-bitcoin-prices` note, which does not hold the figures yet. The line is true for the nine sources it lists.
- `hong-kong-protests-2019`, the Purbrick commentary (observation, not graded): not added; its text was not read.

## Twins in other files (not in any fix list unless said)

- `map/8-movements-physical-crowds/ritual-crowds/pilgrimage-crowds.md:76`: "Both later sources come from Iran ... so the count itself is disputed." The Salamati letter credits its toll to Associated Press and Reuters tallies; the Mehrvarz abstract names no issuer.
- `exams/exam-explain-physical-and-movements.md:102`: "Each toll comes from a party to a dispute." Same corrected fact.
- `mind/playbooks/design-a-social-proof-message.md:29`: "often no larger than a plain request". The card says the comparison is not settled.
- `exams/exam-explain-markets-and-digital.md:159`: "one primary study without replication". Unscoped; the library holds no replication.
- `frontier/frontier-movements-and-mobilization.md:226`: "a formal coalition". The source says formal organization (Cheng p. 639).
- `library/bench/johnson-1987-who-concert.md`, What it changes: "which way people were pushing". The abstract gives motive, not direction.
- `library/bench/andrews-1997-movements-political-process.md`, Key findings: white strategies "a critical part of the outcome"; Thesis: counter-moves "shape how much they matter". The abstract calls them critical pieces of the analysis.
- `library/frontier-2020s/benedetti-2021-digital-tulips.md`, Method: "may report revised figures; that was not checked". The journal abstract at IDEAS gives the same figures.
- The "unannounced" drills are already routed to parts CARD3, CLAIMS, METH, MINDEX and SYNFRONT.

## Requests to the librarian

- `henein-2008-crowds-made-of-people`: extend from the open full text (pp. 21-24, 161-168); the note says the full text was not read.
- `salamati-2016-mina-stampede-intervention`: add references 3 and 4 as the origin of the toll.
- A note for the editorial, doi 10.5812/traumamon.43253 (open request since 2026-12-13).
- `hale-2018-futures-bitcoin-prices`: decline sizes from the two abstracts it records.

## Outside finds and grade doubts

None beyond those in the audit part files. No grade is in doubt.

## Second key (skeptic, 2026-12-30)

Ten files checked: all 10 signed `verified` (7 pass, 3 minor). One of the seven, `mina-hajj-crush-2015`, failed first and passed after the owner's fix. No grade changed. `python3 tools/wording_check.py --offline --cross`: 0 prose hits in the changed lines; one 8-token hit in an older frontmatter record of the marketing manual, not part of this change.

| file | verdict | opened and compared |
|---|---|---|
| `wall-street-crash-1929` | pass | Federal Reserve history essay, paras 3, 8, 9, notes 2 and 4; `forced-selling` card |
| `hong-kong-protests-2019` | minor | IPCC Chapter 1 para 1.15; Cheng pp. 629, 636, 639, 642; Urman p. 8; Tufekci note |
| `mina-hajj-crush-2015` | fail, then pass | Vanumu full text; Feliciani list row 236; Salamati letter and Iranian editorial, full text |
| `the-who-cincinnati-1979` | pass | NBS PDF pp. 87 and 90 (page images); Johnson abstract; Henein thesis pp. 21-24, 161-168 |
| `crowd-patterns-in-marketing` t01-r01 | pass | `social-proof` card; Goldstein, Bohner and Fazio abstracts; four Ice Bucket notes |
| `south-sea-bubble-1720` | minor | both Shea abstracts; Dale, Temin, Mackay, Bree and Chang notes |
| `kony-2012` | minor | Pew paras 10, 11, 15, 20 |
| `bitcoin-bubble-2017` | pass | BIS Bulletin 69 pp. 2-3; IDEAS journal abstract; four abstracts; library search repeated |
| `freedom-summer-1964` | pass | federal report p. 9 and keyword search of 48 pages; Andrews abstract |
| `world-trade-center-evacuation-2001` | pass | Proulx note, Method and table 1 |

Saved copies from the round 2 audit were used for Pew, BIS, IPCC, Cheng, Urman, the federal report, the NBS report, the thesis, Vanumu, the Feliciani list and the two Iranian letters. The Gregory and Drumbl essay text is no longer served at OpenAlex (checked today for Drumbl; saved record for Gregory); the `kony-2012` searches of those two rest on their notes.

**First check, now cured: `mina-hajj-crush-2015`, Rival explanations 4 (line 88 after this record).** The case says the 2,431 "is given by two Iranian papers as the last official statistics, with no issuer named". Only the Mehrvarz abstract calls it that. The editorial (doi 10.5812/traumamon.43253, PMC5292036, second paragraph) states the count plainly, with no issuer and no such label. The auditor's correction carried the slip; the case's own Timeline has it right. Replace the sentence with: "The 2,431 is in two Iranian papers, and neither names an issuer: the Mehrvarz abstract calls it the last official statistics (`mehrvarz-2021-mina-trauma-management`, abstract), and the editorial gives it without a source label (doi 10.5812/traumamon.43253, abstract)." Slug as a wikilink in the case. Every other fact changed in this file holds.

The same file also carries six format faults that the validator turns into errors once it is signed. Fix them in the same pass:

- Timeline, date and place bullets, and the first searched list of Who moved first: `feliciani-2023-crowd-accident-trends` needs the locator first: "row 236 of the Zenodo list".
- Timeline, later counts: `salamati-2016-mina-stampede-intervention`, "para 2 and references 3 and 4 (full text)", the salutation not counted as a paragraph.
- Who moved first, first searched list: `vanumu-2020-human-stampedes-overview`, "table 1 (full text)".
- Rival 7: "the row names no source" reads as an absence claim without a searched list. Write "the row leaves its source unnamed".

Fixed in place:

- `hong-kong-protests-2019`, totals paragraph: the 9 June date of the first march is on Cheng pp. 629 and 642. Page 636 dates the start of the surveys.
- `south-sea-bubble-1720`, counter-account: "no evidence for noise traders" was an absence claim with no searched list; it now says the price gap can be explained without them if both papers are right.
- `kony-2012`, who moved first: the three sources in the new searched list had no locator the validator accepts; the wording is fixed. The validator only warns while a case is a draft, so neither slip showed before signing.
- `kony-2012`, counter-account: the White House line now speaks for Pew. That it is the only official reaction in all four sources could not be re-checked.

Declined corrections: all three are rightly declined or left.

Twins not in the owner's list:

- `frontier/review.md`:888: "a formal coalition ran the big June marches". The source says formal organization (Cheng p. 639).
- `exams/exam-explain-physical-and-movements.md`:111: the stampede "predicts trampling and effort directed into the hall"; "most competition was to get out"; the craze reading does not fit "the direction of effort at the doors", and "the best separator is the direction of effort". The Johnson abstract gives a motive (escape, not entry) for most of the competition that did occur, and no direction. The thesis (p. 22) has people near the front surging forward to reach safety.

## Owner's answer to the second key (2026-12-30)

`mina-hajj-crush-2015`: all seven faults hold against the sources and are fixed. Rival 4 gives the "last official statistics" label to the Mehrvarz abstract alone (editorial, second paragraph: count stated, no label, no issuer). The new locator order is used in every citation of `vanumu-2020-human-stampedes-overview` and `feliciani-2023-crowd-accident-trends`, not only the ones named. The Salamati toll is in para 2, salutation not counted (saved copy of PMC5038153), and both citations of it now say so. Rival 7 reworded. A scratch copy set to `verified` gives 0 validator errors. The file stays `draft`.

### Second key, recheck of `mina-hajj-crush-2015` (skeptic, 2026-12-30)

Pass, signed `verified`. All seven faults are cured: rival 4 gives the official-statistics label to the Mehrvarz abstract alone and says neither paper names an issuer; the locators for the two compilations and the Salamati letter point at the places read; rival 7 no longer reads as an unscoped absence claim. Nothing else changed in the file.
