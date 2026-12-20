# Librarian fix batch, part B (notes l to z), phase 8 step 2: handoffs

Written by the librarian (part B), 2026-12-20. Record key in every changed note: `librarian_fix_p8`. Not a repo note.

## For the orchestrator

- 70 notes changed in `library/`, all with slugs from l to z. All are now `status: draft` with `reviewer_agent` empty and `last_checked: 2026-12-20`. List at the end.
- No grade is touched by this batch. No changelog row is owed.
- No new note and no new source. Every later item added is a note the library already holds.
- Validator after the batch: 0 errors, 2382 warnings (verified files that link draft files, and the `loss-aversion` grade labels the skeptic already handed off).
- Wording check, `python3 tools/wording_check.py --offline --notes <70 slugs>`: 0 prose hits, 0 quote-rule hits.
- W41: about 39 of the 70 notes were `verified` before this batch and are draft now (my count of the status lines read before editing; the other 31 were draft already from today's rewording). Verified cards, claims and cases that cite them need the skeptic's re-sign of the notes before the gate.
- Owed, not done by me: the countersign of the skeptic's 25 changed claims (`work/fix-skeptic-ledger-handoffs.md`, "For the librarian"). My brief limited me to library notes in my half.
- `work/README.md` says "Current count: 32". The folder holds 38 files with this one.

## Fixes applied, by list

| list | notes |
|---|---|
| L-A (stale "no note" lines) | mawson-2005 (X0056), mogan-2017 (X0058), rennung-2016 (X0063), navajas-2018 (X0060), perrin-1981 (X0061), quarantelli-1954 (X0062), schelling-1971 (X0065), ross-arguedas-2022 (X0072); twins: reicher-2012, schkade-2010, schelling-1978 |
| L-B (later items added) | tetlock-2015 (X0082, X0225), muchnik-2013 (X0109), lohmann-1994 (X0107), schkade-2010 (X0112), sunstein-2009 (X0134), sornette-2003 (X0115), van-knippenberg-2013 (X0119), nyhan-2023 (X0124 to X0127, X0130), richerson-2004 (X0131), sherif-1936 (X0132), shiller-2019 (X0133), vosoughi-2018 (X0135), salganik-2006 (X0157, X0223), mclean-2016 (X0191), wermers-1999 (X0207), reicher-2012 (X0194), romero-2011 (X0195), state-2015 (X0202); link-only: mueller-vahl-2022 (X0243), tajfel-1979 (X0224), maier-2022 (X0240) |
| L-C (stale or contradicted) | lakonishok-1992 (Frey abstract line), nyhan-2023 (Bagchi line), sibley-2016 (Leong line), sunstein-2009 (two links) |
| Appendix A (links only) | letexier-2019, mercier-2020, minsky-1986, noelle-neumann-1984, scharfstein-1990, watts-2007, weizsacker-2010, lebon-1895, lorenz-2011, mackay-1841, milgram-1974, moscovici-1980, reicher-1984, reicher-2011, rogers-2003, soros-1987, surowiecki-2004, watts-2002, piccardi-2025, rathje-2021, plus every Appendix A line inside the L-A, L-B and L-C notes. A re-run of the DOI scan over notes l to z now returns no line. |
| Wording flags (W44) | national-commission-2004 (floor qualifier cut; printed p. 289 re-read), mrkva-2020 ("reject" softened to the abstract's hedge), notturno-2013 (agreement narrowed to the two stated points), sheppard-2006 (hedge restored), tay-2026 (definition follows the abstract), scharfstein-1990 ("apply" softened to "discuss"), snow-1986 (field research no longer credited to the authors), weng-2013 (holds: the abstract's second sentence glosses infectious diseases as simple contagions; bullet reworded to say so) |
| Wording flags 4, stale lines | sibley-2016, navajas-2018, watts-2007 (Beaman linked; Hinz 2011 still has no note and the line says so), mercier-2020 |
| Twins triage | pew-2012 (TW1 C6-60: Method now gives what the methodology page says; the "not described" coding line and the "None yet" cards line corrected), pew-2011 (TW2 C4-68: September 2010 survey date on the two bullets) |
| Skeptic handoff | salvi-2025 (item 1: `shares_authors_with: [liu-2025-llm-incentivized-humans]` set), walasek-2024 (item 2: copied run reworded; the RePEc abstract was re-opened and the sentence had two runs, of 9 and 7 words) |
| Theorist and skeptic handoffs, "Cards that depend on it" | stray-2026 and pew-2012 ("None yet" was false). Citing files also named in six notes that were draft already: pfaff-2003, wan-2025, leong-2025, lederrey-2018, park-2018, lucchini-2022; and in walasek-2024. |

Salvi and Liu, the evidence. Crossref (`works/10.1038/s41562-025-02194-6`) gives Francesco Salvi as first author. The arXiv record for 2505.09662 lists 40 authors, the second being Francesco Salvi. OpenAlex author record A5084817430 (one ORCID) lists both works. With the link, `independence_units` in `tools/validate.py` counts 5 units on the supporting side of `llms-persuade-as-well-as-humans` (it counted 6) and 4 on the opposing side.

## Where I departed from the triage text, and why

- lohmann-1994 (X0107). The triage sentence says exit "and the local ties it broke" are part of the explanation. The pfaff-2003 note says the abstract does not spell out that step. My sentence stops at the inverted U and says so.
- schkade-2010 (X0112). The triage calls hobolt-2023 "the closest independent test". The note already gave that name to gronlund-2015. The paragraph now lists three outside experiments and calls hobolt-2023 the closest test of free talk by a third team. Strandberg 2017 is marked as sharing an author with Grönlund 2015.
- tetlock-2015 (X0082). The triage says the Katsagounos training arm "did not give a significant gain". I added that its abstract reads the arm as preliminary support, and that the note's full-text reading contradicts this, so a reader of the abstract is not surprised. mandel-2014 is linked as bearing on expert accuracy in general, not on the tournament.
- nyhan-2023 (L-C). The Bagchi letter is about the companion feed paper, guess-2023-feed-algorithms. The sentence says so, and says the letter does not analyse this study's data.
- reicher-2012 (X0194). The triage wording for the Hollander finding shared a 10-word run with the abstract once I wrote it out. Reworded.
- van-knippenberg-2013 (X0119). The first draft of the context sentence shared a 9-word run with the Antonakis abstract. Reworded before saving.
- navajas-2018 (X0060). Kept the abstract's statement and the note's per-question result as two sentences, each with its source.
- schelling-1971 (X0065). "segregation" became "high segregation", as the Bruch and Mare abstract has it.

## Items declined, and why

- L-B "Optional, counted as holds" for my half: liang-2024 (X0239), pfander-2025 (X0244), roozenbeek-2022 (X0247). The triage counts them as holds; each new link would open the citing files to drift (W30) for no defect.
- "Cards that depend on it" in six verified notes: lee-2025, ma-2013, st-onge-2023, strandberg-2017, simoiu-2019, terren-2021. Their lines are topic lists and are not false. Naming the citing files would drop six verified notes to draft for no correction.
- paez-2015 (T3 incidental). The note has one `## Thesis` heading as of this run. Nothing to merge; the file was not touched.
- pew-2012, first-two-days tone shares (77% supportive, 7% skeptical or negative, 17% from 7 March). I read them on the report page today. The brief keeps the twins note-gap lists out of scope, so they are not in the note. Still an open librarian request.
- Incidental copied runs listed in T1 for wan-2025, leong-2025, lederrey-2018, pfaff-2003 and wagenmakers-2016: the wording check shows 0 prose hits for all five. Already fixed in today's wording batch.
- The five generic runs in `work/wording-flags-4.md` ("Tool gap") were left as that file left them.
- abrams-1990 (two notes, one DOI), ardia-2025, frey-2014, huang-2016, becker-2019, enikolopov-2020, gauthier-2026: part A's half.

## Downstream lines that still need a change (W30)

I ran `python3 tools/twins.py --slug` for each note that gained a later item or a corrected detail, and grepped `map/`, `ledger/claims/`, `cases/`, `frontier/`, `mind/`, `methods/`, `applications/` and `exams/`. The downstream lines T1 listed for my notes are in place: pfaff-2003 in the preference-falsification claim and card and in critical-mass; hobolt-2023 and strandberg-2017 in group-polarization; abrams-1990 in the conformity claim; juul-2021 in narrative-economics; hou-2020 in limits-to-arbitrage; frey-2014 in institutional-herding-is-modest; hollander-2017 in automatic-obedience; st-onge-2023 in simple-versus-complex-contagion; lederrey-2018 in social-influence-makes-hits-unpredictable. I read the pfaff, hollander and mercier lines; they agree with the notes.

Still wrong or still open:

### For the analyst

- `cases/physical/world-trade-center-evacuation-2001.md:40`. The substance is right (the case never had the floor qualifier that I cut from the note). The line shares an 8-word run with printed p. 289 of the Commission report, starting "could begin an orderly ...". Suggested: "Per the Commission, a second South Tower announcement told civilians they could start to leave in an orderly way if conditions called for it, and it too matched no prewritten instruction ([[national-commission-2004-911-report]], p. 289)."

### For the skeptic (ledger)

- `ledger/claims/llms-persuade-as-well-as-humans.md`. The Salvi to Liu link now exists. The validator counts 5 supporting units, the same as the hand count. The body sentence about the gap between 6 and 5 can be cut. The `skeptic_fix_p8` record lines that describe the missing link are history.
- `ledger/claims/influencers-start-cascades.md:51` says Hinz 2011 has "no note yet". That holds (searched: library grep for 10.1509/jm.10.0088 and "Hinz"; only the watts-2007 note names it).

### For the theorist

- `map/5-judgment-uncertainty/heuristics-prospect/loss-aversion-model.md`, lines 16 and 56, still carry "about 1.07 and not significantly above 1" (7-word run with the Yechiam and Zeif abstract at RePEc). The skeptic handed this off already. The note now reads: "the coefficient came out near 1.07, which the authors do not find reliably above 1".
- `map/4-collective-dynamics/networks/network-degree-and-hubs.md`. A dated frontmatter caution (line 22) says Beaman 2021 has no source note. `beaman-2021-network-targeting` exists (verified; draft today for wording only). The card body does not cite it. Optional sentence for the seeding evidence: "A field experiment across 200 Malawian villages found that targeting network-central farmers mattered for getting diffusion started ([[beaman-2021-network-targeting]], Method and Key findings; abstract only, no effect sizes)."
- Optional, T1 marked not material: `social-proof`, `cumulative-advantage` and `feedback-loops` cite muchnik-2013 with neither later field study. Boundary clause if wanted: "In a paid market with well-known films the bias faded fast ([[godinho-de-matos-2016-culling-the-herd]]); on two beer-rating sites the pull of a first rating was still visible after 20 or more ratings ([[lederrey-2018-when-sheep-shop]], observational)."
- Optional, T1 marked not material: `freud-leader-identification` line 54 cites van-knippenberg-2013 without the experiments in antonakis-2021.

### For librarian part A

- `library/bench/gal-2018-loss-of-loss-aversion.md:40`: "[[mrkva-2020-moderating-loss-aversion]] reports loss aversion in five samples and rejects the view that it is a fallacy." The Mrkva abstract says the authors cast doubt on that claim (wording-flags-3). Corrected sentence: "[[mrkva-2020-moderating-loss-aversion]] reports loss aversion in five samples and says its results cast doubt on the view that it is a fallacy."

## Run check

Two checks. First, `tools/wording_check.py --offline` over the 70 notes: 0 prose hits (one hit of 7 tokens against the Pew page appeared in pew-2011 after my first edit and was reworded). Second, a one-off scan of the 70 files, records included, against every abstract opened for this batch (OpenAlex, Europe PMC, EconPapers, RePEc, arXiv, PubMed, the three Pew pages) and every abstract in the wording cache, 7 tokens: no run in any sentence I wrote. The scan lists four older runs (schelling-1971, ross-arguedas-2022, salganik-2006, stray-2026); the repository tool classes each as a quote or exempt, and I did not touch them.

## Not checked

- Full texts. Statements marked "per that note" rest on verified notes and were not re-read at the source today: the Mercier per-question result, the Hobolt 724 and 86, the Epstein shortfall (549 users, 16 worlds, preregistered 1,000), the Katsagounos section 4.3 reading.
- Appendix A link-only edits: the DOI in the sentence was matched to the note's `doi_or_url`, and figures in the sentence were compared with the linked note. The linked papers were not re-fetched for link-only edits.
- The 25 claims awaiting countersign were not opened, except the lines read for the downstream check above.

## Files changed (70)

bench: lakonishok-1992-institutional-trading, lederrey-2018-when-sheep-shop, letexier-2019-debunking-spe, lohmann-1994-informational-cascades, mawson-2005-mass-panic, mclean-2016-academic-research-predictability, mercier-2020-not-born-yesterday, minsky-1986-stabilizing-unstable-economy, mogan-2017-synchrony-meta, muchnik-2013-social-influence-bias, national-commission-2004-911-report, navajas-2018-debates, noelle-neumann-1984-spiral-of-silence, notturno-2013-soros-popper, perrin-1981-asch-child-of-time, pew-2011-tea-party-religion, park-2018-long-range-ties, pew-2012-viral-kony-video, pfaff-2003-exit-voice-dynamics, quarantelli-1954-panic, reicher-2012-working-toward-experimenter, rennung-2016-synchrony-prosociality-meta, romero-2011-hashtag-diffusion, scharfstein-1990-herd-behavior-investment, schelling-1971-dynamic-models-segregation, schkade-2010-deliberation-extremism, sheppard-2006-panic-prone-public, sibley-2016-information-content-sentiment, snow-1986-frame-alignment, sornette-2003-stock-markets-crash, state-2015-equal-sign, van-knippenberg-2013-charisma-critique, watts-2007-influentials, weizsacker-2010-follow-others, weng-2013-virality-community, wermers-1999-mutual-fund-herding.

core-50: lebon-1895-crowd, lorenz-2011-social-influence-wisdom, mackay-1841-delusions, milgram-1974-obedience, moscovici-1980-conversion, nyhan-2023-like-minded-sources, reicher-1984-st-pauls, reicher-2011-mad-mobs, richerson-2004-not-by-genes-alone, rogers-2003-diffusion-innovations, salganik-2006-music-lab, schelling-1978-micromotives, sherif-1936-social-norms, shiller-2019-narrative-economics, soros-1987-alchemy-finance, sunstein-2009-going-to-extremes, surowiecki-2004-wisdom-of-crowds, tajfel-1979-intergroup-conflict, tetlock-2015-superforecasting, vosoughi-2018-true-false-news, watts-2002-global-cascades.

frontier-2020s: leong-2025-sentiment-replication, lucchini-2022-reddit-committed-minorities, maier-2022-nudging-publication-bias, mrkva-2020-moderating-loss-aversion, mueller-vahl-2022-social-media-illness, piccardi-2025-feed-reranking, rathje-2021-outgroup-animosity, ross-arguedas-2022-echo-chambers-review, salvi-2025-conversational-persuasiveness-gpt4, stray-2026-prosocial-ranking-challenge, tay-2026-short-format-claims, walasek-2024-loss-aversion-meta, wan-2025-reach-reinforcement.
