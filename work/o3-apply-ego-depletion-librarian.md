# O3 apply: ego-depletion, librarian (owner part)

Date: 2026-12-27. Worklist: `work/o3-impact-ego-depletion.md`. Written from the note `library/frontier-2020s/dang-2025-revisiting-ego-depletion.md` and from its source, opened again today.

## Opened today

- OpenAlex record and abstract, `https://api.openalex.org/works/doi:10.1177/18344909251386084`: 2025, not retracted, 8 citing works, 14 samples, 2,078 participants, d = 0.31 to 0.35, I2 = 0.
- Full text, author copy at `https://hal.science/hal-05355563v1/document` (11-page PDF, converted to text). Read: p. 2 (first tasks mostly under ten minutes), pp. 3 and 5 (steps 1 to 4, which were registered), Table 1 (p. 5), Table 2 (p. 6), Table 3 (p. 7), individual differences (p. 7), visual-load limit (p. 9).
- My sums from Table 1 agree with the note: 815, 800, 463; five registered samples 168 + 87 + 103 + 92 + 101 = 551 of 1,615; short-control contrast 482 against 463.
- Not opened: supplement, OSF files (not tried; the note and the impact file record 403 today).

## Changed files (all: `status: draft`, `reviewer_agent:` cleared, `last_checked: 2026-12-27`, one `o3_p8` record)

### library/frontier-2020s/dang-2021-ego-depletion-multilab.md

Replication and critique, second paragraph.

- The inline citation with "no note here" is now the link `[[dang-2025-revisiting-ego-depletion]]` (note: frontmatter, Thesis).
- 2,078 is marked as the total across three conditions; the long-control contrast is given as 815 against 800 (note: Method, Key findings; Table 1).
- The two control groups: d = 0.01 added (note: Key findings; Table 2).
- Registered share added: 551 of the 1,615 people in the long-control contrast, marked as the 2025 note's sums (note: Method).
- The "no pooled figure" line is limited to the article text; supplement and OSF files named as unopened (note: Limits, Partial registration).
- The one-sided fatigue sentence is replaced. It now says: hard against long easy, tiredness 0.19, difficulty 0.81, frustration 0.39; long easy against short easy, tiredness 1.38 with No-Go errors 0.01; self-rated tiredness does not track the outcome; fatigue is weakened as a rival, not removed (note: Key findings, self-ratings; Limits; Table 3 read today).
- Deps line: the 2025 note added (it links this note). The new claim is not added: see Declined.

### library/frontier-2020s/vohs-2021-ego-depletion-multisite.md

Replication and critique.

- "No note here" is now the link.
- "d = 0.31 to 0.35 in 14 samples with 2,078 participants. Five of the 14 samples were preregistered" is replaced: 0.35 against an equally long easy task in 14 samples (815 against 800); 0.31 against a short easy task in ten samples; registration covers five samples and the first contrast only; the article text prints no pooled figure for those five; supplement and OSF files unopened (note: Method, Key findings, Limits).
- Optional bullet applied: no moderation by trait self-control, willpower beliefs or action orientation in the five samples that measured them (note: Key findings, No moderators; p. 7 read today; tables in the unopened supplement, said so in the sentence).

### library/bench/hagger-2016-ego-depletion-rrr.md

Replication and critique.

- "No note here" is now the link. Same replacement of the range sentence as above.
- Added from the note's Method (Type and independence): one 2025 author, Zerhouni, is also an author of this report. The note sets no independence link for it, and neither does this file.

### library/bench/hagger-2010-ego-depletion-meta-analysis.md

Replication and critique.

- "No note here" is now the link. Figures left as they were (the impact file confirms them; I compared them with Table 2 again).
- "The paper gives no pooled figure for the five registered samples alone, and the registration files were not opened" is narrowed to the article text, with supplement and OSF files named as unopened.

### library/bench/carter-2015-depletion-meta-analysis.md

Replication and critique.

- "No note here" is now the link. Same replacement of the range sentence as in the vohs note.
- "Cunningham and Baumeister (2016 ... no note yet)" stays: grep of `library/` finds that paper only inside this note.

### library/bench/baumeister-1998-ego-depletion.md

Replication and critique.

- "No note here" is now the link. Same replacement of the range sentence.

### library/frontier-2020s/dang-2025-revisiting-ego-depletion.md

What it changes in the map, second bullet.

