# Librarian countersign of draft ledger claims: fails

Date: 2026-12-26. Brief: `work/brief-countersign-ledger.md`. 39 draft claims were checked (the grep in the brief also matches `ledger/claims/README.md`, whose template line reads `status: draft | reviewed | verified`; it is not a claim). 37 signed (32 pass, 5 minor), 2 failed. Neither fail disputes a grade. No grade is disputed in the batch.

Each fail below gives the sentence, the page or note that contradicts it, and the exact correction. The owner is the skeptic. The claims stay `draft`.

## 1. institutional-herding-is-modest

Grade: contested. Not disputed. The four figures taken from the working paper are right (see "Confirmed" below).

### What is wrong

The claim says the downward bias of the same-quarter measure is one team's unconfirmed result. The working paper that the claim cites says otherwise, on two of the pages the skeptic lists as read.

- Footnote 8, p. 7, attached to the sentence on numerical evaluation: Bellando (2010) is said to confirm the authors' results with a slightly different approach.
- Footnote 5, p. 4: Bellando (2010) is described as a complementary analysis that compares the old and the new measure inside a slightly different theoretical model.
- Footnote 25, p. 16: Bellando is also reported to argue that the authors' new measure is biased in her more general model, which the authors put down to a different definition of herding. The footnote runs past the page break and its end was not read.
- Reference list, p. 18: the entry is Bellando, R. (2010), Measuring Herding Intensity: A Hard Task, a working paper.

Pages opened by the librarian on 2026-12-26: `http://dspace.stir.ac.uk/bitstream/1893/11723/1/Herbst_2012_Measuring_Mutual_Fund_Herding.pdf` (HTTP 200, 431,306 bytes, 36 pages), pp. 3 to 8 in full; on pp. 12, 13, 16, 18, 20 and 31 the passages, footnotes, reference entries and table named in this file. Record of the Bellando paper: `https://api.openalex.org/works?search=Measuring%20herding%20intensity%20a%20hard%20task` returns W1596646649, one author (Raphaëlle Bellando), 2010, preprint, doi 10.2139/ssrn.1622700, no abstract served. Its text was not opened. The library holds no note for it.

So the report of a second analysis is on the page. Whether that analysis is independent, and what it finds at the trade counts of fund studies, is not known here. The claim may say "not confirmed on any page read". It may not say "one team's result under one model" without naming the reported second analysis.

### Sentences to change

1. `grade_history`, row 2026-12-26. Now: "it is one team's numerical result under one model, read in a working paper". Do not rewrite a dated reason. Add a new row dated on the day of the fix, grade contested, reason: "wording corrected, grade kept: the working paper reports a second analysis (Bellando 2010, footnotes 5 and 8) that confirms the bias with a different approach; it is unread and has no note, so the first test for dead is reported as met by the authors and not verified".

2. Body, "Re-decided on 2026-12-26", first bullet. Now: "The result is not confirmed. It is one team's numerical result under one model, read in a working paper. No note in the library repeats it with a second model or a second team (searched: ...)."
   Correction: "The result is not confirmed on any page read. The working paper reports that a second author, Bellando (2010, a working paper, doi 10.2139/ssrn.1622700), confirms the bias with a slightly different approach (footnote 8, p. 7; footnote 5, p. 4). That paper was not opened and has no note. The same working paper reports that Bellando finds the authors' corrected measure biased in her own model (footnote 25, p. 16). No note in the library repeats the result with a second model or a second team (searched: ... unchanged)."

3. Body, Frey bullet under "Against", "Limits: one team, one model and one national market". Correction: "Limits: one team's result on the pages read, with a second analysis reported and unread (footnote 8, p. 7); one model and one national market".

4. "What would change the grade", "Down to dead, both needed", first bullet. Keep the test. Add after it: "The working paper reports such a result (Bellando 2010). It counts only once it is read and has a verified note."

5. Status line. Now: "Neither bullet for dead is met." Correction: "The first bullet is reported as met by the authors and is not verified here: the Bellando paper is unread. The second is not met."

6. Frontmatter record `pass_3`, `searched`: "No note on Wylie or Bellando is held (grep)" is true and stays. Add to `confirmed_on_the_page`: "Footnotes 5 (p. 4) and 8 (p. 7): Bellando (2010) reported as a complementary analysis that confirms the bias."

