# HANDOFF: state of the build after phases 0 to 7

Written 2026-12-19 by the orchestrator at the end of the session that closed phases 4, 5 and 7. Phase 8 (synthesis, final `mind/` pass, full-repo red-team) has not been started. Read this file, then `PROGRESS.md`, `DECISIONS.md` and `CLAUDE.md`.

## 1. Gate status

| phase | gate | status | red-team |
|---|---|---|---|
| 0 scaffold | validator clean on full skeleton | passed 2026-12-13 | none required |
| 1 library | every seed source verified or marked unverifiable | passed 2026-12-13 (85 of 85 seed notes) | covered by the gate 3 red-team |
| 2 ledger | every seed claim graded, grade changes logged | passed 2026-12-13 (70 claims, now 80) | covered by the gate 3 red-team |
| 3 map | 80 verified cards, 8+ per branch | passed 2026-12-13 (136 cards) | 225 files (27 cards, 16 claims, 182 sources): 10 failed, 4.4%; all fixed |
| 4 cases | 40 verified cases, every mechanism linked | passed 2026-12-13 (40 cases, case procedure version 2) | round 1: 2 of 8 failed (gate reopened); round 2 (`random.seed(20261214)`): 0 of 8 failed, 29 mechanical fixes |
| 5 frontier | 60 verified frontier studies; review passes red-team | @@GATE5@@ | @@GATE5RT@@ |
| 6 models and methods | tests pass; each simulation documents one result | passed 2026-12-13 | none required |
| 7 applications and exams | every row traces to verified cards; 100 questions | passed 2026-12-13 | `random.seed(20261218)`, 38 of 190 units: 0 failed, 8 mechanical fixes |
| 8 synthesis | full red-team, validator clean, README stats accurate | **not started** | |

## 2. Counts by type and status

@@STATS@@

Simulations and exam questions read 0 verified because `tools/stats.py` takes status from per-item frontmatter that these items do not carry. All five exam files carry `status: verified` (skeptic-signed in phase 7). The simulation folders have no status field; their review is recorded under gate 6 in `PROGRESS.md`. Fix the counter in phase 8 (weak spot W1).

## 3. Red-team fail rates, every round

| gate | round | seed | sample | fails | rate | result |
|---|---|---|---|---|---|---|
| 3 (covers 1-3) | 1 | earlier session | 225 files | 10 | 4.4% | passed; all fixed in place |
| 4 | 1 | earlier session | 8 cases | 2 | 25% | failed; procedure rewritten (case procedure version 2), all 40 cases re-audited |
| 4 | 2 | 20261214 | 8 cases | 0 | 0% | passed |
| 5 | 1 | 20261216 | 18 units (review.md, 7 frontier files, 10 cited notes) | 2 | 11% | failed; reopen |
| 5 | reopen re-audit | none (all) | 4 first-session frontier files + crowd-safety theme | 5 | 100% | all reworked and re-verified |
| 5 | reopen sweep | none (all) | 26 remaining frontier files | 26 at first audit; 3 after one fix loop | | all 26 re-verified after a second targeted loop |
| 5 | 2 | 20261217 | 18 units (review.md, 7 frontier files, 10 cited notes) | 2 (ashery-2025, kakhbod-2023) | 11% | failed; both fixed, citing files corrected and rechecked |
| 5 | 3 | 20261219 | 18 units (review.md, 7 frontier files, 10 cited notes) | 2 (hypothesis-hostile-content-dose, lu-2023) | 11% | failed; both fixed; critique-and-revision scan ordered |
| 5 | critique-and-revision scan | none (all) | 190 frontier-2020s notes cited in review.md | 14 notes with a missed later item | 7% | all 14 fixed and re-signed; 13 citing cards, theme files and cases corrected and rechecked |
| 5 | 4 | 20261220 | 18 units (review.md, 7 frontier files, 10 cited notes) | 3 | 17% | failed (review.md section 4 Unknown, superspreader hypothesis, allcott-2024); all fixed |
| 5 | cross-file absence check | n/a | 203 absence statements paired with studies recorded in other files, plus 21 library-scoped lines | 10 statements fixed in all | 6 of about 100 live paired statements (6%) | all fixed and rechecked |
| 5 | 5 | 20261221 | 18 units | 3 | 17% | failed (review.md sections 2 and 6 Unknown, generative-AI theme, feeds theme); part B 0 fails |
| 5 | absence triage | none (all) | 81 real absence statements in review.md and the six theme files | 24 (3 round-5 repeats, 21 new; 5 contradicted, 16 too wide) | 30% | all routed for fixing |
| 5 | 2026-12-19 rechecks of the round-5 fix loop | none (all) | 25 draft files, then second keys | 2 files failed a recheck (significance-quest card, ai-persuasion card); 1 case reopened (SVB, false absence claim); 1 new note failed twice (fed-oig-2023); 1 claim countersign withheld | | all fixed and re-signed |
| 5 | 6 | 20261222 | 18 units | 4 (review.md section 2 Unknown, tic-wave hypothesis, fresh-falsehood hypothesis, chen-2023) | 22% | failed; class sweeps ordered (unread open full texts; wording against abstracts) |
@@LATERROUNDS@@
| 7 | 1 | 20261218 | 38 of 190 units | 0 | 0% | passed |

