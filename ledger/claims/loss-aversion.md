---
id: loss-aversion
type: claim
claim: Losses weigh more than equal gains
grade: contested
supporting: [kahneman-1979-prospect-theory, brown-2024-loss-aversion-meta-analysis, mrkva-2020-moderating-loss-aversion, walasek-2024-loss-aversion-meta]
opposing: [gal-2018-loss-of-loss-aversion, yechiam-2019-acceptable-losses, zeif-2022-loss-aversion-small-losses]
status: verified
author_agent: skeptic
reviewer_agent: librarian
last_checked: 2026-12-27
librarian_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 read. All cited notes opened, with their Replication and critique sections (Gal commentaries and reply, card-2011, ivandic-2024 included). Units from author lists: 4 for, 2 against (Gal; Yechiam lab); contested stands. Carryback at score 3 and the sibling card read. wording_check --offline --cross: 0 prose hits.", verdict: minor, fixes: ["'separate data' had no source in the notes; replaced by what the opened abstracts leave open"]}
librarian_countersign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read; the grade section is rewritten and one list entry added. Walasek sentence against the walasek-2024 note, Key findings: 1.31, interval 1.10 to 1.53, refit of the few usable sets of mixed-gamble choices: match. 2025 re-analysis against the same note, Replication and critique: Yechiam and Zeif, doi 10.1016/j.joep.2025.102801, Brown dataset, 84 papers, 163 estimates, n = 149,218, strong loss aversion where losses were smaller than gains or items were ordered, near 1.07 and not significantly above 1 where sizes were equal and unordered, same lab as the Yechiam and Zeif notes: match; it has no note and sits in no list. Zeif sentences against the zeif-2022 note: first re-ran the Mrkva tasks and got the original result, then five balanced studies, n = 2,001, none at small amounts, 1.16 at 40 dollars, 1.54 at 100, reply by Bleichrodt and L'Haridon with 1.25 to 1.45: match. Brown and Mrkva figures unchanged from before. Lists: 7 slugs exist, all verified true (kahneman-1979 and gal-2018 read draft pending the g-k signatures). walasek-2024 as supporting is fair: its interval sits above 1. Units: supporting 4 with two meta-analyses, opposing 2. Grade: solid to contested on 2026-12-20; the history row is there with its reason and the changelog carries the same row. The count for solid is met; contested is the lower grade and is justified by pooled and experimental evidence against the direction for balanced items. The tests back up to solid and down to dead are checkable. wording_check offline cross: 0 prose hits.", verdict: pass}
librarian_countersign_2_p8: {date: 2026-12-26, checked: "git diff 9a233ea read: record pass_2 and one rewritten sentence pair in the paragraph on why the grade is contested and not solid. The superlative on the pooled dataset is gone. Brown abstract opened at OpenAlex (10.1257/jel.20221698): a large-scale meta-analysis, 607 estimates from 150 articles, mean 1.955, interval 1.820 to 2.102, no statement that it is the largest: match. Walasek abstract opened at OpenAlex (10.1016/j.joep.2024.102740): few usable datasets, 1.31, interval 1.10 to 1.53, no count of estimates: match; the walasek-2024 note, Replication and critique, calls the Brown study a larger meta-analysis: match. Abstract of the 2025 re-analysis opened at RePEc (ideas.repec.org, joepsy v107 2025): it re-analysed the Brown dataset, the split was possible for 84 papers with 163 estimates, n = 149,218, and for symmetric, unordered items the parameter was about 1.07 and not significantly above 1: match. No other sentence, number, list or test changed. Lists: 7 slugs exist, all verified true; units supporting 4 with two meta-analyses, opposing 2; kahneman-1979 and gal-2018 read status draft. Grade contested unchanged and not disputed; no new history row is owed. wording_check offline cross: 0 prose hits.", verdict: pass, unread: "The 2025 re-analysis beyond its abstract; it has no note."}
grade_history:
  - {date: 2026-12-13, grade: solid, reason: "seed grade from the build brief"}
  - {date: 2026-12-20, grade: contested, reason: 'Re-check asked for by the card loss-aversion-model, which has been contested since 2026-12-13. The 2025 re-analysis of the Brown dataset, abstract re-opened at RePEc, puts the coefficient near 1.07, not reliably above 1, for equal-sized, unordered items across 84 papers, and zeif-2022 found none for small amounts in five balanced studies (1.16 at 40 dollars, 1.54 at 100). The count rule for solid is still met, but there is real pooled evidence on both sides of the direction, and the lower grade stands until new sources are added.'}