The grade does not move: the test for dead needs both bullets, and the second (a corrected measure on United States fund data at twice the old reading) is on no page read.

### Confirmed, no change needed

Read by the librarian in the same PDF: p. 4, overall pension-fund measure 0.027 with 52.7% and 47.3%; pp. 6 to 7, expected value zero with no herding and below the true parameter with herding unless trades are extremely many, shown by numerical evaluation; footnote 9, p. 7, 0.0874 at 1,000 trades, with the Wermers and Wylie studies named; pp. 7 to 8, bias falls with trades and rises with true herding; p. 12, data extended to 1998 to 2004; p. 13, 2.8 times; table 5, p. 31, means 0.0545 and 0.1526 and 1,865 stock-periods at three or more trades; pp. 3 to 4, the Wylie (2005) critique that limits on short selling and differences between managers can make the old measure show herding where there is none. All match the claim and the frey-2014 note.

### Requests that follow

- Librarian (own task, not done here because the brief limits edits to `ledger/claims/`): add two lines to `frey-2014-measuring-fund-herding`, Replication and critique: the Wylie (2005, Journal of Business 78(1), 381-403) critique reported on pp. 3 to 4, and the Bellando (2010) confirmation reported in footnotes 5 and 8. Open the Bellando SSRN record and, if a text can be read, write a note for it.

## 2. us-elite-outparty-posts-draw-more-engagement

Grade: contested. Not disputed.

### What is wrong

The "Ranking" bullet under "Limits and counter-evidence" was rewritten in phase 8. It now says: "One audit in the library does so, for exposure and not for engagement." and ends: "whether it produces the engagement edge in this claim is not tested by any note in the library."

The library holds a second study that separates what the feed shows from what users choose, and it measures engagement: `brady-2026-redesigning-algorithms-norms` (verified: true, status verified, large-preregistered). The note records:

- Design: a Registered Report on Bluesky, 2,000 people enrolled, randomly assigned for 8 weeks to an engagement-based feed, a reverse-chronological feed or a third feed (note, Method).
- RQ3, users' own engagement by content type: the abstract and the manuscript, as quoted in the peer review file, say the engagement-based feed did not make users more likely to engage with intergroup, moral, emotional, political or toxic content (note, Key findings; Abstract; PRF p. 62).
- The Supplementary Information section on conditional models reports engagement with intergroup content 0.51 percentage points higher on the engagement-based feed than on the time-ordered feed (p = .012), and lower for negative-valence and toxic content (note, Key findings; SI pp. 185-186). The note says the two results still need reconciling.
- Limits that keep it from testing this claim directly: the intergroup classifier marks posts about a social or political group, not attacks on the other party against praise of one's own (note, Key findings, last paragraph; SI p. 58 and p. 129); the ranker was built by the authors; the users are ordinary Bluesky users, not politicians' audiences on X or Facebook.

So "one audit" is an undercount, and "for exposure and not for engagement" is wrong for the library as a whole. The last sentence (the edge of this claim is untested) still holds, for the reasons in the fourth point.

### Sentence to change

Now: "Neither study behind this claim separates what users choose from what the feed puts in front of them. One audit in the library does so, for exposure and not for engagement. Set against a time-ordered baseline, ... it counts no likes or shares. So ranking can raise what is seen; whether it produces the engagement edge in this claim is not tested by any note in the library."

Correction: "Neither study behind this claim separates what users choose from what the feed puts in front of them. Two studies in the library do. An audit, for exposure only: set against a time-ordered baseline, ... it counts no likes or shares. And a Registered Report on Bluesky that assigned 2,000 enrolled users at random to an engagement-based or a reverse-chronological feed for 8 weeks and recorded what they engaged with: per its abstract the engagement feed did not make users more likely to engage with intergroup content, while a supplementary model puts such engagement 0.51 percentage points higher (p = .012) ([[brady-2026-redesigning-algorithms-norms]], Key findings; Abstract; SI pp. 185-186; main text not read). Its classifier marks posts about a group and does not split attacks on the other party from praise of one's own, its ranker was built by the authors, and its users are not politicians' audiences. So ranking can raise what is seen, and the one randomized test of engagement is mixed and does not measure this claim's contrast; whether ranking produces the engagement edge in this claim is still not tested by any note in the library."