Lesson for phase 8: first-pass reviews were lenient. Every frontier file signed in the first pass failed a from-scratch audit against the stricter bar (missed direct tests, windows outside the hypothesis sentence, no power statement, no search record). Budget for from-scratch audits, not samples, where a file was signed quickly.

## 4. Known weak spots and provisional items

Tools
- W1. `tools/stats.py` counts `simulations/forecast_scoring.py` as a simulation (4 against 3) and reports 0 verified for simulations and exam questions.
- W2. The validator does not flag duplicate YAML keys. A one-off scan on 2026-12-14 found none; add the check.

Ledger
- W3. No ledger claim on consistent-minority influence; no ledger claim on dual-process theory (card review asked for both).
- W4. Candidate new ledger claim: the narrow switch-off null (moving from a ranked to a time-ordered feed for 7 weeks to 3 months does not change affective polarization). The skeptic ruled it solid inside `frontier/frontier-feeds-and-polarization.md` (Gauthier 2026 plus guess-2023, no author overlap); the ledger does not yet carry it.
- W5. `exchange-after-first-estimates-helps` was downgraded solid to contested: gurcay-2015 measures an individual-level gain, and gurcay-2015 and mellers-2014 share a lab (independence group tetlock-forecasting).
- W6. The `reddit-gamestop` independence group may under-count shared data across retail-investor notes.

Library: sources not fully read (cite only for what the opened part shows)
- W7. sun-2023: the BMJ correction (doi 10.1136/bmj.r2427) could not be opened (403 or bot check).
- W8. bhargavan-2026 has no abstract on any index.
- W9. khiani-2026-correlated-minds-prereg: results not yet posted; recheck in early 2027.
- W10. Proulx and Sime 1991: a percentage in the note does not match its own table; flagged, not resolved.
- W11. stott-2025 full text unread (bot check; a bypass was refused and must not be attempted).
- W12. The Korean Crowd Safety Act text is an unofficial English rendering; the Presidential Decree is unread. Needs a Korean-reading reviewer.
- W13. Unopened parts: Aslett 2023 SI control rates; bergeron-boutin S86-S87; Garz full text; Gauthier Supplementary Table 2.16; Iida full text (bot check); Mitts, Reuning and Alsharawy (abstracts only); the Qeios review of Prollochs.
- W14. chowhan-2026: its SMS-alert and marshal claims do not match its cited sources. Never cite Chowhan for those.
- W15. mosleh-2024 is a withdrawn preprint. Never cite it as support.
- W16. stein-2023: two reported cell pairs on p. 5 do not match their own effect sizes; check the OSF data (osf.io/p5byq).
- W17. brady-2026: the SI section 8.2 share-scale reading is the skeptic's own reconciliation, labelled as such in the note.

