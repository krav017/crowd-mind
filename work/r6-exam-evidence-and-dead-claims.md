# R6 owner report: exams/exam-evidence-and-dead-claims.md

Agent: theorist. Date: 2026-12-27. Base for linked files: 81371a7. Skeptic's diff base for this file: e38ced7.

Result: the file changed. It is now `status: draft`, `reviewer_agent:` empty, `last_checked: 2026-12-27`, with one `r6_p8` record. It still holds 20 questions (Q81 to Q100), each with a model answer and a common wrong answer.

## 1. Audit findings (work/redteam-r1-A1.md)

- Sampled units in this file: Q81, Q84, Q91, Q95. All four passed. No failed or minor unit to cure.
- "Outside the sample", stale lines in `ledger/claims/war-of-the-worlds-mass-panic.md`: already done by its owner. The claim now cites the three held notes. Q84 was read against the claim and the case as they stand and needs no change.
- "Outside the sample", liquidity-cascades card: not linked from this file.

## 2. Leads (work/r6-leads.md and work/r6-o3-leads.md)

| lead | question | result |
|---|---|---|
| 36-lab project shares ten authors with the 23-lab one; later long-task result left out | Q95 | applied: the two projects count as one source; d = 0.35 after a 30 to 40 minute hard task added with its limits |
| "fits fatigue or boredom" holds for the 0.10 result only | Q95 | applied: the sentence is tied to the 12-lab result; tiredness ratings in the long-task study are reported as weakening that rival, not removing it |
| "a narrower claim could be graded separately" is stale | Q95 | applied: the answer links `mental-effort-lowers-later-self-control` (`contested`) |
| question text presumes a small effect | Q95 | applied: the question now asks what effect remains possible and how the ledger grades it |
| "The only outside test is katsagounos-2021" is stale | Q99 | applied: two outside randomized tests named; the second from `benjamin-2023-hybrid-forecasting` (about 30 minutes against reading popular articles, d = 0.56, no group sizes, no preregistration named, one shared author) |
| name the 2006 prison study | Q83 | applied, with the 2007 recruiting-advert test |
| "three separate teams with separate data" | Q98 | applied: "separate data" dropped; the answer says no held note states how far the two pools share studies |
| consider the assignment studies | Q94 | applied: three held roommate studies of weight, split in sign, with the limit that roommates are not chosen friends and that one study matched roommates on habits |
| "three abstracts the case read" is stale | Q93 | applied: now three sources, following the case; "untested there" stands |
| add the held re-analysis of the civil-resistance book | Q85 | applied to both halves of the answer |

## 3. The file against the repository today

Grade labels. `python3 tools/validate.py` reports no mismatch before or after the edit. Every grade beside a link was compared by hand with the linked file: all equal today's grades.

Linked files. The body linked 68 files before the edit. 62 changed since 81371a7 and I read the body diff of each. Six did not change: `audit-a-pop-science-claim`, `evidence-literacy` (at HEAD), `networks`, `brown-2024-loss-aversion-meta-analysis`, `walasek-2024-loss-aversion-meta`, `zeif-2022-loss-aversion-small-losses`. The modeler changed `methods/evidence-literacy.md` in the working tree during this round. I read that diff too. Its new lines on ego depletion, roommates, the feed trial and loss aversion agree with Q94, Q95, Q97 and Q98 as now written. Its ranking of designs and its section 4 checks still say what Q95 and Q96 quote.

Changes that followed from those diffs, beyond the leads:

- Q81. The claim file now holds a quantitative test by a team outside both crowd schools. The answer said that no study refutes the group mind directly. It now says no study tests it directly and gives the nearest one, `baudains-2013-target-choice-london-riots`, with its limits.
- Q85. The 3.5% claim file was searched again today. The absence line now points to that search, and adds that the outside re-analysis reproduces a graded link between size and success and tests no threshold. The nonviolent half follows the claim: coefficients reproduce, the adjusted lead is not firm, the lead is unproven and not shown to be absent, and the grade sits at the low end of `contested`. The 58% against 27% count was left out, because the claim allows it only as a count for a named sample and the answer does not need it.
- Q87. The claim file now names two meta-analyses of corrections. The limit was "no meta-analysis of backfire was opened". It now says neither held meta-analysis reports a rate of backfire.
- Q89. One sentence added: the borrowed parts have tests, set out in the claim file.
- Q91. The question said eight supporting sources. The claim lists 18 notes in 11 lines. Question and answer now say so. The answer adds that no source gives a frequency of panic, and names the 126-video dataset.
- Q92. The claim now holds two copying experiments that fit the ambiguity half. Added with their limits (one line, payoff choices).
- Q93. The claim and card now hold a second lab. Added: 37 of 56 and 30 of 56 groups with a consistent minority, 28 of 56 with an inconsistent one. The review band is now described as the share of adopters at take-off. The GameStop line follows the case: 30,133 users, no share of the forum, the jump on the day of the first price spike.
- Q97. "Every study counts emotional words" was too wide. The claim says four supporting studies read emotion from text, and that later trials measured feeling while changing hostile content. Added through `piccardi-2025-feed-reranking`.
- Q98. The Zeif note records a published reply that found loss aversion at small stakes. Added, named as having no note of its own.
- Q99. The 2024 reanalysis is now linked (`hauenstein-2024-teams-training`, verified).
- Q100. Evidence types for the density claim now match the claim ("one list of fatal stadium crushes" added). The solid claim's new limit is added: by the court expert's account (p. 27), people heading for a mast, a container and the stairs set off some waves.
- Purpose. "Every number comes from the linked claim, card or case" now also names source notes, since Q93, Q95 and Q97 link notes.

