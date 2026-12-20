# Absence triage T3: section 5a (171 statements) and the non-library part of section 5b (29)

Skeptic, 2026-12-20. Read-only triage under `work/brief-absence-triage.md`. No knowledge-base file was edited. Inputs: `work/absence-report.md` and `.json` (lists `strong_fresh_core_folders`, 171 ids, and `strong_fresh_other_folders`, 68 ids of which 29 sit outside `library/`), each statement opened in its file, each candidate note opened, and a library grep (titles, Thesis, Key findings, `evidence_type`) for two or three key terms of every "no study / no replication / untested" line. The 39 library-only items of 5b are skipped as instructed.

Line numbers in `map/`, `ledger/` and `cases/` are as of this run. Library line numbers may have moved (the librarian is rewording notes today), so library evidence is cited by note and section.

## Counts

| verdict | 5a (171) | 5b non-library (29) | total |
|---|---|---|---|
| holds | 117 | 18 | 135 |
| not-an-absence | 27 | 9 | 36 |
| contradicted (wholly or in part) | 11 | 0 | 11 |
| too-wide, with a recorded study left out | 6 | 0 | 6 |
| too-wide, wording only (universal "exists" or "untested" with no search record) | 7 | 0 | 7 |
| handled through `work/dutta-twins.md` (counted as holds for attitudes) | 3 | 2 | 5 |
| stale-no-note | 0 | 0 | 0 |

Live statements (total minus not-an-absence): 144 in 5a, 20 in 5b, 164 in all.

Fail share: 24 of 144 live in 5a (16.7%); 24 of 164 across both lists (14.6%). Without the 7 wording-only items: 17 of 144 (11.8%). This is above the 7.4% T2 found in the frontier files. The cause is one pattern: card and claim lines of the form "no replication, meta-analysis or large preregistered study is in the library" were written before the phase-7 notes arrived and were never re-run against the library.

Dutta lines (A0138, A0140, A0087 in 5a; A0372, A0395 in 5b) are marked handled. One addendum is at the end of the analyst section.

## Owner: theorist (`map/`)

### T3-1. A3503. Wisdom of crowds: "no large preregistered study". Verdict: contradicted

- File and line: `map/5-judgment-uncertainty/vigilance-wisdom/wisdom-of-crowds.md:64`.
- Current sentence: "No replication, meta-analysis or large preregistered study of the effect is in the library."
- Evidence: [[becker-2019-wisdom-partisan-crowds]] is in the library, typed `large-preregistered`, status verified. Method: two preregistered web experiments, trials of 35 same-party people, four factual questions. Key findings: the error of the group mean fell 35% on average in Experiment 1 (all 24 networks) and 31% in Experiment 2, where control error rose 4% (not significant). Its `independence_group` is `centola-lab`, the same as [[becker-2017-network-dynamics-wisdom]], which the card already cites. The card's `sources` list does not hold it. The ledger claim [[crowd-wisdom-needs-independence]] uses it.
- Replacement: "The library holds one large preregistered study of the influence half: in [[becker-2019-wisdom-partisan-crowds]] the error of the group mean fell 35% and 31% after numeric exchange in evenly connected partisan networks (note, Key findings). It comes from the same lab as [[becker-2017-network-dynamics-wisdom]], so it is not an independent leg. No replication or meta-analysis of the basic pooling effect is in the library."
- Also needed: add `becker-2019-wisdom-partisan-crowds` to `sources`.
- Twins checked: line 60 of the same card (T1 proposes a becker-2021 limit there; keep both). The ledger claim already cites the note; no change there.

### T3-2. A3346. Group polarization: "no modern preregistered replication". Verdict: contradicted (overlaps T1)

