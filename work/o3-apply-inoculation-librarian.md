# O3 apply: inoculation, librarian (owner part)

Date 2026-12-27. Worklist: `work/o3-impact-inoculation.md`. Written from the two new notes, with the sources opened again today.

## Opened today

- Crossref `10.21203/rs.3.rs-6660774/v1` (posted-content, preprint, 26 May 2025, five authors, relation empty) and the OpenAlex record and abstract (preprint, not retracted, 1 citing work).
- Research Square page (200) and the supplement docx, converted to text. Read: Table S3 (totals 19,260 / 30,530 / 12,331; arms 9,228, 5,015, 1,458, 1,246, 1,150, 729, 377, 57; multi-phase 2,711 and 1,466), Table S6 (multi-phase model `~ .trt * phase`, 30,530 data points), Table S7 (all seven arms), Table S9 (phase rows 0.154 and 0.181 on ability, 0.109 and 0.168 on criterion; inoculation at 4 weeks -0.221, -0.329 to -0.112; table note "VS posttest and Control"). Every Sun figure used below was read there.
- OpenAlex and Crossref title searches for a journal version of the preprint: none (only the preprint and the ScienceDB dataset record).
- Crossref `10.1016/j.chbr.2026.101471` (journal article, volume 24, December 2026, relation empty, 70 references) and the OpenAlex record and abstract (online 18 November 2026, not retracted, 0 citing works). The den Elzen full text was not re-opened; its figures are taken from the note signed today.
- OpenAlex `is_retracted` for the five older papers: all false.

## Changed (each: `status: draft`, `reviewer_agent` cleared, `last_checked: 2026-12-27`, one `o3_p8` record)

