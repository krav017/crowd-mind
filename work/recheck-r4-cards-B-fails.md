# R4 cards part B: fails and in-place fixes (skeptic, 2026-12-26)

Scope: the 31 draft model cards in `map/5-*`, `map/6-*`, `map/7-*` and `map/8-*` changed in the phase 8 sweep (records `theorist_fix_p8`; diff base `ebc3b01`). Not a repo note.

## Result

- Fails: 0. No correction is owed by the theorist.
- Pass: 30. Minor: 1. All 31 are `status: verified`, `reviewer_agent: skeptic`, `last_checked: 2026-12-26`, each with a `skeptic_recheck_p8` record that says what was compared.

## Minor, fixed in place

| file | fix | why it is wording only |
|---|---|---|
| `map/5-judgment-uncertainty/heuristics-prospect/dual-process-thinking.md` | Evidence, grade paragraph: the clause "the claim file is a draft awaiting its countersign" was cut. The grade label beside the link stays "(contested, like this card)". | The librarian countersigned `two-systems-fast-and-slow` during this recheck (status verified, grade contested). The clause described the state of a repo file, not evidence, and had gone stale. |

## What was done for every card

1. `git diff ebc3b01 -- <path>` read in full; every changed sentence listed in the card's record.
2. Each changed sentence compared with the cited library note as it stands today.
3. Absence lines: each rechecked with a library grep today; none is contradicted by a note the repo holds.
4. Grade labels beside links: `python3 tools/validate.py | grep labelled` gives 0 lines; a second scan of every grade word within 110 characters of a link to a graded file found no mismatch.
5. `python3 tools/wording_check.py --offline --cross --paths <31 files>`: 5 prose hits, all on lines the sweep did not change, all classed `generic` or `fact-string` in `work/cross-triage-rest.md` (forecasting-and-calibration, engagement-ranking, misinformation-spread, echo-chambers, pilgrimage-crowds). 0 long quotes. No hit in a `skeptic_recheck_p8` record.
6. Rule 7: the "How to use it" section of every card scanned for buy, sell, short, long, enter, exit and hold. No instruction found.
7. Grade rule: 28 cards contested, 2 hypothesis (each still carries its proposed test), 1 solid. `prospect-theory` stays solid for the choice patterns under description only: kahneman-1979 plus ruggeri-2020 (typed replication, independent team). Its text excludes the loss-weighting step, which is contested.

## Pages opened outside the repository

- `http://dspace.stir.ac.uk/bitstream/1893/11723/1/Herbst_2012_Measuring_Mutual_Fund_Herding.pdf` (200, 37 PDF pages): the working paper behind the frey-2014 note. All six figures in the `institutional-herding` Frey bullet match: 0.0874 at 1,000 trades (footnote 9, p. 7); true herding 0.1 in figure 1 (p. 21 and p. 34); 2.8 times (p. 13); 0.0545 and 0.1526 (table 5, p. 31); 1998 to 2004 (p. 12); downward bias (p. 7).
- `https://api.openalex.org/works/doi:10.1038/s41586-026-10098-2` (200) and the open full text PMC13061628 through NCBI efetch (200): the X feed experiment. The card sentence that the switch to the time-ordered feed had no detectable effect on the issue views is supported by the full text, which says no political attitude was affected by that switch. The abstract alone says only that the effects were not comparable. 4,965, 7 weeks and 1 day, 0.12 s.d. and its interval match.
- The Nature article page answered 503 and Europe PMC `fullTextXML` answered 500 today; the NCBI copy was used.

## Not checked

- The published version of the Frey article (paywalled). The card says so.
- Supplementary Table 2.16 of the X paper (point estimates for affective polarization). The card states no such figure.
- The two errata to the Meta feed paper remain unread. The card carries the claim's grade (contested) and the reason.
- Body lines the sweep did not change were not re-audited, apart from the absence lines, grade labels and "How to use it" sections named above.

## For the orchestrator

- `work/README.md` carries a file count. This file adds one. Not edited here.
- `frontier/frontier-feeds-and-polarization.md` (about line 200) holds the same clause, "the claim file is a draft awaiting its countersign", for `time-ordered-feed-leaves-affective-polarization-unchanged`. That claim is now `status: verified` too. The file is outside this unit; its owner or its recheck should cut the clause.
- The `theorist_fix_p8` record of `dual-process-thinking` still says the claim was a draft when the theorist read it. That is a dated record and was left as written.
