Today is 2026-12-19. Repo /home/user/crowd-mind. Do not run git. Edit only the eight library notes below. A theorist is editing frontier/ and map/, and a librarian is countersigning ledger claims.

An earlier skeptic review of these notes was stopped partway on 2026-12-14, so treat any review block it left as unfinished and start each check from scratch. All eight are status: draft. Five show reviewer_agent: skeptic from an older review; that does not count.

Run the full skeptic check (CLAUDE.md "The skeptic's check") on each, in library/frontier-2020s/:
- wolfowicz-2021-radicalization-risk-factors.md: full text, Europe PMC PMC10121227. Check section 6.1.2 and section 6.3.3 with Table 7: 33 factors, 137 effect sizes, the r range and the tiers; the mismatches the librarian found inside the paper; the design-limit statements.
- kirk-2025-relationship-seeking-ai.md: new. arXiv 2512.01991, v1 and v2 PDFs. Check p. 17 (persuasion tasks held for a separate manuscript), p. 10 (+4.93 pp), N in v1 and v2, 7 authors, the search for the separate manuscript, the OSF registration 10.17605/osf.io/7rfzy.
- thomas-2023-disrupting-hate-deplatforming.md: new. PNAS 10.1073/pnas.2214080120, full text Europe PMC PMC10268571. Check 6 disruptions, 26,359 users, 44 and 73 days, the effect size, the backlash and its reversal, Meta authorship, the failed placebo test, classifier precision.
- mitts-2022-anti-vaccine-removal.md: Replication and critique now links thomas-2023.
- cipriani-2024-tracing-bank-runs.md: June 2026 revision (NY Fed SR 1104 revised; Richmond WP 24-10R). Check p. 28 section 5.1 and Table 7 p. 29 (1.7 to 2.1 pp against a 3.5% base), Table 6 p. 27, 624 banks with 22 run, and the statement that earlier versions could not be compared.
- bradley-2024-wallstreetbets-research.md: russelljame.com/wsb_10_19_23.pdf. Check p. 8 user counts, Table 1 p. 50, the footnote 11 gap on p. 9, and that 23,659 is the Seeking Alpha sample.
- rebechi-2024-loneliness-five-countries.md: IZA DP 17223 (docs.iza.org/dp17223.pdf). Check 5 countries, 10 waves, 52,987 observations on 11,059 respondents, Table 2 p. 9 pooled gap, Appendix Figure A4 p. 31 (youngest loneliest in all waves; read as an image), the p. 9 "lower" typo flag, December against November 2022.
- westgate-2023-pandemic-boredom.md: new. Emotion 10.1037/emo0001118, accepted manuscript osf.io/78kma. Check 63,336 people in 116 countries, longitudinal n = 8,031, the boredom finding, the sample limits.

For each note:
- re-open the sources and trace every number to its location;
- check evidence_type and independence_group (thomas-2023 authors work at Meta; westgate is part of PsyCorona: share a group with any other library note on PsyCorona data);
- search for corrections and critiques (OpenAlex citing works, Crossref updated-by);
- check copying: no 7-word run shared with the source, at most one quote under 15 words.

Never solve bot challenges or spoof user-agents.

If a note passes: status: verified, reviewer_agent: skeptic, last_checked: 2026-12-19, with a review block (new key name if one exists; no duplicate YAML keys; check with a strict loader). If it fails, give reasons. Then run python3 tools/build_index.py and python3 tools/validate.py; 0 errors required.

Return: verdicts and fixes; every frontier/, map/, ledger/ or cases/ statement that now misdescribes these works, with file:line (do not edit them); in particular any statement in cases/ (for example silicon-valley-bank-run-2023) or the retail theme that relies on cipriani-2024 and conflicts with the June 2026 revision.
