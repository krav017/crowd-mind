# Tool C: `tools/absence_check.py` (absence-claim checker, W48, W52)

Read `work/brief-tools-common.md` first.

## Purpose
Gate 5 failed round after round on one class: a line says "no study has tested X" (or "untested", "unknown", "no replication found", "no note"), while a study that tests X is recorded somewhere else in the repo. The tool pairs every absence statement with the studies the repo already records, so a skeptic can triage the pairs.

## Design
1. Absence statements: scan the body of every `.md` file outside `work/`, generated indexes and the two prompt files. Start from `ABSENCE_RE` in `tools/validate.py` and widen it: untested, not (yet) tested, no (direct) test, no study, no studies, no experiment, no trial, no evidence, no data, no replication, not replicated, none found, no critique, no correction, no retraction found, unknown, not known, not measured, not reported, has/have not been, never been, remains open, no record, no note, not in the library, the library holds no, cannot be cited. Keep file, line, heading, the sentence and one sentence of context each side. Classify each as `live` (a claim the file makes now) or `record` (inside a frontmatter review block, a "Searched" list, or a quoted log line). Frontmatter is scanned only for the `claim:` field and `unverified_reason`.
2. Evidence index, everything the repo records about studies:
   - every library note: slug, title, year, authors, `## Thesis`, `## Key findings`, `## Replication and critique`;
   - every line anywhere (body and frontmatter records, all folders) that names a study without linking a note: a DOI, an arXiv id, an SSRN id, a PMC or PubMed id, an OpenAlex W id, or an "Author (Year)" / "Author and Author Year" / "Author et al. Year" pattern;
   - the open librarian requests in `HANDOFF.md` section 5 and the outside studies in W40 and W57.
3. Pairing: for each absence statement rank evidence items by TF-IDF cosine (standard library; use the statement plus its heading and context as the query) and keep the top 5 above a tuned threshold. Mark for each candidate: library note or unlinked mention; same file or another file; whether the statement's own paragraph already cites it. A candidate that the paragraph already cites is not a hit.
4. Exact checks, no similarity needed:
   - `no-note-but-note-exists`: a line says a study has no note (or is "record only", "outside find", "not in the library") and names a DOI, arXiv id or first author and year that match an existing library note.
   - `no-critique-but-critique-linked`: source note X says no replication, critique, reply, correction or retraction was found, and another library note links `[[X]]` on a line containing replicat, critique, reply, comment, correction, erratum, retract, reanalys, fail, or has `evidence_type` replication or critique and links X.
   - `untested-but-tested-section`: a frontier hypothesis file or a card graded `hypothesis` whose own text or whose cited notes describe a direct test.
5. `--report PATH` writes `.md` and `.json`. Group by file. Give each statement an id so a triage agent can answer by id.

Earlier one-off versions of this check: the DOI-only version found 6% of live statements wrong; a full manual triage of 81 statements found 30% wrong, because it also used arXiv-only studies and studies named in note text. Your evidence index must include those. See DECISIONS.md 2026-12-14 rows on the cross-file absence check and the absence triage, and `git show b775415:work/gate5/triage-T1-result.md` for the kind of pair that was a true hit.

## Deliverables
- `tools/absence_check.py`, `tools/tests/test_absence_check.py` (statement extraction, live against record, evidence index kinds, pairing, each exact check, on a synthetic mini-repo in `tmp_path`).
- A full run: `work/absence-report.md` and `work/absence-report.json`. Summary: absence statements by folder and by live or record; exact-check hits by kind; similarity pairs above threshold; how many statements have no candidate.
