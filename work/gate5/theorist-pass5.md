# Theorist fix pass 5 (2026-12-19)

Today is 2026-12-19. Repo /home/user/crowd-mind. Do not run git (not even git status). Work in your own scratch subdirectory if you need scripts.

Background: gate 5 fix work. Skeptics re-checked library notes against full texts today and found lines in files you own that the updated notes now make stale, too narrow or too wide. Each item below is line-level. Do not rewrite anything else. For every change, read the cited library note first and use only what the note records, with its location. Cite only notes with `verified: true`. Own words only; no 7-word run shared with a source.

A skeptic is editing `frontier/review.md` near lines 398 and 541 and `frontier/frontier-generative-ai-and-synthetic-crowds.md`. Do not touch those two regions of review.md or that theme file. Re-read a file from disk immediately before each edit, and use targeted replacements, never a whole-file rewrite.

## Part 1: do these first

1. `frontier/frontier-retail-investors-and-social-finance.md`
   - about line 114: cites kelly-2025-rushing-to-judgment "pp. 2-5" for the business-model account. The note's locator is pp. 3-5.
   - about line 132: "The nearest measured order is between stock prices and payments". Too narrow: cipriani-2024-tracing-bank-runs also records an intraday order (Table 5, pp. 24-25: on 10 March outflows concentrated after the closure announcement at about 12 p.m.; the afternoon share rose 28 points to about 90%; no shift on 13 March). State both orders and what neither is (posts against flows).
2. `frontier/hypothesis-run-chatter-follows-large-exits.md`, about line 95: says the full text measures order "for one pair of series" and that "the clock is daily, not hourly". Too narrow for the same reason. Add the intraday result as what it is: an order between a public announcement and payments on one day, not between posts and withdrawals. Check the count of studies that order anything, the Searched section and Current grade still agree. The claim must stay untested; keep the reopen bar intact.
3. `frontier/review.md`, about line 349: "Two measured orders come near the path". Same fix; make it agree with items 1 and 2.
4. `map/1-foundations-history/mass-society-propaganda/hoffer-true-believer.md`, about line 81: "At the top of Table 7 for behaviour stand ..." omits current military service (.35, not significant), which ties criminal history. Say "largest significant estimates". The line calls recent job loss only "the moderate tier"; the wolfowicz note now records that section 7.1.1 names male gender, unemployment and recent job loss as salient for behaviour. Bring the line into agreement.
5. `frontier/frontier-feeds-and-polarization.md`, about line 133: the hostile-exposure bullet lists Bandy and Brady but not guess-2023-feed-algorithms. `frontier/hypothesis-hostility-edge-from-ranking.md` (about line 135) and review.md section 2 count three randomized comparisons. Add the third with its limits (abstract-only note; the bagchi-2024 critique; Facebook only for the incivility result).
6. `frontier/frontier-pandemic-collective-behaviour.md`, Unknown bullet starting "Pooled loneliness": review.md section 1 names the CoMix study (Jarvis 2024, doi 10.1016/j.epidem.2024.100778) as an outside find, not support. Make the theme agree with review.md's wording and searched list.
7. Thomas 2023 caveat. thomas-2023-disrupting-hate-deplatforming now records that the 73-day panel has one more treated organization than the 44-day panel (five removals fall inside the 44-day panel; the 73-day panel takes in the last removal), so the short-against-long comparison is not the same set. Add that caveat in one clause wherever the reversal is used: `frontier/hypothesis-superspreader-supply-substitution.md` (about lines 139, 150, 163, 215; once where the reversal is first used is enough, plus Current grade if it leans on it), `frontier/frontier-misinformation-and-correction.md` about line 166, `frontier/frontier-movements-and-mobilization.md` about line 148, and review.md about lines 515 to 532 if the reversal is stated there without it.

## Part 2: the significance-quest card (depends on the librarian)

Check `library/frontier-2020s/wolfowicz-2021-radicalization-risk-factors.md` for a frontmatter block `librarian_fix_4`. If it is absent, finish Part 1, do not start Part 2, and say so in your report; you will be resumed.

If it is present, read the note's new lines. The skeptic failed `map/3-emotion-identity/needs/significance-quest.md` because the card says the Wolfowicz note records no factor named "significance quest", uses relative deprivation (.34) as a stand-in, and calls the job-loss reading "this card's" reading. The paper pools the factor by name (Table 5 attitudes r = .14; Table 6 intentions r = .11; no Table 7 behaviour row; Table 13 trim-and-fill values) and its section 7.1.1 itself links recent job loss and unemployment to a loss of significance and says the quest may not have the largest direct relationship but may mediate. Use the note's figures and locations, not this summary.

8. `map/3-emotion-identity/needs/significance-quest.md`: replace the stand-in in Evidence and Best counter-evidence with the direct pooled estimates; state the difference between .34 (relative deprivation) and .14 / .11 (the factor itself) and the outcome each belongs to; replace the two "this card's reading" sentences (about line 76) with the authors' own remark, labelled as a remark and not a pooled estimate; say there is no behaviour estimate for the factor. Weigh it against da-silva-2023-significance-quest-meta, which the card already cites. Check the grade against CLAUDE.md's rules; it should stay contested, say why.
9. `frontier/frontier-movements-and-mobilization.md`, Shown item 4 (about line 134) and `frontier/review.md` about line 512: each sets the Wolfowicz review beside da-silva-2023 without the review's own estimate for the factor. Add it in one sentence each, same numbers and locations as the card.

## For every file you change

- status: draft, last_checked: 2026-12-19, and a frontmatter fix block under the NEW key `theorist_fix_r5f` listing every changed sentence with its note location. Leave reviewer_agent and earlier blocks in place. No duplicate YAML keys; check with a strict loader.
- Every Unknown or absence statement you touch ends in "(searched: ...)" and is no wider than the search.
- Twins must agree: the same number, location and hedge in the theme, review.md, the hypothesis and the card.
- Run python3 tools/build_index.py and python3 tools/validate.py at the end; 0 errors required.

Return: each changed sentence (file, old, new, note location), Part 2 done or not done, any twin you found and did not edit with file:line, and anything the notes do not support.
