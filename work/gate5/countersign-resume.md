Today is 2026-12-19. Repo /home/user/crowd-mind. Do not run git.

You may edit:
- the four ledger claims below, for the countersign fields only;
- the "Cards that depend on it" section of the two Asimovic notes.

A theorist is editing frontier/ and map/, and a skeptic is reviewing eight other library notes (wolfowicz-2021, kirk-2025, thomas-2023, mitts-2022, cipriani-2024, bradley-2024, rebechi-2024, westgate-2023). Do not touch those.

Two-key countersign. The skeptic fixed four ledger claims on 2026-12-14 (all now draft):
- ledger/claims/algorithms-drive-polarization.md
- ledger/claims/llms-persuade-as-well-as-humans.md
- ledger/claims/lasting-isolation-residue.md
- ledger/claims/trust-migration-from-institutions-to-in-groups.md

For each claim, check that:
- every slug in supporting and opposing exists in library/ with verified: true and status: verified;
- every sentence that cites a note matches that note (number, location, scope). Read the notes: asimovic-2021, asimovic-2023, hackenburg-2026-ai-out-persuades-experts, liu-2025-llm-incentivized-humans, rebechi-2024-loneliness-five-countries, ireland-2026-science-versus-scientists-trust, and the others cited;
- every absence statement carries a (searched: ...) list;
- the grade fits the CLAUDE.md grade rules.

Cautions:
- rebechi-2024 is draft and under skeptic re-review. The claim cites it for Appendix Figure A4 (p. 31) and Table 2 (p. 9). Confirm those against the IZA PDF (docs.iza.org/dp17223.pdf). If rebechi-2024 sits in a supporting or opposing list while still draft, say so; do not remove it.
- Never solve bot challenges or spoof user-agents.

If a claim passes: reviewer_agent: librarian, status: verified, last_checked: 2026-12-19, and a countersign block (new key name if one exists, e.g. countersign_3; no duplicate YAML keys; verify with a strict loader). If it fails, leave it draft with reasons.

Also update "Cards that depend on it" in library/frontier-2020s/asimovic-2021-facebook-deactivation-bosnia.md and asimovic-2023-deactivation-replication-cyprus.md: they say the polarization claim "cites the DOI with no note". Change that to say ledger/claims/algorithms-drive-polarization lists each note in opposing. Keep their verified status and add a librarian_fix_2 line marking a link-only edit.

Then run python3 tools/build_index.py and python3 tools/validate.py; 0 errors required.

Return a verdict per claim, with reasons.