- File and line: `map/2-social-influence/group-decisions/group-polarization.md:55`.
- Current sentences: "The verified support is one experiment from one team plus one laboratory's mechanism study. No modern preregistered replication of the basic effect was found."
- Evidence: [[hobolt-2023-partisan-echo-chambers]], typed `large-preregistered`, verified. Method: preregistered, 724 Labour and Conservative partisans, 86 Zoom discussions, random assignment to same-party or mixed groups. Key findings: same-party groups rose 1.97 points, mixed groups fell 3.2 points. Replication and critique: one country, one issue, one 30-minute meeting; persistence not tested. [[strandberg-2017-like-minded-deliberation-norms]] is a second randomized design. Both are in the ledger claims [[group-polarization-in-deliberation]] and [[unstructured-like-minded-talk-polarizes]]; the card cites neither.
- Replacement: "The verified support is now three designs: the Finnish enclave experiment, a second randomized design by an overlapping Finnish team ([[strandberg-2017-like-minded-deliberation-norms]]), and one large preregistered experiment in England, where same-party groups moved 1.97 points further apart and mixed groups moved 3.2 points together ([[hobolt-2023-partisan-echo-chambers]], Key findings). The English study is one issue and one 30-minute meeting, and it did not test persistence. No direct replication of it is in the library."
- Also needed: add both slugs to `sources`. T1 proposed the same additions; this block gives the sentence.
- Twins checked: `frontier/frontier-feeds-and-polarization.md:197` already cites hobolt-2023. No other copy of the "no modern preregistered replication" wording was found.

### T3-3. A3573 and A3570. Engagement ranking: "small, short and unreplicated" and "not established". Verdict: contradicted (in part)

- File and lines: `map/7-media-digital-crowds/attention-ranking/engagement-ranking.md:71` and `:59`.
- Current sentences: line 71, "The reranking effect is small, short and unreplicated." Line 59, "The step from exposure to lasting attitude change is not established."
- Evidence, line 71: [[stray-2026-prosocial-ranking-challenge]], typed `large-preregistered`, arXiv preprint 2603.19626v2. Five rankers on Facebook, Reddit and X, run for six months. Key findings: the pooled preregistered affective polarization index fell 0.03 s.d. (text 0.027), including 1.5 points on the 0-100 thermometer gap; the authors set this beside the 2.1 points of [[piccardi-2025-feed-reranking]]. The note's review block records shared authors with piccardi-2025 and sets `independence_group: stanford-feed-reranking` on both. So "short" no longer holds, and "unreplicated" holds only for an independent team.
- Evidence, line 59: [[gauthier-2026-x-feed-algorithm]], typed `large-preregistered`, Nature. Method: 4,965 in the main sample, about 7 weeks. Key findings: switching the ranked feed on raised the combined index of policy and current-event views by 0.12 s.d. (95% CI 0.04 to 0.21); switching it off did not reverse it; affective polarization did not move in either direction.
- The card cites neither note. Both are in the ledger claim [[algorithms-drive-polarization]].
- Replacement, line 71: "The reranking effect is small. A six-month preregistered trial of five rankers on three platforms found a pooled fall of 0.03 s.d. in the affective polarization index, 1.5 points on the 100-point thermometer gap ([[stray-2026-prosocial-ranking-challenge]], Key findings). It is a preprint and shares authors with the 10-day study, so no independent replication is in the library."
- Replacement, line 59: "The step from exposure to lasting attitude change is established in one trial only. Seven weeks on X's ranked feed moved policy and current-event views by 0.12 s.d., and switching the feed off did not move them back; affective polarization did not change ([[gauthier-2026-x-feed-algorithm]], Key findings). No second platform or team has repeated it in the library."
- Also needed: add both slugs to `sources`. T1 proposes a bagchi-2024 caveat at line 69; keep it.
- Twins checked: `frontier/frontier-feeds-and-polarization.md:206` (persistence after reranking stops, still open and correctly worded); `applications/marketing/crowd-patterns-in-marketing.md:88` cites the card only. No other copy.

### T3-4. A3512. Retail herding: "no replication exists in the library". Verdict: contradicted (overlaps T1)

