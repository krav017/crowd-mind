# Phase 8, step 2: library fixes from the sweep triage (librarian)

Read `work/brief-fix-common.md` and follow it. Your record key is `librarian_fix_p8` (append to an existing key, never duplicate a key). You own `library/` only.

Two librarians share this job by note slug: part A takes notes whose slug starts with a to k; part B takes l to z and digits. Edit only notes in your half. Handoffs go to `work/fix-librarian-<A|B>-handoffs.md`.

Sources of fixes (take every item whose note is in your half):
1. `work/absence-triage-T1.md`, "Owner: librarian": L-A (stale "no note" lines inside library notes: link the existing note), L-B (later items missing from "Replication and critique": add the sentence that links the replication, failed replication, critique, reply, correction or reanalysis the library already holds, and says what it found; write it from note Y and, where Y is thin, from Y's abstract re-fetched at Crossref, OpenAlex, PubMed or arXiv), L-C (extra stale or contradicted lines), and Appendix A (studies named by DOI where a library note exists: add the wikilink).
2. `work/wording-flags-1.md` to `work/wording-flags-4.md`: sentences that may say more than the abstract supports (W44), plus the stale and unlinked lines in flags 4. For each, re-open the abstract (or the open full text) and correct the sentence to what the opened text says, or record that it holds and where.
3. `work/absence-triage-T3.md`, "Incidental": the paez-2015 note has `## Thesis` twice (merge); two abrams-1990 notes share one DOI (do not delete or rename either; check both records at Crossref, say in your handoff which note is right or whether they are two papers, and which files link each).
4. `work/twins-triage-TW1.md`: `library/bench/pew-2012-viral-kony-video.md` about line 32 still says the methodology page was not opened although the case cites it; open the page and correct the line. `work/twins-triage-TW2.md`: record in `pew-2011-tea-party-religion` that the 88% against 56% and 87% against 61% figures come from a September 2010 survey, after opening the Pew page.
5. `work/fix-theorist-1-handoffs.md` and `work/fix-theorist-2-handoffs.md` (if present), "For the librarian".

Not in scope: the long note-gap lists in the twins triage files (figures confirmed on their cited pages but not recorded in the note). They stay open librarian requests.

Rules that matter here:
- No new notes. No new sources. A study without a note stays an outside find.
- A later item you add may change what cards, claims and cases say about the note. For each such note run `python3 tools/twins.py --slug <slug>` and list in your handoff file every line outside `library/` that now needs a change, with the corrected sentence (W30). Many were already listed by triage T1 and fixed today; list only what is still wrong.
- Keep the wording check clean: after your edits `python3 tools/wording_check.py --offline --notes <your edited slugs>` must show 0 prose hits.
- A note you change goes to `status: draft` (most already are, from today's rewording).
