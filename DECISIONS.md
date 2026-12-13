# Decisions

Every judgment call, dated, newest last.

| date | decision | reason |
|---|---|---|
| 2026-12-13 | All work is committed to `main`. No feature branches. | Owner instruction for this build. |
| 2026-12-13 | `.claude/agents/` and `.claude/commands/` have no README.md. | Claude Code would load a README there as an agent or a command. Their purpose is stated in `CLAUDE.md`. |
| 2026-12-13 | Templates live in `CLAUDE.md` and the folder READMEs, not in a `templates/` folder. | The brief fixes the tree exactly. |
| 2026-12-13 | Source notes carry extra fields: `verified_via`, `verified_on`, `unverified_reason`, `evidence_type`, `independence_group`. Cards and cases carry `title`. Cases carry `domain`, `event_date`, `mechanisms`, `sources`. | The validator needs them to enforce "opened, not remembered", source independence, and mechanism links. |
| 2026-12-13 | "Independent sources" is enforced as: different first author, unless `independence_group` says otherwise. The skeptic applies the stricter human test (different lab, different data). | A machine-checkable floor. |
| 2026-12-13 | A `solid` grade needs one supporting source with `evidence_type` of replication, meta-analysis or large-preregistered. The validator enforces it. | Section 7 of the brief. |
| 2026-12-13 | Core-50 entries that pair two works get one note per work. The core-50 folder therefore holds more than 50 notes. | One source note per work. |
| 2026-12-13 | Sources are verified through Crossref, OpenAlex, PubMed, arXiv, Open Library and publisher pages. `doi.org` returns 403 to scripts in this environment. | The API record is the same registry record. |
| 2026-12-13 | Shared tool helpers live in `tools/validate.py`; other tools import from it. | The brief lists exactly three tools. |
| 2026-12-13 | Claims are written by the skeptic and verified by the librarian. | Two-key rule: the skeptic cannot sign its own work. |
