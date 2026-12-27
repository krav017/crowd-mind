---
id: heuristics-and-biases
type: model-card
title: "Heuristics and biases"
branch: 5
grade: contested
sources: [tversky-1974-heuristics-biases, schley-2026-anchoring-meta-analysis, gigerenzer-1996-narrow-norms, kahneman-2011-thinking-fast-slow, klein-2014-many-labs, kahneman-2017-priming-comment]
related: [prospect-theory, loss-aversion-model, dual-process-thinking, affect-heuristic, wisdom-of-crowds, forecasting-and-calibration, informational-cascades, framing-effects, social-proof, attention-driven-trading, epistemic-vigilance]
status: verified
author_agent: theorist
reviewer_agent: skeptic
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 against the notes and three abstracts re-opened: Roseler and Schutz 2022 (g = 0.689, 0.589 to 0.789, k = 393, incentives no effect; Crossref shows no journal version), Many Labs 2 (28 effects, 125 samples, 15 significant, median d 0.15 against 0.60), Chandrashekar 2021 (N = 1,032, effect for Linda, none for the second profile). All match. Absence lines on representativeness, availability and a ledger claim for anchoring tried by library and ledger grep: they hold. Label behavioural-priming dead is right today. Sources all verified and cited; wording check clean. Fixed in place, How to use it: the flat line that paid stakes and informed buyers weaken the effect now carries the dispute the card already states, and says that informed buyers are untested here.", verdict: minor}
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "grade contested confirmed: one of three heuristics has a meta-analysis, the founding source is a theory review, and no ledger claim is out-graded"
    - "re-fetched abstracts of tversky-1974 and schley-2026 on Crossref; 2,601, 1,280 and 0.765 to 0.884 match; Chandrashekar 2021 re-opened, N = 1,032 matches"
    - "counter-evidence is fair: Gigerenzer's two charges, the null for incidental anchors and the publication-bias finding are all stated; klein-2014 is correctly labelled background"
    - "fix: added that a preprint meta-analysis (Röseler and Schütz 2022, opened by the skeptic) disputes the incentive moderator"
    - "request to the ledger: open a claim for anchoring"
last_checked: 2026-12-27
carryback_p8: {date: 2026-12-27, added: [kahneman-2017-priming-comment], thin_lines_changed: 1}
glossary:
  heuristic: "A mental shortcut that replaces a hard judgment with an easier one."
  representativeness: "Judging the chance that a case belongs to a class by how much it resembles the class."
  availability: "Judging how frequent something is by how easily examples come to mind."
  anchoring: "A number met before an estimate pulls the estimate toward it."
  shared bias: "An error that most members of a crowd make in the same direction, so pooling does not remove it."
---
## Claim
People judge chances and quantities with a few shortcuts that usually work and that err in predictable directions; one of the three named shortcuts, anchoring, has strong pooled evidence, and the programme as a whole remains disputed.

## Mechanism
1. A person faces a hard question: how likely, how many, how much.
2. The person answers an easier question instead. How similar is this case to the type (representativeness)? How easily do examples come to mind (availability)? What number is already on the table (anchoring)?
3. The easy answer is close enough most of the time. The founding paper says so itself.
4. Where the easy cue and the true quantity part ways, the error has a direction. Vivid events seem frequent. A stated number drags the estimate.
5. In a crowd the cue is often common to everyone: one news story, one list price, one headline figure. The errors then point the same way and do not cancel when judgments are pooled. See [[wisdom-of-crowds]].

## Boundary conditions
- Anchoring is strong when the anchor is a direct comparison on the same dimension as the judgment.
- It is reduced or null for incidental numbers, numbers from another dimension, random numbers, incentivised judgments, debiasing interventions, and anchors that carry no directional information ([[schley-2026-anchoring-meta-analysis]]). A 2022 preprint meta-analysis described in that note found that incentives made no difference, so that one moderator is disputed.
- The label "bias" needs a norm. If the statistical norm does not fit the question as the person understood it, the answer may not be an error.
- The library holds no pooled source on representativeness or availability. For representativeness it has one preregistered repeat, of the conjunction problem, logged in [[gigerenzer-1996-narrow-norms]] without a note of its own; the effect held for one profile and not for a second (see Real example). For availability it has nothing beyond the founding review. Treat both as weakly supported here.