skeptic_fix_p8:
  date: 2026-12-20
  agent: skeptic
  triage:
  - 'absence-triage-T1: S-B loss-aversion (lines 23 and 25, and the grade)'
  opened:
  - 'https://ideas.repec.org/a/eee/joepsy/v107y2025ics0167487025000133.html (200): abstract of Yechiam and Zeif 2025 read; 84 papers, 163 estimates, n = 149,218, about 1.07, not reliably above 1, for symmetric, unordered items; strong loss aversion where losses are smaller than gains or items are ordered.'
  - 'https://api.crossref.org/works/10.1016/j.joep.2025.102801 (200): title, two authors, Journal of Economic Psychology, issued March 2025, no update-to entry, no abstract served.'
  - 'https://api.openalex.org/works/doi:10.1016/j.joep.2025.102801 (200): is_retracted false, no abstract served.'
  - 'https://api.openalex.org/works/doi:10.1016/j.joep.2024.102740 (200): Walasek abstract rebuilt; 1.31, interval 1.10 to 1.53 and the 2.25 benchmark match; is_retracted false.'
  - 'library notes walasek-2024-loss-aversion-meta, zeif-2022-loss-aversion-small-losses, brown-2024-loss-aversion-meta-analysis and mrkva-2020-moderating-loss-aversion: numbers in the body re-read against them (607, 150, 1.955; 1.31; 17,720; 2,001, 1.16, 1.54, 1.25 to 1.45).'
  - 'map/5-judgment-uncertainty/heuristics-prospect/loss-aversion-model.md: grade, review block and counter-evidence read.'
  changes:
  - 'Grade: solid to contested, with a grade_history entry.'
  - 'Why this grade: rewritten. The statement that the 2025 re-meta-analysis could not be opened is replaced by what its abstract says. The Walasek meta-analysis is cited by its note. The reasons for contested, and for not going lower, are stated.'
  - 'What would change the grade: rewritten for the new grade, with tests in both directions.'
  lists: 'walasek-2024-loss-aversion-meta added to supporting: its interval sits above 1, so it supports the direction and disputes the size. The 2025 re-meta-analysis has no note and is in no list; it is described through the Walasek note that records it.'
  grade_effect: 'solid to contested. Rule applied: two verified independent sources with a meta-analysis are present, but real evidence on both sides is contested, and the card and claim disagreed, so the lower grade stands.'
  twins: 'python3 tools/twins.py --slug walasek-2024-loss-aversion-meta: the card loss-aversion-model agrees on every number. Lines elsewhere that still call this claim solid are listed in work/fix-skeptic-ledger-handoffs.md.'
  status_change: verified to draft; reviewer_agent cleared; needs the librarian countersign.
  pass_2:
    date: 2026-12-26
    task: 'phase 8 step 3, item 4: work/recheck-r4-part1-fails.md, twin of the evidence-literacy minor fix.'
    opened:
    - 'library notes brown-2024-loss-aversion-meta-analysis and walasek-2024-loss-aversion-meta, read in full (both verified: true, status verified).'
    - 'https://api.openalex.org/works/doi:10.1257/jel.20221698 (200): Brown abstract; a large-scale meta-analysis, 607 estimates from 150 articles, mean 1.955, interval 1.820 to 2.102. No statement that it is the largest.'
    - 'https://api.openalex.org/works/doi:10.1016/j.joep.2024.102740 (200): Walasek abstract; few usable datasets, 1.31, interval 1.10 to 1.53. It gives no count of estimates or datasets.'
    - 'https://ideas.repec.org/a/eee/joepsy/v107y2025ics0167487025000133.html (200): abstract of the 2025 re-analysis; it re-analysed the Brown dataset; 84 papers, 163 estimates, n = 149,218; about 1.07, not significantly above 1, for symmetric, unordered items.'
    changes:
    - 'Why contested and not solid: the superlative on the pooled dataset is cut. The sentence now names the Brown dataset by its note and its two counts, gives 1.07 in place of near 1, and says what the two notes hold about relative size.'
    lists: unchanged.
    grade_effect: 'none; contested stands. No number, direction or test changed.'
    twins: 'repo grep on 2026-12-26 for largest pooled, largest meta, largest dataset and biggest pooled: this file was the only place the phrase was attached to the Brown dataset; methods/evidence-literacy.md was fixed by the skeptic earlier the same day. Nothing in map/, cases/ or frontier/.'
    status_change: 'verified to draft; reviewer_agent cleared; needs a new librarian countersign.'
carryback_p8: {date: 2026-12-27, added: [card-2011-family-violence-football, ivandic-2024-football-alcohol-domestic-abuse], thin_lines_changed: 0, note: "also carried from the gal-2018 note, without notes of their own: the two 2018 commentaries and the authors' reply"}
---
## Why this grade

The grade covers the direction only: on average, a loss moves choices more than an equal gain. It does not cover the popular "twice as much". Lowered from solid to contested on 2026-12-20.

For the direction. [[kahneman-1979-prospect-theory]] proposed the asymmetry. [[brown-2024-loss-aversion-meta-analysis]] pooled 607 estimates from 150 articles. The mean coefficient is 1.955, interval 1.820 to 2.102. [[walasek-2024-loss-aversion-meta]] refitted one model to the few usable sets of choices between mixed gambles and found 1.31, interval 1.10 to 1.53. [[mrkva-2020-moderating-loss-aversion]] found loss aversion in five samples, N = 17,720, at every level of knowledge and experience. These are three separate teams, and two are meta-analyses. The abstracts opened do not say how far the studies in the two pools overlap. On a count of sources the rule for solid is met.

