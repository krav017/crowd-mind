# Phase 8, step 2, item R4: recheck of draft cards, part A (branches 1 to 4)

Written by the skeptic, 2026-12-26. Not a repo note. Diff base `ebc3b01`. 28 cards checked: 22 pass, 5 minor, 1 fail. Each verdict is in the card's `skeptic_recheck_p8` record.

## Fail (1)

### `map/1-foundations-history/modern-turn/deindividuation-and-side.md` (stays `draft`)

What passes: the Evidence bullet for Huang 2016. I read the open PDF today (ijoc.org, article download 4037/1544, 19 pages). Pearson's r is on p. 405. The 23 correlations, N = 2,042 and the interval 0.08 to 0.24 are on p. 407. Publication bias is named as a limit on p. 412, and the text holds no funnel, fail-safe, trim or Egger test. No change is needed there.

What fails: Best counter-evidence, last bullet.

1. "The one independent pooling in the library that bears on it" is contradicted by a note the card cites. `chu-2026-anonymity-cyber-aggression` is a meta-analysis by other authors (80 studies, N = 57,725). It is the first bullet of the same section. Its note links `postmes-1998-deindividuation` on its critique line as a result it conflicts with in emphasis. So two independent poolings in the library bear on the 1998 result, and they point in different directions.
2. The closing absence line, "No later re-pooling of the 1998 study set is in the library", does not end with what was searched.

Exact replacement for the bullet (owner: theorist):

> - The 1998 pooling predates modern bias correction. Two independent poolings in the library bear on it, and they point in different directions. [[huang-2016-anonymity-conformity-meta]] agrees with it but covers online conformity only; its full text runs no test for publication bias and names that bias as a limit (same note, Replication and critique; p. 412). [[chu-2026-anonymity-cyber-aggression]] pools correlations between anonymity and cyber aggression, and its authors read the result as support for the classic account (first bullet above; abstract only, and the note records no test for publication bias). No later re-pooling of the 1998 study set is in the library (searched: library grep for deindividuation and anonymity, 2026-12-26; three notes are typed meta-analysis, replication or large-preregistered: the 1998 paper, Huang 2016 and Chu 2026, and neither later one re-pools the 1998 set).

The search in the bracket was run by me today and gives exactly those three notes. The Chu figures are already in the card and in the note; the replacement adds no number. Grade stays contested.

Twins checked: no other file in `map/`, `ledger/`, `frontier/`, `mind/`, `cases/` or `exams/` calls Huang 2016 the one or the only independent pooling.

## Minor (5): fixed in place, no claim changed

Four cards carried an absence line that did not end with its search. The brief requires that. I reran each search today and added the bracket in the body. Counts are my own.

| card | line | bracket added |
|---|---|---|
| `elaborated-social-identity-model` | grade paragraph | library grep for elaborated social identity and ESIM: 14 notes, none typed replication, meta-analysis or large-preregistered |
| `emotional-contagion-mimicry` | Mechanism, last line | library grep for mimicry among notes that mention a crowd, audience or gathering: 6 notes, all laboratory or conceptual |
| `clustering-and-weak-ties` | Evidence, grade bullet | library grep for weak tie: 23 notes, one typed replication (Dodds 2003), none typed meta-analysis or large-preregistered |
| `voter-model` | grade paragraph | library grep for voter model, voter rule and proportional, unbiased or random copying: 7 notes, none a test on individuals |

The fifth, `committed-minorities` (How to use it, Markets bullet), has two fixes:

1. Search bracket added to "No source in the library tests a threshold in markets": 7 notes on committed minorities, critical mass or tipping carry market terms; none tests a threshold among traders. One of the 7, `card-2008-tipping-segregation`, estimates a tipping point for neighbourhoods, not for a trading convention.
2. "It measured no committed share ... (same note, Replication and critique)" was credited to a section of the Lucchini note that does not hold it. The note holds only that the abstract gives no counts (Key findings). I narrowed the clause to "Its abstract gives no committed share (same note, Key findings)" and left the other two limits with their locator. This is a narrowing to the note, not a new claim. If the orchestrator wants a second key on it under W34, this is the one line to look at.

## For the librarian (not blocking)

- `lucchini-2022-reddit-committed-minorities`: the note rests on the abstract. The open full text is at Europe PMC (PMC8984357). I read it today for one question. It reports 36,128 commitment events by 30,133 users, out of a subreddit with 1,364,080 authors in the full data. It states no share of committed users and tests no threshold; the word threshold does not occur in the body. If the note is extended with this, `committed-minorities` can go back to the stronger wording with a true locator. Any extension must be followed by a grep of the citers (W30): `committed-minorities`, `meme-stocks`, `status-seeking`, the case `gamestop-2021`.

## For the theorist (not blocking)

- `minority-influence-and-conversion`, grade paragraph: "(contested; the claim file is a draft awaiting its countersign)" is true today. Cut the second half when the librarian countersigns `consistent-minorities-convert-private-judgment`.
- `digital-emotion-contagion`, Twitter bullet: the Ferrara abstract states 4.34% and 4.50% as averages. Neither the old nor the new card sentence says so. Optional: add "on average". The note's first Key findings bullet lacks it too.

## What I opened outside the repository

- OpenAlex abstracts, all 200 and none retracted: Hobolt 2023, Strandberg 2017, Lucchini 2022, Beaman 2021, Dodds 2003, Pfaff 2003, Dezecache 2021, Wan 2025, Lee 2025, Ferrara 2015, State 2015, Haslam 2014.
- DataCite record of the Efferson 2008 repository copy (doi 10.5167/uzh-3943, 200).
- Full texts: Huang and Li 2016 (ijoc.org PDF); Lucchini 2022 (Europe PMC, PMC8984357).

## Could not check

- Nothing was blocked. Notes with file names g to k that these cards cite (hampton-2014, hollander-2017, gonzalez-bailon-2023, huang-2016, gronlund-2015) read `status: draft` because their signatures are not yet written; each is `verified: true` and I read each as it stands.
- Figures that rest on a librarian's full-text reading and that I did not reopen: Lee 2025 "about 4 million focal people"; Hobolt 2023 within-condition changes (+1.97, -3.2). The abstracts I fetched agree with the design and direction of both.
