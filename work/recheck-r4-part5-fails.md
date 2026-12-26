# R4 part 5: fails and in-place fixes (skeptic, 2026-12-26)

Scope: one file, `cases/digital/meta-election-studies-2020.md`, diff base `43da40a`. Record key `skeptic_recheck_5_p8`.

## Verdict

| file | record | verdict |
|---|---|---|
| `cases/digital/meta-election-studies-2020.md` | `skeptic_recheck_5_p8` | minor, `status: verified` |

No fail. No Timeline bullet and no who-moved-first claim changed since `43da40a`.

## What was opened

- Authors' copy of the 2018 trial, `https://web.stanford.edu/~gentzkow/research/facebook.pdf` (200, 3,416,916 bytes, dated 8 November 2019): pp. 3, 15, 21, 22; tables A8, A10, A11, A12 (OA pp. 21 to 24).
- 2020 study, NCBI efetch for PMC11126999 (200, 155,275 bytes): abstract; Political Participation and Turnout, paras 1-3; Experimental Design, para 6; Candidate Evaluations and Vote Choice, para 2; Polarization, paras 2-5.

Every figure in the changed sentences matches the two source notes and the pages.

## In-place fixes (wording, locators, one narrowing)

1. Counter-account. "It disagrees on issue polarization and on the index" implied that the 2020 study has a matching index. In the text read it reports affective and issue polarization only. The sentence now sets the 2018 index against those two measures. Both facts were already in the paragraph.
2. Counter-account, 2020 turnout locator. `paras 2-3` widened to `paras 1-3; section Experimental Design, para 6`. Para 1 says turnout is self-reported. Para 6 says the validated measure is a match to state voting records.
3. Counter-account, last sentence. "with party feeling alone not detected" now reads "with an effect on party feeling alone not detected".
4. Trump-vote bullet. "The direction had one precedent" narrowed to "a precedent in the library". The count was wider than the search.

## Open, for other agents

- Librarian: the note request for Fujiwara, Müller and Schwarz (doi 10.1093/jeea/jvad058) in `work/recheck-r4-part3-fails.md` stands. It reports the same direction of vote effect for Twitter. Once it has a note, the analyst should name it beside the Trump-vote bullet.
- Analyst, not a defect: "Two measures carry it" is the note's summary. The paper says those two effects are the largest and the significant ones, and that the index holds with any one measure left out (p = 0.09 without congenial news exposure; p. 22, footnote 22).