- "Whether that meets the trigger is for the skeptic" is replaced by the ruling in the impact file's "Grade rulings": not shown met on 2026-12-27, the claim stays `dead`, because the one registered figure printed is single-laboratory and the 0.35 is not a registered test. The open check is named: the pooled estimate for the five registered samples, or for the four step 2 laboratories, from the supplement or the OSF files.
- "Cards that depend on it" left as it is, as the task message says.

## Unchanged files

None. All seven changed.

## Declined

- **Deps lines, new claim `mental-effort-lowers-later-self-control`** (dang-2021 L52, vohs L52, hagger-2016 L47, hagger-2010 L55, carter L50, baumeister L54). Not applied. The claim file did not exist when I finished (`ls ledger/claims | grep mental-effort` returns nothing), so the link would be broken and the line would state a citation I could not see. The impact file itself makes these conditional ("once they link it", "after the claims are written"). For the orchestrator's regeneration at the end: by the ruling, the claim lists dang-2025 and dang-2021 as supporting, hagger-2016, vohs-2021 and carter-2015 as opposing, and names baumeister-1998 and hagger-2010 in the body.
- **dang-2025 L93 (deps list).** Not applied, by the task message: the orchestrator regenerates that list. As it stands the line is stale: it says "None yet" and lists six notes as naming the study without a link. All six now link it.
- **dang-2025 map section, link to the new claim.** Not added, same reason (file not there yet). The trigger line says the grade stays `dead` without naming the split.

No bullet was wrong against the note or the source.

## Absence and thinness lines tried (rule 7)

- "No independent repeat was found" (dang-2021): `grep -rli "antisaccade\|go/no-go\|go-nogo" library` returns only the seven depletion notes. Holds.
- "The article text prints no pooled figure for the registered samples": full text read today, pp. 3 to 8; none printed. Holds, in the narrowed form.
- "No note yet" for Cunningham and Baumeister 2016 (carter): holds by grep.
- Baumeister and Vohs 2016 reply (hagger-2016): no note in `library/`; the line does not claim one.
- No "no note / outside find / without weight" line about Dang 2025 is left in the seven files (`grep -n "no note here"` returns nothing).

## Twins in other owners' files

All are already in the impact file; listed here with the corrected fact.

- `ledger/claims/ego-depletion.md:42`: "An outside find ... has no source note here, so it carries no grade weight": the note exists, `[[dang-2025-revisiting-ego-depletion]]`. "d = 0.35 ... in 14 samples with 2,078 people": 2,078 is the three-condition total; the 0.35 contrast is 815 against 800 (1,615 people). "The dang-2021 note records": cite the 2025 note instead.
- `ledger/claims/ego-depletion.md:49`: "It needs a librarian's source note, then a fresh grade": the note exists; the skeptic's ruling is "not shown met".
- `ledger/claims/ego-depletion.md:40`: "A small dip after a tiring task fits fatigue or boredom": holds for the short-task results only; in the 2025 study tiredness ratings (1.38 between the two controls) did not track No-Go errors (0.01).
- `DECISIONS.md:116`: "looks like it meets the claim's own trigger ... it has no library note": the note exists; ruled not shown met.
- `PROGRESS.md:62`: "Could move `ego-depletion` from `dead` to `contested`": it does not; a narrower claim is split off.
- `methods/evidence-literacy.md:68, 81, 102`, `exams/exam-evidence-and-dead-claims.md:275, 279`, `synthesis/unified-model.md:180`: as the impact file's R6 leads say. No new twin found beyond these (grep for "2,078", "0.31 to 0.35", "Dang 2025", "Dang and colleagues (2025" outside `library/` and `work/`).

## Changelog rows owed

None from the librarian part (no claim file is mine). The impact file names the one row the skeptic's part owes: `[[mental-effort-lowers-later-self-control]] | (new) | contested`.

## Grade doubts

None. The notes state what the ruling states. All seven notes are now `draft` until the skeptic signs; any claim that counts them will show draft sources until then.

## Tool runs

- `python3 tools/wording_check.py --offline --cross --paths <the seven files>`: 0 prose hits, 0 long quotes.
- `python3 tools/validate.py | grep -E "^ERR|error\(s\)"`: 3 errors, none in my files. All three are `work/r6-o3-leads.md: broken link [[mental-effort-lowers-later-self-control]]` (the new claim is not written yet).
- `tools/build_index.py` not run. `git` used read-only.
