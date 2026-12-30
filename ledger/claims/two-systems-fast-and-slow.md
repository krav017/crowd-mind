---
id: two-systems-fast-and-slow
type: claim
claim: "The mind runs on two systems: a fast, automatic one that produces errors and a slow, deliberate one that corrects them"
grade: contested
supporting: [evans-2013-dual-process-theories, kahneman-2011-thinking-fast-slow, finucane-2000-affect-heuristic]
opposing: [melnikoff-2018-mythical-number-two, bouwmeester-2017-rrr-time-pressure-cooperation]
status: verified
author_agent: skeptic
reviewer_agent: librarian
last_checked: 2026-12-30
librarian_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 read. Each changed sentence against the finucane-2000, efendic-2022, kahneman-2017, carpenter-2014, bouwmeester-2017, melnikoff-2018 and evans-2013 notes. Library grep: 12 notes, as the claim says. Units: 3 for (one empirical), 2 against (one large preregistered); contested stands. Carryback at score 3 read. wording_check --offline --cross: 0 prose hits.", verdict: minor, fixes: ["'the same note' had come to point at the efendic note; the bouwmeester-2017 note is now named"]}
librarian_countersign_p8: {date: 2026-12-26, checked: "New claim, full check from scratch; every sentence read against its note. kahneman-2011 note: a book, not opened, with the caution that many treat the two-system split as a metaphor: match. evans-2013 note: theoretical review with no new data, default-interventionist model, two defining features (working memory and hypothetical thinking), long lists of paired traits dropped, support from cognitive science claimed with no study or number in the abstract: match. melnikoff-2018 note: opinion article with no new data, four features as separate dimensions that do not align, the two-type split never tested directly, four published comments listed on PubMed and not opened: match. bouwmeester-2017 note: 21 preregistered replications, -0.37 percentage points against 8.6 on the original data, 65.9% under time pressure missed the limit, 10.37 points among compliers read as selection, one manipulation in one game; the 2016 meta-analysis by the original author (67 studies, 17.3% more pure cooperation) is recorded there, predates the report and has no note: match. Absence line (nothing in the library tests the slim two-type version directly) re-checked by grep for dual-process, System 1, two systems, time pressure, cognitive load and working memory load: no further test found. Lists: 4 slugs exist, all verified true. Listing the book as supporting is fair as the popular statement, and the body says it is not evidence. Units: supporting 2 with no strong type, opposing 2 with one large preregistered study. Grade contested follows: not solid because no supporting source is a test, not dead because the critique is argument and one prediction failed. One history row, 2026-12-20, with its reason. The tests under What would change the grade are real and checkable. wording_check offline cross: 0 prose hits.", verdict: pass}
grade_history:
  - {date: 2026-12-20, grade: contested, reason: "first grading, phase 8 ledger gap W3: support is a theory review and a popular book, neither an empirical test; a theoretical critique rejects the trait-bundle form; one large preregistered replication found no causal effect for one derived prediction; the slim two-type version has no direct test for or against it in the library"}
skeptic_fix_p8:
  date: 2026-12-20
  agent: skeptic
  task: 'new claim for HANDOFF W3; the review of map/5-judgment-uncertainty/heuristics-prospect/dual-process-thinking.md asked for it'
  opened:
  - 'Notes read in full: evans-2013-dual-process-theories, kahneman-2011-thinking-fast-slow, melnikoff-2018-mythical-number-two, bouwmeester-2017-rrr-time-pressure-cooperation. All verified true.'
  - 'https://api.crossref.org/works/10.1177/1745691612460685 (200): abstract; five lines of criticism answered; default-interventionist model; two defining features; no data; no update record.'
  - 'https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&rettype=abstract&retmode=text&id=29571664 (200): abstract; four published comments listed; none opened.'
  - 'https://api.crossref.org/works/10.1177/1745691617693624 (200): abstract; 21 preregistered replications; -0.37 against 8.6 percentage points; 65.9% and 7.5% non-compliance; 10.37 against 15.31 among compliers; no update record.'
  searched: 'library grep for dual-process, dual process, System 1, Type 1, two systems and intuition: 12 notes; the four listed are the only ones that state, defend, attack or test the theory. python3 tools/twins.py --slug for evans-2013, melnikoff-2018 and bouwmeester-2017: no retraction or failed replication of the replication report recorded.'
  lists: 'kahneman-2011 is listed as supporting because it is the popular statement; its note says the book is not evidence by itself.'
  grade_decision: 'contested. Not solid: no supporting source is a test. Not dead: the slim version is defended and untested here, and the critique is argument, with its four published replies unread.'
carryback_p8: {date: 2026-12-27, added: [finucane-2000-affect-heuristic, efendic-2022-affect-heuristic-replication, kahneman-2017-priming-comment, carpenter-2014-elm-argument-quality-meta], thin_lines_changed: 4}
redteam_fix_r2: {date: 2026-12-30, changed: "the 2018 critique is described only as far as its abstract goes, and the published exchange is counted as three comments and a rejoinder, with what PubMed shows of each"}
librarian_redteam_r2: {date: 2026-12-30, checked: "The critique paragraph against the PubMed abstract of 29571664 and the records 29571662, 29571665, 29937320 (comments) and 29937319 (rejoinder) re-opened: three comments and one rejoinder, all 2018, only the Chater one with an abstract; four Pennycook co-authors, with Evans and Stanovich. Lines 59 and 64 agree with it. Grade contested holds", verdict: pass}
---
## Why this grade

