# Librarian part E (Allcott 2020 extension, Ferguson later item): handoffs, phase 8 step 2

Date: 2026-12-26. Author: librarian. Source of the task: `work/recheck-r4-part3-fails.md`, Fail 1 correction 1 and Fail 2.

## Notes changed

| note | status now | what changed |
|---|---|---|
| `allcott-2020-welfare-effects-social-media` | draft | Extended from the abstract to the full text. Turnout, match rate, vote preference and the split of the polarization index added to Key findings with page locators. Record: `librarian_fix_p8`. |
| `ferguson-2025-social-media-experiments` | draft | The Rausch and Haidt item is now a journal commentary read in abstract; erratum line and adolescent bullet updated. Record: `librarian_fix_p8.followup_2026_12_26_b`. |

No other library note was changed. No note was added.

## Pages opened on 2026-12-26 (all 200)

- `https://web.stanford.edu/~gentzkow/research/facebook.pdf`: the authors' copy of the 2018 trial paper, dated 8 November 2019, 122 PDF pages. Not the AER version of record; the AER print was not opened, so page numbers are this copy's. Its online appendix has its own page numbers (OA p.). Read in whole: main text pp. 3, 13, 15, 21; OA pp. 19-23. Read in part: pp. 2, 10-11, 14, 16, 18, 22; OA pp. 14, 17, 24, 56.
- `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11126999&retmode=xml`: the 2020 study, turnout and Trump-vote paragraphs, for the comparison sentences.
- `https://api.openalex.org/works/doi:10.1037/ppm0000662` and `https://api.openalex.org/works/doi:10.2139/ssrn.5224958`: one work, W4409639536, abstract read.
- `https://api.crossref.org/works/10.1037/ppm0000662`: 16(1), 85-89, created 2026-12-17, issued 2027-01, no abstract.

## What the extended Allcott 2020 note now holds (start every twin from the note, W55)

All locators are the authors' copy.

