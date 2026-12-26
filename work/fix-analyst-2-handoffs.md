# Phase 8, step 2, item R5: analyst wording fixes in cases, handoffs

Written by the analyst, 2026-12-26. Input: `work/cross-triage-cases.md`. Record key in the changed files: `analyst_fix_p8` (a new key in 24 files; a nested `r5_2026_12_26` entry under the existing key in `ira-troll-farm-2016`, `tiktok-tics-2021`, `silicon-valley-bank-run-2023`). A work file, not a repo note. It holds no source text and none of the replaced wording.

## Files changed: 28 (all now `status: draft`, `reviewer_agent` empty, `last_checked: 2026-12-26`)

- digital (7): `facebook-emotional-contagion-2014`, `ice-bucket-challenge-2014`, `ira-troll-farm-2016`, `kony-2012`, `qanon-2017-2021`, `tiktok-tics-2021`, `war-of-the-worlds-1938`
- markets (6): `bitcoin-bubble-2017`, `dot-com-bubble-2000`, `flash-crash-2010`, `gamestop-2021`, `silicon-valley-bank-run-2023`, `wall-street-crash-1929`
- movements (7): `black-lives-matter-2020`, `capitol-january-6-2021`, `freedom-summer-1964`, `gezi-park-2013`, `occupy-wall-street-2011`, `tahrir-square-2011`, `tea-party-2009`
- physical (8): `astroworld-2021`, `itaewon-crush-2022`, `london-bombings-2005`, `london-riots-2011`, `mina-hajj-crush-2015`, `st-pauls-riot-1980`, `the-who-cincinnati-1979`, `world-trade-center-evacuation-2001`

## Rows applied

- Every `reword` row: 65 replacement sentences and 9 frontmatter pointer edits. None declined.
- Outside the rows, as briefed: `ira-troll-farm-2016` line 100 (one of two quoted spans from the Special Counsel report kept, the other described); `world-trade-center-evacuation-2001` line 40 (the 8-word run from `work/fix-librarian-B-handoffs.md`; the triage row for line 40 covered it).
- Outside the rows, asked by the triage: `st-pauls-riot-1980` line 30, first sentence (the row is `generic` for its place-name run and asks for the rest of the bullet to be reworded).
- From `work/fix-skeptic-ledger-3-handoffs.md`, For the analyst: `facebook-emotional-contagion-2014`, three sentences (old lines 50, 62, 81). See the Kramer section below.

Total: 69 body sentences or clauses and 10 frontmatter record edits. Each changed line is listed in the file's own `analyst_fix_p8` record by old line number and section.

## Where my sentence is not the triage's tested replacement

Each triage replacement was read against the sentence it replaces. In 15 sentences (14 rows below) the tested text added, dropped or shifted something the old sentence did not hold, so the sentence is mine. All passed the same run check.

| file, old line | what the triage text did | what the case now says |
|---|---|---|
| `ira-troll-farm-2016` 212 | named cable systems | a town carried Fox News, as before |
| `qanon-2017-2021` 72 | "work inside government" | insider in government |
| `qanon-2017-2021` 111 | "subreddits" | sub-communities, as before |
| `dot-com-bubble-2000` 42 | added "in price" | left out |
| `flash-crash-2010` 40 | "Greek government default" | Greek default, as before |
| `flash-crash-2010` 47 | added that the firms "said" so | stated as the report's finding, as before |
| `black-lives-matter-2020` 58 | added "in United States history" | United States protest on record |
| `capitol-january-6-2021` 44, 98 | "march on the Capitol" | march to the Capitol, as before |
| `occupy-wall-street-2011` 73 | "only part of the day" | not in the camps day and night |
| `astroworld-2021` 43 | made the response complete ("had answered") | still in progress ("answering") |
| `london-riots-2011` 32 | "aimed at the police" | aimed at police targets, as before |
| `st-pauls-riot-1980` 39 | added that the figures were alarmed (the abstract has it; the old sentence did not) | left out |
| `st-pauls-riot-1980` 67 | dropped the return of order | kept |
| `world-trade-center-evacuation-2001` 40 | "free to start leaving" | could start to leave |

One addition was kept: "on average" in `facebook-emotional-contagion-2014` line 50. The triage flagged it; I re-read the cached OpenAlex abstract of Ferrara and Yang today and the hedge is there.

For `war-of-the-worlds-1938` line 24 the triage gave two options; I took the second and removed the whole list of phrases.

## Kramer effect sizes (facebook-emotional-contagion-2014)

- The source note still holds no effect size (its Key findings say the abstract reports none). The wording cache holds the abstract only. No copy of the full text was opened today; no fetch was tried, as instructed.
- So d = 0.02 and d = 0.001 stay, attributed and located. The sentence in the mechanism paragraph now says the figures come from the full text opened on PubMed Central on 2026-12-13 and are not yet in the source note. All three citations carry "not re-opened on 2026-12-26" after the locator.
- Still open from 2026-12-20: whether d = 0.02 sits in para 10 or para 11. Not resolved.

## Run check after the edits

`python3 tools/wording_check.py --offline --cross --paths cases applications`: 52 files scanned, 54 prose hits in 24 case files (47 body, 7 frontmatter), 0 in applications, 0 long quotes.

- All 54 are rows the triage classed `generic` or `fact-string`. No `reword` row is left.
- The triage counted 56 such rows. Two no longer show: `world-trade-center-evacuation-2001` line 35 run 2 (cleared by the replacement, as the triage expected) and line 36 of the same file (a `fact-string` row; I did not touch that sentence, so the cause is outside my edits).

## For the skeptic (re-sign)

- Every changed line is a Timeline bullet, a who-moved-first claim, a mechanism or counter-account sentence, or a frontmatter record. Numbers, times, units, names and located citations were not edited. Check the 14 own-wording rows above first.
- `ice-bucket-challenge-2014` line 40, `occupy-wall-street-2011` line 51, `london-riots-2011` line 32 and `st-pauls-riot-1980` line 34: the reworded sentence has no citation of its own, as before; the citation sits on the next sentence of the same bullet.
- `ira-troll-farm-2016`, `tiktok-tics-2021` and `silicon-valley-bank-run-2023` were already draft from 2026-12-20; this pass adds to the same open re-sign.

## For the librarian

- `kramer-2014-facebook-emotional-contagion`: the note gap stands (d = 0.02, d = 0.001, the paragraph number for d = 0.02). It waits on a readable copy of the full text.

## For the orchestrator

- Twins: `tools/twins.py` was not run per sentence. These are wording changes with no change of fact, and the run check over `cases` and `applications` shows no copy left in the folders I own. Copies in other folders are the subject of `work/cross-triage-rest.md`.
- `work/README.md` carries a file count; this file adds one. Not edited by me.
- Verified notes that link the newly drafted cases (applications tables, ledger claims, cards) will draw the usual validator warnings until the skeptic re-signs.