## Evidence
- [[tversky-1974-heuristics-biases]]: a review article that organises the authors' earlier experiments under the three shortcuts. Evidence type: theory. No effect sizes in the record.
- [[schley-2026-anchoring-meta-analysis]]: meta-analysis of 2,601 effect sizes, 1,280 of them high-anchor against low-anchor comparisons. The interval for Hedges' g is 0.765 to 0.884, and the effect stays large after a correction for publication bias. This covers anchoring only. The preprint meta-analysis logged in the same note (Röseler and Schütz 2022, no journal version on its Crossref record on 2026-12-27) agrees on a large effect: g = 0.689, interval 0.589 to 0.789, from 393 effects in open datasets.
- [[klein-2014-many-labs]]: 36 samples, 6,344 participants, 10 of 13 classic effects replicated. The note does not name which judgment effects were tested. The follow-up logged there, by the same lead author, repeated 28 effects in 125 samples: 15 came out significant in the original direction, and the median effect was d = 0.15 against 0.60 in the originals. Both are background, not support for this card.
- [[kahneman-2011-thinking-fast-slow]]: the popular summary; a guide, not evidence.

The grade is contested. One heuristic of three has a meta-analysis. No ledger claim exists.

## Best counter-evidence
- [[gigerenzer-1996-narrow-norms]] makes two charges. The norms used to call an answer wrong are too narrow. The heuristics are so loosely defined that they fit any result after the fact; the reply says they explain "everything and nothing". Neither charge is answered by counting replications.
- The anchoring meta-analysis itself removes the popular strong form. A stray number does not reliably move judgment.
- The priming chapter of the popular book rests on studies its author later conceded were underpowered ([[kahneman-2017-priming-comment]]; ledger claim [[behavioural-priming]], dead).

## Rival explanations
- Independent people responding to the same signal. A crowd clustered near one number may all have seen the same informative figure. That is shared information, and moving toward an informative number is sound inference.
- Ecological rationality. A shortcut fitted to the usual environment looks like an error only on trick problems built to break it.
- Question ambiguity. The person answers a different, reasonable reading of the question.
- Selection, not influence. Published demonstrations are the items that produced an effect; the meta-analysis reports extensive publication bias.

## Real example
The Linda problem asks whether a described woman is more likely to be a bank teller or a bank teller who is also a feminist. Choosing the second breaks the conjunction rule. Critics said the wording caused it. A preregistered test with N = 1,032, described in [[gigerenzer-1996-narrow-norms]], found that frequency wording and removal of ambiguity did not remove the effect for Linda. The effect did not appear for a second profile. Both camps got part of what they predicted.

## How to use it
- Marketing and sales: a real reference number on the same dimension (a true former price, a true competitor price) shifts value estimates. Use only numbers that are true. Invented reference prices are fabricated proof and out of scope.
- The effect may be weaker when stakes are paid; that moderator is disputed (see Boundary conditions). No source here tests informed buyers.
- Markets: round numbers, purchase prices and recent highs are candidate anchors for many traders at once. This describes a possible shared bias, not a signal to act on.
- Forecasting: write your own estimate before you see anyone else's number. See [[forecasting-and-calibration]].

## How it fails or backfires
- Naming a bias after the fact explains nothing. With a long enough list, some bias fits every outcome.
- An implausible or irrelevant anchor is ignored, and it can cost the source credibility.
- Treating an audience as irrational hides the cases where its shortcut is correct.

## Diagnostic questions
1. What exact norm makes this judgment wrong, and did the people share that reading of the question?
2. Which cue replaced the hard question: similarity, ease of recall, or a number already present?
3. Is the number a direct comparison on the same dimension, or an incidental one?
4. Did the crowd share one cue, so that errors line up, or did members use different cues?
5. Does the error shrink when stakes are paid or the people are experts?