- File and line: `map/6-markets/herding/retail-herding.md:51`.
- Current sentence: "No replication, meta-analysis or preregistered study exists in the library."
- Evidence: [[ardia-2025-revisiting-retail-order-imbalance]], typed `replication`, verified. Method: reruns [[boehmer-2021-tracking-retail]] on 2016-2021 data and with the quote-midpoint method. Key findings (arXiv abstract): the predictive power of retail order imbalance weakens markedly, is gone for large caps, and the two flagging methods disagree in the later period. The card cites boehmer-2021 and not ardia-2025.
- Replacement: "No replication, meta-analysis or preregistered study of the clustering is in the library. The one replication held concerns the return-prediction measure: rerun on 2016-2021 data, retail order imbalance predicts much less and nothing for large caps ([[ardia-2025-revisiting-retail-order-imbalance]], Key findings)."
- Also needed: add the slug to `sources`. T1 proposes an ardia sentence at line 55 and at `noise-traders.md:59`; one of the two card sentences is enough, but line 51 must change either way.
- Twins checked: `frontier/frontier-retail-investors-and-social-finance.md:153` already cites ardia-2025.

### T3-5. A3588. Tic-like illness: "No study has a comparison group". Verdict: contradicted (in part)

- File and line: `map/7-media-digital-crowds/online-collectives/social-media-induced-illness.md:56`.
- Current sentence: "No study has a comparison group. Without the viewing rate among unaffected teenagers, the exposure figure cannot become a risk."
- Evidence: [[arbuckle-2022-functional-tic-vs-provisional]], verified, independent of the Hannover and Calgary groups. Method: compares published functional cases with 89 children with Provisional Tic Disorder seen a median of 3.6 months after the first tic. Key findings: obscene words or gestures appear at or soon after onset in over half of reported functional cases, and in 1 of the 89 children. That is a comparison group for clinical features. It is not one for exposure. Neither the card nor the ledger claim cites the note.
- Replacement: "No study compares exposure among affected and unaffected teenagers, so the exposure figure cannot become a risk. The one comparison group in the library is clinical: 89 children with ordinary early tics, of whom 1 showed obscene words or gestures, against over half of published functional cases ([[arbuckle-2022-functional-tic-vs-provisional]], Key findings)."
- Also needed: add the slug to `sources`.
- Twins: `ledger/claims/mass-social-media-induced-illness.md:27` (T3-13). Line 45 of the card (A3587) holds.

### T3-6. A3324. Deindividuation and SIDE: "No independent update was found". Verdict: contradicted (inside the card)

- File and line: `map/1-foundations-history/modern-turn/deindividuation-and-side.md:62`.
- Current sentence: "The 1998 pooling predates modern bias correction. No independent update was found."
- Evidence: the same card cites [[huang-2016-anonymity-conformity-meta]] at lines 51 and 61, and the ledger claim [[crowds-follow-shared-identity-and-norms]] (line 28) calls it the only independent check on [[postmes-1998-deindividuation]]: 23 effects from 2,042 people, no test for publication bias.
- Replacement: "The 1998 pooling predates modern bias correction. The one independent update in the library, [[huang-2016-anonymity-conformity-meta]], ran no test for publication bias either."
- Twins checked: none. Line 60 (A3323, Diener Halloween study, "No replication was found") holds: no such note in the library.

### T3-7. A3464. Voter model: "No individual-level test of the copying rule". Verdict: too-wide

- File and line: `map/4-collective-dynamics/simulation/voter-model.md:46`.
- Current sentence: "No individual-level test of the copying rule is in the library."
- Evidence: [[efferson-2008-conformists-mavericks]], verified. Method: laboratory task in which social learners saw only the distribution of others' choices. Key findings: a subset copied as a conformity model predicts; the rest did not respond to frequency information; the abstract gives no proportions. It was not designed as a test of the voter rule, but it is an individual-level test of copying by frequency, and neither group copied in simple proportion.
- Replacement: "No individual-level test of the voter rule itself is in the library. The nearest is a laboratory study in which some social learners copied the majority more than in proportion and the rest ignored frequency ([[efferson-2008-conformists-mavericks]], Key findings; no proportions in the abstract). That does not favour simple proportional copying."
- Also needed: add the slug to `sources`.
- Twins checked: none.

### T3-8. A3447. Clustering and weak ties: "No replication ... is in the library". Verdict: too-wide (low)