Map and frontier
- W18. Emotion and virality cards should treat prollochs-2021 as evidence of audience reaction (replies are scored), not of message wording.
- W19. `frontier/frontier-feeds-and-polarization.md`: only its edge Unknown bullet was updated for brady-2026. The study also reports ranking raising perceived partisan animosity and a shift in prescriptive norms; recheck the theme's other items and the pluralistic-ignorance and descriptive-and-injunctive-norms cards.
- W20. A risk-compensation (Peltzman) card is missing; liang-2023 and the post-vaccine adherence literature need one.
- W21. The misinformation-spread card's Claim line reads more strongly than the covid-infodemic case summary (optional fix).
- W22. `frontier/review.md` needed 33 fixes in red-team round 1; it is the most edited file in phase 5 and the first place to re-audit.

- W23. `map/7-media-digital-crowds/ai/synthetic-consensus.md` cites none of the four LLM-population notes (ashery-2025, barrie-2025, passaro-2026, mehdizadeh-2026), though each lists the card as dependent. Either add one bounded line under Mechanism step 7 and detection (machine populations tipped at 2% to 67% by model; hub placement needed the smallest share; leakage caveat; context, not support; grade stays hypothesis), or remove the card from those notes' dependent lists.
- W24. kakhbod-2023-finfluencers: both full texts (2023 SFI and 2025 CEPR) unread (403). If the 2025 full text relates follower growth to tone and skill, `frontier/hypothesis-finfluencer-audience-ignores-accuracy.md` is no longer untested and must be rechecked.
- W25. Shared-author overlaps a single `independence_group` field cannot hold. centola-2018 (centola-lab) shares Baronchelli with the baronchelli-naming-game notes (ashery-2025, iacopini-2022, passaro-2026); lucchini-2022 (reddit-gamestop-shared-authors) shares Aiello and Baronchelli with them. These pairs must never count as independent. They are handled by hand today: committed-minorities-flip-conventions counts 4 group labels but 3 independent units. Phase 8 should give the validator or stats tool a way to record a second overlap (for example a `shares_authors_with:` list) and count independent units, not labels.
- W26. Source notes miss later revisions and replies. Rounds 2 and 3 of gate 5 each failed on this class (a published reply, a working-paper revision, a companion trial, a methods critique). A scan of the 190 notes cited in `frontier/review.md` found 14 more (about 7%). The roughly 980 library notes outside that set have not been scanned; expect a similar rate. Phase 8 audits should re-run a cites: search, a Crossref update-to check and a version check on every note they sample; the scan script pattern is described in DECISIONS.md (2026-12-14).

- W27. Twin sentences drift. Round 4 and the cross-file absence check found that a correction made in one file often does not reach the same claim in another file (review.md mirrors the theme files; cards, cases and ledger claims restate source notes). In this session about 10 of roughly 100 live absence statements, and the allcott-2024 scope in 5 files, had to be fixed this way. Phase 8 needs a tool that lists, for each source slug and each frontier item, every file that restates it, so a fix can be carried to all of them. The TF-IDF pairing script used here is described in DECISIONS.md (2026-12-14).
- W28. `frontier/hypothesis-forum-fame-dilutes-signal.md` is posed so that it is not testable today: the library's own evidence puts the average established author's signal near zero or below, so the test needs a 0.40% pre-surge signal floor and 25 times the original post counts, and no archive in the library is known to reach those counts. A true claim is still refuted in up to about 8% of runs at full dilution and about 45% under half-size gaps; the file states both. Treat it as a design on paper until an archive is found.
- W29. Studies recorded only by DOI in Searched lists (no note) number about 300 across frontier/. They cannot be cited as support, and several turned out to bear on Unknowns elsewhere. Phase 8 should note the ones that keep recurring.

