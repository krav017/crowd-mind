# Tool D: fix `stats.py` and `validate.py`, add `redteam_sample.py` (W1, W2, W25, W36, W41)

Read `work/brief-tools-common.md` first. You own `tools/stats.py`, `tools/validate.py`, `tools/build_index.py` and the new `tools/redteam_sample.py` in this batch. Keep every existing public name in `validate.py` (three other tools import from it).

1. W1, `tools/stats.py`:
   - `simulations/forecast_scoring/` holds the tests of `tools/score_forecasts.py`; it is not a simulation. Count 3 simulations.
   - Exam questions take the status of the exam file that holds them.
   - Simulations: find where the gate 6 review of each simulation is recorded (the simulation README, PROGRESS.md gate 6 row, git log) and give each simulation folder an honest, machine-readable status that `stats.py` reads. Use the status the record supports, not a higher one. If only a `reviewed` state is on record, say so in your final message.
   - `synthesis` takes the status of `synthesis/unified-model.md` when it exists.
   - Add rows for `frontier` files, `mind` files, `methods` and `applications` so every type has a count.
2. W2, `tools/validate.py`: flag duplicate YAML keys in frontmatter as an error (a loader that raises on a duplicate mapping key at any depth). Run it; fix nothing in notes yourself, list any hit.
3. W41, `tools/validate.py`: a `status: verified` file that links a source note, card, claim or case whose status is below verified gets a warning that names both files.
4. W25 and W36, independence: add an optional source-note field `shares_authors_with: [<source slugs>]`. `independent_groups` must count independent units: notes joined by the same `independence_group` or by a `shares_authors_with` link (either direction, transitive) are one unit. The solid rule uses the unit count. Unknown slugs in the field are an error. Do not set the field on any note; the librarian does that.
5. `tools/redteam_sample.py --seed N --frac 0.2 [--out PATH]`: draws the full-repo red-team sample. Units: every model card, claim, source note, case, frontier file, `mind/` file and playbook, methods guide and synthesis file is one unit; each application table row and each exam question is one unit (gate 7 counted 90 rows and 100 questions; reproduce those counts and state your row-counting rule). Stratify by type: `ceil(frac * n)` per type, drawn with `random.Random(seed).sample` over the sorted unit list of that type. Always include `frontier/review.md` and `synthesis/unified-model.md` on top. Output Markdown and JSON lists with type, path, and row or question id. Deterministic for a seed.
6. Tests in `tools/tests/test_core_tools.py`: duplicate-key detection, the draft-link warning, unit counting with `shares_authors_with`, sample determinism and stratum sizes, the simulation count.
7. Update the "Current count" handling if `build_index.py` needs to know about `tools/tests/`. Run `python3 tools/build_index.py`, `python3 tools/validate.py`, `python3 tools/stats.py` and the tests.
