# HANDOFF: state of the build after phases 0 to 7

Written 2026-12-19 and completed 2026-12-20 by the orchestrator. Phases 4 and 7 passed their gates; gate 5 was closed on 2026-12-20 by owner decision with residual defects after its final red-team round (round 7) failed 4 of 30 units (13.3%). Phase 8 (synthesis, final `mind/` pass, full-repo red-team) has not been started. Read this file, then `PROGRESS.md`, `DECISIONS.md` and `CLAUDE.md`.

## 1. Gate status

| phase | gate | status | red-team |
|---|---|---|---|
| 0 scaffold | validator clean on full skeleton | passed 2026-12-13 | none required |
| 1 library | every seed source verified or marked unverifiable | passed 2026-12-13 (85 of 85 seed notes) | covered by the gate 3 red-team |
| 2 ledger | every seed claim graded, grade changes logged | passed 2026-12-13 (70 claims, now 80) | covered by the gate 3 red-team |
| 3 map | 80 verified cards, 8+ per branch | passed 2026-12-13 (136 cards) | 225 files (27 cards, 16 claims, 182 sources): 10 failed, 4.4%; all fixed |
| 4 cases | 40 verified cases, every mechanism linked | passed 2026-12-13 (40 cases, case procedure version 2) | round 1: 2 of 8 failed (gate reopened); round 2 (`random.seed(20261214)`): 0 of 8 failed, 29 mechanical fixes |
| 5 frontier | 60 verified frontier studies; review passes red-team | **closed 2026-12-20 by owner decision with residual defects** (452 frontier-2020s notes, 32 frontier files and `frontier/review.md` verified; the 10% red-team bar was never met) | 7 rounds, fail rates 11%, 11%, 11%, 17%, 17%, 22%, 13.3% (round 7: 4 of 30); every failed unit fixed; see section 3 and W48 to W57 |
| 6 models and methods | tests pass; each simulation documents one result | passed 2026-12-13 | none required |
| 7 applications and exams | every row traces to verified cards; 100 questions | passed 2026-12-13 | `random.seed(20261218)`, 38 of 190 units: 0 failed, 8 mechanical fixes |
| 8 synthesis | full red-team, validator clean, README stats accurate | **not started** | |

## 2. Counts by type and status

| type | total | draft | reviewed | verified | target |
|---|---|---|---|---|---|
| model-card | 136 | 0 | 0 | 136 | 80 |
| source-note (core-50 + bench) | 735 | 0 | 0 | 735 | 66 |
| source-note (frontier-2020s) | 452 | 0 | 0 | 452 | 60 |
| claim | 80 | 0 | 0 | 80 | 60 |
| case | 40 | 0 | 0 | 40 | 40 |
| playbook | 12 | 0 | 0 | 12 | 12 |
| simulation | 4 | 0 | 0 | 0 | 3 |
| exam question | 100 | 0 | 0 | 0 | 100 |
| synthesis | 0 | 0 | 0 | 0 | 1 |

source-note (core-50 + bench): 735 with the source itself confirmed (`verified: true`).

source-note (frontier-2020s): 452 with the source itself confirmed (`verified: true`).

Cards per branch: 1: 17, 2: 19, 3: 18, 4: 18, 5: 12, 6: 18, 7: 20, 8: 14
Claim grades: contested: 52, dead: 14, hypothesis: 6, solid: 8
Forecasts: 12 logged, 0 resolved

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
| 5 | full-text sweeps g1 to g4 (after round 6) | none (all) | the open full texts behind the tested sections of 19 hypothesis files | 0 fatal; material findings in every file (g1 9, g2 6, g3 8, g4 7; 30 in all) | | all fixed in existing notes and files, skeptic-rechecked, ledger changes librarian-countersigned; g4 run as report only under the owner's scope freeze |
| 5 | yang-2024 twin chain | n/a | 8 files citing yang-2024 | 7 files drifted from one misread phrase ("mostly news-based"); the opened PDF says all 293 incidents are news-coded | | all 7 reversed from the opened page and re-signed (DECISIONS 2026-12-20) |
| 5 | 7 (final) | 20261223 | 30 units (review.md, 12 frontier files, 17 cited notes) | 4 (generative-AI theme, kim-2025, bail-2020, katsagounos-2021) | 13.3% | failed against the 10% bar; all 4 fixed with their twins and rechecked; gate closed by owner decision with residual defects; no round 8 |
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
- W45. Wording close to the abstract. A scripted check on 2026-12-19 compared the 288 frontier-cited notes that have an OpenAlex abstract with that abstract: 77 notes (27%) shared at least one run of 7 or more words (115 runs; quotes, titles and number strings excluded). Those were reworded and re-signed. The other notes in the library (about 810, and the 84 frontier-cited notes with no DOI or no abstract on OpenAlex) were NOT scanned; expect a similar rate. Phase 8 should run the same check on every note before the full-repo red-team. The method is in DECISIONS.md (2026-12-19) and below. The script was a one-off in the session scratchpad and was not committed, so phase 8 should rewrite it as `tools/wording_check.py`. It works in five steps:
   1. Fetch the note's OpenAlex record by DOI.
   2. Rebuild the abstract from `abstract_inverted_index` by placing each word at its positions.
   3. Lower-case both texts and split them into tokens of letters and digits.
   4. Remove quoted spans from the note.
   5. Report every run of 7 or more consecutive tokens shared with the abstract. Runs that are only a title or a string of numbers are exempt.

  Round 7 also tested at 6 words. Some 6-word runs remain in bench notes; most are names, dates and counts.
- W46. Notes written from the abstract can hide a direct test. Round 6 failed two hypothesis files because the open full text of a source they already cited held data that tests the claim. A sweep then read the open full texts behind the tested sections of all hypothesis files (48 notes). Not swept: abstract-only notes with open full texts cited elsewhere in `frontier/` (about 105 more), and all such notes cited only from cards, claims and cases. A headline figure in an abstract can also differ from the Results (hartgerink-2015: abstract d above 1.4, Results -1.36).
- W47. Small unsupported lines found on 2026-12-19 and not fixed: amsalem-2020 says a limit was "first shown" by Chong and Druckman (no opened page states priority); the first Thesis sentence of chong-2007-framing-competitive-democracies ("most framing experiments show one frame") is not in its abstract, and the framing-effects card's "single frame" rests on it; the de-freitas note's "right after use" is the note's wording (the abstract says momentary reductions after use); chan-2017 calls the Walter residue "much smaller" while comparing d with r unconverted.

**Gate 5 residual defects (closed by owner decision, 2026-12-20)**

Gate 5 closed without meeting the brief's 10% bar. The measured fail rates were:
- round 1: 2 fails in 18 units, 11% (both fails turned up in the first 8 units audited);
- round 2: 2 of 18, 11%;
- round 3: 2 of 18, 11%;
- round 4: 3 of 18, 17%;
- round 5: 3 of 18, 17%;
- round 6: 4 of 18, 22%;
- round 7: 4 of 30, 13.3%.

Each failed unit was fixed. Most rounds turned up a defect class that the round before had missed. Expect the files that were never drawn to carry the classes below at roughly the round 7 rate, about one in eight. Phase 8's full-repo red-team should check each class on purpose.