Found in the 2026-12-19 rechecks
- W30. Abstract-to-full-text drift. When the librarian extends a note from the abstract to the full text, statements in cards, cases, claims and frontier files that were written from the abstract go stale. Six notes were extended on 2026-12-19 (cipriani-2024, kelly-2025, wolfowicz-2021, kirk-2025, hackenburg-2026, thomas-2023) and each needed fixes in two to ten citing files. Any phase 8 note extension must be followed by a grep of every citer.
- W31. Notes still read from the abstract or record only, where a full text exists: guess-2023, cookson-2026, allcott-2020, mccabe-2024, walter-2019-continued-influence-meta. Cite them only for what the abstract states.
- W32. walter-2019-continued-influence-meta: the accepted manuscript was not read. The repository and publisher pages return a bot challenge, and a web-archive fetch was refused by the session's permission system. Neither may be worked around. The note makes no statement about outcome timing or the comparison group.
- W33. PDF absence claims are fragile. Three slips in this session came from PDF search: a phrase broken across a line, scanned pages with no text layer (Inspector General report pp. 48-51), and hyphenated line ends. Rule now in the skeptic briefs: search with line breaks removed, then with spaces and hyphens removed; count text per page and read any near-empty page by eye.
- W34. Skeptic in-place fixes that add or change substance need a second key. Second keys on 2026-12-19 caught a false absence claim (SVB case), a false "measured once" sentence (ai-persuasion card) and wrong independence lines (ledger claim). Mechanical cuts do not need one.
- W35. `cases/markets/silicon-valley-bank-run-2023.md` was reopened twice in this session. Still open in it: the SEC 8-K was not opened, so the 21 against 24 billion dollar securities-sale figures are attributed to their reports and not resolved; one locator is loose (the 85 percent two-day share is cited "(pp. 4, 24)" but is on printed p. 4 only; same in the federal-reserve-2023-svb-review note).
- W36. Independence overlaps across the Rand and Hackenburg persuasion groups (costello-2024, lin-2025, hackenburg-2025-levers, hackenburg-2026, the Liu preprint: shared authors Hewitt and Tappin). The single `independence_group` field cannot hold a second overlap; the ledger claim llms-persuade-as-well-as-humans counts groups by hand (supporting: 6 notes in 4 groups; opposing: 4 notes in 3 groups). Same remedy as W25.
- W37. hackenburg-2026 is typed `primary-study` although it is a very large preregistered design; the choice follows a convention recorded in DECISIONS.md (2026-12-19). Revisit when the `solid` rule is next applied to AI persuasion.
- W38. `cases/digital/meta-election-studies-2020.md` (about line 134) names allcott-2020 as the deactivation evidence without the Asimovic trials that the feeds theme file now cites beside it.
- W39. `map/` significance-quest card: the da-silva-2023 obsessive-passion measure is not yet explained in the card (librarian request open).
- W40. Outside studies named by skeptics during the rechecks have no notes: Ludwig 2025, Bowles 2025, Jarvis 2024 (CoMix), Arouch 2026, Zhong and Zhang 2025, Pi and Hunter 2026, a 2026 systematic review, a JAMA Network Open 2026 paper, Buntain 2023. They were left as librarian requests on purpose: each new note creates drift (W30) and the gate needed a stable base. Several bear on Unknown bullets in `frontier/review.md`; add them first in phase 8 and recheck those bullets.
- W41. A librarian edit drops a note to draft. Files verified earlier the same day can then cite a draft note until the skeptic re-signs it. A script check at handoff found none left; phase 8 should run the same check after every librarian batch.
- W42. "Cards that depend on it" in source notes is free text in 1,025 of 1,184 notes (no wikilink). Most were written before the cards existed and name planned cards, some of which were never written (example: chan-2017-debunking-meta lists "Misinformation" and "Prebunking", but only the debunking card cites it). The section is not evidence of anything. Phase 8 should regenerate it from the map with a tool (grep each note's slug across `map/`), not by hand.
- W43. The two debunking meta-analyses (chan-2017, walter-2019) share no author, but Walter and Tukachinsky cite Chan, and six works appear in both reference lists. Whether the two pools share primary studies is not known. The debunking card's `solid` grade rests on these two; it says "different authors" and no longer "different methods". `frontier/frontier-misinformation-and-correction.md` (about line 160) and `frontier/review.md` (about line 605) call them independent meta-analyses, which holds under the repo's definition (different first authors and labs) but does not state the unknown overlap.
- W44. Unsupported detail words in older notes. The Walter note carried "minutes after the correction" and the Chan and Johnson notes carried "fictional reports" with no opened source behind either word. A check of four other "minutes after" statements found one unsupported (amsalem-2020, cut), one supported only by an unread full text (hartgerink-2015, locator added) and one partly supported (companion-bots card, narrowed). Notes written from an abstract in phases 1 to 3 can carry design details from background knowledge. Phase 8 audits should ask of every design detail: which opened page says this.
- W45. Wording close to the abstract. A scripted check on 2026-12-19 compared the 288 frontier-cited notes that have an OpenAlex abstract with that abstract: 77 notes (27%) shared at least one run of 7 or more words (115 runs; quotes, titles and number strings excluded). Those were reworded and re-signed. The other notes in the library (about 810, and the 84 frontier-cited notes with no DOI or no abstract on OpenAlex) were NOT scanned; expect a similar rate. Phase 8 should run the same check on every note before the full-repo red-team. The method is in DECISIONS.md (2026-12-19) and @@WORDINGSCRIPT@@.
- W46. Notes written from the abstract can hide a direct test. Round 6 failed two hypothesis files because the open full text of a source they already cited held data that tests the claim. A sweep then read the open full texts behind the tested sections of all hypothesis files (48 notes). Not swept: abstract-only notes with open full texts cited elsewhere in `frontier/` (about 105 more), and all such notes cited only from cards, claims and cases. A headline figure in an abstract can also differ from the Results (hartgerink-2015: abstract d above 1.4, Results -1.36).
- W47. Small unsupported lines found on 2026-12-19 and not fixed: amsalem-2020 says a limit was "first shown" by Chong and Druckman (no opened page states priority); the first Thesis sentence of chong-2007-framing-competitive-democracies ("most framing experiments show one frame") is not in its abstract, and the framing-effects card's "single frame" rests on it; the de-freitas note's "right after use" is the note's wording (the abstract says momentary reductions after use); chan-2017 calls the Walter residue "much smaller" while comparing d with r unconverted.

## 5. Open librarian requests

None is blocking. Each phase 8 agent that touches a listed file should clear the requests on that file first.

### 5a. From the phase 5 frontier work

@@P5REQS@@

### 5b. From the case audits (205 requests across 40 cases)

@@CASEREQS@@

## 6. Exact first steps for phase 8

1. Read this file, `CLAUDE.md`, `PROGRESS.md` (Next action) and `DECISIONS.md`. Run `python3 tools/validate.py` (expect 0 errors) and `python3 -m pytest simulations -q` (expect all pass) to confirm the starting state.
2. Fix the tools first (W1, W2), so counts and checks are honest before any synthesis claims rest on them.
3. Clear the ledger gaps (W3, W4): the skeptic drafts the claims, the librarian countersigns.
4. Write `synthesis/unified-model.md` (theorist): one model that links the 8 branches, built only from verified cards with their grades shown, the cases that test each link, and the frontier review's Shown, Suspected and Unknown bins. Every link cites `[[card-slug]]` and carries its grade.
5. Final `mind/` pass (theorist): bring the 00-08 reasoning files and the 12 playbooks into line with the phase 4 case procedure, the phase 5 review and the synthesis.
6. Full-repo red-team (skeptic): draw a seeded 20% sample across every type (cards, claims, sources, cases, frontier, applications, exams, mind, synthesis), re-audit from scratch, gate at 10% or fewer fails, all fixed. Start with `frontier/review.md` (W22) and the files listed in section 4.
7. Run `python3 tools/build_index.py`, `python3 tools/validate.py`, `python3 tools/stats.py`; update README stats and `PROGRESS.md`; commit and push.