### library/frontier-2020s/higham-2024-difference-scores-discernment.md
- L54 bullet cured. The lead line now says three later works; Seabrooke 2025 still has no note of its own (grep of `library/` for its DOI: recorded here and in `roozenbeek-2022-inoculation-videos` only); the other two have notes.
- L56 bullets cured. Sun bullet rewritten from the note's Method and Key findings: 14 papers, 25 experiments, 19,260 people, 729 in inoculation arms; inoculation ability 0.002 (-0.127 to 0.144), criterion 0.104 (0.008 to 0.212); media literacy 0.078 (-0.002 to 0.161) and 0.106 (0.049 to 0.157); incentives 0.199 (0.089 to 0.314). The 30 experiments and 30,530 are named as the multi-phase base. The three-to-four-week sentence is now: the abstract reads it as a late gain; the supplement's rows are shifts shared with control; the inoculation row at 4 weeks is -0.221 (Tables S6, S9; the reading is the note's). "So the null is not uniform" is gone. Limits carried: preprint, 29 of 44 papers without data, papers not named, overlap not confirmed.
- Added sentence cured, as a third bullet: [[den-elzen-2026-bad-news-youth]], from its Method, Key findings and Replication sections. Carries: registered by the paper's own statement (registry 403), 2,010 people, AUC 0.75 against 0.76, p = .071; the registered measure was a difference score and AUC was analysed instead; d = 0.18; exploratory d = 0.22 and d = -0.12; limits.
- One fact found today and stated in the bullet: den Elzen's Crossref reference list does not include Higham 2024. It cites Modirrousta-Galian and Higham 2023 and takes AUC from there. So the bullet says the team applied "the kind of measure this paper recommends", not that it followed this paper.

### library/frontier-2020s/simchon-2026-inoculation-sdt-meta.md
- L42 first bullet cured: same Sun facts as above, link added, "no note / no weight" line removed, overlap with this paper's 33 experiments stated as likely and not confirmed (note, Independence).
- L42 second bullet cured: den Elzen added with its authors' account of the gap (different method, or the wider set of interventions here). One closing sentence says neither settles the dispute.

### library/frontier-2020s/modirrousta-galian-2023-gamified-inoculation.md
- L42 first bullet cured: Sun restated and linked, same facts.
- L42 second bullet cured: den Elzen as the first large outside test of one of the two games held in the library (grep of `library/` for Bad News and Go Viral), using this paper's AUC and bias measures, same pattern.
- L45 (librarian's call): "The strongest opposing source" replaced by "the first held source to argue that the games shift response bias and do not improve discrimination", with the fresh outside sample named. "First opposing source" alone would be wrong: `maertens-2021` is older and sits in the claim's opposing list on durability.
- Added beyond the impact file (carryback place 2): the lab's own 2025 rerun, recorded in the higham-2024 note without a note of its own, is named without weight. It found no change in bias over its whole sample, which bears on this note's second Key finding.

### library/frontier-2020s/lu-2023-inoculation-meta.md
- L128 cured: two outside teams lean toward the critics, both linked; the 33-experiment analysis stands against; "None of the three" is now "None of the five works"; the preprint does not name its papers, so it is not a re-estimate.
- Added beyond the impact file, one short paragraph: on the one outcome this note is cited for (lower ratings of false items), den Elzen's d = 0.18 (0.09 to 0.27) is set beside Lu's -0.37 for the 24 immediate studies, with the caution that the two are not like for like. No grade statement.

### library/frontier-2020s/maertens-2021-long-term-inoculation.md
- L40 cured: den Elzen added (post items build on this paper's, same Tetris control, d = 0.18, no discernment gain, day of play only, so no test of the long-term result).
- Added beyond the impact file: [[maertens-2025-booster-shots]] linked (same group, abstract only: games appear to fade faster; boosters strengthen fading effects). It was held and missing from this note. An absence line on outside retests of the Experiment 2 decay, with its search (grep of `library/` for the slug, Bad News and Tetris; Sun's follow-up rows mix time with study). This is the twin of the inoculation card's L87 line.

### library/frontier-2020s/sun-2025-prebunking-ipd-network-meta.md
- L58 cured: one sentence links [[den-elzen-2026-bad-news-youth]].
- Lead taken: accuracy-prompt figures added to Key findings from Table S7, read by me today: ability 0.044 (-0.101 to 0.203), criterion 0.002 (-0.091 to 0.086), 1,150 people. The frontier file may now carry them from the note.
- L72 left for the orchestrator, as instructed. The note returns to draft because its body changed; the skeptic re-signs.

## Unchanged

### library/frontier-2020s/den-elzen-2026-bad-news-youth.md
The impact file lists only L69 (Cards that depend on it), which the orchestrator regenerates. It already links the Sun note. Status stays `verified`.

## Declined

None of the impact file's bullets was wrong against the notes or the supplement.

## For the orchestrator (my own files, outside the impact list, not touched)

- `library/frontier-2020s/sun-2025-prebunking-ipd-network-meta.md` L66 to L67 ("Those files say the result covers 30 experiments and 30,530 people"; "The files also report a gain after three to four weeks") and `den-elzen-2026-bad-news-youth.md` L65 ("The files that name it say ...") describe the cards as they were this morning. They go stale once the theorist and skeptic finish. Reword with the deps refresh.
- "Cards that depend on it" in `maertens-2021` (topics only) and `lu-2023` (no frontier files) are older than today's format; left for `work/deps_o3.py`.

## Twins in other owners' files (all already in the impact file unless marked new)

- `map/7-media-digital-crowds/misinformation/prebunking.md:66`: den Elzen "abstract only; no source note and no weight". Now [[den-elzen-2026-bad-news-youth]], full text read.
- `map/7-media-digital-crowds/misinformation/prebunking.md:67`: "30 experiments and 30,530 people" and the three-to-four-week gain. Post-test base is 14 papers, 25 experiments, 19,260 people, 729 in inoculation arms; the week rows are phase shifts shared with control.
- `map/2-social-influence/persuasion/inoculation-theory.md:76`: same two errors, plus "no note of its own" for both papers.
- `ledger/claims/prebunking-durability.md:64` and `:68`: same; also "outside find without a note".
- `frontier/frontier-misinformation-and-correction.md:262`, `:251`, `:270` and `frontier/review.md:897`: same.
- New: `frontier/frontier-misinformation-and-correction.md:270`: the accuracy-prompt arm figures are now in the Sun note (ability 0.044, -0.101 to 0.203; criterion 0.002, -0.091 to 0.086; 1,150 people).
- New: any file that says den Elzen "applied the measure Higham recommends" should say it took AUC from Modirrousta-Galian and Higham 2023; Higham 2024 is not in its reference list (Crossref, 70 references).
- New, optional: `library/frontier-2020s/maertens-2025-booster-shots.md:41` (not in my file list) says the response-bias objection applies to the game arm; a pointer to den Elzen would fit.

## Changelog rows owed

None (no claim in my files; no grade moved).

## Checks

- `python3 tools/wording_check.py --offline --cross --paths <file>` on each of the six changed notes: 0 prose hits, 0 long quotes.
- Own 7-word scan of the six bodies against the two abstracts (OpenAlex, fetched today): 0 runs.
- `python3 tools/validate.py | grep -E "^ERR|error\(s\)"`: `validate: 0 error(s)`. The new warnings are the expected "verified file links a draft note" lines for the five older notes until the skeptic re-signs.
