---
id: loss-aversion-model
type: model-card
title: "Loss aversion"
branch: 5
grade: contested
sources: [kahneman-1979-prospect-theory, brown-2024-loss-aversion-meta-analysis, walasek-2024-loss-aversion-meta, mrkva-2020-moderating-loss-aversion, gal-2018-loss-of-loss-aversion, yechiam-2019-acceptable-losses, zeif-2022-loss-aversion-small-losses, ruggeri-2020-prospect-theory-replication, card-2011-family-violence-football, ivandic-2024-football-alcohol-domestic-abuse]
related: [prospect-theory, heuristics-and-biases, affect-heuristic, framing-effects, cialdini-principles, collective-fear, forced-selling, retail-herding, noise-traders, sport-crowds]
status: verified
author_agent: theorist
reviewer_agent: skeptic
skeptic_twin_r6: {date: 2026-12-27, checked: "git diff HEAD: one sentence. The words separate data are gone; the new wording, that no note says how far the two pools share studies, was tried by grep on the brown-2024 and walasek-2024 notes and the ledger claim loss-aversion: right. Both intervals, 1.820 to 2.102 and 1.10 to 1.53, match the notes and the abstracts opened at OpenAlex. Grade contested unchanged. All 10 sources verified and cited, 9 units. carryback.py at score 3 read. wording_check offline cross: 0 prose hits.", verdict: pass}
skeptic_twin_r5: {date: 2026-12-27, checked: "git diff HEAD: the added bullet against the card-2011 and ivandic-2024 notes and both OpenAlex abstracts: 10% after upset losses, little after upset wins, eight years of Greater Manchester calls, unexpected results without effect: match. The limit that violence is no measure of the coefficient is right, so neither paper adds weight to the grade. Units 7 to 9, contested. Sources verified and cited; carryback.py at score 5 read. wording_check --cross: 0 prose hits.", verdict: pass}
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7: the two 2018 commentaries compared with the gal-2018 note and with their abstracts re-opened on OpenAlex (Higgins and Liberman on reference points; Simonson and Kivetz on an overstated conclusion and a less universal effect). Both match. Bleichrodt and L'Haridon 2023 re-opened: 1.25 to 1.45, small and high stakes. The brown-2024, walasek-2024, mrkva-2020, yechiam-2019, zeif-2022 and ruggeri-2020 lines match their notes. The no-note line on Yechiam and Zeif 2025 still holds. Same evidence as the ledger claim loss-aversion, contested today. Sources all verified and cited; wording check clean. Fixed in place, Markets bullet: the statement that holders below their reference price are slower to accept a loss had no source in the library, so it is now worded as what the model suggests and marked untested here.", verdict: minor}
skeptic_recheck_p8: {date: 2026-12-26, checked: "git diff ebc3b01: three body passages and one review-note line changed. (1) Evidence, grade paragraph: the ledger claim loss-aversion read today: grade contested, grade_history entry of 2026-12-20 (solid to contested), direction only; the card's label and date agree. (2) Yechiam and Zeif 2025 bullet: compared with the walasek-2024 note, Replication and critique (verified): 84 papers, 163 estimates, n = 149,218, about 1.07 for equal-sized unordered items; the note says not significantly above 1 and the card says not reliably above 1, the wording the ledger claim also uses; same meaning. (3) Real example, car-buyer sentence: compared with the mrkva-2020 note, Key findings: more knowledge of one attribute went with lower loss aversion for that attribute only; still correlational in the card. Grade rule: contested stands on counter-evidence, not on the count. No buy or sell instruction under How to use it. wording_check --offline --cross: 0 prose hits.", verdict: pass}
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "DOWNGRADE solid -> contested. The skeptic opened the abstract of Yechiam and Zeif 2025 (re-meta-analysis of the Brown dataset) on RePEc. In studies with symmetric, unordered gains and losses the coefficient is about 1.07, not reliably above 1. The ledger claim loss-aversion names this paper as an unread gap and lists this kind of result as a trigger for contested. Real pooled evidence now sits on both sides, including on direction."
    - "the count rule for solid is still met (brown-2024, walasek-2024, mrkva-2020 are independent; two are meta-analyses); the downgrade rests on counter-evidence, not on the count"
    - "re-fetched abstracts of brown-2024, walasek-2024 and mrkva-2020; 607, 150, 1.955, 1.820 to 2.102, 1.31, 1.10 to 1.53 and 17,720 match; zeif-2022 and Bleichrodt numbers match the verified note"
    - "fix: added the Yechiam and Zeif 2025 result to the counter-evidence and rewrote the grade sentences; claim sentence given one hedging clause"
    - "request to the orchestrator: add the changelog row for this downgrade; request to the ledger: re-check the claim loss-aversion against its own downgrade test; request to the librarian: write a source note for Yechiam and Zeif 2025"
