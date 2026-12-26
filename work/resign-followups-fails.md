# Phase 8, step 2: second key on the librarian follow-ups (skeptic, 2026-12-26)

8 notes re-signed against `git diff 385627e`. Fails: none. Minor fixes in place: none. All 8 pass.

Each verdict is recorded in the note's `skeptic_resign_followup_p8`. The earlier `skeptic_resign_p8` records are kept. The 2026-12-20 fail on `lakonishok-1992-institutional-trading` now carries `superseded_by`.

| note | verdict | what was compared |
|---|---|---|
| `lakonishok-1992-institutional-trading` | pass | Working paper p. 4 (0.027; 52.7% against 47.3%) and pp. 6-7 (direction of the bias). |
| `frey-2014-measuring-fund-herding` | pass | Working paper, every figure at its locator. See below. |
| `wermers-1999-mutual-fund-herding` | pass | Working paper pp. 6-7, footnote 9 on p. 7, and p. 8. |
| `bikhchandani-1992-informational-cascades` | pass | OpenAlex abstracts of Anderson and Holt 1997 and Banerjee 1992; both linked notes verified, same record or DOI. |
| `ardia-2025-revisiting-retail-order-imbalance` | pass | Published abstract at Semantic Scholar. |
| `bernays-1928-propaganda` | pass | Murphree and Topic abstracts at OpenAlex and Crossref; grep of `library/` for the absence claim. |
| `murphree-2015-torches-of-freedom` | pass | Same two abstracts; grep of `library/` for the absence claim. |
| `abrams-1990-self-categorization-influence` | pass | Crossref and OpenAlex records and abstract; the other note read in full; author list of the 1987 book. |

## Frey working-paper figures (all confirmed)

Source: the 2012 working paper at the University of Stirling repository, fetched 2026-12-26 (HTTP 200, 431,306 bytes, 36 pages). Printed page numbers equal PDF page numbers.

| figure in the note | where it is in the working paper | result |
|---|---|---|
| 0.0874 expected at 1,000 trades | footnote 9, p. 7 | confirmed |
| true herding 0.1 (10%) for figure 1 | figure 1 notes, p. 34; appendix A, p. 21 | confirmed; the footnote does not restate it |
| figure 1 plots 2 to 40 trades | appendix A, p. 21 | confirmed |
| new measure 2.8 times the old | section 3.2.1, p. 13 | confirmed |
| mean estimates 0.1526 and 0.0545, six thresholds | table 5, p. 31 | confirmed; 0.1526 / 0.0545 = 2.80 |
| 1,865 stock-periods, three or more funds trading | table 5, p. 31 | confirmed |
| data cover 1998 to 2004; holdings reported twice a year | section 3.1, p. 12 | confirmed |
| 0.027; 52.7% against 47.3% (in the Lakonishok note) | section 2.1, p. 4 | confirmed as a quoted secondary report |

Own recomputation from appendix A, equation 11, with exact binomial sums at 1,000 trades and buy probability 0.5: 0.0874 at a true parameter of 0.1, 0.0374 at 0.05, 0.1374 at 0.15. The footnote value belongs to 0.1.

Limit that stays: these are working-paper figures. The published article (paywalled) was not read. The notes say so.

## For the librarian (not blocking)

- `abrams-1990-self-categorization-influence`: an outside find from the skeptic's replication search. Usto, Drace and Hadziahmetovic 2019, Psihologijske teme 28(3), 589-599, doi 10.31820/pt.28.3.7, abstract read at `https://api.openalex.org/works/doi:10.31820/pt.28.3.7`. An Asch line task with 95 students. Conformity was highest with an in-group majority and lowest with an out-group majority. It is another lab's conceptual test of the group effect in experiment 2. It has no public against private manipulation, so it is not a direct replication, and the note's sentence stands. It deserves a library note and one line under Replication and critique; the sentence "Hold it as one lab's result" should then be narrowed to the parts that have no second lab (the autokinetic and polarization experiments, and the rise in out-group influence under privacy). Start from the opened abstract, not from this file.
- `ardia-2025-revisiting-retail-order-imbalance`: the new sentence says spreads "were wider in the later period"; the abstract says wider on average. The Key findings bullet already carries "on average". Optional alignment.

## For the orchestrator

- Signature key is `skeptic_resign_followup_p8` on all 8 notes, because six of them already hold a `skeptic_resign_p8` record and the validator rejects duplicate keys.
- `abrams-1990-knowing-what-to-think` was not touched. The kept note's Cards line names `self-categorization-theory` and `uncertainty-identity`, which still cite the old slug, as does `turner-1987-rediscovering-social-group` and the claim `conformity-under-ambiguity-and-unanimity`. Repoint those four before deleting the duplicate.

## Not checked

- The published Frey, Herbst and Walter article (paywalled); only its abstract at EconPapers.
- The Lakonishok primary text for 0.027; the note marks it as a secondary report.
- Full texts of Murphree 2015, Topic 2021, Abrams 1990 and Ardia 2025; abstracts only, as the notes say.