- W48. Defect class: an absence statement that a recorded study answers. A line says "no study has tested X", but a note held elsewhere in the library tests X. (Seen in rounds 4 and 5, and in the cross-file absence check.)
- W49. Defect class: twin drift. The same fact is told in a note, a theme file, a card, a ledger claim and a case, and only some copies get fixed. The yang-2024 chain spread one misreading to 7 files. Round 7's bail-2020 and katsagounos-2021 fixes had 5 and 4 twins. Phase 8 should keep a twin list per fact, or generate it with a tool (grep the slug and the figure).
- W50. Defect class: a later item missed. A correction, reply, failed replication or critique published after the study is not recorded in its note. The critique-and-revision scan found this in 14 of 190 notes (7%).
- W51. Defect class: a hypothesis that has already been tested, or that cannot be refuted. A "hypothesis" file whose claim is already settled by a cited study, or which gives no result that would refute it.
- W52. Defect class: an absence wider than its search. "No test exists" when the search covered only one database or only the library. Round 7, bail-2020: the note said "both null", but an outside study, Dutta 2021, reports a change in behaviour.
- W53. Defect class: a direct test hidden in an open full text. The note was written from the abstract, while the full text holds the data that test the claim, or contradicts what the note says. Round 6: two hypothesis files. Round 7: katsagounos-2021 (section 4.3, Fig. 3). See W46.
- W54. Defect class: copied runs of 7 or more words. Round 7 kim-2025 had an 8-word run and katsagounos-2021 a 9-word run. Only part of the library has been scanned (see W45).
- W55. Defect class: a twin chain started from a paraphrase. A fixer corrects a twin from another note's wording, not from the source. The yang-2024 reversal came from this. Every twin fix should start from the opened page.
- W56. Lines found in rechecks that are outside the drawn units, not fixed under the freeze:
  - `frontier/review.md` (about line 573) and the retail theme (about line 180): Fascione 2025, "Mind the App", SSRN 10.2139/ssrn.5388190, has no note.
  - `frontier/review.md` (about line 723) and the misinformation theme (about line 224): Broniatowski 2023, doi 10.1126/sciadv.adh2132, has no note.
  - `frontier/review.md` (about line 752): "10 days after".
  - The itaewon case (about line 89): the Feliciani selection caveat is not stated.
  - `islam-2020` (about line 53): 14.0% on Facebook.
  - The tiktok-tics-2021 case (about line 47): the mueller-vahl full text (PMC9014744) dates the channel to 21 Feb 2019 and the first patient to May 2019.
  - The `mass-social-media-induced-illness` ledger claim (line 19) and the social-media-induced-illness card (line 49): the reply PMC9129092 reports 32 patients and a roughly equal sex ratio.
  - The `becker-2021` locator, p. 21.
  - The committed-minorities grade reason ("at some round").
  - The demirel-pegg p. 16 clearance date.
  - The cornelli $69,000 peak.
  - stray-2026: "before September".
  - koont-2024: a 5-word run in the Kelly sentence (advisory).
  - ira-troll-farm-2016 case (about line 186): the rival says the election calendar could produce Dutta's before-and-after pattern. The Dutta full text (arXiv 2008.01273v2) compares contacted users with a random baseline of 8,023 uncontacted users, which bears on that rival. The line is scoped to the abstract and was left as it is.
  - Frontmatter change records are outside the copied-run check. The skeptic's ledger_edit_r7 `opened` lines in two claims repeat short abstract runs without quote marks: an 11-word Monsted run in troll-farms-shift-opinion, and the Chang "6 to 11% over the control condition" in forecasting-skill-is-real-and-trainable; and a 9-word Pew run in the skeptic_fix_r7 record of hypothesis-science-trust-fall-is-partisan (about line 148). Phase 8 should decide whether the run rule covers frontmatter, and reword these if it does.
  - bail-2020 (from the analyst's second key): the open full text (PMC6955293) lists 4 survey attitude outcomes and 2 Twitter behaviour outcomes, and the authors say voting was not studied. The note could be extended from that text.
- W57. Outside studies named during the gate 5 fixes that have no notes, because the scope freeze barred new notes. Each is named in its file as an outside find, not as support:
  - Dutta 2021, doi 10.1145/3449164: change in IRA-contacted users' tweeting, with no comparison group described;
  - Fascione 2025;
  - Broniatowski 2023;
  - Enríquez 2024;
  - Oswald 2025;
  - Xiang 2026;
  - the Anadu 2023 revision;
  - Falkenberg 2024;
  - Jovancevic 2026;
  - Briola 2023;
  - the Skurka appendix;
  - the piccardi 7-of-10-day split;
  - the ACLED 2021 report;
  - Prentice 2020;
  - the Georgetown thesis (OpenAlex W3117097858);
  - RAND (OpenAlex W3092826416).
  Add notes for them in phase 8, then recheck the lines that name them. Dutta first: it bears on the troll-farm claim, the IRA case and five bench notes.

- W58. The `work/` folder was deleted at handoff, as the owner instructed. Frontmatter change records in many files still cite paths such as `work/gate5/sweep-r6-g3.md` or `work/gate5/r7-results.md`. Those files are kept in git at commit b775415 (`git show b775415:work/gate5/r7-results.md`). The validator does not check these paths.

## 5. Open librarian requests

None is blocking. Each phase 8 agent that touches a listed file should clear the requests on that file first.

### 5a. From the phase 5 frontier work

- [frontier-collective-intelligence-and-forecasting] Optional source notes for finds stated in the frontier files without notes: Isch and Centola 2026 (doi 10.23919/jsc.2026.0005), Abels and Lenaerts 2025 (doi 10.24963/ijcai.2025/37), Berger, Analytis and Satopaa 2026 (arXiv 2603.29866), Aitchison, Jeen and Shevlane 2026 (arXiv 2606.29661), Husu 2026 (doi 10.1007/978-3-032-11892-9_3). (optional). Why: They are stated as finds without notes and are not cited as support. Notes would let the hybrid-crowd and language-model Unknown items rest on library sources. [Note now in library: abels-2025-hybrid-human-llm-crowds; check whether the request is done.]
- [frontier-collective-intelligence-and-forecasting] Check the OSF data (osf.io/p5byq) for stein-2023, for the two p. 5 cells that do not reconcile with their ATEs (conservative-first true items; liberal-first false items). (optional). Why: Until checked, those cells stay 'not verified'. No frontier file uses them.
- [hypothesis-model-ensembles-share-errors] Optional source notes for Begin, Gho, Muppavarapu and Tsay 2026 (arXiv 2606.26583) and Tsiklauri 2026 (SSRN 10.2139/ssrn.6709818). Both are model-only ensemble forecasting studies, listed in the Searched section of hypothesis-model-ensembles-share-errors. (optional). Why: Near tests of the model side of the claim. Notes would let the theme file cite them. They do not change the hypothesis status.
- [hypothesis-model-ensembles-share-errors] Recheck khiani-2026-correlated-minds-prereg in early 2027 for posted results. Re-checked 2026-12-14: OSF has_data, has_papers and has_analytic_code are all false; Zenodo still shows 3 versions, the last dated 2026-10-03. (optional). Why: A results posting would be a near-direct test (model panel against Survey of Professional Forecasters headroom). It could change the Current grade text of the model-ensembles hypothesis.
- [hypothesis-model-ensembles-share-errors] Theorist, for the preregistration, not blocking. Model-ensembles: extend overlap precondition (e) to each recruitment channel, because condition (2) uses channel-alone fits. Note that adding blocks after the pilot makes (e) harder to meet, and (e) held in only 0.60 to 0.71 of simulated runs. Forum-fame: replace the assumed 2% pre-surge signal with discovery-sample values and raise the counts in (b) if needed. (optional). Why: The two designs are now decidable and complete. These changes would cut the risk of a run that is not a test, and the risk of an underpowered refutation.
- [hypothesis-oscillation-onset-warning] Source notes for Chang 2026 (doi 10.23919/icact68090.2026.11431437) and Chang, Jung and Park 2024 (doi 10.18517/ijaseit.14.1.19764). The oscillation file cites them as record-only nearest finds. (optional). Why: With notes, the oscillation file could cite the seconds-scale lead on Meron and Seoul footage as located counter-evidence rather than record only.
- [hypothesis-oscillation-onset-warning] Source note for Kim et al. 2026 (doi 10.1016/j.dibe.2026.101104), the VR study of an AR virtual safety manager. (optional). Why: It is the nearest test of a person-like messenger in the staff-guidance file. It is currently record only.
- [hypothesis-oscillation-onset-warning] Look again for abstracts of doi 10.1016/j.ssci.2026.107537, 10.1016/j.ssci.2026.107438 and 10.1016/j.ssci.2026.107450 (publisher pages). OpenAlex and Crossref hold none for any of the three. (optional). Why: Their titles suggest a video crush-risk predictor, a CCTV warning framework and a VR pre-evacuation study. If any has a lead-time or messenger arm, the status of the oscillation or staff file could change. [Note now in library: bhargavan-2026-cctv-early-warning; check whether the request is done.]
- [hypothesis-hostility-edge-from-ranking] Source note for Brady et al. 2026, Nature 655, 942-956, doi 10.1038/s41586-026-10536-1 ('Redesigning algorithms to intervene on social norm misperceptions during a national election'), a registered report. Use the Stage 1 protocol at figshare, doi 10.6084/m9.figshare.27027961, or OSF c9a3m for the registered hypotheses. Record: whether the feed was a researcher-built platform or an extension on X; the engagement outcomes; the effect sizes for users' own engagement with intergroup, moralised and emotional content; and the outcomes for perceived animosity. (blocking). Why: This is the near-direct test that fails hypothesis-hostility-edge-from-ranking. It also bears on frontier-feeds-and-polarization and possibly on hypothesis-hostile-content-dose, both verified. The theorist cannot cite it as support without a note. [Note now in library: brady-2026-redesigning-algorithms-norms; check whether the request is done.]
- [hypothesis-hostility-edge-from-ranking] Theorist and skeptic: once the Brady 2026 note exists, do a targeted recheck of hypothesis-hostile-content-dose and of the frontier-feeds-and-polarization items on ranking and hostile exposure. (optional). Why: Both files are verified. Brady 2026 is an 8-week randomised ranking test with a 'diversified extremity' ranker and an outcome on perceived animosity, and neither file names it.
- [hypothesis-hostility-edge-from-ranking] Optional source notes, carried over from the earlier red-team: Falkenberg et al. 2024 (doi 10.1038/s41467-024-53868-0), Chuai et al. 2026 (doi 10.1038/s41467-026-72597-0), Lin et al. 2024 (doi 10.31234/osf.io/u8anb), Mekacher et al. 2023 (doi 10.1093/pnasnexus/pgad346), Garimella et al. 2025 (doi 10.1609/icwsm.v19i1.35833). (optional). Why: These would turn the two files' library gaps (community notes, accuracy prompts, migration, WhatsApp) into citable evidence.
- [frontier-generative-ai-and-synthetic-crowds] Note for Diel and colleagues 2024, Computers in Human Behavior Reports, doi 10.1016/j.chbr.2024.100538. It is a meta-analysis of 56 papers and 86,155 participants; pooled text detection was 52.00%, with an interval crossing 50%. (optional). Why: With a verified note it is the meta-analysis that could lift the Suspected item 'unaided readers cannot tell AI text from human text' toward Shown.
- [frontier-generative-ai-and-synthetic-crowds] Note for Hackenburg, Hewitt, Wagner and Summerfield 2026, PNAS, doi 10.1073/pnas.2611368123. Open text: arXiv 2604.09200 and PMC13684214. (optional). Why: It is the peer-reviewed test of real petition signing and donations, now recorded only in the theme file's Behaviour Unknown bullet.
- [frontier-generative-ai-and-synthetic-crowds] Notes for Skurka and colleagues 2025, Science Communication, doi 10.1177/10755470251316777, and Shen 2025, PSRM, doi 10.1017/psrm.2025.10040. (optional). Why: These are the two forced-versus-chosen exposure tests, pointing in opposite directions, that bear on the attention-cap threshold argument. Both are recorded but not cited. [Note now in library: shen-2025-forced-selective-propaganda; check whether the request is done.]
- [frontier-generative-ai-and-synthetic-crowds] Notes for Zoizner 2025 (doi 10.1177/19401612251342679), Gilardi 2026 (doi 10.1038/s41598-026-58743-0) and Valenzuela 2026 (doi 10.1080/21670811.2026.2649018). (optional). Why: These are the AI-label studies on the choice to read that are recorded in the attention-cap file. Repeats the earlier request.
- [hypothesis-ai-persuasion-edge-fades] Source note for the IJPOR 2026 two-wave comment experiment (doi 10.1093/ijpor/edag028; South Korea, N = 600; perceived public opinion mediates the effect of comments on opinion, but a model in which opinion change drives perceived opinion fits as well). (optional). Why: It is the closest recent evidence on the projection rival in hypothesis-synthetic-majority-perception. Both the theme file and that hypothesis could cite it once it has a note.
- [hypothesis-ai-persuasion-edge-fades] Source note for Talk2AI (arXiv 2604.04354, with its companion analysis 2604.16935): 770 Italian adults, four weekly sessions, AI only. (optional). Why: hypothesis-ai-persuasion-edge-fades lists it only as a record. A note would let it be cited as a located near-test. [Note now in library: carrillo-2026-talk2ai-dataset; check whether the request is done.]
- [frontier-movements-and-mobilization] Set independence_group penn-css-nielsen-panel on hosseinmardi-2021-radical-content-youtube and allen-2020-fake-news-ecosystem. Only horta-ribeiro-2023-parler-deplatforming has it now, but its note says the three share one panel group. (optional). Why: Without the shared tag, these three notes can be counted as independent confirmations.
- [frontier-movements-and-mobilization] Write source notes for the platform-migration studies: Mekacher 2023 (10.1093/pnasnexus/pgad346), Monti 2023 (10.1093/pnasnexus/pgad324), Wei and Yang 2025 (10.1177/14614448251388993) and Rogers 2020 (10.1177/0267323120922066). Write notes for the riot-aftermath studies: Enos 2019, Wasow 2020, Abbs and Gleditsch 2021, and Leon and John 2022. (optional). Why: With these notes, the migration item could move toward Shown and the aftermath studies could be cited as support.
- [frontier-movements-and-mobilization] Theorist or orchestrator: frontier/frontier-misinformation-and-correction.md also names 'Wei and Tian 2025' for doi 10.1177/14614448251388993. The authors are Longhan Wei and Tian Yang, so it should read Wei and Yang 2025. (optional). Why: Wrong author attribution in a file outside this recheck.
- [hypothesis-police-force-next-week-turnout] Optionally add to steinert-threlkeld-2021-state-protester-violence, under Replication and critique: Steinert-Threlkeld and Steinert-Threlkeld 2021, PLOS One, doi 10.1371/journal.pone.0250784. It is a simulation showing that sampling alone can make repression appear to raise, lower or not change protest size. It shares an author, so it is not independent. (optional). Why: It is the nearest critique of observational repression-dissent estimates that the skeptic search found. The note currently says no direct critique was found, which is still true.
- [hypothesis-police-force-next-week-turnout] Optional source note for Doroshenko and Wilson 2026, New Media & Society, doi 10.1177/14614448261445077. It is a content and network analysis of about 800 local Belarus Telegram chats. (optional). Why: It is the nearest new find for the report-versus-call question. It has no onset model, so the hypothesis status does not change.
- [frontier-pandemic-collective-behaviour] A source note for Liang et al. 2023, 'Human mobility increased with vaccine coverage...', J Glob Health, doi 10.7189/jogh.13.06009 (107 countries, Feb 2020 to Feb 2022). (blocking). Why: Without it the theorist cannot move the post-2020 waning question from Unknown to Suspected in frontier-pandemic-collective-behaviour. [Note now in library: liang-2023-vaccine-mobility-107-countries; check whether the request is done.]
- [frontier-pandemic-collective-behaviour] A source note for Sulemana et al. 2023, Sustainability, doi 10.3390/su15076220 (Japan panel, distancing down 13% from Jan 2021 to Jan 2022). Optionally also a note for Delussu et al. 2022, doi 10.1371/journal.pdig.0000035. (optional). Why: These are independent single-country evidence that adherence kept waning after 2020. [Note now in library: sulemana-2023-pandemic-fatigue-japan; check whether the request is done.]
- [frontier-pandemic-collective-behaviour] Add the October 2025 figures to the tyson-2024 note, or write a new note for the Pew report of 15 Jan 2026 (chapter https://www.pewresearch.org/science/2026/01/15/americans-confidence-in-scientists/): n = 5,111; Democrats 90%, Republicans 65%; both largely unchanged on 2024; gap broadly similar since 2021. (blocking). Why: The theme file's US trust Unknown and its Suspected heading need these figures.
- [frontier-pandemic-collective-behaviour] Set independence_group: wellcome-global-monitor on gallup-2019-wellcome-global-monitor, and pew-atp-trust-in-scientists on kennedy-2023-trust-scientists-decline. (optional). Why: The ireland-2026 and tyson-2024 notes say these sources share a data family, but the older notes leave the field empty.
- [hypothesis-stockpiling-follows-announcements] Optional source note for Alexander and Karger 2023, doi 10.1162/rest_a_01108 (Chicago Fed WP 2020-12 is open). The theorist could then cite it in What is already tested for the stockpiling file: it shows the US response came on effective dates rather than announcement dates. (optional). Why: It is the closest regional staggered-timing event study on spending. It does not change the untested status.
- [hypothesis-stockpiling-follows-announcements] Orchestrator: a concurrent skeptic instance was signing rose-2023 and brackley-2025 at the same time as this run. Check that no other file got duplicate frontmatter keys from parallel edits. (optional). Why: Duplicate review: blocks were found and merged in both notes. The validator does not flag duplicate YAML keys.
- [frontier-retail-investors-and-social-finance] Optional source notes for Freibauer, Grawert and Rieger 2024 (doi 10.1080/1351847x.2024.2401604), Baeckstrom and Matkovskyy 2026 (doi 10.1016/j.jcorpfin.2026.103044), Klaucke 2026 (doi 10.1111/infi.70039), Anadu et al. 2023 (doi 10.59576/sr.1073) and arXiv 2612.14298. The files would then cite them as support instead of as search records. (optional). Why: These are now recorded in the reworked files as search finds, not as support. Notes would let a later revision use them as evidence.
- Source notes for Kim and Lee 2022 (doi 10.1016/j.jhealeco.2022.102589), Sorrentino and colleagues 2025 (doi 10.3389/fpubh.2025.1661015, meta-analysis) and Delussu and colleagues 2022 (doi 10.1371/journal.pdig.0000035) | why: The 'why distancing waned' Unknown in frontier-pandemic-collective-behaviour names these as searched finds only. With notes it could cite them, and Sorrentino would be the first meta-analysis on post-vaccine adherence. | optional
- Theorist: re-audit the other items in frontier-feeds-and-polarization that Brady 2026 bears on (ranking and hostile exposure; perceived partisan animosity; norm perception) | why: Only the edge Unknown bullet was updated, as a mechanical fix. The verified note also reports ranking raising perceived partisan animosity and an unexpected shift in prescriptive norms, which may change Suspected or Shown items there and in the pluralistic-ignorance and descriptive-and-injunctive-norms cards. | optional
- Theorist backlog: a risk-compensation (Peltzman) card | why: Liang 2023 (verified) and Sorrentino 2025 would be its first sources. The pandemic file currently has no card to link the mechanism to. | optional
- [misinformation theme] Source notes for Altay 2026 (doi 10.31234/osf.io/sgvr8_v1; review of 443 studies, top 1% of users and 70% median; may answer part of the concentration Unknown if the full text splits by platform or country) and, lower priority, Lyons 2026 Nature Aging (doi 10.1038/s43587-025-01059-x). (optional) [Note now in library: altay-2026-misinformation-prevalence-review; check whether the request is done.]
- [misinformation theme] Source notes for Drolsbach, Solovev and Prollochs 2024 (doi 10.1093/pnasnexus/pgae217) and Chuai 2024 CSCW (doi 10.1145/3686967); earlier outside finds still without notes: Chuai 2026, Lin 2024, Mekacher 2023, Garimella 2025. (optional)
- [rt2 part A] Optional source notes for Komlos 2023 (doi 10.1515/bejeap-2023-0255; 6 January arrestees) and Wippell and Towers 2024 (doi 10.1080/19434472.2024.2419386). (optional)
- [rt2 part B] Open the Daly 2023 letter (doi 10.1001/jamapediatrics.2023.3046) and the authors' reply (10.1001/jamapediatrics.2023.3043) on madigan-2023 if a readable copy exists. (optional)
- [rt2 part B] Optional notes: Drury 2023 report on British false-alarm incidents (doi 10.20919/vjvt7448); Edelmann 2026 stadium-crush database (doi 10.1038/s41598-026-78422-4). (optional) [Note now in library: edelmann-2026-stadium-crushes; check whether the request is done.]
- [rt2 kakhbod] Possible note: 'YouTube influencers as information intermediaries' (2026, Review of Accounting Studies, doi 10.1007/s11142-026-10004-1); title only seen, may be counter-evidence to kakhbod-2023. (optional)
- [rt2 ashery] Decide whether De Marzo, Castellano and Garcia 2026, Science Advances (doi 10.1126/sciadv.aea6091; independent LLM majority-following study) gets a note; also Flint 2026 PNAS e2531697123 (source of Passaro's choice rules) and Ashery's Supplementary Text unopened. (optional)
- [rt2 resign] Optional: Flint et al. 2026 PNAS 123(34) e2531697123 and Flint arXiv 2609.25194 'Indirect tipping' (same group as ashery/passaro). Independence: ashery-2025 shares Baronchelli with centola-2018 but they sit in different groups (baronchelli-naming-game vs centola-lab); decide the grouping. (optional)
- [rt3 part A] Source note for Edelmann and Goda 2026, Safety Science 205, 107412 (doi 10.1016/j.ssci.2026.107412; 35 fatal music-event crushes, near-test for hypothesis-warning-to-stop-interval). (optional)
- [rt3 part A] rebechi-2024: full text unreadable (403); add sample size and country list if a readable copy is found. (optional)
- [rt3 part B] Extend beknazar-yuzbashev-2026-toxicity-mental-health from the open Warwick full text (four-arm design, random-hiding control, companion political trial AEARCTR-0013997, party-congruence finding); consider a record-only note for AEARCTR-0013997. (optional unless the theorist needs it)
- [rt3 part B] Theorist: check frontier-feeds-and-polarization and hypothesis-network-level-feed-effects against the companion political trial AEARCTR-0013997. (optional)
- [rt3 lu fix] Possible notes: Loughnan 2025 letter as a critique note (doi 10.2196/64430); record-only note for AEARCTR-0013997; leads not opened: doi 10.3758/s13423-025-02827-x (Bad News game re-test) and doi 10.21203/rs.3.rs-6660774/v1 (prebunking network meta-analysis preprint). (optional)
- [rt3 hostile fix] Optional: add arm-level shown toxic shares (sec 4.2) and symptom cutoffs (secs 3.1, 4.1) to beknazar-yuzbashev-2026; records with no abstract: Bao and Liu 2025 (doi 10.2139/ssrn.5363611), Enikolopov and Petrova 2026 (doi 10.2139/ssrn.7811778). (optional)
- [critscan A] Candidate notes: Yang and Ma 2026 cologna reanalysis (doi 10.31234/osf.io/xc6t7_v2); Fed OIG 2023 SVB material loss review (2023-SR-B-013); Ejsing 2026 tipping critique (doi 10.1016/j.envsci.2026.104439); Klaucke 2026 SVB tweet sentiment (International Finance). cornelli-2023: companion BIS WP 1049 published as Auer et al. 2025, IMF Economic Review (doi 10.1057/s41308-025-00275-0), abstract unread; 73-81% figure unchecked against it; note still says no replication searched. (optional)
- [critscan B] Candidate notes: hosseinmardi-2024 counterfactual bots (doi 10.1073/pnas.2313377121); roozenbeek-2025 Twitter inoculation field test (doi 10.1098/rsos.251377). Read the I4R report on brady-2023-overperception-outrage (Carriere 2026, Zenodo 24894154). Infodemic exchange outside the library: Valensise 2021 (arXiv 2107.07946), Gallotti comment (OSF m8j32), reply (OSF sxd5t). mueller-vahl-2022 Brain reply (awac029) now readable at OpenAlex. (optional)
- [critscan cases] Standalone note for the Fed OIG Material Loss Review of SVB (2023-SR-B-013), full report read incl. social-media search; full text of Richmond Fed WP 24-10 to settle the three first-version Cipriani points. Skeptic: possible tension on "coordination on a public signal" between an earlier case review and the cipriani note. (optional)
- [critscan theorist] Source note for Hosseinmardi et al. 2024 PNAS counterfactual bots (doi 10.1073/pnas.2313377121), now cited only through hosseinmardi-2021. (optional)
- [critsign] Source notes for Pennycook 2024 (doi 10.1038/s41562-024-02023-2), Roozenbeek 2025 RSOS field study (doi 10.1098/rsos.251377), Hosseinmardi 2024 bots (doi 10.1073/pnas.2313377121); described inside notes but not citable by cards. (optional)
- (skeptic, hostile-dose recheck) beknazar-yuzbashev-2026: re-label the 0.20 s.d. random-hiding comparison and the 0.17/0.13 dynamic estimates, now filed under "Registered primary outcome", as robustness checks in the paper's own specification (p. 9 calls them variant-specific comparisons). Not blocking.
- (skeptic, critscan recheck) Add the Fed Inspector General's Material Loss Review of SVB (Board Report 2023-SR-B-013) as its own source note; the SVB case cites it only through federal-reserve-2023-svb-review. Optional.
- (theorist, review.md fix) Optional: add a source note for Briola et al. (2023) on the Terra-Luna collapse, mentioned in liu-2026-terra-luna-run.
- (skeptic, re-sign) Optional: andreoni-2021 note could add two Results facts: the 96% is 23 of 24 societies compared with the model; the chance of change drops sharply beyond a 35% tipping threshold.
- (librarian countersign) Optional: committed-minorities-flip-conventions claim could name the 35% tipping threshold from Andreoni's Results at its next edit.
- (librarian, round 4) Wang and Yang 2026, "Masking the crowd", Journal of Financial Markets, doi 10.1016/j.finmar.2026.101098: nearest independent study to hirshleifer-2026; no abstract available anywhere; assess when readable.
- (librarian, round 4) allcott-2024: the average-user follow-up (Allcott, Kiefer and Tangkitvanich 2025, SSRN 5341362) is unread (SSRN 403; no other copy found). Whether it changes the note's reading is unknown.
- (librarian, round 4) cookson-2023: two Chinese-forum echo-chamber papers (10.1016/j.frl.2026.110006; 10.2139/ssrn.5625050) cite it; no abstracts readable; whether they replicate it is unknown.
- (librarian, round 4) jaidka-2026-elite-effect: registration plans four arms and 1,200 compliant finishers; only three arms and 648 endline reported. Recheck for a v2 or a published version.
- (skeptic, round 4 signing) Source notes wanted: Cassidy, Dam, Janssens, Kiani and Morsink 2024, IFS WP doi 10.1920/wp.ifs.2024.2324 (cluster-randomized trial in Pakistan on targeting against child marriage; adjacent to efferson-2019); the AEJ: Economic Policy emotional-state paper doi 10.1257/pol.20240806 (allcott follow-up). Retry SSRN 5341362 later.
- (skeptic, round 4 signing) Independence: Efferson also co-wrote mcelreath-2008-payoff-frequency-strategies (group efferson-richerson-lab), while efferson-2019 and ehret-2022 are efferson-vogt-lab. No claim or card cites them together today.
- (skeptic, round 4 signing) jaidka-2026: the source's arm-level endline counts disagree (Fig. 1 sums to 644, Table E5 to 648; 414 installs against 406 baseline in Blocking). Never cite arm-level endline counts.
- (librarian, absence check) Optional notes: Ecker and colleagues 2025, doi 10.1037/amp0001448, and the Altay and Mercier 2026 reply; Drolsbach 2024, doi 10.1093/pnasnexus/pgae217; Chuai 2024, doi 10.1145/3686967; Cheng, Lin and Zhao 2025, doi 10.1016/j.jacceco.2025.101821; Rathje 2024 (unfollowing); Chua and Tsiaplias 2026 OBES, doi 10.1111/obes.70057.
- (skeptic, altay signing) Optional: add to jaidka-2026-elite-effect the full-text locations the superspreader hypothesis cites: Fig. 2C split between followed accounts and linked domains; the Methods 4.4 definition of viewed; Table 2 active days; Methods 4.1 activation-code and daily-use null; supplement Appendices C and D.1.
- (theorist, cross-file fixes) Optional notes so these can be cited, not only recorded: Lu 2025 (doi 10.1007/s10694-025-01746-6, VR warden instructions), Kim 2026 (doi 10.1016/j.dibe.2026.101104, VR safety manager), Roman 2025 (doi 10.1017/s1537592725000052, George Floyd effect on police stops), Shevchenko 2026 (doi 10.1038/s41598-026-39555-8), Olah 2026 (doi 10.3390/soc16010038), Yan 2023 (doi 10.1038/s41598-023-46630-x). Chua and Tsiaplias 2024 (SSRN 4816459) still unread.
- (analyst, meta-election fix) allcott-2024 note Method could add: the paper estimates the effect of 5 weeks of individual-level deactivation (Empirical Strategy, second limitation); account dates (off 23 Sep Instagram, by end of 24 Sep Facebook; controls back on 30 Sep; treatment back on 4 Nov) (Experimental Design, para 4). Earlier request stands for the team's eLetter response and the Gonzalez-Bailon and Lazer letter.
- (librarian, countersign) Optional: allcott-2020-welfare-effects-social-media Method could add that all 2018 participants, control included, deactivated for two 24-hour periods (contrast is about four weeks against about one day).
- (skeptic, forum-fame recheck) bradley-2024-wallstreetbets-research: add the working-paper sample counts (5,015 single-stock DD reports July 2018 to June 2021; 2,443 before and 2,572 after the squeeze; 23,659 Seeking Alpha reports; Table 1 Panels A and C; russelljame.com/wsb_10_19_23.pdf section 2.3).

#### From the SVB case rewrite (2026-12-19), non-blocking
- cipriani-2024-tracing-bank-runs: record the June 2026 pages on events after 10 March (12 March guarantee pp. 1, 16, 45; discount window and BTFP p. 37 fn 32; First Republic's $30bn p. 15; Silvergate p. 9), so the case Timeline can cite them.
- cipriani-2024-tracing-bank-runs: record whether Silicon Valley Bank is in the 624-bank sample and among the 22 run banks.
- cipriani-2024-tracing-bank-runs: Table 6 significance for tier-1 capital and cash.

#### Added 2026-12-19 (recheck batch 1)
- New note: Ludwig, Mueller, Nikolajevic and Grote 2025, Information, Communication & Society, doi 10.1080/1369118x.2024.2435998 (open text at the KIT repository, publikationen.bibliothek.kit.edu/1000188950). Working news recommenders, Germany n = 1,786 and United States n = 1,306, one sitting. Same lab as ludwig-2023: one independence group. Once it exists, the theorist weighs it against feeds Shown item 4, What changed item 1 and the echo-chambers card.
- almaatouq-2020-adaptive-networks, "What it changes in the map": says the best member could not adapt to the shift at round 11. The paper's statement is about the adapted periods in both halves (rounds 6-10 and 16-20).

#### Added 2026-12-19 (recheck batch 2)
- hackenburg-2026-ai-out-persuades-experts: add the Table S9 per-class per-session changes; the redraw of condition at each session (SI 2.1, 2.3); non-disclosure of partner type (Methods; SI 4.25); the Table S10 first-against-repeat contrast. hypothesis-ai-persuasion-edge-fades cites these at the full text until the note carries them.
- thomas-2023-disrupting-hate-deplatforming: record that the 73 days are the panel length including pre-removal days, that the authors put the reversal within two months, and that the quartile split uses views in the two weeks before the first disruption.
- cookson-2026-social-media-bank-run: abstract-only note. A full-text read would settle whether the deposit-outflow analysis has timing finer than a quarter.
- guess-2023-feed-algorithms: abstract-only, two errata unopened. It is now a near-test in hypothesis-hostility-edge-from-ranking.

#### Added 2026-12-19 (recheck batch 3)
- New note: Bowles and colleagues 2025, APSR, doi 10.1017/s0003055424001394 (six months of fact-checks over WhatsApp in South Africa). Named in the misinformation theme as an outside find, not support.
- altay-2026-misinformation-prevalence-review: record the Supplementary Fig. 2 counting rule (PDF p. 31).
- allcott-2020-welfare-effects-social-media: only the abstract was read. Record from the full text which polarization measure fell in 2018; the affective-polarization card and the feeds theme lean on it.
- bhargavan-2026-cctv-early-warning: abstract still unavailable on 2026-12-19; retry later.

#### Added 2026-12-19 (theorist second-key check)
- guess-2023-feed-algorithms: read the full text when a copy opens (the UNC repository copy reset the connection twice on 2026-12-19). Record the assignment procedure, share against count for the uncivil and slur results, any engagement outcome by content type, and the two errata.

#### Added 2026-12-19 (recheck batch 4)
- New notes for outside finds now named in frontier files: Jarvis 2024 (CoMix, doi 10.1016/j.epidem.2024.100778); Arouch 2026 (doi 10.1136/bmjph-2025-004086); Zhong and Zhang 2025 (doi 10.1017/s1537592725101941); Pi and Hunter 2026 (doi 10.1080/10447318.2026.2670529); a 2026 systematic review (doi 10.1016/j.chbah.2026.100323, title only).
- cipriani-2024-tracing-bank-runs: record the abstract's wording on few but large depositors.
- hackenburg-2026-ai-out-persuades-experts: session spacing still not found in the full text; evidence_type is large-preregistered although one of its four studies has only a timestamped plan (convention question).

#### Added 2026-12-19 (skeptic A1, levers note)
- hackenburg-2025-levers-political-persuasion: add Table S2 (p. 49, imputed: interaction -3.00, -5.36 to -0.64, p = 0.013); the interval for the 2.94 lead (1.45 to 4.43, Table S3); the definition of chat 1 and chat 2 (Methods p. 30; pp. 31, 37; Table S123); that the study 1 OSF plan (registered 4 December 2024) does not mention a follow-up; the linked Perspective (Argyle, Science 390(6777), 983-984, doi 10.1126/science.aec9293) under Replication and critique. The version of record at science.org was not opened (HTTP 403).
- New note: JAMA Network Open 2026, doi 10.1001/jamanetworkopen.2026.16822 (1,297 parents; a GPT-4o chat against static government health materials; follow-ups at 15 and 45 days). Outside find, not cited anywhere.

#### Added 2026-12-19 (recheck of fix pass 5)
- da-silva-2023-significance-quest-meta: record from the OSF preprint (osf.io/6muyd) that its 13 quest studies mostly measured the quest with an obsessive-passion subscale, that the link was stronger with that measure (r = .41), and the authors' caution that those items may reflect ideological commitment. Wolfowicz pools obsessive passion separately at .50 for intentions (k = 5, Table 6). This likely explains much of the .34 against .11 gap in the significance-quest card; the theorist then adds it to the card.
- kelly-2025-rushing-to-judgment: record that printed p. 36, footnote 110, refers to the Fed Inspector General's reviews of Silvergate and SVB.

#### Added 2026-12-19 (librarian, independence overlaps)
- liu-2025-llm-incentivized-humans and hackenburg-2026-ai-out-persuades-experts: neither note body records that Hewitt and Tappin are authors of both (and of the levers paper; Tappin also of hackenburg-2025-scaling). liu-2025 has an empty `independence_group`. Record the overlap in prose; see weak spot W25 for the single-value limit.
- hackenburg-2025-levers-political-persuasion, Method searched list: says hits occur "only on PDF pp. 5-6, 33, 41 and 49"; the terms also hit pp. 23, 24, 39, 117 and 118 (reference titles, a contents line, prompt text). None is relevant; tighten the clause.

#### Added 2026-12-19 (skeptic C)
- chan-2017-debunking-meta: could carry two located facts from the full text (PMC5673564): 69.2% of samples collected in laboratories and 30.8% online (Results); the warehouse-fire design has a 10-minute unrelated task between messages and questions (Method). Check "fictional reports" for most pooled studies against Table 1; the Method passage says many topics involved real-world matters.
- costello-2024-ai-conspiracy-dialogues: a detail about stray rows from a code-merging error was removed because the Retraction Watch page as opened does not say it; the Science notice returned 403. Re-add only with a located source.
- lin-2025-ai-voter-persuasion: the same-lab bullet names three of the seven other notes in the group; the other four share Costello, Pennycook and Rand with this paper too.

#### Added 2026-12-19 (round 6 and side finds)
- amsalem-2020-framing-meta-analysis: "first shown" by Chong and Druckman has no opened source; Cards line names cards that do not cite it.
- chong-2007-framing-competitive-democracies: first Thesis sentence (most framing experiments show one frame) is not in the abstract; locate or cut. The framing-effects card's "single frame" follows.
- de-freitas note cited by the companion-bots card: "right after use" is the note's wording; the abstract says momentary reductions after use.
- chan-2017-debunking-meta: "a much smaller residue" compares d with r unconverted; soften or convert with a stated method.
- beknazar-yuzbashev-2026-toxicity-mental-health: the registry also plans to split the control group after the midline survey into an engagement-altering arm and none.
- Possible new notes: the Aslett group's extended abstract "Measuring Belief in Fake News in Real-Time" (CEUR-WS Vol-2890); the PIMMUR audit (arXiv 2509.18052); the Argyle Perspective on Hackenburg (doi 10.1126/science.aec9293); Shaw's Focus piece on Chen 2023 (doi 10.1126/sciadv.adk2031) if not folded into the chen note.
- `verified_via` fields that use http://export.arxiv.org now redirect; change to https when a note is next touched.

### 5b. From the case audits (205 requests across 40 cases)

- **kony-2012** (6)
  - pew-2012-viral-kony-video: add the methodology-page facts to the source note (814 adults, telephone, 9 to 11 March 2012, margin of error 4.0 points; tone analysis of more than 5.4 million keyword-matched tweets, 5 to 12 March, coded with Crimson Hexagon), ...
  - Still open from the analyst: an official or policy record of the campaign's effect (for example, US government action on the Lord's Resistance Army in 2012) to test Gregory's claim of policy momentum
  - A primary or official record of US policy action on Joseph Kony and the LRA in 2012. Search congress.gov for 2012 Senate or House resolutions on Joseph Kony or the Lord's Resistance Army, and verify the bill number, date and status from the record pa
  - Preston, Jennifer (2012), New York Times article quoting Invisible Children CEO Ben Keesey on the campaign being too successful too early (cited by Gregory as Preston 2012). Also the 9 March 2012 NYT page-one story 'Online, a Distant Conflict Soars t
  - The Pew methodology page (https://www.pewresearch.org/internet/2012/03/15/methodology-36-6/markdown): survey dates, sample size, and the Twitter coding method. Add these to pew-2012-viral-kony-video.
  - Lotan (2012), the network analysis Gregory cites for the claim that IC's student nodes kick-started the online push. Locate and verify it if it exists as a stable publication.
- **tiktok-tics-2021** (3)
  - Update conelea-2022-call-for-caution: OpenAlex (https://api.openalex.org/works/doi:10.1093/brain/awac028) returns the whole letter text, not just the opening. The Method line should say so. The note could add the letter's objections to the eco-anxiet [Note now in library: conelea-2022-call-for-caution; check whether the request is done.]
  - Update mueller-vahl-2022-social-media-illness Key findings: the abstract at OpenAlex says the index case is 'the second most successful YouTube creator in Germany' and that spread is 'solely via social media'. The note currently says 'very popular'.
  - Optional: find and verify the Mueller-Vahl et al. reply to Conelea (Brain, doi 10.1093/brain/awac029) and the Zea Vera et al. 2022 TikTok video study (Pediatric Neurology, doi 10.1016/j.pediatrneurol.2022.02.003), abstracts read.
- **meta-election-studies-2020** (7)
  - Add the team's own replies (the eLetter response to Bagchi et al. and the González-Bailón and Lazer PNAS letter) as source notes. The case knows them only second-hand, through the Freiling and Scheufele reply.
  - Open the texts of the corrections: 10.1126/science.adu8261 and 10.1126/science.aeh2575 (feed paper), 10.1038/s41586-023-06795-x (Nature paper) and 10.1073/pnas.2607249123 (deactivation paper). Record in the study notes what each one changes.
  - Source notes for the participants' own account: (1) the Guess et al. team's Science eLetter reply to Bagchi et al. (2024, science.org eLetters on doi 10.1126/science.abp9364); (2) the González-Bailón and Lazer letter in PNAS (2025) that Freiling and [Note now in library: guess-2023-feed-algorithms; check whether the request is done.]
  - Source note for Wagner, M. W. (2023) 'Independence by permission', Science, doi 10.1126/science.adi2430. The OpenAlex record, opened 2026-12-13, gives 27 July 2023, the same day as the four papers. Needed: its argument from the text, not only the rec
  - Bagchi et al. full text and data (arXiv 2409.18393 PDF; Zenodo doi 10.5281/zenodo.13787981): start and end dates of Facebook's post-election emergency ranking changes, and the size of the drop in misinformation in the control group. [Note now in library: bagchi-2024-algorithms-curb-misinformation; check whether the request is done.]
  - Texts of the two Science errata to Guess et al. 2023 (doi 10.1126/science.adu8261, 2024-12-06; doi 10.1126/science.aeh2575, 2026-03-19). Needed: what each one corrects.
  - Source note for Gauthier et al. 2026, Nature, doi 10.1038/s41586-026-10098-2 (an independent algorithmic-versus-chronological feed experiment on X, 7 weeks). The ledger already cites its abstract. [Note now in library: gauthier-2026-x-feed-algorithm; check whether the request is done.]
- **war-of-the-worlds-1938** (6)
  - Open the text of Cantril 1940 (The Invasion from Mars), or a reliable published summary of its tables. The case cites only the catalogue record, and Cantril's own scale estimates (listeners, how many took it as news, how many were frightened) are not ...
  - Optional: open the full Socolow Chronicle article beyond the HNN excerpt, and the War of the Worlds chapter of Campbell 2010 (chapter 2, pp. 26-43, 2016 edition).
  - Text access or page locations for Cantril, H. (1940) The Invasion from Mars, Princeton University Press (OpenAlex doi 10.1515/9781400852833; check the Internet Archive for a lendable or open copy). Needed: pages for the AIPO-based audience and 1-mill [Note now in library: cantril-1940-invasion-from-mars; check whether the request is done.]
  - The primary Hooper ratings summary in Broadcasting magazine (November 1938), probably on the worldradiohistory.com archive. Needed: the sample (5,000 households), the 2 percent share and the wording of the 'news broadcast' answer.
  - Full text of Socolow, M. J. (2008) 'The Hyped Panic Over War of the Worlds', Chronicle of Higher Education, 24 October 2008. Only the HNN excerpt has been read.
  - Record the paragraph-count convention used for locators in the potter-2003-letters-fcc-war-worlds and pooley-2013-panic-myth notes: count text paragraphs from the article's first line, excluding image captions, as served on 2026-12-13. Potter para 4
- **bitcoin-bubble-2017** (6)
  - Issuer's (Tether's or Bitfinex's) own published response to Griffin and Shams or to the 2021 CFTC orders; this request already stands from the analyst conversion.
  - Optional: notes for Wei 2018 (Economics Letters, 10.1016/j.econlet.2018.07.001) and Grobys and Sapkota 2019 (10.1016/j.econlet.2019.03.028), so the counter-evidence is held in its own notes and not just mentioned in the Griffin and Liu notes.
  - Add to cftc-2021-tether-bitfinex-order the Bitfinex-order findings in release 8450-21 (Bitfinex case background, body paras 9-10): illegal off-exchange financed retail commodity transactions from at least 1 March 2016 through at least 31 December 201
  - Source notes for Wei (2018) Economics Letters, DOI 10.1016/j.econlet.2018.07.001 (SSRN 10.2139/ssrn.3175876) and Lyons and Viswanath-Natraj (2023) JIMF 131, DOI 10.1016/j.jimonfin.2022.102777
  - The issuer's own published response to Griffin and Shams (2018 working paper / 2020 JF) and to the October 2021 CFTC settlement, from Tether's official site or press statement, if it can be located and opened
  - A source note for Grobys and Sapkota (2019) Economics Letters 180, DOI 10.1016/j.econlet.2019.03.028, stating its momentum design (cross-sectional or time-series)
- **crypto-cycle-2021** (7)
  - Court outcome of the FTX criminal case (verdict and sentence) from a primary court or DOJ record; this request already stands.
  - Terraform Labs court outcome (SEC civil case judgment or settlement) from a primary record; this request already stands.
  - Optional: a note for Briola et al. 2023 (Finance Research Letters 51, 10.1016/j.frl.2022.103358), which is cited as scholarly dissent on herding but has no note of its own.
  - Official record of the court outcome in SEC v. Terraform Labs Pte. Ltd. and Do Hyeong Kwon (S.D.N.Y., filed February 2023): SEC press release or litigation release on the 2024 jury verdict and final judgment, from sec.gov
  - Official record of the verdict in United States v. Samuel Bankman-Fried (S.D.N.Y.): US Attorney's Office SDNY press release on the November 2023 jury verdict and the 2024 sentence, from justice.gov
  - Source note for Briola et al. (2023) Finance Research Letters 51, DOI 10.1016/j.frl.2022.103358 (arXiv 2207.13914)
  - Add to fsoc-2022-digital-asset-risks the Box B facts read on printed pp. 38-40: 3AC Chapter 15 filing 1 July 2022; Voyager loan reportedly about 60 percent of its loan book at year-end 2021; commentators' account of a leveraged Bitcoin/Grayscale arbi
- **dot-com-bubble-2000** (5)
  - Optional: an opened record giving the month of first publication of Shiller's Irrational Exuberance (March 2000 currently rests on the library note only; Open Library gives year 2000)
  - Standing analyst request: a primary record of Greenspan's 5 December 1996 speech
  - Primary record of Alan Greenspan's 5 December 1996 speech, 'The Challenge of Central Banking in a Democratic Society' (Federal Reserve Board speech page, federalreserve.gov/boarddocs/speeches/1996/19961205.htm). Needed: the date and the 'irrational e
  - Confirm the first-edition date of Shiller, Irrational Exuberance (Princeton University Press, 2000). Open Library work OL3638785W gives first_publish_year 2000 but no month. Update shiller-2015-irrational-exuberance Key findings to say where 'March 2
  - A verified source for the Nasdaq Composite peak (level and day in March 2000) and the size of the 2000-2002 decline, e.g. the FRED NASDAQCOM series or an index-provider record.
- **flash-crash-2010** (7)
  - Re-open CFTC release 7156-15 and record by paragraph where the over-two-hours, close-to-200-million-dollar and contributed-to-conditions statements sit, and whether the release describes the crash as a sharp fall followed by a quick rebound
  - Add the outcome of the Sarao case and the Aldrich, Grundfest and Laughlin (2016, DOI 10.2139/ssrn.2721922) paper if they can be opened
  - Record in library/bench/cftc-2015-sarao-spoofing-complaint.md where each statement sits in release 7156-15, counting the Washington, DC paragraph as para 1. Para 3 has the large sell orders, most of them cancelled. Para 5 is the only 6 May 2010 paragraph ...
  - If they can be opened, add the outcome of the Sarao case and the Aldrich, Grundfest and Laughlin 2016 SSRN paper (DOI 10.2139/ssrn.2721922).
  - Outcome of the Sarao case: US Department of Justice press release on Navinder Singh Sarao's guilty plea (November 2016) and sentencing (January 2020), or the CFTC consent order. Needed: the date and the charges pleaded to, and whether any finding tie
  - Aldrich, Grundfest and Laughlin (2016), 'The Flash Crash: A New Deconstruction', SSRN, DOI 10.2139/ssrn.2721922. Needed: the abstract or full text, and its view on whether spoofing or the sell program drove the fall.
  - Update the cftc-sec-2010-flash-crash-findings note. Record that the executive summary sits at printed pp. 1-8 of the sec.gov PDF and that section I.4 to I.5 (pp. 15-17) has now been read. Add the facts used there: the European news (p. 1), the 20-min
- **gamestop-2021** (4)
  - Add printed-page locators to sec-2021-gamestop-staff-report. Prices and volume: p. 18. 22 Jan volume: p. 19. Accounts: p. 20 and note 60. Short interest and the 40.59 low: p. 21. 2020 short interest: p. 25. Covering finding: pp. 25-26. CAT sample start: p. ...
  - Add printed-page locators to house-financial-services-2022-game-stopped: 2.6 to 1.2 billion dollars on p. 3; Key Finding 1 summary on pp. 4-5; 5:11 a.m., 3.7 billion and 700 million on p. 51; 1.3 and 2.2 billion on p. 52; the 9.7 billion waiver across six ...
  - Source notes for the February 18, 2021 House Financial Services hearing testimony of the Robinhood, Citadel and Melvin Capital heads. Their URLs are listed in SEC staff report note 92, e.g. ...
  - A peer-reviewed empirical study of how much short covering drove GME prices in January 2021, and the Hasso et al. 2022 Finance Research Letters paper on brokerage accounts in the frenzy, if its abstract can be opened.
- **silicon-valley-bank-run-2023** (3)
  - Source note for the Joint Statement by Treasury, Federal Reserve, and FDIC, 12 March 2023, https://www.federalreserve.gov/newsevents/pressreleases/monetary20230312b.htm. Facts needed: the deposit guarantee for the bank's depositors and the emergency ...
  - Source note for the California Department of Financial Protection and Innovation's own review of its oversight of Silicon Valley Bank (May 2023, published on dfpi.ca.gov; the exact URL must be found and opened). Also the FDIC's records of the later sale of ...
  - Add printed-page locators to federal-reserve-2023-svb-review: the 8 March figures and the 85% share on p. 4 (also p. 23); 94% on p. 21 and table 1 on p. 23 (41% at peers); rating agencies, Silvergate, 'fueled by social media', the over-40 billion and ...
- **south-sea-bubble-1720** (6)
  - Write a library note for Frehen, Goetzmann and Rouwenhorst 2013, 'New evidence on the first financial bubble', Journal of Financial Economics, DOI 10.1016/j.jfineco.2012.12.008. It is a major multi-market study of 1720 and is missing from the case. Found ...
  - Write a library note for Shea 2007, Economic History Review 60(4), 742-765, DOI 10.1111/j.1468-0289.2007.00379.x. The case relies on it as the noise-trader rebuttal and cites it only through the Dale note. The abstract was re-checked at OpenAlex.
  - Optional: Reports No. 2 and later of the 1721 committee, so that dates for the money subscriptions and the cashier's later movements can be traced.
  - Update house-of-commons-1721-committee-of-secrecy. Record that printed pp. 1-6 of Report No. 1 were opened (IA djvu leaves 4-9). Add the facts now cited: the House agreed and ordered the Bill on 2 Feb 1719 OS (p. 2); the Royal Assent on Thursday 7 April ...
  - New source note: Shea, Gary S., 'Financial market analysis can go mad (in the search for irrational behaviour during the South Sea Bubble)', Economic History Review 60(4), 742-765, 2007, DOI 10.1111/j.1468-0289.2007.00379.x (abstract confirmed at ...
  - A verified source with a 1720 South Sea price series, giving the peak and trough and their dates. Candidates: Frehen, Goetzmann and Rouwenhorst, 'New evidence on the first financial bubble', Journal of Financial Economics 2013; Neal, The Rise of Financial ...
- **tulip-mania-1637** (7)
  - Write a library note for Jonker 2008, review of Goldgar, Economic History Review 61(3), 744-745, DOI 10.1111/j.1468-0289.2008.00436_15.x. The full text is in the OpenAlex abstract field and has been checked. The case leans on it in five sections.
  - Find a primary or official 1637 record, or a modern scholarly edition of one, for the Strongest counter-account. Examples: the Haarlem florists' resolution of February 1637, or a ruling by the Court or States of Holland. Mark it verified only if a real ...
  - Rework the Goldgar note's key findings. Two claims (the trade run by well-off merchants and craftsmen; fewer than half a dozen people in financial trouble) come from Wikipedia, not from an opened page of the book or a review. Remove them or mark them not ...
  - Thompson 2007 has no abstract on OpenAlex. Keep the IDEAS page as verified_via, and note that the online year is 2006 while the issue year is 2007.
  - New source note: Jonker, Joost, review of Goldgar, 'Tulipmania: money, honor, and knowledge in the Dutch golden age', Economic History Review 61(3), 744-745, 2008, DOI 10.1111/j.1468-0289.2008.00436_15.x. Full review text is at ...
  - A primary or edited record of the 1637 official rulings on tulip contracts (Haarlem and the Court of Holland), e.g. N.W. Posthumus, 'Die Speculatie in Tulpen in de Jaren 1636 en 1637', Economisch-Historisch Jaarboek (1926-1927), or an English edition.
  - Fix goldgar-2007-tulipmania. Its Key findings take the trader profile (well-off merchants and craftsmen) and the 'fewer than half a dozen' insolvency count from Wikipedia, not from an opened page. Either open the book pages that give them, or mark them as ...
- **wall-street-crash-1929** (5)
  - No official inquiry record (for example the Pecora hearings) is in the library. The Federal Reserve History essay is the only official account available. A primary inquiry source would strengthen the counter-account.
  - Update library/bench/fama-2014-two-pillars.md with what section E of the Nobel Foundation copy (https://www.nobelprize.org/uploads/2018/06/fama-lecture.pdf, p. 376) says. It lists August 1929 to June 1932 as the largest of five declines on Figure 2. It ...
  - Update library/bench/richardson-2013-stock-market-crash-1929.md. Record that 381.17, 3 September 1929, 8 July 1932 and 23 November 1954 come from the chart 1 caption, and that the body text rounds them. Add n. 1 (Babson's 5 September forecast, the Babson ...
  - New source notes: Romer, C. (1990) 'The Great Crash and the Onset of the Great Depression', Quarterly Journal of Economics 105(3), 597-624; Meltzer, A. (2003) A History of the Federal Reserve, Vol. 1, University of Chicago Press, pp. 252-257; Galbraith, J. ...
  - A primary or scholarly source with 1929 NYSE trading volumes, brokers' loan totals by month, and margin-call or liquidation counts for 24-29 October 1929, for example Federal Reserve Bulletin 1929-1930 brokers' loan series.
- **hillsborough-1989** (6)
  - The library has no record of criminal proceedings after 2016. A source note for the 2019 trials would let the case state the full criminal outcome; as I understand it, there was a 2019 health-and-safety conviction of the club secretary. Until then the case ...
  - The 1989 and 1990 Taylor reports are not in the library. A note on the Interim Report would let the case cite Taylor directly instead of through the panel.
  - New source note: Lord Justice Taylor, 'The Hillsborough Stadium Disaster, 15 April 1989: Interim Report' (Cm 765, HMSO, August 1989), and the Final Report (Cm 962, January 1990). Facts needed: Taylor's findings on cause, on the Gate C decision, on the ...
  - New source note: the 2016 Hillsborough inquests' jury determinations and questionnaire answers (Hillsborough Inquests website / judiciary archive, 26 April 2016). Facts needed: the full list of questions and answers, the vote on unlawful killing, and ...
  - Open the GOV.UK page for the December 2023 government response to the Hillsborough report and record why it gives 97 deaths, in the Jones note or a new note.
  - Update library/bench/hillsborough-independent-panel-2012-report.md. Its Method says only the first 30 pages were read. The analyst has now read pp. 3-36 in full and pp. 94, 134, 169, 190, 192-193 and 359-360. Add the clock times (2.47pm, 2.54pm, 3pm, ...
- **itaewon-crush-2022** (6)
  - Korean National Assembly national investigation report on the Itaewon disaster (Liang ref 22) and the police / Office of the President reports (Liang refs 7, 17), for a stronger official counter-account.
  - Liang 2024 S1 Table (full event timeline) is not opened; open it and add any pre-18:34 warnings to the Liang note.
  - Add the Liang full-text facts the case uses (18:30 driveway decision, eleven calls, 22:15, 22:18, 22:28, 38,000, 380%/650%, 18.24 m2) to the liang-2024-seoul-crowd-crush note with the corrected locators.
  - Orchestrator: kim-2026-itaewon-early-warning-index is verified: true but still status draft and unreviewed. I re-opened its abstract on OpenAlex and every figure the case uses matches. It needs a skeptic review pass to reach status verified.
  - Add to liang-2024-seoul-crowd-crush note the full-text facts now cited in the case, opened at Europe PMC PMC11244771 on 2026-12-13: introduction para 2 (over 38,000 visitors, more than 3x the October average); section 'An empirical report of the disaster' ...
  - Source note for the Korean National Assembly 'National Investigation Report for Uncovering the Truth and Preventing Recurrence of the Yongsan Itaewon Tragedy' (2023), cited by Liang as ...
- **mina-hajj-crush-2015** (4)
  - Create a library note for the Iranian editorial 'Mass Fatalities in Hajj in 2015' (doi 10.5812/traumamon.43253; authors Ganjeh and Einollahi; abstract confirmed on OpenAlex 2026-12-13), so the case can cite it as a slug.
  - Any published result of the Saudi probe into Mina 2015, or an independent crowd-dynamics study of the event, for a stronger counter-account.
  - New source note for Mehrvarz et al. editorial 'Mass Fatalities in Hajj in 2015' (Trauma Monthly, 2016), doi 10.5812/traumamon.43253, abstract opened at https://api.openalex.org/works/doi:10.5812/traumamon.43253 on 2026-12-13. It gives 24 September 2015, at ...
  - Any published result of the Saudi probe the health minister ordered on 24 September 2015 (Saudi Ministry of Interior, Civil Defense or royal court statement), or a final official Saudi toll. Also any independent crowd-dynamics or witness study of Mina 2015 ...
- **love-parade-2010** (5)
  - Full anonymised reasoned order of the Landgericht Duisburg of 4 May 2020, which the court press statement (p. 3) says is published on the court's website. Not blocking.
  - gu-2025-collective-oscillations has verified: true but status: reviewed. Its own skeptic sign-off is still open. Not blocking.
  - Source note for the full reasoned order (Einstellungsbeschluss) of the Landgericht Duisburg, 6th Grand Criminal Chamber, of 4 May 2020 in the Love Parade proceedings. The press statement (p. 3) says it is published in anonymised form on www.lg-duisburg.nrw.de.
  - Update the gerlach-2021-loveparade-ursachen note. Its review says the no-cordon conclusion is on 'page 116', which is the PDF page. The printed pages are S. 111-116. The court counted 183 trial days; Gerlach S. 1 gives 184. The 16:31 fence opening was by ...
  - Any parliamentary (Landtag NRW) or police inquiry report on the Love Parade 2010, if one exists and can be opened.
- **the-who-cincinnati-1979** (5)
  - Cincinnati Task Force on Crowd Control and Safety report 'Crowd Management', 8 July 1980 (cited in NBSIR 81-2361, p. 29, ref. 1). It is the strongest official account and is not in the library. Not blocking: Fruin's workshop paper serves as the located ...
  - Update the ventre-1981-crowd-ingress note to record what appendix C holds and that it was opened. PDF pp. 61-74: J. J. Fruin, 'Crowd Disasters - A Systems Evaluation of Causes and Countermeasures', Port Authority of NY & NJ, prepared for the workshop of 4 ...
  - Separate source note for Chet Flippo, 'Rock & Roll Tragedy: Why Eleven Died in Cincinnati', Rolling Stone, 24 January 1980 (issue 309). Reprinted in NBSIR 81-2361, appendix C, PDF pp. 86-90. The scan's OCR is poor, so a cleaner copy is needed to confirm ...
  - Source note for the City of Cincinnati, Report of the Task Force on Crowd Control and Safety, 'Crowd Management', 8 July 1980, if a copy can be opened. Needed facts: door opening time, number of doors opened, crowd size, seating policy, and the ...
  - Open the full text of Johnson 1987 (Social Problems 34(4), 362-373; DOI 10.2307/800813) and record the number of interviews and any passage on trampling or climbing over the fallen. [Note now in library: johnson-1987-who-concert; check whether the request is done.]
- **london-riots-2011** (6)
  - Add official accounts of the 2011 police response and first night, if verifiable: HMIC 'The rules of engagement' (2011), Metropolitan Police '4 Days in August' (2012), Riots Communities and Victims Panel final report (2012), and LSE/Guardian 'Reading the ...
  - Home Office overview PDF has 35 pages, not 36 as an earlier analyst note says. Check the source note's page references. Printed page equals PDF page.
  - Fix locators in library/bench/home-office-2011-disorder-overview.md: the 5,175 total for 20 forces is on printed p. 10, footnote 6, not p. 9. Record page locators: p. 3 (first outbreak, peaks, 5,112 crimes, 4,105 and 4,681 arrests), p. 4 (crime types, ...
  - Official accounts of the first night and the police response: HMIC, 'The rules of engagement: A review of the August 2011 disorders' (December 2011); Metropolitan Police Service, '4 Days in August: Strategic review into the disorder of August 2011' (March ...
  - Participants' own account: Guardian and LSE, 'Reading the Riots: Investigating England's summer of disorder' (December 2011), and Newburn, Deacon, Diski, Cooper, Grant and Burch on participants' motives (DOI 10.1177/1741659016667438, already confirmed in ...
  - A source for the date and circumstances of the Mark Duggan shooting (IPCC investigation report, or a court or inquest record), and the Ministry of Justice statistical bulletin on the public disorder of 13 September 2012 (3,103 defendants by 10 August 2012) ...
- **st-pauls-riot-1980** (5)
  - Add the Avon and Somerset chief constable's report on 2 April 1980, and any later Bristol court or inquiry record, if a verifiable copy exists. A library text search for Bristol, St Pauls and St Paul's found none.
  - Peplow source note: OpenAlex gives publication_year 2017 for 10.1093/tcbh/hwx021, but the slug and year field say 2018. Confirm the print year and record both if they differ. [Note now in library: peplow-2018-public-inquiries-bristol-riot; check whether the request is done.]
  - Record column locators in library/bench/house-of-commons-1980-bristol-disturbance.md: col. 659 (statement at 10.55 am, raid, stones, reinforcements outnumbered, 200-300, withdrawal pending further reinforcements, riot shields, midnight, injuries, arrests, ...
  - A stronger official or scholarly counter-account: Joshua, Wallace and Booth, 'To Ride the Storm: The 1980 Bristol Riot and the State' (Heinemann, 1983); the chief constable of Avon and Somerset's report to the Home Secretary (April 1980) or any later ...
  - Full text of Ball 2012 thesis (UWE repository output 943122) or the Reicher and Potter companion paper (DOI 10.1111/j.2044-8309.1987.tb00758.x) as a note.
- **black-lives-matter-2020** (6)
  - Still open: a source that argues the 'summer of riots' side or gives national damage, death or arrest totals for 2020, so that rival 1 can be tested on scale and the counter-account is not limited to one city's inquiry.
  - nyc-doi-2020-nypd-floyd-protests: nyc.gov now returns 403 to scripts. Please record a stable mirror, for example an Internet Archive capture, in the note so the PDF can be re-opened later.
  - Minneapolis official account: 'Independent After Action Review of the City of Minneapolis Response to Civil Unrest' (Hillard Heintze for the City of Minneapolis, published 2022; URL to be confirmed on minneapolismn.gov). Needed: the day-by-day order of ...
  - New York State Attorney General, 'Preliminary Report on the New York City Police Department's Response to Demonstrations Following the Death of George Floyd' (July 2020, ag.ny.gov). Needed: its findings on force, and any NYPD response printed in it.
  - A national figure for property damage from the 2020 unrest, for example an insured-loss estimate from Property Claim Services as reported by a reliable outlet, or a peer-reviewed study arguing the riot account.
  - Update notes kishi-2020-acled-summer-demonstrations and nyc-doi-2020-nypd-floyd-protests to record what the case now cites. ACLED: footnote 7 (violent events include police-started violence), the Oregon before-and-after figures, force at over 5% against ...
- **capitol-january-6-2021** (4)
  - Court records on who led: the seditious conspiracy verdicts in United States v. Rhodes et al. (Oath Keepers, D.D.C., November 2022) and United States v. Nordean et al. (Proud Boys, D.D.C., May 2023), for example the Justice Department press releases on ...
  - A study of the people arrested for the Capitol breach, for example Robert Pape's Chicago Project on Security and Threats analysis of January 6 arrestees (2021), or a peer-reviewed survey of participants' prior beliefs and group ties.
  - Update source note select-committee-2022-january-6-final-report to record the chapter 8 pages now cited: p. 638 (Proud Boys instigated the Peace Circle assault; some entrants had not planned to), p. 644 (Proud Boys at the Capitol shortly after 11:00 a.m.), ...
  - A source for officer injury totals and causes of death on 6 January 2021, for example a Capitol Police or Metropolitan Police statement to Congress, or the relevant section of the Senate report if a count appears beyond pp. 1-2 and 22-27.
- **gezi-park-2013** (6)
  - Source note for the European Commission Turkey 2013 Progress Report, SWD(2013) 417 final, section 2.1, p. 5. Opened copy: https://www.ab.gov.tr/files/2013%20ilerleme%20raporu/tr_rapport_2013_en.pdf
  - Source note for the Council of Europe Commissioner's report CommDH(2013)24 (26 November 2013), cited in judgment para 20
  - Add to echr-2019-kavala-v-turkey Key findings the facts the case now cites from the judgment and the note lacks. Para 15: 2012 demonstrations, administrative suits by the Chambers of Architects and Landscape Architects, platforms including Taksim ...
  - Create a source note for the European Commission, Turkey 2013 Progress Report, SWD(2013) 417 final (October 2013), with the page numbers for 'overall peaceful', six dead including one policeman, and over 3,500 taken into custody. The copy on ab.gov.tr ...
  - Source note for the Council of Europe Commissioner for Human Rights report following his visit to Turkey 1-5 July 2013, CommDH(2013)24, 26 November 2013, https://rm.coe.int/16806db680 (cited in para 20 of the Kavala judgment).
  - A dated event chronology for Gezi after 31 May 2013 (e.g. Demirel-Pegg 2018 open repository copy, handle 1805/16938), or the date the park was finally cleared.
- **tahrir-square-2011** (5)
  - A verified official Egyptian fact-finding report on the January-February 2011 events. It would replace the HRW chapter as the counter-account.
  - A dated event record of the attacks on police stations, to settle their order relative to police force
  - An official Egyptian account of the January-February 2011 events. Specifically, the report or summary of the government-appointed national fact-finding commission on the 25 January events (reported around April 2011; exact title, publisher and URL to be ...
  - A verified source giving the dates and length of the 2011 Egyptian internet and mobile shutdown (e.g. Renesys/Dyn or an academic measurement paper with DOI).
  - Full text or a dated event record of the attacks on police stations (Kadivar and Ketchley 2018, case-study section, open access at DOI 10.1177/2378023118773614). [Note now in library: kadivar-2018-unarmed-collective-violence; check whether the request is done.]
- **gilets-jaunes-2018** (5)
  - Add to the assemblee-nationale-2021-maintien-ordre note the annex facts now cited by the case, all opened today at the verified_via URL. Hearing of 21 October 2020 (Bilancini and Rolland): the movement started after the fuel-tax announcement, the anti-80 ...
  - Update assemblee-nationale-2021-maintien-ordre. The 52,000 demonstrations figure is the Interior Minister's, counted by the ministry's monitoring centre (section I.C.1.a, footnote 53). The 2,000 injured police and gendarmes is the Interior Minister's ...
  - Add a verified source on the Gilets jaunes trigger (fuel tax, online petition), dated Saturday turnout, government concessions with dates, and the end of the movement.
  - Update ipcc-2020-thematic-study-public-order-events with facts read on the opened Chapter 1, 4 and 16 PDFs at https://www.ipcc.gov.hk/en/public_communications/ipcc_thematic_study_report.html: the bill proposed in February 2019 and the CHRF marches of 31 ...
  - Optional: read the Purbrick commentary (DOI 10.1093/police/paaa074, Policing 14(4), 836-839) and note its content.
- **hong-kong-protests-2019** (3)
  - Add to the ipcc-2020-thematic-study-public-order-events note the paragraphs now cited by the case, all opened today. 4.5: bill proposed February 2019; CHRF marches 31 March and 28 April, 12,000 and 130,000 against police counts of 5,200 and 22,800. ...
  - Update ipcc-2020-thematic-study-public-order-events with the Chapter 1, 4 and 16 facts listed in the gilets-jaunes entry: paras 4.5, 4.17-4.28, 4.104, 4.171, 4.208, 16.10, 16.24 and Chart 4-1. These were read on PDFs opened from ...
  - An independent dated series of police dispersal operations and protest violence in Hong Kong, June to December 2019 (for example, an academic event dataset).
- **leipzig-monday-demonstrations-1989** (6)
  - Leipzig: find a source with turnout for single Monday demonstrations in autumn 1989, for example 9 October. Candidates: Lohmann 1994 full text (the turnout series), or a published police or Stasi count. The case says none of the opened pages or abstracts ...
  - Leipzig: open the Opp and Gern 1993 full text if a legal copy exists. Two mechanism readings rest only on its abstract: the repression result and friend networks.
  - A turnout series for the Leipzig Monday demonstrations, including 9 October 1989: either the tables in Lohmann 1994 (World Politics 47(1), 42-101, DOI 10.2307/2950679, full text) or Opp, Voss and Gern 1995 (DOI 10.3998/mpub.13792) [Note now in library: lohmann-1994-informational-cascades; check whether the request is done.]
  - Update the bundestag-1994-enquete-sed-diktatur source note to record that pp. 91 and 207-210 were read, that PDF page numbers equal the printed page numbers, and the facts now cited from them (January 1989 arrests, p. 91; Tiananmen warning and May 1989 ...
  - The Pfaff 2006 book (DOI 10.1215/9780822387923), opened at the pages on Leipzig, or another opened source on Soviet non-intervention in 1989
  - Theorist: a model card for focal points and tacit coordination (fixed time and place as a coordination device)
- **occupy-wall-street-2011** (7)
  - Occupy: add an official city or police account, or the Garcia v. Bloomberg opinion (S.D.N.Y., 7 June 2012) as its own source note. Also add any later appeal ruling in that suit. As far as I know, the Second Circuit later reversed on qualified immunity, but ...
  - Occupy: open a page of Tufekci 2017 that makes the fragility argument, or keep the book as record only. The case says the argument was not traced to an opened page.
  - Official New York City account of the 15 November 2011 clearing of Zuccotti Park: the Mayor's statement or press release of 15 November 2011 (nyc.gov, Office of the Mayor), or an NYPD statement
  - Garcia v. Bloomberg, No. 11 Civ. 6957 (JSR), S.D.N.Y., 7 June 2012 (reported at 865 F. Supp. 2d 478), plus the later Second Circuit decisions in the same case
  - Reich, Adam (2017), Socius, DOI 10.1177/2378023117700651: open the text
  - Update the knuckey-2012-suppressing-protest source note: pages read (vi-vii, 1, 3, 6-13, 19, 88, 110 printed); the Adbusters call and planners (p. 7); the Garcia ruling (pp. 19, 110); that the 700 figure cites a New York Times article (p. 88); and that the ...
  - Update the conover-2013-digital-evolution-occupy source note's Key findings with the full-text figures now cited from Results: about 30% of retweets and almost a quarter of mentions in-group before the movement; more than 40% of users giving 64% of ...
- **facebook-emotional-contagion-2014** (4)
  - PubMed Central now shows a captcha to scripts, so the Kramer full-text paragraphs were checked against a PubMed Central page capture made earlier today in the session scratchpad. The capture matches the OpenAlex abstract, the sentence quoted in the Verma ...
  - A regulator or court finding on the experiment is still missing from the library (standing request).
  - Update kramer-2014-facebook-emotional-contagion. Its full text is open at https://pmc.ncbi.nlm.nih.gov/articles/PMC4066473/ and was opened by the analyst. Record: experiment dates 11-18 January 2012 (main-text para 7), a 10-90% omission chance per ...
  - Find any regulator or official action on the experiment, for example a 2014 statement by the UK Information Commissioner's Office or the Irish Data Protection Commissioner, or an FTC complaint filed in July 2014. Confirm each at its publisher page.
- **qanon-2017-2021** (6)
  - The House select committee's 6 January final report is still needed as a post-6 January official account (standing request).
  - Clifford, Kim and Sullivan 2019 (DOI 10.1093/poq/nfz049): record confirmed on Crossref and abstract on OpenAlex. It is cited inside three source notes but has no library note of its own. Write one so the case can cite the question-format critique directly.
  - Buntain and colleagues on Gab after the January 2021 removals (DOI 10.51685/jqd.2023.004) has no library note; the case mentions it only through the McCabe note.
  - Add a source note for the Final Report of the Select Committee to Investigate the January 6th Attack on the United States Capitol, H. Rept. 117-663, U.S. Government Publishing Office, December 2022 (govinfo.gov, collection GPO-J6-REPORT). Facts needed: ...
  - Update papasavva-2022-gospel-according-to-q to record the conflicting 8chan dates in the arXiv v3 text (section 2.2: December 2018; table 5 and section 5.3: November 2017). Also record section 2.1 (bans: Reddit 2018; Twitter, Facebook and YouTube 2020) and ...
  - Find independent polls that ask about specific QAnon beliefs and that run past 6 January 2021, for example the PRRI American Values Survey reports from 2021 onward. Confirm each at its publisher page.
- **freedom-summer-1964** (4)
  - The independent critique of the McAdam Freedom Summer findings is still missing; the request stays open. A full-text search of library/ finds only notes that cite McAdam 1986 in agreement (kruglanski-2014, arendt-1951, pfundmair-2022). An independent ...
  - New source note: Nepstad, Sharon Erickson and Smith, Christian (1999), 'Rethinking Recruitment to High-Risk/Cost Activism: The Case of Nicaragua Exchange', Mobilization: An International Quarterly 4(1). DOI 10.17813/maiq.4.1.8152670287r21558 (record found ...
  - Book record and, if any chapter is openly accessible, chapter notes for McAdam, Doug (1988), 'Freedom Summer', Oxford University Press. Crossref has chapter DOIs under the prefix 10.1093/oso/9780195064728.003, e.g. .0002 'America on the Eve of Freedom ...
  - Update us-doj-2016-neshoba-murders-report with page locators. The justice.gov PDF has 49 pages, and printed page numbers equal PDF page numbers. COFO and the Klan authorization are on p. 5; the 16 June church attack and the 3 p.m. arrest on p. 6; the 6 ...
- **us-housing-bubble-2008** (2)
  - Update fcic-2011-financial-crisis-inquiry-report. Digits in the govinfo PDF text layer are not lost: they are old-style figure glyphs U+F643-U+F64C (0-9), U+F642 (%) and U+F653 ($). Mapping them back recovers dates and figures. Checked against Public Law ...
  - Open the abstract of Mian and Sufi 2017, 'Fraudulent Income Overstatement on Mortgage Applications during the Credit Expansion of 2002 to 2005', Review of Financial Studies, DOI 10.1093/rfs/hhw104 (via ...
- **tea-party-2009** (5)
  - Harvard DASH now returns an AWS bot challenge for the Madestam manuscript, and Wayback is blocked by egress. This audit used the DASH bitstream PDF that another agent in this session downloaded earlier today: ...
  - Optional: add a primary movement document (for example a Tea Party umbrella group's own published account) or the Skocpol and Williamson 2012 book record. Either would let the counter-account section cite the movement's own account directly.
  - Source note for Mellon, American Journal of Political Science 2024, DOI 10.1111/ajps.12894 (critique of weather instruments). Open the text and record whether it discusses the Madestam et al. 2013 Tax Day rain instrument, and what it finds.
  - Open chapters of Skocpol and Williamson, The Tea Party and the Remaking of Republican Conservatism (Oxford University Press, 2012, DOI 10.1093/acprof:osobl/9780199832637.001.0001), or the 2011 edition the Madestam paper quotes at p. 85 and p. 93. Facts ...
  - Source note with the abstract or opened text of Parker and Barreto, Change They Can't Believe In (Princeton University Press, DOI 10.23943/princeton/9780691163611.001.0001), and of Tope, Pickett and Chiricos, Social Science Research (DOI ...
- **astroworld-2021** (5)
  - Still open: a police investigation summary, the 2023 grand-jury outcome, or the promoter's own published account. The counter-account could then cite a non-legislative primary dissent at a location.
  - Source note for the Houston Police Department's Astroworld investigation report (2023), from an official City of Houston or HPD page. The task-force note says it could not be opened there. Facts needed: time of the fatal injuries against the 21:38 log ...
  - Source note for the Harris County District Attorney's statement on the June 2023 grand jury decision about Astroworld (official Harris County DA page).
  - Open and note the Harris County officials' published response to the Texas Task Force on Concert Safety report (April 2022). The task-force note mentions press headlines that county officials rejected the report but did not open them. Also any public reply ...
  - Update house-oversight-2021-astroworld-letter to record what the analyst read on the release page: the Houston fire chief's statement that his staff warned the producers (para 3), and the release's claim that Live Nation has a history of safety fines and ...
- **london-bombings-2005** (4)
  - Add and verify the coroner's inquests report on the 7 July 2005 London bombings (Hallett, Rule 43 report, 2012). It is the strongest official account of conduct and rescue timing and is not in the library. The case currently uses the London Assembly review ...
  - Source note for the coroner's inquests: 'Coroner's Inquests into the London Bombings of 7 July 2005: Report under Rule 43 of the Coroners Rules 1984', Lady Justice Hallett, May 2011. It should be on the UK National Archives web archive copy of the 7 July ...
  - Source note for Rubin GJ et al. 2007, 'Enduring consequences of terrorism: 7-month follow-up survey of reactions to the bombings in London on 7 July 2005', British Journal of Psychiatry, doi 10.1192/bjp.bp.106.029785. Abstract opened on OpenAlex on ...
  - In london-assembly-2006-7-july-review, record paragraph locators: 2.1 (52 murdered, 700 injured, blast timing), 2.2, 2.4 and 2.5 (darkness, power surge, derailment), 2.37 to 2.70 (station arrival times), 3.38 (no records of carriage arrival times), 4.1 to ...
- **world-trade-center-evacuation-2001** (2)
  - Source note for Su JC et al. 2009, 'Driving Under the Influence (of Stress): Evidence of a Regional Increase in Impaired Driving and Traffic Fatalities After the September 11 Terrorist Attacks', Psychological Science, doi 10.1111/j.1467-9280.2008.02257.x. ...
  - In national-commission-2004-911-report, record printed-page locators: p. 285 (8:46:40, floors 93-99), p. 287 (self-started evacuation, relatively calm and orderly, fire wardens, Morgan Stanley security, FDNY order by 8:57, the 8:49 exchange), pp. 288-289 ...
- **covid-infodemic-2020** (7)
  - Source note for the WHO/UN joint statement of 23 September 2020 (who.int) and for Resolution WHA73.1, so they no longer ride inside who-2020-situation-report-13-infodemic (already filed by analyst; still open)
  - Source note for Ecker et al. 2024, Nature 630(8015) 29, doi 10.1038/d41586-024-01587-3, with its text read (already filed; still open)
  - Add a separate source note for the joint statement 'Managing the COVID-19 infodemic: Promoting healthy behaviours and mitigating the harm from misinformation and disinformation' (WHO, UN, UNICEF, UNDP, UNESCO, UNAIDS, ITU, UN Global Pulse, IFRC; 23 ...
  - Add a source note for World Health Assembly Resolution WHA73.1 (May 2020, COVID-19 response), with the resolution text from WHO IRIS or the WHA73 documents page. Facts needed: adoption date and the operative paragraphs on the infodemic and mis- and ...
  - Add a source note, with text read, for Ecker, Roozenbeek, van der Linden, Tay et al. 2024, Nature 630(8015), 29, doi 10.1038/d41586-024-01587-3.
  - Update allen-2020-fake-news-ecosystem. The full text (PMC7124954), Results para 1, gives the data window as January 2016 through December 2018. The note currently says the dates are not in the abstract and does not record this.
  - Check van-bavel-2020-covid-response. The PubMed abstract (PMID 32355299) lists threats, social and cultural influence, science communication, moral decision-making, leadership, and stress and coping. It does not mention misinformation, yet the note's 'What ...
- **ice-bucket-challenge-2014** (5)
  - Update library/bench/ni-2014-ice-bucket-transmissibility.md to record the full text read (PMC4267700): its Replication and critique line 'Net worth may stand in for follower count' should note that Results para 1 reports follower and like counts were not ...
  - The ALS Association's own published reports on Ice Bucket Challenge spending, as an official account for the counter-account section (already filed by analyst; still open)
  - Update ni-2014-ice-bucket-transmissibility. The full text is open at PMC4267700 (PMC OAI service). Record: 145 videos viewed up to 13 September 2014; nominees with no online response assumed to have declined; 247 nominations, 12 to people who had already ...
  - Add a source note for the ALS Association's own published account of Ice Bucket Challenge receipts and spending: its annual reports or impact statements on als.org, URL to be confirmed by fetching. Facts needed: total received, spending by category and ...
  - Update sohn-2017-ice-bucket-delivers. Record the publication date of 19 October 2017 shown on the nature.com page, and the paragraph-count rule used by cases: body para 1 is 'In the spring of 2014'; standfirst, headings and pull quote are skipped; 29 ...
- **justine-sacco-2013** (5)
  - The earlier request still stands: a source note for IAC's public statement on the dismissal (December 2013). It would give the case a primary-source counter-account.
  - Ronson, Jon. 'How One Stupid Tweet Blew Up Justine Sacco's Life', The New York Times Magazine, 12 February 2015 (Laidlaw reference 87 gives the title as 'How One Stupid Tweet Ruined Justine Sacco's Life'); ...
  - Vingiano, Alison. 'This Is How a Woman's Offensive Tweet Became the World's Top Story', BuzzFeed News, 21 December 2013. Facts needed: the 30,000 and 100,000 retweet counts, their measurement method, and any timestamps
  - A contemporaneous report of IAC's public statement on the dismissal (December 2013), from a major outlet or IAC itself
  - Update laidlaw-2017-online-shaming-privacy note: record that the one-day counts come from BuzzFeed (reference 27), the relay tweet from Valleywag (reference 26), and that the citation for the target's intent explanation points to reference 15 (Reidenberg ...
- **ira-troll-farm-2016** (5)
  - Update mueller-2019-russian-interference-report note: record printed Volume I page numbers used (pp. 1, 14, 15, 26, 28, 29, 33), the 16 February 2018 indictment date on p. 174, and the campaign-affiliate promotion passage on p. 33
  - Update ssci-2019-russian-social-media note: add printed page numbers for findings 1-8 (pp. 4-8), finding 6 (petitions, personal data, self-defence courses, rally help), p. 20 expert statements that the aim is not to persuade, p. 22 call for sobriety, p. 51 ...
  - Update eady-2023-ira-exposure-2016 note: Method says sample size not given; the full text gives 1,496 respondents with 70% (n = 1,042) exposed, retweets 75-80% of exposure by election day, about 4 vs 106 vs 35 posts a day, the nine-times partisan gap, the ...
  - Open the full text of Howard et al. 2018, The IRA, Social Media and Political Polarization in the United States, 2012-2018 (https://digitalcommons.unl.edu/senatedocs/1/) and record page locators for platform order, 30 million sharers, April 2017 ad peak ...
  - Any verified study measuring the effect of IRA exposure on trust in institutions or perceived division (not vote choice), for example individual-level panel or experimental work post-2019

#### Added 2026-12-19 (QAnon case fix)
- New note: Buntain, Innes, Mitts and Shapiro 2023, "Cross-Platform Reactions to the Post-January 6 Deplatforming", Journal of Quantitative Description: Digital Media, doi 10.51685/jqd.2023.004. cases/digital/qanon-2017-2021 cites it through the mccabe-2024 note.

## 6. Exact first steps for phase 8

1. Read this file, `CLAUDE.md`, `PROGRESS.md` (Next action) and `DECISIONS.md`. Run `python3 tools/validate.py` (expect 0 errors) and `python3 -m pytest simulations -q` (expect all pass) to confirm the starting state.
2. Fix the tools first (W1, W2), so counts and checks are honest before any synthesis claims rest on them.
3. Clear the ledger gaps (W3, W4): the skeptic drafts the claims, the librarian countersigns.
4. Write `synthesis/unified-model.md` (theorist): one model that links the 8 branches, built only from verified cards with their grades shown, the cases that test each link, and the frontier review's Shown, Suspected and Unknown bins. Every link cites `[[card-slug]]` and carries its grade.
5. Final `mind/` pass (theorist): bring the 00-08 reasoning files and the 12 playbooks into line with the phase 4 case procedure, the phase 5 review and the synthesis.
6. Full-repo red-team (skeptic): draw a seeded 20% sample across every type (cards, claims, sources, cases, frontier, applications, exams, mind, synthesis), re-audit from scratch, gate at 10% or fewer fails, all fixed. Start with `frontier/review.md` (W22) and the files listed in section 4.
7. Run `python3 tools/build_index.py`, `python3 tools/validate.py`, `python3 tools/stats.py`; update README stats and `PROGRESS.md`; commit and push.