- Sample: 2,743 recruited; 1,661 randomized (580 treatment, 1,081 control); treatment paid $102 (pp. 2, 10-11, 16).
- Turnout, voter-file match (L2): 81% matched, 1,341 people. Estimate 0.03 (3 percentage points up), standard error 0.03, unadjusted p = 0.32. Not detected (p. 21; Table A10, OA p. 22; Table A8, OA p. 21).
- Turnout, self-report (secondary): -0.03, standard error 0.02, unadjusted p = 0.18. Not detected (p. 21; Table A11, OA p. 23).
- Vote preference, `Voted Republican` (secondary; a survey answer that includes non-voters' hypothetical choice, not a ballot record): -0.04, standard error 0.02, unadjusted p = 0.06, adjusted 0.08. The authors call it marginally significant and note it was labelled secondary, and that they had expected it to be too imprecise to be of interest (pp. 15, 21; Table A11, OA p. 23).
- Polarization: the index of seven measures dropped 0.16 standard deviations (standard error 0.04). Congenial news exposure and issue polarization carry it. Party affective polarization alone was not a detected effect: -0.06 standard deviations, standard error 0.04, p = 0.16 (pp. 3, 22; Table A10, OA p. 22; Table A12, OA p. 24).
- The two deactivation trials share Allcott and Gentzkow. They are one line of evidence.

## Twins inside the library: re-read

`python3 tools/twins.py --slug allcott-2020-welfare-effects-social-media` and a grep of every citer were run after the edit.

| note | line | finding |
|---|---|---|
| `allcott-2024-deactivation-2020-election` | Replication and critique: closest thing to a large replication; does not repeat the drop in polarization | Holds. No line says it is the only trial with a turnout or vote outcome. Not changed. |
| `asimovic-2021-facebook-deactivation-bosnia` | Replication and critique: news knowledge and anxiety line up; outgroup result runs against the drop in polarization | Holds at index level. Not changed. Reader's caution: the 2018 party-feeling measure alone was a non-detection. |
| `asimovic-2023-deactivation-replication-cyprus` | Key findings: lower anxiety, in line with the 2018 study | Holds (Table A11 of the 2018 paper, anxious row). Not changed. |
| `braghieri-2022-social-media-mental-health` | Replication and critique: overlapping team found a well-being gain | Holds. Not changed. |
| `boxell-2017-internet-use-polarization` | Replication and critique: 2018 trial lowered polarization; 2020 study "found no effect" | First half holds at index level. Not changed, since nothing in it is made stale by the extension. The words "found no effect" for the 2020 nulls are older than this fix; a skeptic may want "effects near zero". |
| `haidt-2026-social-media-harm` | Replication and critique: attacks the null meta-analysis as blending unlike studies | Holds. It does not mention the commentary or the SSRN preprint. Not changed. |
| `thrul-2025-reanalysis-abstinence-length`, `lemahieu-2025-social-media-abstinence` | lines naming the Ferguson note | Hold. Neither mentions the commentary. Not changed. |

## Stale lines outside the library (owners: theorist, analyst, skeptic)

Each corrected sentence is written from the extended note. Owners should open the note, not copy from here.

### T1. `frontier/frontier-feeds-and-polarization.md`, Unknown, Behaviour (theorist)

- Stale: "Two studies of platform access, not of ranking, measured votes: one randomized trial and one natural experiment."
- Corrected: "Three studies of platform access, not of ranking, measured votes in the library: two randomized deactivation trials by overlapping authors, which count as one line of evidence, and one natural experiment."
- Add after the 2020 result: "The 2018 trial also measured turnout. Four weeks off Facebook, set against continued use, gave an estimate of 3 percentage points up in voter-file records (standard error 0.03, p = 0.32, 1,341 matched people, 81% match rate) and 3 points down in self-reports (standard error 0.02, p = 0.18). Neither was a detected effect, and the standard errors are too wide to rule out a change of a few points ([[allcott-2020-welfare-effects-social-media]], Key findings; authors' copy, p. 21 and Online Appendix Tables A8, A10 and A11). A secondary survey item on preference for the Republican congressional candidate moved by -0.04 (standard error 0.02, p = 0.06, adjusted 0.08); the authors call it marginally significant and flag it as secondary (same note, Key findings; p. 21)."
- "That is one company, one US election and heavier users." now needs "two US elections, one author team"; the heavier-user scope belongs to the 2020 study only.
- Keep the 2026-12-19 search line as dated history and add a 2026-12-26 line: the 2018 note was extended from the full text and now also holds a turnout result.

### T2. `frontier/review.md`, section 2, Unknown, Behaviour after a feed change (theorist)

- Stale: "One randomized test of votes exists, and it changes access to the platform, not its ranking."
- Corrected: "Two randomized tests of votes exist, both deactivation trials that change access to the platform, not its ranking, and both by overlapping authors ([[allcott-2020-welfare-effects-social-media]] and [[allcott-2024-deactivation-2020-election]])."
- Add the 2018 result in one sentence, as in T1.
- Stale in the search records: "which finds the deactivation note as the only platform experiment with a turnout result" and "9 notes, two with a vote outcome under a change in platform access". Both were true of the notes on their dates. Add a 2026-12-26 follow-up: the 2018 trial note now holds a turnout and a vote-preference result, so the count is three.

### T3. Same two files, Suspected, "Leaving the platform lowers polarization, in the United States, once" (theorist)

- Not false, but coarser than the note now is. Suggested addition: "The 2018 drop was in an index of seven measures, carried by issue polarization and exposure to congenial news; on party affective polarization alone that trial did not detect an effect (-0.06 s.d., standard error 0.04, p = 0.16) ([[allcott-2020-welfare-effects-social-media]], Key findings; authors' copy, pp. 3, 22 and Table A10)."

### T4. `map/7-media-digital-crowds/polarization/affective-polarization.md`, Best counter-evidence, Platforms as cause (theorist)

- Stale for this card: "An earlier, smaller study by an overlapping team points the other way: four weeks off Facebook before the 2018 midterm election lowered political polarization". The card is about feeling toward the other party. On that measure the 2018 trial does not point the other way.
- Corrected: "An earlier, smaller study by an overlapping team found that four weeks off Facebook before the 2018 midterm election lowered an index of political polarization by 0.16 s.d. The drop came from issue polarization and exposure to congenial news. On party affective polarization alone it did not detect an effect: -0.06 s.d., standard error 0.04, p = 0.16 ([[allcott-2020-welfare-effects-social-media]], Key findings; authors' copy, pp. 3, 22 and Table A10)."
- The summary sentence "a break from a platform has lowered a polarization measure, left the measure unchanged, or lowered regard for the other group" still holds, since the index is a polarization measure. The frontmatter line that the 2018 abstract "says nothing" about out-party feeling can gain a dated follow-up: the full text does.

### A1. `cases/digital/meta-election-studies-2020.md` (analyst)

- Strongest counter-account: "An earlier deactivation trial, 4 weeks before the 2018 midterms, reduced political polarization per its abstract (..., abstract)." Holds as worded. Suggested addition with a locator: "Its full text puts the drop in an index (0.16 s.d.), with no detected effect on party affective polarization alone (authors' copy, pp. 3, 22)." If the case discusses turnout, the 2018 trial is a second turnout null by the same lead authors (p. 21).
- Sources list, stale: "2018 deactivation trial that lowered polarization. Abstract only." Corrected: "2018 deactivation trial that lowered a polarization index. Note extended on 2026-12-26 from the authors' copy of the full text (turnout, vote preference, polarization measures)."

### S1. `ledger/claims/algorithms-drive-polarization.md`, Why this grade (skeptic)

- "[[allcott-2020-welfare-effects-social-media]] found deactivation lowered polarization." Holds at index level. Corrected, if the claim is read as affective polarization: "... found deactivation lowered a polarization index by 0.16 s.d.; its party affective polarization measure alone showed no detected effect (note, Key findings)." No grade change is implied; the note was already counted as weakened by its follow-up.

### S2. `ledger/claims/social-media-harms-teen-mental-health.md`, Why this grade (skeptic)

- Stale after the Ferguson fix: "the only opened page that ties the paper to adolescents is that chapter's citation of the paper's p. 205, and p. 205 was not opened."
- Corrected: "two opened pages tie the paper to adolescents, the chapter's citation of the paper's p. 205 and the abstract of a later commentary by the same two authors (doi 10.1037/ppm0000662, read in abstract, no note); p. 205 was not opened."
- The erratum sentence there still holds. Optional addition: the commentary's abstract calls the corrections inadequate and does not say how.
- The line "[[allcott-2020-welfare-effects-social-media]] found a well-being gain ...; its abstract describes no teenage sample" still holds. The pages read today do not give participants' ages.

### O1. `HANDOFF.md` and `PROGRESS.md` (orchestrator)

- HANDOFF, "Added 2026-12-19 (recheck batch 3)": "allcott-2020-welfare-effects-social-media: only the abstract was read." Stale as of 2026-12-26.
- HANDOFF 5a optional item (two 24-hour deactivation periods for all 2018 participants) is still open. The pages that would settle it were read only in part, so the note still says the control group kept using Facebook.
- The reversal of a skeptic fix: on 2026-12-14 the skeptic changed "paid to deactivate" to "assigned to switch off" because no opened page stated a payment. The full text states it (p. 2), so the Method now gives the $102 payment. The skeptic should see this at re-sign.

## Outside find for the theorist (no note, none added, not support)

Fujiwara, Müller and Schwarz, "The Effect of Social Media on Elections: Evidence from the United States", Journal of the European Economic Association, doi 10.1093/jeea/jvad058. Named by the skeptic in `work/recheck-r4-part3-fails.md`, who read its abstract at OpenAlex. The librarian did not open it and did nothing in the library for it (owner rule: no new notes in this step). By the skeptic's reading of the abstract, it is a US natural experiment on Twitter use and presidential vote share. It bears on the theme file's sentence "The natural experiment is outside the United States", which is true of the library and not of the literature. Until a note exists, the bullet may name it only as a find with no note, never as support.

## Not read

- The AER version of record of the 2018 paper (page numbers unchecked against print).
- Most of the 2018 paper beyond the pages listed above.
- The full text of the Rausch and Haidt commentary; the Ferguson erratum text; p. 205 of the Ferguson paper.
- Fujiwara, Müller and Schwarz: not opened by the librarian.