- File and line: `map/4-collective-dynamics/networks/clustering-and-weak-ties.md:50`.
- Current sentence: "No replication, meta-analysis or large preregistered study is in the library."
- Evidence: [[dodds-2003-global-social-search]], typed `replication` (of [[travers-1969-small-world-experiment]]), verified. Method: more than 60,000 participants, 18 targets in 13 countries. Key findings: successful chains ran mainly through ties of intermediate to weak strength. It replicates the search experiment, not the job result. The card does not cite it.
- Replacement: "No replication, meta-analysis or large preregistered study of the weak-tie job result is in the library. The one replication held is of the small-world search: successful e-mail chains ran mainly through intermediate to weak ties ([[dodds-2003-global-social-search]], Key findings)."
- Twins: `ledger/claims/weak-ties-carry-novel-opportunities.md` lines 14, 28 and 31 carry the same "no replication" wording for the job result. They hold as scoped to that claim; the skeptic may add the same pointer. Line 48 of the card (A3446) holds.

### T3-9. A3356. Committed minorities in markets: "No source in the library tests this in markets". Verdict: too-wide (low)

- File and line: `map/2-social-influence/minority-influence/committed-minorities.md:117`.
- Current sentence: "No source in the library tests this in markets."
- Evidence: [[lucchini-2022-reddit-committed-minorities]] (verified true, note status draft). Key findings: commitment in the Reddit community rose before the first GameStop price surge; early committed users were central. Observational, one event, no committed share measured, forum posts are not trades.
- Replacement: "No source in the library tests a threshold in markets. The nearest is observational: commitment on a Reddit forum rose before the first GameStop surge ([[lucchini-2022-reddit-committed-minorities]], Key findings), with no committed share measured and no trades observed."
- Twins checked: none.

### T3-10. Wording-only items (too-wide, mechanical)

Each line states a universal with no search record. No recorded study contradicts any of them (library grep run for each). The fix is the scope.

| id | file:line | current | replacement |
|---|---|---|---|
| A3325 | `map/1-foundations-history/modern-turn/elaborated-social-identity-model.md:55` | "No replication, meta-analysis or preregistered study exists." | "No replication, meta-analysis or preregistered study is in the library." |
| A3603 | `map/8-movements-physical-crowds/crowd-physics/crowd-crush.md:54` | "No meta-analysis or large preregistered study exists." | "No meta-analysis or large preregistered study is in the library." |
| A3636 | `map/8-movements-physical-crowds/ritual-crowds/pilgrimage-crowds.md:60` | "No second lottery study exists." | "No second lottery study is in the library (searched: library notes for lottery, 2026-12-20; [[clingingsmith-2009-impact-hajj]] is the only one)." |
| A3522 | `map/6-markets/mania-anatomy/narrative-economics.md:52` | "The strong claim, that stories spread like epidemics and cause price moves, is untested." | "The strong claim, that stories spread like epidemics and cause price moves, is not tested by any note in the library ([[bybee-2023-narrative-asset-pricing]], Replication and critique, says its result does not show it)." |
| A3617 | `map/8-movements-physical-crowds/mobilization/networked-protest.md:74` | "It has not been tested on a systematic sample." | "No note in the library tests it on a systematic sample." |
| A3396 | `map/3-emotion-identity/emotional-contagion/emotional-contagion-mimicry.md:29` | "The whole chain has not been tested in a crowd." | "No note in the library tests the whole chain in a crowd." |

The pilgrimage slug was checked against the library file name.

## Owner: skeptic (`ledger/`)

These are files I wrote or own. Under the two-key rule the librarian countersigns each edit.

### T3-11. A1103. Influencers start cascades: "no ... large preregistered study on either side". Verdict: contradicted (inside the claim)

- File and line: `ledger/claims/influencers-start-cascades.md:34`.
- Current sentence: "Not solid: no replication, meta-analysis or large preregistered study on either side."
- Evidence: [[kim-2015-network-targeting-trial]] is typed `large-preregistered` (cluster randomised trial registered as NCT01672580, 32 villages, 5,773 people; note, Method). It is in this claim's `opposing` list and is discussed at line 36.
- Replacement: "Not solid: the one registered cluster trial, [[kim-2015-network-targeting-trial]], sits on the opposing side and tests seeding rules, not cascades from influencers. No replication, meta-analysis or large preregistered study supports the claim."
- Grade effect: none. Contested stands.
- Twins checked: none in `map/`; the cards that cite kim-2015 describe it as a trial.