The popular claim bundles three statements.

1. Mental processes come in two kinds.
2. Each kind has a fixed set of traits. Fast goes with automatic, unconscious and error-prone. Slow goes with controlled, conscious and correct.
3. Hurry and load push people onto the fast kind, with predictable effects on what they do.

The card is [[dual-process-thinking]] (contested).

Support is mostly theory and narrative, with one test of one prediction. [[kahneman-2011-thinking-fast-slow]] is the popular statement. It is a book, and it was not opened. Its note says many researchers treat the two-system split as a metaphor, not a tested mechanism (note, Replication and critique). Its author later conceded that the priming chapter leaned on underpowered studies ([[kahneman-2017-priming-comment]]). [[evans-2013-dual-process-theories]] is the careful defence. It is a theoretical review with no new data. It defends a slimmer version of statement 1: quick autonomous processes supply a default answer, and slower reasoning sometimes steps in. Two features define the slower kind, heavy use of working memory and hypothetical thinking. The long lists of paired traits are dropped as defining features. The authors say recent cognitive science supports the two-type distinction; the abstract names no study and gives no numbers (note, Key findings). So the best defence on record gives up statement 2.

Against. [[melnikoff-2018-mythical-number-two]] is an opinion article with no new data. It targets the pairing of each type with a fixed setting on four features: intention, control, awareness and efficiency. It argues that this scheme lacks empirical support, conflicts with established findings and is incoherent, and that the split into two types has never been tested (note, Thesis; Key findings; abstract only, which names no finding). It hits statement 2 hardest and the slim version less. PubMed lists three published comments on it and a rejoinder by the authors, all from 2018; no body was opened. The short abstract of one, by Chater, calls the critique powerful and says the distinction may still serve public policy. Another is by Pennycook with four colleagues, among them Evans and Stanovich, who wrote the 2013 defence. PubMed gives no abstract for it or for the rejoinder, so what they argue is not stated here (note, Replication and critique). A 2023 critique by De Neys does reach the slim version. As the evans-2013 note records it, fast processes can also produce the answers credited to slow reasoning, and what triggers the switch is poorly specified. It has no note of its own and carries no weight here.

[[bouwmeester-2017-rrr-time-pressure-cooperation]] is the one strong design in the lists, and it tests statement 3 for one behaviour. It pools 21 preregistered replications of a study in which people forced to decide fast gave more to a group project than people forced to wait. In the planned analysis of everyone assigned, contributions differed by -0.37 percentage points, against 8.6 points for the same calculation on the original data. 65.9% of those under time pressure missed the limit. Among those who complied, the gap was 10.37 points, which the authors read as selection and not as an effect of time pressure (note, Key findings). It covers one manipulation in one game. It does not test the theory as a whole. One held test of statement 3 points the other way. In Study 1 of [[finucane-2000-affect-heuristic]], time pressure made the inverse link between judged risk and judged benefit stronger, as reliance on the fast kind predicts. The abstract gives no sample size, and the note says the design has the same compliance problem. The independent replication, [[efendic-2022-affect-heuristic-replication]], repeated Study 2 and not this one. On the giving task itself, a 2016 meta-analysis by the original author disagrees with the replications: 67 studies and 17.3% more pure cooperation when intuition was promoted (recorded in the bouwmeester-2017 note, Replication and critique). It predates the replication report, is not independent of the original study and has no note, so it is not counted.

Why not solid. One supporting source is an empirical test: a single study of one kind of judgment, with no held replication. The only source of replication grade in the lists is on the opposing side.

Why not dead. The slim two-type version is defended, and nothing in the library tests it directly, for or against (searched: library grep 2026-12-27 for dual-process, dual process, System 1, Type 1, two systems and intuition; 12 notes, of which four state, defend, attack or test the theory, one is the time-pressure study above and one pools a relative). The critique is an argument, not a failed test. The failed prediction is one of two tested here, each in one task. A claim limited to statement 2, the fixed trait bundle, would have no supporting source in the library and would be a candidate for dead.

Neighbours. The book's priming chapter is graded on its own: [[behavioural-priming]] (dead). The persuasion version of two routes has its own card, [[elaboration-likelihood-model]]. Its prediction has pooled support: across 134 cases the gap between strong and weak arguments was wider under effortful processing, though stronger inductions did not give larger effects ([[carpenter-2014-elm-argument-quality-meta]]). That meta-analysis does not test a fast default being overridden, so it is in neither list.

## What would change the grade

Up to solid, for the slim version only ("slower reasoning that loads working memory sometimes overrides a fast default answer"):
- Source notes for direct tests: preregistered experiments in which a working-memory load lowers the rate of overriding a default answer, repeated by an independent lab, or a meta-analysis of such tests.

Down to dead, for the popular version:
- A direct test across many tasks showing that speed, control, awareness and effort do not cluster into two groups, together with a reading of the three published comments and the authors' rejoinder that finds no answer to it.
- A second large preregistered test of another flagship prediction of statement 3 that also fails.

Split, not granted today: "time pressure makes people more cooperative" would be graded on the replication report against the 2016 meta-analysis, which needs a note first.

Needed in the library: notes for the three comments on the 2018 critique and its authors' rejoinder, for the 2016 meta-analysis, and for the 2023 critique named in the evans-2013 note (De Neys, doi 10.1017/S0140525X2200142X).