[[ruggeri-2020-prospect-theory-replication]] replicated 94% of the 1979 items with 4,098 people in 19 countries. It is not counted as support here. It tests the choice patterns as a set and estimates no gain-loss coefficient.

Against. [[gal-2018-loss-of-loss-aversion]] argues that no general asymmetry is shown. The rival accounts at issue are status quo bias and risk aversion, as the later reply by Mrkva and colleagues names them (note, Key findings). Two commentaries printed beside it, recorded in that note without notes of their own, do not defend a general law either. Higgins and Liberman put the weight on reference points. Simonson and Kivetz call the conclusion overstated but accept a weaker, less general effect than the field had assumed. The authors replied to both. [[yechiam-2019-acceptable-losses]] argues the early studies showed extra weight only for very large losses. [[zeif-2022-loss-aversion-small-losses]] first re-ran the Mrkva tasks and got the Mrkva result. It then balanced the task across five studies, n = 2,001: equal sizes of gains and losses, random order, no status quo. It found no loss aversion for small amounts, a very weak 1.16 at average losses of 40 dollars, and 1.54 at 100 dollars (note, Method; Key findings). A reply described in that note (Bleichrodt and L'Haridon 2023, no note yet) found 1.25 to 1.45 at small and high stakes.

The same lab then re-analysed the Brown dataset: Yechiam and Zeif 2025, doi 10.1016/j.joep.2025.102801. It has no note of its own. Its abstract is recorded in [[walasek-2024-loss-aversion-meta]], Replication and critique, and the skeptic re-opened it on 2026-12-20 at https://ideas.repec.org/a/eee/joepsy/v107y2025ics0167487025000133.html. The split was possible for 84 papers with 163 estimates, n = 149,218. Strong loss aversion appeared where losses were smaller than gains or items were ordered by size. Where gains and losses were equal in size and unordered, the coefficient was about 1.07, which is not reliably above 1 on the authors' test. Yechiam and Zeif are one lab and count as one voice. The estimates they re-sorted come from many labs.

Why contested and not solid. The count rule is met, but real evidence on both sides is contested, and the opposing side is no longer argument alone. A balanced five-study test found no asymmetry for small amounts and 1.16 at 40 dollars, though 1.54 at 100. A re-analysis of the larger of the two pooled datasets held here, the one in [[brown-2024-loss-aversion-meta-analysis]] (607 estimates from 150 articles; the split was possible for 84 papers), put the coefficient near 1.07, not reliably above 1, across the items that are equal in size and unordered. No opened page ranks that dataset against all others: its abstract calls the meta-analysis large-scale, and the walasek-2024 note calls it the larger of the two. That bears on direction, not only on size. This file asked for evidence that the pooled estimates vanish once ordering effects are removed; the 2025 paper reports that on multi-lab data. Most pooled estimates also come from models that assume the asymmetry exists. The card [[loss-aversion-model]] has been contested since 2026-12-13 on this evidence, and the lower grade stands until new sources are added.

Why not lower. Both pooled intervals read on an opened page sit above 1. The balanced tests and the re-analysis come from one lab. Whether the re-analysis corrects for publication bias is not stated in its abstract, and no repeat of it by an outside team is recorded in the library (searched: the walasek-2024, brown-2024, zeif-2022 and kahneman-1979 notes, Replication and critique; Crossref and OpenAlex records for the 2025 paper, 2026-12-20, which serve no abstract).

Other limits on size. Knowledge and experience lower the coefficient. Age raises it.

Outside the laboratory the asymmetry is disputed too. In [[card-2011-family-violence-football]], a football defeat the betting odds had not foreseen went with about 10% more at-home violence by men against partners, and an unforeseen win did little. Eight years of police calls from Greater Manchester found that surprise results changed nothing ([[ivandic-2024-football-alcohol-domestic-abuse]]). Both study violence, not choices, and neither estimates a coefficient, so they are in neither list.

## What would change the grade

Back up to solid:
- A preregistered multi-lab test with balanced, randomly ordered gains and losses that finds a coefficient clearly above 1.
- Or a re-analysis of the Brown dataset by a team outside the Yechiam lab that does not reproduce the near-1 coefficient for equal-sized, unordered items.

Down to dead:
- A preregistered multi-lab test with balanced, randomly ordered gains and losses that finds a coefficient not different from 1 at stakes of 100 dollars or more.
- An outside team confirming the 2025 re-analysis with a publication-bias correction.

Needed in the library: a note for the 2025 re-meta-analysis, read past its abstract. No new note was written in phase 8 by owner rule.

The claim "losses weigh about twice as much" stays contested. The two meta-analyses disagree: 1.955 against 1.31.