Also check the second bullet of "Would weaken it further" ("Evidence that the edge disappears in chronological feeds"): it can stay, with the Brady study named as the nearest design.

`lists`: brady-2026 stays in neither list, for the same reason milli-2025 does.

### Twin to check

`ledger/claims/moral-outgroup-content-spreads-further.md` (the parent, not in this batch) and the card `engagement-ranking`: run `python3 tools/twins.py --slug brady-2026-redesigning-algorithms-norms` and confirm no copy carries the same "one audit" count.

## Minor: wording fixed in place, no change of substance

Each is a run of 7 or 8 words shared with a source text, reported by `tools/wording_check.py --offline --cross`. Four of the five sentences are older than phase 8. Each was reworded with the same figures and meaning, checked against its note, and the check re-run: 0 prose hits over all 39 files.

- `anonymity-makes-crowds-antisocial`, Postmes bullet: the phrase on anonymity and group immersion (spears-2016 full text).
- `forecasting-skill-is-real-and-trainable`, frontmatter `ledger_edit_r7`, an `opened` line: the Chang percentage and the words after it (chang-2016 abstract).
- `parasocial-crowds-synchronize-like-physical-ones`, Garcia sentence: the user count and the words after it (garcia-2019 abstract).
- `social-media-lowers-protest-coordination-costs`, Enikolopov bullet, first sentence: the phrase on VK penetration, cities and year (enikolopov-2020 full text).
- `troll-farms-shift-opinion`, Eady bullet: the two percentages and the words between them (eady-2023 abstract).

## Not fails: recorded for the owners

- `untrustworthy-source-volume-is-concentrated` (solid, signed). The validator counts 4 supporting units. The body itself says the Meta paper shares two authors with the browsing study and one with the 2016 Twitter study. Those links are not in the library as `shares_authors_with` (bergeron-boutin-2026 with guess-2020-untrustworthy-websites: Guess and Nyhan; with grinberg-2019-fake-news-twitter: Lazer; author fields of the three notes read). With the links recorded, the supporting list falls to 2 units: the joined one, which holds the large preregistered study, and deverna-2024, which shares no author with the other four. The rule for solid is still met. Librarian follow-up: add the two links to the bergeron-boutin note. Crossref lists no correction or retraction for any of the five supporting DOIs (opened 2026-12-26), so the unread-erratum rule does not touch this claim.
- `automatic-obedience` (signed). The hollander-2017 note records a 2018 reply by Haslam and Reicher and a rejoinder. The claim calls the Hollander paper a published critic of the identification reading and does not mention the reply. Nothing stated is wrong and the grade does not turn on it; one clause naming the reply would be fairer to the opposing side.
- `rational-herding-and-fragile-cascades` (signed). The skeptic left to the librarian whether cipriani-2005-herd-behavior-laboratory-market should join drehmann-2005 in `opposing`. Not required: the body links it and the list is accurate as it stands.
- `time-ordered-feed-leaves-affective-polarization-unchanged` (signed). Both erratum records were opened at Crossref on 2026-12-26 (10.1126/science.adu8261, Science 386(6726); 10.1126/science.aeh2575, Science 391(6791)). Each is marked as a correction to 10.1126/science.abp9364 and neither record carries an abstract or text. For the first, Crossref gives 2024-12-05 as the date of the correction and 2024-12-06 as the issue date; the claim and the note use 2024-12-05. The erratum texts remain unread by anyone, so the way back to solid is unchanged.
- Other solid claims, outside this batch. The unread-erratum rule was re-checked at Crossref (`updated-by` field) for the supporting DOIs of all 7 claims graded solid. 22 records opened, none lists a correction. 7 requests returned HTTP 429 and were not retried in a loop: helbing-2012-love-parade, ma-2013-crowd-quakes, simon-1998-collective-identification, sturmer-2004-collective-identification-panel, hung-2001-cascades-replication, balliet-2014-ingroup-favoritism-meta, lane-2016-discrimination-laboratory. Two notes have no DOI (anderson-1997-cascades-laboratory, tajfel-1979-intergroup-conflict).
