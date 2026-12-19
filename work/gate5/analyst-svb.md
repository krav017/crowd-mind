Today is 2026-12-19. Repo /home/user/crowd-mind. Do not run git. Edit only cases/markets/silicon-valley-bank-run-2023.md. A theorist is editing frontier/ and map/; a librarian is editing one library note (wolfowicz-2021).

The case is verified and passed gate 4, but one of its sources has changed. library/frontier-2020s/cipriani-2024-tracing-bank-runs.md was abstract-only; it now records the June 2026 revised full text (NY Fed SR 1104 revised; Richmond WP 24-10R) and the May 2024 text, and is verified. Several statements in the case are now stale. Rewrite them from the note, under case procedure version 2 (cases/README.md): located citations, every number attributed to its report, absence claims ending in (searched: ...), strongest counter-account.

Read the cipriani-2024 note in full first. Use only what the note records, with the note's page locators. Do not open new sources; if a statement needs a fact the note lacks, narrow the statement and list the gap in your report.

Stale lines reported by the skeptic (line numbers approximate; find by text):
- ~L63: an absence claim that searched only the "abstract of each version". The June 2026 full text covers the 12 March guarantee (pp. 1, 16, 45), discount window and BTFP (p. 37 fn 32), First Republic's $30bn (p. 15) and Silvergate (p. 9). Use these only if the note records them.
- ~L73, L79, L81, L107: searched lists and locators that say "abstract of each version"; redo them against what the note now holds.
- ~L77: "Whether the revised full text keeps the weak-but-not-run comparison is not verified". It does (Appendix E, pp. 71-75).
- ~L85: "Whether survivors sold securities is therefore not settled". June 2026 p. 36 reports no material change in securities during the run.
- ~L87: "the first version calls them institutional". The June 2026 text does too (p. 17).
- ~L94: "its abstract drops the weak-but-not-run remark ... as revised, supports a mixed reading". True of the September 2024 abstract only. The full text keeps the remark, finds losses on held-to-maturity securities not significant, and calls an AUC of about 0.8 relatively high.
- ~L120: 9 of 22 can be cited directly (June 2026 p. 71).
- ~L136: "Two versions ... Both abstracts only" is stale: three versions, and the full text has been read.

Also check every other sentence that cites cipriani-2024 against the note, and re-read "Strongest counter-account", "Rival explanations" and "What was foreseeable" for conclusions that the full text changes (for example: uninsured deposits add 1.7 to 2.1 pp to run probability against a 3.5% base; stock returns lead outflows in the panel VAR, not the reverse).

Set status: draft, last_checked: 2026-12-19, add an analyst_fix block listing each change (new key name if one exists; no duplicate YAML keys; check with a strict loader). Run python3 tools/build_index.py and python3 tools/validate.py; 0 errors required.

Return: each change in one line, and any gap you could not fill from the note.