### T3-12. A1203. Untrustworthy-source volume: "any year after 2020 ... No meta-analysis exists". Verdict: contradicted (in part)

- File and line: `ledger/claims/untrustworthy-source-volume-is-concentrated.md:40`.
- Current sentences: "Still untested: closed messaging apps, video platforms, and any year after 2020. No meta-analysis exists."
- Evidence:
  - [[dahlke-2026-ai-untrustworthy-websites-2024]] (verified true, note status draft; same team as [[moore-2023-untrustworthy-websites-2020]]). A 2024 browsing panel of 1,069 US adults (p. 25). 16.5% visited an untrustworthy site, against 26.1% in 2020 and 44.3% in 2016 (p. 7). Mean visits among the exposed rose from 22.8 to 46.0 (p. 8). The authors read this as concentration in fewer, heavier users. It gives no top-share statistic.
  - [[altay-2026-misinformation-prevalence-review]], a systematic review, verified. 19 concentration studies; the 5 that report the top 1% give a median of 70%, range 37-80% (pp. 1, 9). It calls exposure on video and closed messaging platforms "essentially unmeasured" (p. 11). It reports study-level medians, not a pooled effect.
  - [[chen-2023-youtube-subscriptions]] (verified true, note status draft): 1.7% of participants supplied 80% of minutes on alternative-channel videos and 0.6% for extremist channels (Results, Fig. 2). A near measure on a video platform, by channel type and not by source trust rating.
- No ledger claim cites the first two notes.
- Replacement: "Still untested: closed messaging apps. After 2020 the library holds one browsing panel, from 2024 and by the team behind the 2020 panel: 16.5% of 1,069 US adults visited an untrustworthy site, and mean visits among the exposed rose from 22.8 to 46.0 ([[dahlke-2026-ai-untrustworthy-websites-2024]], pp. 7-8). That points to more concentration but gives no top-share figure. On video the nearest measure is by channel type: 1.7% of participants supplied 80% of minutes on alternative channels ([[chen-2023-youtube-subscriptions]], Results, Fig. 2). No pooled meta-analysis is in the library; one systematic review reports a median top-1% share of 70% across 5 studies, range 37-80% ([[altay-2026-misinformation-prevalence-review]], pp. 1, 9)."
- Grade effect: to be judged at the fix. The review is not a pooled meta-analysis and the 2024 panel is not independent, so I expect no change.
- Twins: `ledger/claims/fake-news-exposure-is-concentrated.md:51` (A1078) holds for its exact measure; adding the altay-2026 pointer there is optional. Lines 29 and the claim sentence (A1075, A1074) hold.

### T3-13. A1125. Tic-like illness claim: "No source has a comparison group". Verdict: too-wide

- File and line: `ledger/claims/mass-social-media-induced-illness.md:27`.
- Current sentence: "No source has a comparison group."
- Evidence: true of the six listed sources. [[arbuckle-2022-functional-tic-vs-provisional]] is in the library, is independent of all of them, has a clinical comparison group (see T3-5), and is not listed.
- Replacement: "No listed source has a comparison group for exposure. One independent study compares clinical features with 89 children who had ordinary early tics ([[arbuckle-2022-functional-tic-vs-provisional]], Key findings); it does not measure viewing."
- Also needed: decide whether arbuckle-2022 joins `supporting` (it supports a distinct functional presentation, not the social-media cause). Grade effect: none expected.
- Twins: T3-5. T1 lists line 45 of this claim as stale-no-note (hartung-2025); separate fix.

### T3-14. A1205. Elite out-party posts: "No source separates user choice from what the feed shows". Verdict: contradicted (in part)

