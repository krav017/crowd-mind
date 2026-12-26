# R4 part 4: verdicts, in-place fixes and follow-ups (skeptic, 2026-12-26)

Not a repo note. Seven files. No fail. Record key in every file: `skeptic_recheck_4_p8`.

## Verdicts

| file | diff base | verdict |
|---|---|---|
| `frontier/frontier-feeds-and-polarization.md` | `87681c6` | pass, now `verified` |
| `frontier/review.md` | `87681c6` | pass, now `verified` |
| `map/7-media-digital-crowds/polarization/affective-polarization.md` | `944ad4b` | pass, now `verified` |
| `map/6-markets/herding/institutional-herding.md` | `944ad4b` | minor, now `verified` |
| `map/1-foundations-history/modern-turn/deindividuation-and-side.md` | `a466cc7` | minor, now `verified` |
| `map/2-social-influence/minority-influence/minority-influence-and-conversion.md` | stale clause | minor, stays `verified` |
| `frontier/hypothesis-hostile-content-dose.md` | stale phrase | minor, stays `verified` |

Totals: 7 verified (3 pass, 4 minor), 0 failed.

## What was opened outside the repository

- `https://web.stanford.edu/~gentzkow/research/facebook.pdf` (200, 3,416,916 bytes, 121 pages): the authors' copy of the 2018 deactivation paper, dated 8 November 2019. Read at pp. 2, 3, 6, 7, 10, 16, 21, 22 and Online Appendix Tables A8, A10, A11, A12 (OA pp. 21 to 24).
- `http://dspace.stir.ac.uk/bitstream/1893/11723/1/Herbst_2012_Measuring_Mutual_Fund_Herding.pdf` (200, 431,306 bytes, 36 pages): the Frey working paper. Footnotes 5 (p. 4), 8 (p. 7), 19 (p. 11) and 25 (pp. 16-17) and the reference list read.
- `https://api.openalex.org/works/doi:10.1093/jeea/jvad058` (200): Fujiwara, Müller and Schwarz, record and abstract. Crossref for the same DOI answered 429.
- `https://api.openalex.org/works/doi:10.2139/ssrn.1622700` (200) and `https://api.crossref.org/works/10.2139/ssrn.1622700` (200): Bellando (2010), record; the abstract is on the Crossref record only.

## The count of vote studies (W48), re-run

The theorist's search reproduces: vote, votes, voted, voting, voter, elector, ballot and turnout, crossed with Facebook, Twitter, Instagram, social media, VK, WhatsApp, TikTok and YouTube, gives 30 notes when the whole file is searched (29 on the body alone).

A wider search of my own, which adds platform, deactivation, internet, broadband, mobile and Reddit, gives 40 notes. I read the matching lines in all 40. A vote or turnout outcome under a change in platform access is in three: `allcott-2020-welfare-effects-social-media`, `allcott-2024-deactivation-2020-election`, `enikolopov-2020-social-media-protest`. No fourth. The nearest misses:

- `eady-2023-ira-exposure-2016`: exposure to Russian accounts related to vote choice. Not a change in access. The files say so.
- `nyhan-2023-like-minded-sources`: a content change with eight attitude outcomes. No vote outcome in the note.
- `velez-2026-stealth-ai-persuasion`: recruits from voter files; the outcome is an attitude toward a policy.
- `chen-2026-persuasion-risks-framework`: a cost per vote under an assumed effect. Not a measured outcome.
- `zhuravskaya-2020-political-effects-internet`: a review that lists voting as a topic; its note holds no vote result.

So "three studies of platform access measured votes in the library, two trials by overlapping authors and one natural experiment" holds today.

## The 2018 figures, each read on the page

| figure in the files | page | holds |
|---|---|---|
| paid to deactivate; control offered nothing for deactivating | pp. 2, 10 | yes |
| 1,661 randomized; 1,341 matched; 81% | p. 16; Table A8, OA p. 21 | yes |
| turnout, records: 0.03, SE 0.03, p 0.32 | Table A10, OA p. 22 | yes |
| turnout, self-report: -0.03, SE 0.02, p 0.18 | Table A11, OA p. 23 | yes |
| voted Republican: -0.04, SE 0.02, p 0.06, adjusted 0.08; marginally significant; secondary | p. 21; Table A11 | yes |
| polarization index: -0.16 SD, SE 0.04 | p. 22; Table A12, OA p. 24 | yes |
| party affective polarization: -0.06 SD, SE 0.04, p 0.16 | Table A10 | yes |
| largest and significant moves: congenial news exposure, issue polarization | p. 22; Table A10 | yes; the other five measures have p from 0.16 to 0.96 |

