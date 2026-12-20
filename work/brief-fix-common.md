# Phase 8, step 2: common rules for sweep fixes (all owners)

Read `CLAUDE.md` and HANDOFF.md W27, W30, W34, W41, W49, W55. You do not run git. Today is 2026-12-20.

- The triage files in `work/` give, for each confirmed defect: file and line, the current sentence, the evidence, and a proposed replacement sentence. Line numbers may have moved; find the sentence by its words.
- Do not paste a proposal blind. Open the library note the fix rests on (and its abstract or page when the fix states a number or design fact) and write the sentence from that. A twin fix starts from the source note, never from another file's paraphrase (W55).
- Before each fix run `python3 tools/twins.py --slug <source-slug>` and fix every copy of the statement inside the folders you own. List copies in folders you do not own in your handoff file, with the corrected sentence.
- Owner rule: no new library notes and no new sources. Where a fix would need a source the library does not hold, narrow the sentence to what the library holds and record `(searched: ...)`. A study named without a note is an outside find, never support. Cards, cases and claims cite only library notes.
- Keep grades as they are unless the triage says otherwise; any grade change is the skeptic's and is logged in `ledger/changelog.md` by the orchestrator from your report.
- Every file you change: set `status: draft`, clear `reviewer_agent`, set `last_checked: 2026-12-20`, and add one frontmatter record `<role>_fix_p8` listing the triage ids applied and one line per change. Do not store old copied source wording in the record. Do not create duplicate YAML keys (the validator now rejects them).
- Plain writing: short sentences, concrete nouns, numbers with units. No run of 7 or more words taken from a source.
- Finish with `python3 tools/build_index.py && python3 tools/validate.py` (0 errors; warnings that verified files link draft files are expected).
- Final message under 200 words: files changed, fixes applied by triage id, fixes you declined and why, handoffs to other owners, validator result.
