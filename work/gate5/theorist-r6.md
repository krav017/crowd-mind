---
id: theorist-r6
type: note
title: Theorist fix passes after round 6 (2026-12-20)
status: draft
author_agent: orchestrator
reviewer_agent:
last_checked: 2026-12-20
---

# Theorist fix passes, round 6 (common rules)

Today is 2026-12-20. Repo /home/user/crowd-mind. Do not run git (not even git status). Scratch scripts go in your own subdirectory under /tmp/claude-0/s/111493159849/scratchpad/.

Other theorist passes run in parallel on OTHER files. Edit only the files in your pass list. Re-read a file from disk immediately before each edit and use targeted replacements, never a whole-file rewrite. NO pass edits `frontier/review.md` except T-R.

SCOPE FREEZE (owner decision 2026-12-20): no new library notes will be written. Where a fix would need a source the library does not hold, narrow the sentence to what the library holds, name the outside study only as an outside find (never as support), and record the search as `(searched: ...)`. Sweep reports sometimes ask for new notes (Enríquez 2024, Oswald 2025, Xiang 2026, Anadu 2023 revision, Falkenberg 2024, Jovancevic 2026, Briola 2023): apply this rule to each.

Sources of the work:
- `work/gate5/r6-fixlist.md` (items 1 to 14; sections C1, C2, C3) and each failed file's `redteam_r6` frontmatter block.
- Sweep reports `work/gate5/sweep-r6-g1.md`, `-g2.md`, `-g3.md`, `-g4.md`: each finding gives the file line, the full-text location and the theorist fix.
- Skeptic signing reports, collected in `work/gate5/sign-r6-results.md` (stale citing sentences by file:line).
- Librarian reports, collected in `work/gate5/librarian-r6-results.md`.

Write ONLY from the library note as it now stands, at the location it records. Cite only notes with `verified: true`. If a note you need is still `status: draft` or the note does not hold the figure the sweep report gives, do not use the sweep's figure: say so in your report and leave the line narrowed. The sweep reports are pointers, not sources.

For a hypothesis file, keep the reopen bar: located citations in What is already tested; a genuinely untested claim; the window inside the hypothesis sentence; numbered one-sided Confirms with Refutes as every other result; a not-run precondition; power with labelled assumptions (recompute when a design input changes; show the arithmetic or the simulation seed); a Searched section; Current grade says what each near-test changes; grade `hypothesis`. If a finding shows the hypothesis as posed is already answered, restate it openly: keep only what is untested, say what was known when it was restated, and set the break date openly.

Twins must agree: the same number, location and hedge in the theme file, the hypothesis file, the card, the ledger claim and review.md. List every twin outside your pass with file:line in your report (T-R and the skeptic pick them up).

For every file you change: `status: draft`, `last_checked: 2026-12-20`, and a frontmatter block under the NEW key `theorist_fix_r6` listing each changed sentence (old gist, new gist, note location, which finding). Leave reviewer_agent and earlier blocks in place. No duplicate YAML keys; check with a strict loader. Every Unknown or absence statement you touch ends in "(searched: ...)" and is no wider than its search. Own words; no 7-word run shared with a source. Plain short sentences.

Run `python3 tools/build_index.py` and `python3 tools/validate.py` at the end; 0 errors required.

Return: per file, each finding handled (id, done / narrowed / not done and why); twins outside your pass (file:line); anything the notes do not support.

## Pass lists

T-A (pandemic and misinformation): `frontier/hypothesis-tic-wave-recedes-with-restrictions.md` (item 2), `frontier/hypothesis-fresh-falsehood-discernment-gap.md` (item 3), `frontier/hypothesis-stockpiling-follows-announcements.md` (g2 1.1 to 1.4), `frontier/hypothesis-science-trust-fall-is-partisan.md` (g3 F5-1), `frontier/frontier-pandemic-collective-behaviour.md` (items 2, 14; g2 twins; g3 twins about lines 206, 222, 232), `frontier/frontier-misinformation-and-correction.md` (items 3, 12; g1 twins), `map/7-media-digital-crowds/misinformation/misinformation-spread.md` (item 10).

T-B (AI, collective intelligence, committed minorities): `frontier/hypothesis-ai-persuasion-attention-cap.md` (g1 F1-1 to F1-5; item 1's 76,977 line), `frontier/hypothesis-synthetic-majority-perception.md` (g1 F3-1 to F3-3), `frontier/hypothesis-model-ensembles-share-errors.md` (g1 F4-1 to F4-4), `frontier/hypothesis-ai-persuasion-edge-fades.md` (optional E2-1), `frontier/hypothesis-identity-tags-block-tipping.md` (g1 Ye supplement; g3 F6-1, F6-2; new power section), `frontier/frontier-generative-ai-and-synthetic-crowds.md`, `frontier/frontier-collective-intelligence-and-forecasting.md` (g1 and g4 twins), `map/7-media-digital-crowds/ai/synthetic-consensus.md`, `map/2-social-influence/minority-influence/committed-minorities.md` and `map/2-social-influence/minority-influence/minority-influence-and-conversion.md` (g3 twins; find the exact paths with grep), and the g4 files `frontier/hypothesis-blind-first-forecast-gain.md`, `frontier/hypothesis-exchange-helps-mean-hurts-vote.md`.

T-C (crowd safety): `frontier/hypothesis-warning-to-stop-interval.md` (g2 2.1, 2.2), `frontier/hypothesis-staff-guidance-cuts-delay.md` (g2 3.1, 3.2), `frontier/hypothesis-oscillation-onset-warning.md` (g2 4.1), `frontier/frontier-crowd-safety-and-dynamics.md` (g2 twins about lines 109, 118). Match `cases/physical/love-parade-2010.md` times (read only). Counts taken from the Feliciani Zenodo file are one skeptic's own count: do not write them unless the signed note records them.

T-D (feeds): `frontier/hypothesis-hostility-edge-from-ranking.md` (g3 F1-1 to F1-4), `frontier/hypothesis-network-level-feed-effects.md` (g3 F2-1, F2-2), `frontier/frontier-feeds-and-polarization.md` (items 4, 6; g3 twin about line 165), `map/7-media-digital-crowds/attention-ranking/engagement-ranking.md` (item 11).

T-E (movements and finance): `frontier/hypothesis-protest-news-not-calls.md` (g3 F3-1 to F3-3), `frontier/hypothesis-police-force-next-week-turnout.md` (g3 F4-1, F4-2), `frontier/hypothesis-run-chatter-follows-large-exits.md` (g3 F7-1 to F7-4; item 7), `frontier/hypothesis-finfluencer-audience-ignores-accuracy.md` (item 5; g4), `frontier/hypothesis-forum-fame-dilutes-signal.md` (g4), `frontier/frontier-movements-and-mobilization.md` (items 4, 13; g3 twin about line 171), `frontier/frontier-retail-investors-and-social-finance.md` (item 5; g3 twin about line 168; g4 twins).

T-R (runs last, alone): `frontier/review.md`: item 1 in full (including every `also_fix` line), every review.md twin named in items 2 to 14 and in the sweep reports, then a line-by-line mirror check of each review.md section against its now-corrected theme file and the hypothesis table against the 24 hypothesis files (status, grade, one-line claim).