## Minor fixes made in place (wording only)

1. `institutional-herding`, Best counter-evidence, Frey bullet. "Bellando (2010, ...) is unread and has no note here" now reads "has no note here and its full text is unread". Reason: the ledger claim `institutional-herding-is-modest` (verified) records that her abstract was read at Crossref and HAL today, and the Crossref record carries it. "Unread" was wider than the repository's own record. A narrowing; the card takes nothing from the abstract. If a second key is wanted under W34, this is the one clause.
2. `deindividuation-and-side`, Best counter-evidence, last bullet, search bracket. "library grep for deindividuation and anonymity" now reads "library grep for notes that name both deindividuation and anonymity, 2026-12-26, 11 notes". The count of three typed notes is exact for that search. A grep for either word gives 27 notes and four more typed ones (`becker-2019`, `bouwmeester-2017`, `lalancette-1990`, `blair-2020`); none pools deindividuation studies, so the absence line holds either way.
3. `minority-influence-and-conversion`, grade paragraph. "(contested; the claim file is a draft awaiting its countersign)" now reads "(contested)". The claim reads `status: verified`, `reviewer_agent: librarian`.
4. `hypothesis-hostile-content-dose`. Item 6: "left affective polarization unchanged" now reads "produced no statistically significant change in affective polarization", the ledger claim's wording. The same wording was applied to the two summaries of items 5 and 6 further down (Why the claim was re-scoped, item 1; Current grade). The brief named item 6 only; the other two are the same phrase about the same two experiments.

## Follow-ups, none blocking

### For the librarian

1. `allcott-2020-welfare-effects-social-media`, Method. The note does not record the usage screen of the 2018 trial. The authors' copy does: the sample held only people who reported using Facebook more than 15 minutes a day (p. 6, the limits paragraph), and the pre-screen admitted US residents who reported more than 15 and no more than 600 minutes a day (p. 7). The limits paragraph on p. 6 also says the sample was younger, better educated and more left-leaning than the average user. Add both with locators, then grep the citers (W30).
2. `frey-2014-measuring-fund-herding`, Replication and critique: footnotes 5, 8 and 25 on Bellando (2010), still owed. One more on the same page set: footnote 19 (p. 11) says a 2011 paper with Bellando among its authors applies the Frey measure to French investors.
3. Notes for Fujiwara, Müller and Schwarz (doi 10.1093/jeea/jvad058) and Bellando (doi 10.2139/ssrn.1622700), both still owed.
4. `gauthier-2026-x-feed-algorithm`, Replication and critique and What it changes in the map: "also left polarization unchanged" and "with no change in" describe the Meta result in the old wording. A twin of fix 4 above.

### For the theorist, after librarian item 1

The scope clause in both frontier files reads "the 2020 result covers heavier users only". It is true and it is all the note supports today. The paper shows the 2018 trial had the same kind of screen, by self-report. Once the note holds it, the clause should cover both trials, for example: "and both trials took only people above 15 minutes a day on the platform, by self-report in 2018". Until then a reader may take the 2018 turnout result to cover light users. It does not.

Twins to read at the same pass: `cases/digital/meta-election-studies-2020` and `ledger/claims/algorithms-drive-polarization` both state the 15-minute screen for the 2020 study only.

### For the orchestrator

- `synthesis/unified-model.md`, section 9, the "In re-sign today" bullet: `affective-polarization`, `institutional-herding`, `deindividuation-and-side` and the two frontier review files are verified again.
- `frontier/review.md`, Shown, the time-ordered feed item: unchanged since part 3. The open call recorded there (legend against the ledger's uncounted-leg rule) still stands.

## Could not check

- The AER version of record of the 2018 paper. All page numbers are the authors' copy's.
- Bellando (2010) beyond its abstract; Fujiwara, Müller and Schwarz beyond its abstract.
- `huang-2016-anonymity-conformity-meta` is `verified: true` and still `status: draft` for an owed signature. Read as it stands.
