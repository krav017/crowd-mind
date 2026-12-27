# Phase 8, step 0, N3: carrying the 14 new notes into the files they affect (owners fix, second key signs)

Read `CLAUDE.md`, `work/brief-redteam-fix.md` (rules 1 to 7 apply unchanged; rule 3 now reads: no new library notes beyond the 14 written today), and the last section of `work/brief-carryback.md` ("where the misses were"). Date: 2026-12-27. Git is read-only: `git diff`, `git log`, `git show`. **Do not run `tools/build_index.py`** and do not edit `ledger/changelog.md` (the orchestrator writes both between batches; put changelog rows in your report). Touch only the files in your task message; other agents edit other files now. Scratch files go in your own subfolder of the scratchpad, never in a shared path.

Fourteen source notes were added and signed today. A read-only skeptic then listed, per topic, every file they make stale and ruled on grades: `work/o3-impact-<topic>.md`. That file is your worklist.

## Owner, per file in your task message

1. Open the section `### <path>` of your topic's impact file (a file may appear in more than one topic's impact file; your task message names them all). Each bullet names a line, what it says now, what the new note says and what the file must say.
2. **Write from the note, not from the impact file** (W55). Open the new note, and its source where the sentence is strong. Keep the note's design, sample, direction, size and hedges. Where the note was written from an abstract only, say so in the sentence ("abstract only"). If a bullet is wrong against the note, do not apply it; say why in your report.
3. Link the note as `[[slug]]`. Card: add the slug to `sources` (the note is `verified: true`). Claim: `supporting` or `opposing` only where the impact file's ruling says so; otherwise the note is named in the body. Case (procedure 2): any new Timeline or who-moved-first line needs a located citation; a `(searched: ...)` list that now misses a held note gains it. Application row: the row's cells must agree with its card today.
4. Replace every "no note", "outside find", "without weight", "not in the library" line about these papers with the link and what the note shows.
5. **Grades do not move**, except as the impact file's "Grade rulings" and "New claims" sections say. A claim whose grade was examined and stays gets a `grade_history` row dated 2026-12-27 with the same grade and the reason, in the form the file already uses. A new claim is written from the template in `CLAUDE.md` with `status: draft`, `author_agent: skeptic`, `reviewer_agent:` empty and a first `grade_history` row; the parent claim links it and it links the parent.
6. Sibling check: a card and the ledger claim on the same topic must not disagree about what evidence exists. Read the sibling as it stands when you write.
7. Every absence or thinness line in the paragraphs you touch is tried by grep over `library/` first.
8. Own words. `python3 tools/wording_check.py --offline --cross --paths <file>`.

Each file you change: `status: draft`, `reviewer_agent:` cleared, `last_checked: 2026-12-27`, one frontmatter record `o3_p8: {date: 2026-12-27, added: [<slugs>], changed: "<one clause per change, no old wording>"}` (never duplicate a YAML key; keep earlier records). A manual (`applications/`) carries the record once for all its changed rows. A file the impact file lists but that needs no change after you open it keeps its status: say so with the reason.

Report file `work/o3-apply-<topic>-<role>.md`: per file what changed and from which note section; bullets declined with evidence; twins you saw in other owners' files; for claims, any changelog row owed. Finish with `python3 tools/validate.py | grep -E "^ERR|error\(s\)"` (errors only in your own files matter; say if another agent's file is failing).

## Second key, per changed file

Skeptic for library notes, cards, frontier files, cases and manuals; librarian for claims (the skeptic wrote them). You did not write the change. `git diff HEAD -- <path>` shows it (a new file: read it whole).

1. Each changed or added sentence against the new note it rests on, and against the source (abstract by DOI, or the open text) where the sentence carries a number or a strong word. Direction, design, sample, number with unit, hedge, "abstract only" where the note says so.
2. Each bullet for the file in the impact file(s): cured, or declined with good reason; not over-corrected.
3. Whole file: grade labels equal today's grades; every absence and thinness line tried by grep over `library/`; no remaining "no note / outside find / without weight" line about any of the 14 papers (`ls library/*/ | grep -E "dang-2025|crabtree-2026|chenoweth-2026|dworschak-2023|eisenberg-2013|yakusheva-2011|frijters-2019|van-woerden-2020|sun-2025|den-elzen-2026|haroon-2023|horta-ribeiro-2020|goetzmann-2026|tannenberg-2021"`).
4. Grade rule in independent units for any card or claim whose `sources`, `supporting` or `opposing` changed; a claim's `grade_history` row; a new claim against the template and the ruling.
5. Sibling agreement between card and claim. Case: every changed line at its location. Manual: each changed row against its card.
6. `python3 tools/wording_check.py --offline --cross --paths <path>`.

Fail only what would mislead a reader (a false or stale line, a wrong number, a missing held item that bears on the file's own statement). A nice-to-have is an advisory.

- **pass** or **minor** (wording only, fixed in place): `status: verified`, `reviewer_agent: skeptic` (librarian for claims), `last_checked: 2026-12-27`, one record `skeptic_o3_p8` (or `librarian_o3_p8`): `{date: 2026-12-27, checked: "<what you compared>", verdict: pass|minor}`.
- **fail**: leave `draft`; exact correction with its source. The owner fixes once; you check again.

Finish with `python3 tools/validate.py | grep -E "^ERR|error\(s\)"`.
