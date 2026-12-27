---
id: weak-ties-carry-novel-opportunities
type: claim
claim: Weak ties deliver more novel information and job opportunities than strong ties
grade: contested
supporting: [granovetter-1973-weak-ties, rajkumar-2022-weak-ties-causal, bakshy-2012-social-networks-diffusion, greenberg-2016-weak-ties-mba-job-search]
opposing: [gee-2017-strong-ties-job-finding, gee-2017-paradox-weak-ties, aral-2011-diversity-bandwidth, kim-2023-weak-ties-review, park-2018-long-range-ties, jahani-2023-long-ties-prosperity]
status: verified
author_agent: skeptic
reviewer_agent: librarian
last_checked: 2026-12-27
librarian_countersign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read; one removed sentence, two changed sentences and one list entry. Park sentences against the park-2018 note (Method; Key findings; Replication and critique): 11 population-scale networks of mobile phone subscribers and Twitter users, long-range ties nearly as strong as ties embedded among mutual friends, no test of jobs or of novelty of information, abstract only: match. The stale line that the study had no note is gone. Lists: 8 slugs exist, all verified true (granovetter-1973 and gee-2017-paradox-weak-ties read draft pending the g-k signatures). park-2018 as opposing is fair: it undercuts the premise that bridges are weak, and the body states what it does not test. Units: supporting 3, opposing 4; no supporting note is a replication, meta-analysis or large preregistered study. Grade contested follows. History rows for solid and contested on 2026-12-13 present. wording_check offline cross: 0 prose hits.", verdict: pass}
grade_history:
  - {date: 2026-12-13, grade: solid, reason: "seed grade from the build brief"}
  - {date: 2026-12-13, grade: contested, reason: "No replication, meta-analysis or large preregistered study is in the library. The claim holds for weak ties as a group and fails tie for tie: two Facebook studies and one field experiment find a single strong tie worth more than a single weak tie. The one causal test finds an inverted U and an industry limit."}
skeptic_fix_p8:
  date: 2026-12-20
  agent: skeptic
  triage:
  - 'absence-triage-T1: X0050 (S-A)'
  opened:
  - 'library/bench/park-2018-long-range-ties.md, read in full (verified: true; status draft for a wording fix).'
  - 'https://api.openalex.org/works/doi:10.1126/science.aau9735 (200): abstract rebuilt; 11 networks, 56 million Twitter users, 58 million phone subscribers, long-range ties nearly as strong; is_retracted false.'
  changes:
  - 'Why this grade: the stale has-no-source-note sentence is deleted; the new-search paragraph already cites the note and now adds what the study does not test.'
  - 'What would change the grade: the Park mention is linked to the note.'
  lists: 'park-2018-long-range-ties added to opposing: it undercuts the premise that bridging ties are weak. It tests neither jobs nor novelty, which the body states.'
  grade_effect: none; contested stands.
  twins: 'python3 tools/twins.py --slug park-2018-long-range-ties: the copy in map/4-collective-dynamics/networks/clustering-and-weak-ties.md agrees; no other ledger copy.'
  status_change: verified to draft; reviewer_agent cleared; needs the librarian countersign.
carryback_p8: {date: 2026-12-27, added: [dodds-2003-global-social-search, jahani-2023-long-ties-prosperity, greenberg-2016-weak-ties-mba-job-search], thin_lines_changed: 1, note: "jahani-2023 and greenberg-2016 were in the body and are now also in the lists"}
librarian_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 read. All 11 cited notes opened with their Replication and critique sections; abstracts of Rajkumar, Dodds and Aral re-opened: both tie-strength measures and the search result match. No replication, meta-analysis or large preregistered study of jobs or novelty: tried by library grep and the evidence types of the hits, holds; dodds-2003 is the one typed replication and is named. jahani-2023 as opposing and greenberg-2016 as supporting are fair. Units from author lists: 4 for, 5 against. Contested stands. The card clustering-and-weak-ties agrees. Fixed in place: Roberto Fernandez added as the second author who stands on both sides. wording_check --offline --cross: 0 prose hits.", verdict: minor}
---
## Why this grade