Checked and left as they were: Q82, Q84, Q86, Q88 (two narrowings only), Q90, Q96.

## 4. Absence and thinness lines tried

| line | tried against | result |
|---|---|---|
| Q81 "no study refutes it directly" | the-group-mind claim; library grep for group mind, riot | rewritten: a held study tests the neighbouring question |
| Q83 "never repeated with the same result" | Stanford claim; `reicher-2006-bbc-prison-study` | kept; the nearest rerun added |
| Q85 "No independent test of the threshold exists" | 3.5% claim (searched again 2026-12-27); `dworschak-2023-civil-resistance-streetlight` | rewritten: tied to the claim's searches; the re-analysis tests no threshold |
| Q86 "The one archival history in the library" | library grep for tulip: 11 notes; Goldgar is the only archival history, the others are economic papers, popular history or later comparisons | kept |
| Q87 "no meta-analysis of backfire was opened" | backfire claim (library grep for backfire, 2026-12-27) | rewritten |
| Q88 "The one large dataset" | 8-second claim: the Flynn-effect pool is the one dataset on change over time; the 71-study pool is a correlation | narrowed to "on change over time" |
| Q88 "No study tests a lasting causal effect" | short-form claim; it names two outside finds without weight | narrowed to "No study in the library" |
| Q89 "No experiment, survey or dataset behind it could be confirmed" | mass-formation claim | kept; it concerns the book's own evidence |
| Q90 "An independent team reproduced it" | subliminal claim | kept |
| Q91 "None is a replication, a meta-analysis or a large preregistered study" | panic claim (follow-up search 2026-12-13, units 2026-12-27) | kept, widened with "none gives a frequency of panic" |
| Q93 "untested there" | gamestop-2021 case, committed-minorities mechanism | kept; the sentence before it rewritten |
| Q97 "No direct replication of the experiment was found" | emotional-contagion claim | kept |
| Q97 "None measures felt emotion" | same claim; three later feed trials | narrowed to the four supporting studies |
| Q98 "the paper has no note of its own" | library listing for the 2025 re-analysis: none | kept |
| Q99 "The only outside test" | forecasting claim; `benjamin-2023-hybrid-forecasting` | rewritten |
| Q99 "No reply was found" | `hauenstein-2024-teams-training`, Replication and critique | kept |
| Q99 "nothing shows a fixed elite" | persistence claim, Limits | kept |
| Q100 "inferred, not measured" | dense-crowds claim, Limits | kept |

## 5. Numbers

Each number added was read today in a verified note or in the claim or case that cites it: 8 days (Reicher 2006); 48% and 30% (Anisin 2020); 18 notes and 11 lines (panic claim); 126 videos and 107 incidents (van der Wal 2021); 37, 30 and 28 of 56 (Mlakar 2026); 30,133 users (GameStop case, from Lucchini 2022); ten shared authors, d = 0.10, 30 to 40 minutes, d = 0.35, 14 samples, five registered (ego-depletion claims and Dang notes); about 5 points of 100 (Piccardi 2025, 5.05); 1.25 to 1.45 (Zeif note); about 30 minutes and d = 0.56 (Benjamin 2023); p. 27 (Gerlach 2021). No count of ledger claims or grade tally appears in the file.

## 6. Checks run

- `python3 tools/wording_check.py --offline --cross --paths exams/exam-evidence-and-dead-claims.md`: 0 prose hits, 0 long quotes.
- `python3 tools/validate.py | grep -E "^ERR|error\(s\)|labelled"`: `validate: 0 error(s), 0 warning(s)`.
- All 87 distinct body links resolve. Every linked library note is `verified: true`.
- `tools/build_index.py` not run. No git write command run.

## 7. Declined

- Q85: the 58% against 27% count was not added. The claim permits it only as a count for a 134-campaign sample, and the answer stands without it.
- Q87: studies of reversals after other kinds of message were not added. The claim says it does not cover them.
- Q82 and Q84: the essay and book the claims added were not named. The answers' statements do not depend on them.
- Q97: the held test of word counts against felt emotion (`kross-2019-counting-emotion-words`) was not added. The answer already states the measure problem, and `methods/evidence-literacy.md` now carries it.

## 8. Twins for other files

- `exams/exam-explain-markets-and-digital.md:145`: says "the three abstracts read do not measure the committed share" and states flat that commitment in forum posts rose before the first surge. The case now reads three sources (one in full text) and puts the tenfold rise in proof-of-stake posts on the day of the first price jump.
- `synthesis/unified-model.md:180`: the ego-depletion row gives only the 23-lab result and "a tiring task may cause a small dip". It does not carry the long-task result (d = 0.35, one team) or the new claim `mental-effort-lowers-later-self-control` (`contested`).

## 9. Unsettled

- Q93 and Q99 now each carry a second test that comes from the claim's own text. If the skeptic re-grades either claim, both answers need another read.
- `methods/evidence-literacy.md` is a draft in the working tree. Q94 to Q98 agree with that draft. If the skeptic sends it back and its lines on ego depletion or roommates change, re-read those answers.
- The 2025 re-analysis of the pooled loss-aversion data and the 2023 reply on small stakes still have no notes. Q98 names both as recorded inside other notes and gives them no weight of their own. Request to the librarian: one note for each (DOIs are in the Walasek and Zeif notes).