- File and line: `ledger/claims/us-elite-outparty-posts-draw-more-engagement.md:91`.
- Current sentence: "Ranking. No source separates user choice from what the feed shows."
- Evidence: [[milli-2025-engagement-divisive-content]], verified. Method: preregistered audit comparing each participant's engagement-ranked Twitter timeline with a reverse-chronological baseline. Key findings: ranking raised out-group-hostile posts, and users did not prefer the political tweets the algorithm chose. It covers what users see, not elite posts or share counts. The claim does not cite it; the sibling claim [[identity-first-sorting-by-feeds]] does.
- Replacement: "Ranking. Neither study behind this claim separates user choice from what the feed shows. One audit in the library does so for exposure: Twitter's engagement ranking raised out-group-hostile posts above a time-ordered baseline, and users did not prefer the political posts it chose ([[milli-2025-engagement-divisive-content]], Key findings). It does not measure shares of politicians' posts."
- Grade effect: none.
- Twins checked: none.

### T3-15. A1056. Conformity under ambiguity: "No replication of Sherif's convergence result could be read". Verdict: contradicted (in part; overlaps T1)

- File and lines: `ledger/claims/conformity-under-ambiguity-and-unanimity.md:32`, with twins at lines 24 (T1) and 39.
- Current sentence: "No replication of Sherif's convergence result could be read on a primary page."
- Evidence: [[abrams-1990-self-categorization-influence]], verified, abstract read at OpenAlex. Method: experiment 1 reran the autokinetic task with confederates. Key findings: confederates shaped the emerging norm less as their out-group status became salient. It is a moderation test by the self-categorization lab. It shows that norm formation on the task recurred and depended on who the others were; it is not an independent direct replication.
- Replacement, line 32: "The one rerun of Sherif's task in the library is a moderation test, not a direct replication: confederates shaped the emerging norm less as their out-group status became salient ([[abrams-1990-self-categorization-influence]], Key findings; abstract only, no effect sizes)."
- Replacement, line 39: "A verified source note for an independent direct replication of Sherif's convergence result, plus one study that varies stimulus ambiguity and finds more yielding as ambiguity rises."
- Grade effect: none. Line with A1057 (mori-2010) holds.

### T3-16. A1065. Crowds follow shared identity: "No field study from outside the network measured identity". Verdict: too-wide

