# Skeptic recheck of theorist fix pass 5 (2026-12-19)

Today is 2026-12-19. Repo /home/user/crowd-mind. Do not run git (not even git status). Edit only the files in YOUR LIST (given in the message that pointed you here). Work in your own uniquely named scratch subdirectory; the session scratchpad is shared. Other skeptics are working on other files today; re-read a file from disk immediately before each edit and use targeted replacements, never a whole-file rewrite.

TASK: each file in your list is status: draft and carries a `theorist_fix_r5f` frontmatter block listing every sentence changed today. The changes are line-level: a skeptic's re-check of library notes against full texts found lines that the fuller notes made stale, too narrow or too wide. The brief the theorist worked from is work/gate5/theorist-pass5.md. The rest of each file was verified earlier today; do not re-audit it, but do check that each change agrees with the sentences around it.

For each file:
1. Read the `theorist_fix_r5f` block. For every changed sentence, open the cited library note and check number, sign, unit, location, scope and direction. Open the source itself where the note cites a full text and the statement carries a number (Cipriani June 2026 revision, New York Fed staff report PDF: p. 24, pp. 24-25 and Table 5, Section 5.3 pp. 31-32 and Table 8; Wolfowicz 2021, PMC10121227 through NCBI efetch db=pmc: Tables 5, 6, 7, 12, 13, section 7.1.1; Thomas 2023, PMC10268571 through NCBI efetch). A statement may cite only notes with verified: true. wolfowicz-2021-radicalization-risk-factors may still read status: draft while another skeptic re-checks its new rows; check the statement against the note and the source and accept the citation if it holds.
2. Every Unknown or absence statement touched ends in "(searched: ...)" and is no wider than the search. A text search of a PDF must ignore line breaks. Run your own grep of library/ for each changed Unknown to see whether a verified note answers it.
3. Twins: the same claim must carry the same number, location and hedge in frontier/review.md, the theme file, the hypothesis file, the card and the ledger claim. Report a mismatch in a file outside your list with file:line; do not edit it.
4. Hypothesis files: the reopen bar must hold (a tested section with located citations, a genuinely untested claim, the window inside the hypothesis sentence, numbered one-sided Confirms with Refutes as every other result, a not-run precondition, power with labelled assumptions, a Searched section), and Current grade must say what any new near-test changes.
5. Cards: template sections and grade rules in CLAUDE.md. Solid needs two verified independent sources, one a replication, meta-analysis or large preregistered study; a card whose claim is wider than what its sources cover stays contested.
6. Copying: no 7-word run shared with a source; at most one quote under 15 words per source.

Fix minor problems yourself (wording, locators, a missing searched list). If the file then passes: status: verified, reviewer_agent: skeptic, last_checked: 2026-12-19, and a review block under the NEW key `recheck_r5f` (no duplicate YAML keys; check with a strict loader). If a problem is substantive, leave the file draft and give the exact sentence, the source location and the fix needed.

Never solve bot challenges or spoof user-agents. Use a generic client name in requests, never the project name or any personal detail. Run python3 tools/build_index.py and python3 tools/validate.py at the end; 0 errors required.

Return: a verdict per file (pass / minor / fail), fixes made, fails with reasons, twin mismatches outside your list with file:line, and anything you could not open.
