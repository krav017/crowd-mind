# Phase 8, step 2: second key on librarian part E (skeptic, 2026-12-26)

2 notes re-signed against `git diff 67f6455`. Fails: none. Each verdict is recorded in the note's `skeptic_resign_e_p8`.

| note | verdict | what was compared |
|---|---|---|
| `allcott-2020-welfare-effects-social-media` | minor | The authors' copy, fetched again (200, 3,416,916 bytes, dated 8 November 2019), every added figure at its locator; PMC11126999 for the two comparison sentences. |
| `ferguson-2025-social-media-experiments` | pass | OpenAlex and Crossref records for 10.1037/ppm0000662, 10.2139/ssrn.5224958, 10.1037/ppm0000541 and 10.1037/ppm0000586 (all 200); the commentary abstract and the paper's abstract read. |

## Allcott 2020: figures against the page (all study figures confirmed)

Printed page numbers equal PDF page numbers for the main text (pp. 1-63). Online appendix page n is PDF page n + 63.

| figure in the note | where it is in the copy | result |
|---|---|---|
| 2,743 recruited; those under $102 randomized; treatment paid | p. 2 | confirmed |
| $102 for deactivation; offer prices $102 and $0 | pp. 10-11 | confirmed |
| 1,661 in the impact evaluation sample; 580 and 1,081 | p. 16 | confirmed |
| local average treatment effects, for people the payment moved | p. 18 | confirmed |
| L2 match on name, birth year, zip code | p. 13 | confirmed |
| both secondary items and the reason for each label | p. 15 | confirmed |
| match rate 81%, no detectable difference by group | OA p. 19; Tables A6, A7, OA p. 20 | confirmed |
| turnout in records 0.03, SE 0.03, p 0.32; 1,341 people; control mean 0.71 | p. 21; Table A10, OA p. 22; Table A8, OA p. 21 | confirmed |
| 0.02 (SE 0.02) on 1,661; 0.02 (SE 0.03) on 818 | Table A8, OA p. 21 | confirmed |
| self-report -0.03, SE 0.02, p 0.18 | p. 21; Table A11, OA p. 23 | confirmed |
| 43% of recorded non-voters said they voted | Table A9, OA p. 21 | confirmed |
| engagement index 0.07 SD, SE 0.06, p 0.27 | Table A12, OA p. 24 | confirmed |
| `Voted Republican` -0.04, SE 0.02, p 0.06, adjusted 0.08; scale -1 to 1 | p. 21; Table A11, OA p. 23; OA pp. 14, 17 | confirmed |
| caveats: labelled secondary; expected to be too imprecise | pp. 21, 15 | confirmed |
| vote polarization -0.00, SE 0.02, p 0.91 (original units) | Table A10, OA p. 22 | confirmed |
| polarization index -0.16 SD, SE 0.04 | pp. 3, 22; Table A12, OA p. 24 | confirmed |
| congenial news exposure -0.20 SD, SE 0.05; issue polarization -0.10, SE 0.04, p 0.01 | Table A10, OA p. 22 | confirmed |
| party affective polarization -0.06 SD, SE 0.04, p 0.16 | Table A10, OA p. 22; pp. 3, 22 | confirmed |
| index holds with any one measure dropped; p 0.09 without congenial news exposure | p. 22, footnote 22 | confirmed |
| 2020 study: turnout by self-report and by state records, not significant; Q = 0.076 against Q below 0.05 | PMC11126999 | confirmed |
| 122 PDF pages | `pdfinfo` and `pypdf`: 121 (63 + 58) | **did not match; corrected to 121 in the body** |

Nulls: every one is worded as not detected. No sentence says no effect.

## The payment question

The librarian is right. On 2026-12-14 the skeptic replaced "paid to deactivate" with "assigned to switch off" because no page then open stated a payment. The page states it: p. 2 says the treatment group was paid to deactivate, and p. 10 gives $102 in exchange for deactivation. The reversal stands. The earlier fix was right about what had been opened and wrong about the study.

## Minor fixes made in place (wording or a mechanical number; no study fact changed)

1. Method: "122 PDF pages" is now "121 PDF pages".
2. Method: "the control group was offered nothing" now ends "for deactivating". Page 10 says every participant was paid $5 per survey.
3. Replication and critique: "against a preregistered threshold of 0.05" now reads "against that study's preregistered threshold of 0.05". No opened page gives a preregistered threshold for the 2018 trial.

## For the librarian (not blocking)

- The `librarian_fix_p8.opened` line in the Allcott note and `work/fix-librarian-E-handoffs.md` still say 122 PDF pages. The skeptic did not edit another agent's record.
- HANDOFF 5a is confirmed by a page the skeptic read today. Page 10 of the copy says every participant was asked to keep the account deactivated for the 24 hours after midline and after endline. The note's Method still says the others kept using Facebook. One clause with the locator would close the item.
- "Two measures carry it" is the note's summary. The paper says those two effects are the largest and are significant after adjustment (p. 22), and that the index result holds with any one measure left out (footnote 22). The note states the footnote, so the line passes; "two measures show a detected effect on their own" would be closer.
- Ferguson: "in press" follows the skeptic's own earlier instruction and the two records. No opened page says whether the commentary is already online.

## Ledger lines applied (both notes passed, so none is held back)

| item | claim | change | grade |
|---|---|---|---|
| S1 | `algorithms-drive-polarization` | Platform paragraph: the 2018 result is an index drop of 0.16 SD (SE 0.04), with the non-detection on party affective polarization alone (-0.06 SD, SE 0.04, p 0.16). Record `skeptic_fix_p8.pass_4`. Status verified to draft. | contested, unchanged |
| S2 | `social-media-harms-teen-mental-health` | Against paragraph: two opened pages tie the paper to adolescents, one pair of authors, p. 205 unopened; three sentences on the commentary. Record `skeptic_fix_p8.pass_2`. Already draft. | contested, unchanged |

Both need the librarian countersign. `ledger/LEDGER.md` was not regenerated; `build_index.py` is the orchestrator's.

## Not read

- The AER version of record of the 2018 paper. Page numbers are the authors' copy's.
- The 2018 paper outside pp. 1-4, 10-11, 13-16, 18, 21-22 and OA pp. 14, 17, 19-24, 56.
- The full text of the Rausch and Haidt commentary, the Ferguson erratum text, and p. 205 of the Ferguson paper.