last_checked: 2026-12-27
carryback_p8: {date: 2026-12-27, added: [], thin_lines_changed: 0, late_twins: {date: 2026-12-27, added: [card-2011-family-violence-football, ivandic-2024-football-alcohol-domestic-abuse], thin_lines_changed: 0, changed: "the disputed football field case added, as in the ledger claim loss-aversion; grade untouched"}, r3_twins: {date: 2026-12-27, added: [], thin_lines_changed: 0, changed: "separate data taken out of the grade paragraph, as in the ledger claim loss-aversion; no note says how far the two pools share studies"}}
theorist_fix_p8:
  date: '2026-12-26'
  agent: theorist
  triage:
  - 'work/fix-skeptic-ledger-handoffs.md, For the theorist: loss-aversion claim downgraded solid to contested on 2026-12-20 (grade sentences; copied run in the Yechiam and Zeif bullet and in the review note)'
  - 'work/fix-librarian-B-handoffs.md, For the theorist: the same copied run'
  - 'work/wording-cross-report.md: line 67, 9-token run shared with the Mrkva abstract'
  opened:
  - 'ledger/claims/loss-aversion.md read as it stands (grade contested, grade_history entry of 2026-12-20, status draft).'
  - 'Notes walasek-2024-loss-aversion-meta (Replication and critique) and mrkva-2020-moderating-loss-aversion (Key findings) read. No page outside the repository opened; no number changed.'
  changes:
  - 'Evidence, grade paragraph: the ledger claim is no longer called solid. It was re-checked on 2026-12-20 and is contested, like this card. The sentence that waited for the re-check is removed.'
  - 'Best counter-evidence, Yechiam and Zeif 2025 bullet: the 1.07 sentence reworded (same number, same meaning). The same words in the review note of 2026-12-13 reworded.'
  - 'Real example: the car-buyer sentence reworded (same finding).'
  run_check: 'python3 tools/wording_check.py --offline --cross --paths on this file after the edit: 0 prose hits. The Yechiam and Zeif abstract is not in the cache, so the 1.07 sentence was also compared by eye with the run the two handoffs quote.'
  status_change: 'verified to draft, reviewer_agent cleared; needs the skeptic recheck.'
glossary:
  loss aversion coefficient: "The ratio of the weight of a loss to the weight of an equal gain; 1 means no asymmetry."
  status quo bias: "A preference for the current state that needs no gain-loss asymmetry to explain it."
  endowment effect: "People ask more to give up an item than they would pay to get it."
---
## Claim
On average a loss moves choices more than an equal gain, by a factor that pooled studies put between about 1.3 and 2, and that shrinks for small stakes and for knowledgeable people; whether the asymmetry survives balanced task designs is disputed.

## Mechanism
1. The person codes an outcome as a gain or a loss from a reference point. See [[prospect-theory]].
2. The loss side of the value curve is steeper than the gain side.
3. A mixed gamble, such as an even chance to win or lose the same amount, is therefore refused.
4. Giving up what one holds is coded as a loss, so people demand more to part with it.
5. In a crowd, a shared reference point makes many people feel the same loss at once. Their defensive moves then line up.

## Boundary conditions
- Stakes. The asymmetry is clearer for meaningful amounts. For small amounts it is weak, absent or dependent on task layout, and that is itself disputed.
- Knowledge and experience lower it. Age raises it ([[mrkva-2020-moderating-loss-aversion]]).
- Task design moves the number: unequal sizes of gains and losses, the order of items, and a built-in status quo.
- The coefficient is not a constant. The 2.25 cited in [[walasek-2024-loss-aversion-meta]] is a 1992 benchmark.

## Evidence
- [[kahneman-1979-prospect-theory]] proposed the asymmetry from hypothetical choice problems.
- [[brown-2024-loss-aversion-meta-analysis]]: meta-analysis of 607 estimates from 150 articles. Mean coefficient 1.955, interval 1.820 to 2.102.
- [[walasek-2024-loss-aversion-meta]]: meta-analysis that refitted one model to usable choice data. Pooled coefficient 1.31, interval 1.10 to 1.53. The authors call much of the data poor.
- [[mrkva-2020-moderating-loss-aversion]]: five samples, combined N = 17,720. Loss aversion appeared at every level of knowledge and experience.
- [[ruggeri-2020-prospect-theory-replication]] replicated the 1979 choice patterns with 4,098 people. It estimates no coefficient and is not counted as support for the asymmetry.
- A field case outside the laboratory is disputed. In the United States, an unforeseen football defeat went with about 10% more violence by men against partners at home, and an unforeseen win did little ([[card-2011-family-violence-football]]); in Greater Manchester, eight years of police calls showed no difference after surprise results ([[ivandic-2024-football-alcohol-domestic-abuse]]). Both measure violence, not choices, so neither bears on the coefficient.

