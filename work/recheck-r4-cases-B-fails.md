# Phase 8, step 2, item R4: recheck of draft cases, part B, movements and physical (skeptic, 2026-12-26)

15 cases rechecked against `git diff ebc3b01`. Fails: none. Pass: 15. Minor: 0. No case text was edited by me; only the signature fields and one `skeptic_recheck_p8` record per case.

A work file, not a repo note. It holds no source text. Each verdict is recorded in the case's `skeptic_recheck_p8`.

## Method, the same for every case

1. `git diff ebc3b01 -U0` read in full. A script then diffed everything after the frontmatter, old against new, and compared per changed line the numbers, the `[[links]]` and the located citations in order. Result for all 15: no difference in any number, time, link or locator; no body line changed beyond those listed in `analyst_fix_p8`.
2. Each changed sentence was read beside the old sentence and beside the cited source's own text in the wording cache (abstract from OpenAlex, open full text or PDF), not beside another file's paraphrase (W55). For the PDFs the passage was located by PDF page and matched to the printed page in the citation.
3. The source note of each changed sentence was opened as it stands today.
4. `python3 tools/validate.py | grep labelled`: no line. Grade labels equal the linked files today.
5. `python3 tools/wording_check.py --offline --cross --paths <case>` per case, before and after my records were written.

| case | verdict | body lines changed | what was compared |
|---|---|---|---|
| `black-lives-matter-2020` | pass | 1 | Who-moved-first clause against the Pressman abstract. |
| `capitol-january-6-2021` | pass | 4 | 10:30 a.m. bullet and its twin against the Senate review p. 22; defence bullet against p. 1; rival 5 against the Inspector General report pp. 4-5. |
| `freedom-summer-1964` | pass | 1 | 1964 bullet against the federal report p. 5. |
| `gezi-park-2013` | pass | 0 | Body identical. One record pointer against Demirel-Pegg p. 16. |
| `occupy-wall-street-2011` | pass | 3 | 80.8% sentence against the Twitter study full text; two report sentences against Knuckey pp. 11 and vi. |
| `tahrir-square-2011` | pass | 2 | 25 January bullet against the HRW chapter opening; survey sentence against the Hassanpour abstract. |
| `tea-party-2009` | pass | 1 | 2010 clause against the Williamson abstract. |
| `astroworld-2021` | pass | 3 | 21:38 bullet against the congressional release para 3; outcome and conduct sentences against the task force report pp. 4, 8, 9. |
| `itaewon-crush-2022` | pass | 2 | Both bullets against the Liang full text: each count with its call, 21:34, 22:18 and 22:28 each with its actor. |
| `london-bombings-2005` | pass | 4 | Four Timeline sentences against the London Assembly review paras 4.7, 5.1, 2.69, 2.70, 11.6. |
| `london-riots-2011` | pass | 1 | Haringey sentence against the Stott 2018 abstract. |
| `mina-hajj-crush-2015` | pass | 0 | Body identical. One record pointer against the ministry page, minister's statement para 1. |
| `st-pauls-riot-1980` | pass | 8 | Five Timeline bullets, the who-moved-first sentence, the counter-account bullet and Lessons item 4 against Hansard cols 659, 662-664, 667; the 1981 bullet against the Peplow abstract. |
| `the-who-cincinnati-1979` | pass | 2 | Two mechanism sentences against the Henein and Johnson abstracts. |
| `world-trade-center-evacuation-2001` | pass | 4 | North Tower sentence and who-moved-first clause against NIST p. xxxiii; three sentences of the stay-put bullet against the Commission pp. 287-288; 9:02 bullet against p. 289; one record pointer against p. 317. |

## The analyst's own-wording rows in these cases (7 rows, 8 sentences)

All eight were read against the old sentence first, then the source. Each one keeps what the old sentence held and nothing more.