- File and line: `ledger/claims/crowds-follow-shared-identity-and-norms.md:28`.
- Current sentence: "No field study from outside the network measured identity before or during a crowd event."
- Evidence: [[paez-2015-perceived-emotional-synchrony]] (abstract re-fetched today at https://api.openalex.org/works/doi:10.1037/pspi0000014, not retracted). Four studies, two correlational, one semi-longitudinal and one experimental, on folkloric marches and protest demonstrations. Participation strengthened collective identity and identity fusion. The authors are outside the Reicher and Drury network. The abstract gives no sample sizes and does not say when identity was measured. The outcomes are feelings and beliefs, not conduct. [[pizarro-2022-collective-effervescence-meta]] pools 50 studies from the same group (demonstrations: group identity r = 0.52). The claim cites neither.
- Replacement: "Outside the network, the library holds one field programme that measured identity around crowd events: four studies of marches and demonstrations in which taking part strengthened collective identity ([[paez-2015-perceived-emotional-synchrony]], Method and Key findings). It measured feelings and beliefs, not conduct, and its abstract does not say when identity was measured. No outside field study in the library tests whether identity guides conduct inside a crowd."
- Grade effect: none.
- Twins checked: `map/1-foundations-history/modern-turn/social-identity-model-of-crowds.md:64` (A3335) holds because it is scoped to conduct.

### T3-17. A1105. Institutional herding: "no replication ... is in the library". Verdict: too-wide (low)

- File and line: `ledger/claims/institutional-herding-is-modest.md:33`.
- Current sentence: "Why not solid: no replication, meta-analysis or preregistered study is in the library, and the two supporting studies share a measure that later work disputes."
- Evidence: [[cipriani-2009-herding-professionals]], typed `replication`, verified: a laboratory market with financial professionals in which subjects seldom herded when the price adjusted. It repeats earlier student experiments, not the fund-holdings studies. The claim does not cite it.
- Replacement: "Why not solid: no replication, meta-analysis or preregistered study of herding in fund trading data is in the library, and the two supporting studies share a measure that later work disputes. The one replication held is a laboratory market: professionals seldom herded when the price adjusted ([[cipriani-2009-herding-professionals]], Key findings)."
- Grade effect: none. T1 separately proposes linking frey-2014 here.

### T3-18. A1092 and the neighbour of A1140. Wording only

| id | file:line | current | replacement |
|---|---|---|---|
| A1092 | `ledger/claims/identity-first-sorting-by-feeds.md:37` | "No study tests the claim as stated." | "No study in the library tests the claim as stated." |
| (next to A1140) | `ledger/claims/outrage-is-socially-reinforced-online.md:31` | "No strong opposing study exists." | "No strong opposing study was found in that search." |

A1140 itself holds; its neighbour is listed because the fixer will have the file open.

## Owner: analyst (`cases/`, `applications/`)

No case or application statement in my lists failed. Every flagged case absence line was compared with the case's `sources` list. Where a source is missing from the `(searched: ...)` list I opened its note; none contains the thing said to be absent (Gilets jaunes lines 45 and 59; London bombings line 55; St Pauls line 77; Love Parade line 72; COVID infodemic line 81; Mina lines 44, 54, 72; Freedom Summer line 102; Ice Bucket line 72; GameStop line 104).

Two low-priority list repairs, wording only, not counted as fails:

- `cases/physical/mina-hajj-crush-2015.md:54`. The searched list for "no result is in the sources read" names three of the four 2015 sources and omits [[vakili-2016-mina-news-discourse]], which lines 44 and 72 do list. The note holds no inquiry result (Key findings read). Add "; [[vakili-2016-mina-news-discourse]], abstract".
- `cases/digital/ira-troll-farm-2016.md:138` and `:161` (Dutta addendum). When `work/dutta-twins.md` adds the Dutta note to this case, add `[[dutta-2021-ira-contact-behavior]]` to both searched lists. It is Twitter only, gives no vote estimate and no Facebook or Instagram test, so both absence lines still hold.

`applications/` A0087 and exam lines A0372 and A0395 are not in `work/dutta-twins.md`. Their wording ("the two attitude studies") holds for attitudes; no change needed.

## Incidental, for the librarian (outside my lists)

- Two notes for one paper and one DOI (10.1111/j.2044-8309.1990.tb00892.x): `library/bench/abrams-1990-knowing-what-to-think.md` (status draft; cited by `uncertainty-identity` and `self-categorization-theory`) and `library/bench/abrams-1990-self-categorization-influence.md` (status verified; cited by `normative-conformity` and `informational-conformity`). Merge into the verified one and repoint the two cards.
- `library/bench/paez-2015-perceived-emotional-synchrony.md` shows the `## Thesis` heading and paragraph twice as of this run. It may be an edit in progress.

## Overlaps with T1

T1 already lists: the two group-polarization source additions (T3-2), the ardia sentence in retail-herding and noise-traders (T3-4), the abrams addition at conformity line 24 (T3-15), the bagchi caveat in engagement-ranking, the becker-2021 limit in wisdom-of-crowds, and two stale-no-note lines (`investor-sentiment-predicts-returns.md:33`, `mass-social-media-induced-illness.md:45`). I did not re-judge them. The blocks above give the absence sentences T1 did not rewrite.

## Not checked

- Full texts. Verdicts rest on the library notes; only the Paez 2015 abstract was re-fetched today. Figures quoted from notes built on abstracts only (arbuckle-2022, ardia-2025, efferson-2008, abrams-1990, lucchini-2022) are as the notes record them.
- Outside searches. For the seven wording-only items I ran a library grep, not an OpenAlex search. That is why the replacements say "in the library".
- The 39 library-only items in section 5b (skipped as instructed).
- A3409 (`shared-fate.md:53`) holds only because the independent longitudinal study named in the card's review block (DOI 10.1371/journal.pone.0307829) still has no note. Under the no-new-notes rule it stays an outside find.
- `forecasts/log.csv` behind A0396 (judged not-an-absence from the statement alone).
- Twin search used `tools/twins.py --line` and grep on the key phrase. The similarity ranking is noisy on short sentences, so a reworded twin can have been missed.