Grade: contested, set by the skeptic on 2026-12-13. The ledger claim [[loss-aversion]] covers the direction only. It was re-checked on 2026-12-20 and lowered from solid to contested, so claim and card now agree. Three separate teams support the direction, two of them with meta-analyses, and no note says how far those two pools share studies; the Brown and Walasek intervals sit above 1. But a re-analysis of the Brown dataset finds a coefficient near 1 in balanced designs (see below). The count of sources would allow solid. Real pooled evidence on both sides does not. "Losses hurt twice as much" is contested as well: the two meta-analyses give 1.955 and 1.31.

## Best counter-evidence
- [[gal-2018-loss-of-loss-aversion]] argues that the evidence shows no general tendency for losses to outweigh gains, and that classic demonstrations have other explanations. It is a review with no new data. Two commentaries printed beside it, logged in that note without notes of their own, do not defend a general law either. Higgins and Liberman put the weight on reference points. Simonson and Kivetz call the conclusion overstated but accept a weaker, less universal effect than the field had assumed.
- [[yechiam-2019-acceptable-losses]] re-reads the early utility studies: very large losses were overweighted, smaller ones often were not.
- [[zeif-2022-loss-aversion-small-losses]]: five studies, n = 2,001, with symmetric and randomly ordered items. No loss aversion for small amounts; 1.16 at average losses of 40 dollars; 1.54 at 100 dollars. Yechiam and Zeif are one lab and count as one voice.
- Yechiam and Zeif (2025, Journal of Economic Psychology, doi 10.1016/j.joep.2025.102801, described in [[walasek-2024-loss-aversion-meta]], no note yet) re-analysed the Brown dataset: 84 papers, 163 estimates, n = 149,218. Strong loss aversion appeared where losses were smaller than gains or items were ordered by size. Where gains and losses were equal in size and unordered, the coefficient was about 1.07, not reliably above 1. Same lab as the two notes above, but the data come from many labs.
- Most pooled estimates come from models that assume the asymmetry exists. They measure its size given the model more than they test it.

## Rival explanations
- Status quo bias and inertia. People refuse a trade because change takes effort or risks regret.
- Risk aversion. Refusing a mixed gamble may reflect dislike of variance, not extra weight on the loss.
- Task artefact. Listing losses in rising order and with unequal sizes produces an apparent asymmetry.
- Independent people responding to the same signal. A wave of selling or cancelling after bad news can be each person updating on the news.
- Selection, not influence. Experts and frequent traders show less loss aversion; they may have been less loss averse before they chose that life, since the moderator results are correlational.

## Real example
The dispute itself is the documented case. Mrkva and colleagues measured loss aversion in five samples, one of them car buyers. A buyer who knew more about one feature of a car, fuel economy for example, showed less loss aversion on that feature and no less on the others. Zeif and Yechiam re-ran those tasks and got the same result in the same layout. Once they balanced the size and order of gains and losses, the small-stake asymmetry vanished. A reply by Bleichrodt and L'Haridon, described in the Zeif note, used a different control and found coefficients of 1.25 to 1.45 at small and high stakes.

## How to use it
- Marketing and sales: stating a true cost of inaction can move more than stating the matching gain. Expect the edge to be small for low stakes and for expert buyers.
- Trials, guarantees and return rights lower the perceived loss of trying. They must be real.
- Retention: people defend what they already hold. A fake deadline or invented scarcity is fabricated proof and out of scope.
- Markets: the model suggests that holders below their reference price are slower to accept the loss. No source here tests that. It is at most a population tendency, not a rule for any trader or asset.

## How it fails or backfires
- Heavy loss framing reads as a threat and draws reactance or distrust.
- On small stakes the effect may be absent, so a campaign built on it does nothing.
- Planning with a fixed coefficient of 2 overstates the effect by an unknown margin.

## Diagnostic questions
1. What is the reference point, and who set it?
2. Are the stakes large enough for the asymmetry to appear?
3. How knowledgeable or experienced is this audience in this domain?
4. Would inertia or risk aversion alone produce the same behaviour?
5. Does the measured asymmetry survive when gains and losses are shown in equal sizes and random order?