The sentence hides two claims. One is about weak ties as a group. The other is about one weak tie against one strong tie. The evidence splits on exactly that line.

As a group, weak ties win. [[bakshy-2012-social-networks-diffusion]], a field experiment on 253 million Facebook users, found that weak ties carried most of the novel links people shared. [[gee-2017-strong-ties-job-finding]] found most job matches ran through weak ties. The reason is count. People have far more weak ties than strong ones.

Tie for tie, strong ties win. The same Bakshy experiment found each strong tie more influential. Both Gee studies found a single strong tie more valuable, and [[gee-2017-paradox-weak-ties]] found that in all 55 countries studied. The two Gee papers share a team and a platform, so they count once. [[aral-2011-diversity-bandwidth]] gives the mechanism: little flows over a weak bridge.

The only causal test of jobs is [[rajkumar-2022-weak-ties-causal]]: randomized experiments on more than 20 million LinkedIn members. Weaker ties raised job moves up to a point, then returns fell. Counted by shared contacts, moderately weak ties did best. Counted by how often people interact, the weakest did best. In less digital industries, strong ties did better. It is one platform and one algorithm, and no preregistration is stated in its abstract.

[[granovetter-1973-weak-ties]] is theory. [[kim-2023-weak-ties-review]] is a narrative review that raises two challenges: whether weak ties really are bridges, and whether they pass information well enough for bridging to pay. It finds limits and remaining promise, not a refutation.

Solid needs a replication, a meta-analysis or a large preregistered study of the result on jobs or novelty. None is in the library (searched: library grep for weak tie, 2026-12-27). One repeat of another study touches the point. [[dodds-2003-global-social-search]] reran the small-world search by e-mail with more than 60,000 people, and the chains that arrived ran mainly through ties of intermediate to weak strength. That is about routing a message to a stranger, not about jobs or news, so it is in neither list.

New search, 2026-12-13. No replication of the LinkedIn experiment, no meta-analysis and no large preregistered study was found, so no narrow version reaches solid. Three notes were added, all read as abstracts. [[park-2018-long-range-ties]] finds long-range ties nearly as strong as embedded ones in 11 networks of phone and Twitter users; it tests neither jobs nor novelty of information (note, Key findings; Replication and critique). [[jahani-2023-long-ties-prosperity]] finds that stronger long ties go with better economic outcomes on Facebook; it is correlational. Both say the useful property is bridging, not weakness. [[greenberg-2016-weak-ties-mba-job-search]] is mixed: network offers paid 16 to 17% less than offers from formal search, but offers through weak ties were accepted more often. The per-tie reading weakens further. The grade stays contested. Jahani is listed as opposing, because extra strength went with better outcomes. Greenberg is listed as supporting, because its authors read the acceptance result as support for the information account; on pay it gives no support.

Independent lines. Supporting: Granovetter's theory and three studies with data, by three teams. Opposing: five, with the two Gee papers as one. Two authors stand on both sides: Sinan Aral, of the LinkedIn experiment and of the 2011 paper, and Roberto Fernandez, of the MBA study and of the 2023 review.

## What would change the grade

Up to solid, for the narrow claim "weak ties as a group carry most novel information and job leads":
- An independent replication of the LinkedIn result on another platform or in registry data, with random or quasi-random variation in tie strength.
- A meta-analysis of job-finding studies that reports aggregate and per-tie effects separately.

The per-tie reading would move toward dead if:
- A second causal study again finds a strong tie beats a weak tie one for one.
- New work confirms that bridging ties are often strong, as [[park-2018-long-range-ties]] reports.

The grade would stay contested if a replication finds the inverted U but with a different peak. The shape would then be real and the popular sentence still too simple.
