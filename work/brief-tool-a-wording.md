# Tool A: `tools/wording_check.py` (copied-run checker, W45, W54, W56)

Read `work/brief-tools-common.md` first.

## Purpose
Find wording in a source note that is close to the source: every run of 7 or more consecutive tokens that a note shares with its source's abstract or open full text. Run over every source note in `library/` (1,187 notes).

## Method (fixed in DECISIONS.md 2026-12-19 and 2026-12-20)
1. For each note take the DOI from `doi_or_url` (and any arXiv id, PMC id or URL in `doi_or_url` and `verified_via`).
2. Abstract: OpenAlex by DOI (batch with `filter=doi:a|b|...`, up to 50 per call, `select=doi,title,abstract_inverted_index,open_access,best_oa_location,ids`); rebuild the abstract from `abstract_inverted_index`. Fallbacks: Crossref `abstract` (strip JATS tags), Europe PMC search by DOI (`resultType=core`, field `abstractText`).
3. Open full text, best effort, only from open copies: Europe PMC `fullTextXML` when a PMCID is open access; arXiv PDF or HTML; the OpenAlex `best_oa_location.pdf_url` or `oa_url` (PDF through `pdftotext`, HTML with tags stripped; cap 40 MB, timeout 60 s). For a note without a DOI, try `verified_via` or `doi_or_url` when it is an http(s) page or PDF (gov reports, arXiv, PMC). Record per note which texts were obtained and every failure with its HTTP status.
4. PDF text: join lines, undo end-of-line hyphenation, and build a second copy with all spaces and hyphens removed to catch runs broken across lines (W33). A page with almost no text layer is recorded as unread, not as clean.
5. Tokens: lower-case, split into runs of letters and digits.
6. Note text: the whole file, frontmatter change records included, except the `title`, `authors`, `venue`, `doi_or_url`, `verified_via` fields. Remove quoted spans ("..." and curly quotes) first.
7. Report every maximal run of `--min-run` (default 7) or more consecutive tokens shared with the abstract or the full text. Classify each run: `prose`, `title` (inside the source title), `numbers` (half or more of the tokens are numbers or statistic labels such as n, p, ci, sd, se, or, d, r, m), `names` (a list of proper names, institutions or a place-and-date string), `reference` (a cited work's title in a reference list). Only `prose` counts as a hit; the others are listed as exempt. Also count quotes per note: more than one quoted span of 5 or more words that matches the source, or any matched quote of 15 or more words, is a `quote-rule` hit (CLAUDE.md rule 3).
8. Options: `--notes slug ...`, `--folder`, `--min-run N`, `--offline` (cache only), `--report PATH` (writes `.md` and `.json`), `--refresh`. Exit code 0 unless `--strict` and prose hits exist.

## Deliverables
- `tools/wording_check.py`, `tools/tests/test_wording_check.py` (tokeniser, inverted-index rebuild, quote removal, maximal-run finder, line-break and hyphen cases, each exemption class, cache-path refusal).
- A full run over `library/`: `work/wording-report.md` and `work/wording-report.json`. For each hit: note path, line number, frontmatter or body section, the shared run (run text only), which text it matched (abstract or full text, with the URL). Summary: notes scanned; notes with an abstract; notes with a full text; notes with neither (list them); notes with prose hits; hit count; quote-rule hits.
- Also run once with `--min-run 6` and give only the counts.
- Be polite to the servers (about 5 requests a second to OpenAlex, 1 to 2 elsewhere). The full run may take a long time; run it in the background and keep going while it runs. If a host blocks you, stop calling it and say so in the report.
