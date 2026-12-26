# Theorist pass 5 (R4 part 3, librarian-E and ledger-4 handoffs): handoffs, phase 8 step 2

Date: 2026-12-26. Author: theorist. Sources of the task: `work/recheck-r4-part3-fails.md` (Fail 1, corrections 2 to 5), `work/fix-librarian-E-handoffs.md` (T1 to T4), `work/fix-skeptic-ledger-4-handoffs.md` (For the theorist). Not a repo note.

## Files changed (4)

All four: `status: draft`, `reviewer_agent` empty, `last_checked: 2026-12-26`, new lines under the existing `theorist_fix_p8` key.

| file | was | what changed |
|---|---|---|
| `frontier/frontier-feeds-and-polarization.md` | draft | Unknown, Behaviour: count, 2018 turnout result, vote-preference item, scope sentence, outside find, one dated search line. Suspected, leaving the platform: index against party feeling. Shown item 2: stale countersign clause cut. |
| `frontier/review.md` | draft | Section 2, Unknown, behaviour after a feed change: same corrections in short form, two dated follow-up lines. Section 2, Suspected: index against party feeling. Hypothesis table untouched. |
| `map/7-media-digital-crowds/polarization/affective-polarization.md` | verified | Best counter-evidence, Platforms as cause: the 2018 trial no longer "points the other way" on party feeling. Grade unchanged (contested). |
| `map/6-markets/herding/institutional-herding.md` | verified | Best counter-evidence, Frey bullet, limits: Bellando (2010) as the Frey working paper reports her, both ways. Grade unchanged (contested). |

`python3 tools/twins.py --slug allcott-2020-welfare-effects-social-media`, run before and after: the copies in the theorist folders are the three files above. No copy in `mind/` or `exams/`. `frontier/hypothesis-network-level-feed-effects.md` names the note only in a search list and needed no change.

## What the corrected lines rest on

- The note `allcott-2020-welfare-effects-social-media`, read as it stood after the librarian extension and again after the skeptic re-sign (`skeptic_resign_e_p8`, verdict minor). Every 2018 figure and locator is the note's. Two wordings follow the re-sign record, not the first draft of the note: the control group is "offered nothing for deactivating" (the note's Method; the open HANDOFF 5a item on two 24-hour deactivations for everyone is why the files do not say the control group "kept using" the platform), and the two index components are called the largest and the significant ones, not the ones that "carry" the index.
- The Frey working paper, fetched by the theorist (`http://dspace.stir.ac.uk/bitstream/1893/11723/1/Herbst_2012_Measuring_Mutual_Fund_Herding.pdf`, 200, 36 pages): footnote 5 (p. 4), footnote 8 (p. 7), footnote 25 (pp. 16-17).
- The Fujiwara, Müller and Schwarz abstract (`https://api.openalex.org/works/doi:10.1093/jeea/jvad058`, 200). Named as an outside find with its DOI; in no source list; supports nothing.
- A library grep on 2026-12-26 for vote words crossed with platform names: 30 notes, matching body lines read. A vote or turnout outcome under a change in platform access is in three notes: `allcott-2020`, `allcott-2024`, `enikolopov-2020`. `eady-2023-ira-exposure-2016` relates exposure to Russian accounts to vote choice in survey data joined to feeds; that is not a change in access.

## Synthesis: sentences made stale (not edited, as instructed)

`synthesis/unified-model.md` was read for votes, turnout, deactivation, leaving a platform, the 2018 trial and the Frey measure. No sentence states the vote count, the 2018 result or the herding measure's bias, so no factual sentence goes stale. One status line does:

- Section 9, Residual defects, the bullet that starts "In re-sign today:" (about line 293). It lists the files in re-sign. Two cards now belong on it: `[[affective-polarization]]` (cited under Link 7, Feeds and ranking, Cards, about line 95, by grade only) and `[[institutional-herding]]` (cited under Link 7, markets, Cards, about line 101, by grade only). Both went from verified to draft in this pass; neither grade changed. "The two frontier review files" on that line still holds.

Checked and not stale: Link 7 Evidence (about line 96) cites no deactivation study; the Shown-or-contested line on the time-ordered feed (about line 252) and the scope line "Link 7 (feeds) is mostly US data" (about line 277) are untouched by these corrections.

## Same-class defects seen, outside this brief, not fixed

1. `map/2-social-influence/minority-influence/minority-influence-and-conversion.md`, Evidence, grade paragraph (line 80): "(contested; the claim file is a draft awaiting its countersign)". The claim `consistent-minorities-convert-private-judgment` reads `status: verified`, `reviewer_agent: librarian`. Same stale clause as the one cut from the theme file. The card is `verified`; a cut would send it to draft, so it is left for the orchestrator to schedule. Corrected text: "(contested)".
2. `frontier/hypothesis-hostile-content-dose.md`, What is already tested, item 6 (line 198): "left affective polarization unchanged". The ledger claim words the same result as no statistically significant change. Named in `work/recheck-r4-part3-fails.md`, Notes for the orchestrator, for the next theorist pass; it was not in this brief and the file is `verified`. Corrected text: "A time-ordered feed in the 2020 election produced no statistically significant change in affective polarization."

## For the librarian (requests, no new source added here)

1. A note for Fujiwara, Müller and Schwarz, doi 10.1093/jeea/jvad058. With a verified note, the two Behaviour bullets can count a second natural experiment and drop the "outside find" wording.
2. A note for Bellando (2010), doi 10.2139/ssrn.1622700, and the three footnotes (5, 8, 25) added to `frey-2014-measuring-fund-herding`, Replication and critique. The card states them from the working paper's pages, which the theorist opened; the note does not hold them yet.
3. `allcott-2020-welfare-effects-social-media`, Method: "Others kept using it" against p. 10 of the copy (HANDOFF 5a; the skeptic's re-sign note). The frontier files avoid the phrase.
4. `boxell-2017-internet-use-polarization`, Replication and critique: "found deactivation lowered polarization; ... found no effect". At index level the first half holds; the card that cites it now says which measures moved.

## For the analyst and the skeptic

The librarian's items A1 (`cases/digital/meta-election-studies-2020`), S1 (`ledger/claims/algorithms-drive-polarization`) and S2 stand as written in `work/fix-librarian-E-handoffs.md`. One addition for A1 and S1: prefer "largest and significant moves in congenial news exposure and issue polarization" to "carried by", for the reason given above.

## Checks

- `python3 tools/wording_check.py --offline --cross --paths frontier map`: no prose hit in any of the four changed files. One 8-token run shared with the 2018 abstract appeared in a first draft of the turnout sentence and was reworded.
- Own 7-token run check of the new sentences against the authors' copy of the 2018 paper (fetched for this check only, 121 pages by `pdfinfo`), the Frey working paper and the Fujiwara abstract: no shared run.
- `python3 tools/build_index.py && python3 tools/validate.py`: see the final message.

## Unread

- Bellando (2010), in any form.
- Fujiwara, Müller and Schwarz beyond the abstract.
- The 2018 paper: no figure was read from it by the theorist; the journal's print was not opened by anyone.