- `black-lives-matter-2020` 58: "on record" stands for the abstract's "reported". No added scope.
- `capitol-january-6-2021` 44 and 98: "march to the Capitol", as before and as on p. 22.
- `occupy-wall-street-2011` 73: "not in the camps day and night" is closer to p. 11 than the triage text.
- `astroworld-2021` 43: the response stays in progress at 21:38, as the release has it.
- `london-riots-2011` 32: "police targets", as in the abstract.
- `st-pauls-riot-1980` 39: the abstract does carry the alarm; the old sentence did not; leaving it out changes nothing.
- `st-pauls-riot-1980` 67: see the note for the analyst below.
- `world-trade-center-evacuation-2001` 40: "could start to leave", as on p. 289.

## Remaining wording hits: 25 in 11 cases, all on unchanged lines

None is a restated clause. By kind: counts or percentages with their object (`black-lives-matter-2020`, `gezi-park-2013`, `occupy-wall-street-2011` line 56, `tahrir-square-2011` twice, `tea-party-2009` line 79, `london-riots-2011` twice); clock times, durations and a date string (`london-bombings-2005` three, `mina-hajj-crush-2015` twice, `tea-party-2009` line 77); place names, an office title and a venue description (`london-bombings-2005`, `st-pauls-riot-1980` twice, `astroworld-2021`); a list of defendants (`occupy-wall-street-2011` twice); an odds ratio after its noun (`london-bombings-2005`); a common idiom of time (`occupy-wall-street-2011`); two parties named in reported speech (`st-pauls-riot-1980` line 71); one factor name from an abstract's list (`world-trade-center-evacuation-2001` twice). Zero hits in `capitol-january-6-2021`, `freedom-summer-1964`, `itaewon-crush-2022`, `the-who-cincinnati-1979`.

My first draft of eight `skeptic_recheck_p8` records itself shared runs of 7 to 10 words with the sources (the tool scans frontmatter records). I reworded those records before finishing; the last run shows 0 frontmatter hits in the 15 files.

## Could not check

- Nothing in the changed lines. Every changed sentence had a cached source text to read.
- Not rechecked, by scope: the unchanged Timeline bullets, absence lines and counter-accounts of these cases. They were audited under procedure 2 on 2026-12-13 (Gezi on 2026-12-20) and no line of them moved.

## For the analyst (no error; wording only, optional)

- `st-pauls-riot-1980`, counter-account, withdrawal bullet. At col. 667 the Home Secretary says the chief constable coped with the position without loss of life or serious injury, and that this goes some way to justify his action. The case says "getting order back with no one killed or seriously injured". "Getting order back" is the case's gloss and was in the verified old sentence; order by midnight is in the same statement at col. 659. The triage text, which named only the absence of death and serious injury, is the closer reading of col. 667.
- `astroworld-2021`, outcome bullet: the task force gives the youngest victim's age as ten, and the case attributes it to the task force. As far as I recall, press accounts give nine; this is from memory, not opened today, and no library source holds it. Nothing to change now; if the librarian confirms it in a note, give both ages and name each report (rule 3).

## For the orchestrator

- The brief says all library notes are re-signed. Five notes cited by the changed sentences are still `status: draft`: `knuckey-2012-suppressing-protest`, `hrw-2012-world-report-egypt`, `house-oversight-2021-astroworld-letter`, `henein-2008-crowds-made-of-people`, `house-of-commons-1980-bristol-disturbance`. All five are `verified: true`, sit in the g-k part whose review passed but whose signatures were not written (`work/resign-g-k-fails.md`), and their phase 8 change is a wording change with no change of fact. I checked the case sentences against the sources themselves, so the verdicts do not rest on those signatures.
- The validator therefore still prints "verified file links ... draft" for these cases (17 such lines for `cases/movements` and `cases/physical`, 13 of them in my 15). They clear when the g-k notes are signed.
- `cases/CASES.md` shows as modified in the working tree. I did not run `build_index.py`; I touched only the 15 cases and this file.
- Final `python3 tools/validate.py`: 0 errors, 673 warnings.
