# Phase 8, step 1: common rules for the four tool builds (modeler)

Read `CLAUDE.md` and HANDOFF.md weak spots W1, W2, W25, W27, W33, W41, W45, W48, W49, W52, W54, W56 before you start.

- Python 3, standard library plus PyYAML only (no scikit-learn, no numpy needed). Import shared helpers from `tools/validate.py` (`ROOT`, `load_notes`, `parse`, `Note`, `FM_RE`, `LINK_RE`, `iter_md`); do not copy them.
- Tests go in `tools/tests/test_<tool>.py` (pytest). Fixtures are synthetic text you write yourself, built in `tmp_path`. No test may use the network. `python3 -m pytest tools simulations -q` must pass when you finish.
- Never store fetched abstracts or full texts in the repo (copyright rule 3). Cache them under `${CROWD_MIND_CACHE:-~/.cache/crowd-mind}/`; the tool must refuse a cache path inside the repo. Reports may quote only the shared run found.
- Network: outbound HTTPS goes through a proxy; if TLS fails read `/root/.ccr/README.md`. Use the User-Agent `crowd-mind-tools/1.0` with no e-mail address or personal detail. Never work around a 403, captcha or bot check: record the failure and move on.
- You do not run `git`. You do not edit `tools/README.md`, `CLAUDE.md`, `PROGRESS.md`, `HANDOFF.md` or any file another brief owns. Three other modelers are working in `tools/` at the same time on other files.
- Do not edit any knowledge-base file (library, map, ledger, cases, frontier, mind, applications, exams). Your tool reports; owners fix.
- Reports go to `work/` as Markdown plus JSON. Every report starts with: date, command line, counts.
- Finish with `python3 tools/validate.py` (0 errors expected) and the test command.
- Final message to the orchestrator: under 200 words. State files written, test count, the report's headline counts, and anything that could not be done. No long tables.
