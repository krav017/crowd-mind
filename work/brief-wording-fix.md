# Phase 8, step 2: reword copied runs (librarian)

Read `CLAUDE.md` rule 3 (own words; at most one quote per source, under 15 words) and DECISIONS.md 2026-12-20 (the run rule covers the whole note file, frontmatter records included). You do not run git. Today is 2026-12-20.

Your batch is the list of note paths in `work/wording-batch-<N>.txt`. Other librarians hold the other batches: edit only notes on your list.

For each note:
1. List its hits: `python3 tools/wording_check.py --offline --notes <slug>` (the fetched texts are cached outside the repo; `--offline` reuses them). `work/wording-report.md` has the same hits with line numbers.
2. Body hits: rewrite each sentence that holds a prose run in your own words. Restructure the sentence; do not just swap one word to break the run. Keep the meaning exactly. Keep every number, unit, name, date, direction and hedge. Add no fact and drop no fact. If the sentence is a deliberate quotation, the note may keep at most one quote under 15 words, in quote marks; otherwise paraphrase.
3. Frontmatter hits in a `before:` field (old wording stored by an earlier rewording record): replace the field's value with `"(old wording removed 2026-12-20; see git history)"`. Other frontmatter record hits: reword the record sentence the same way as body text.
4. `quote-rule` notes: cut down to at most one quoted span of the source, under 15 words, across body and frontmatter.
5. If, while rewording, you see that a sentence says something its abstract does not support (W44), do not change its substance in this pass. Add a line to `work/wording-flags-<N>.md`: note, line, the doubt.
6. Add one frontmatter record `librarian_wording_p8: {date: 2026-12-20, runs: <count>, change: "reworded runs shared with the source text; no fact changed"}` (do not store the old wording). Set `status: draft` when a body sentence or a non-`before` record changed; the skeptic re-signs from the diff. A note where only `before:` values were replaced keeps its status (mechanical cut, DECISIONS 2026-12-20).

When the batch is done: `python3 tools/wording_check.py --offline --notes <all your slugs>` must report 0 prose hits at 7 tokens and 0 quote-rule hits; also run it with `--min-run 6` on the sentences you rewrote and fix any new 6-word prose run you introduced. Then `python3 tools/build_index.py && python3 tools/validate.py` (0 errors; warnings that verified files link draft notes are expected).

Final message under 150 words: notes edited, runs reworded, notes left with hits and why, flags written, validator result.
