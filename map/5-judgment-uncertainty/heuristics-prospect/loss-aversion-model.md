---
id: loss-aversion-model
type: model-card
title: "Loss aversion"
branch: 5
grade: solid
sources: [kahneman-1979-prospect-theory, brown-2024-loss-aversion-meta-analysis, walasek-2024-loss-aversion-meta, mrkva-2020-moderating-loss-aversion, gal-2018-loss-of-loss-aversion, yechiam-2019-acceptable-losses, zeif-2022-loss-aversion-small-losses, ruggeri-2020-prospect-theory-replication]
related: [prospect-theory, heuristics-and-biases, affect-heuristic, framing-effects, cialdini-principles, collective-fear, forced-selling, retail-herding, noise-traders, sport-crowds]
status: draft
author_agent: theorist
reviewer_agent:
last_checked: 2026-12-13
glossary:
  loss aversion coefficient: "The ratio of the weight of a loss to the weight of an equal gain; 1 means no asymmetry."
  status quo bias: "A preference for the current state that needs no gain-loss asymmetry to explain it."
  endowment effect: "People ask more to give up an item than they would pay to get it."
---
## Claim
On average a loss moves choices more than an equal gain, by a factor that pooled studies put between about 1.3 and 2, and that shrinks for small stakes and for knowledgeable people.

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

The ledger claim [[loss-aversion]] is graded solid for direction only. This card takes the same grade and the same limit. Three teams with separate data support the direction and two are meta-analyses. Every pooled interval read sits above 1. "Losses hurt twice as much" would be contested: the two meta-analyses give 1.955 and 1.31.

## Best counter-evidence
- [[gal-2018-loss-of-loss-aversion]] argues that the evidence shows no general tendency for losses to outweigh gains, and that classic demonstrations have other explanations. It is a review with no new data.
- [[yechiam-2019-acceptable-losses]] re-reads the early utility studies: very large losses were overweighted, smaller ones often were not.
- [[zeif-2022-loss-aversion-small-losses]]: five studies, n = 2,001, with symmetric and randomly ordered items. No loss aversion for small amounts; 1.16 at average losses of 40 dollars; 1.54 at 100 dollars. Yechiam and Zeif are one lab and count as one voice.
- Most pooled estimates come from models that assume the asymmetry exists. They measure its size given the model more than they test it.

## Rival explanations
- Status quo bias and inertia. People refuse a trade because change takes effort or risks regret.
- Risk aversion. Refusing a mixed gamble may reflect dislike of variance, not extra weight on the loss.
- Task artefact. Listing losses in rising order and with unequal sizes produces an apparent asymmetry.
- Independent people responding to the same signal. A wave of selling or cancelling after bad news can be each person updating on the news.
- Selection, not influence. Experts and frequent traders show less loss aversion; they may have been less loss averse before they chose that life, since the moderator results are correlational.

## Real example
The dispute itself is the documented case. Mrkva and colleagues measured loss aversion in five samples, one of them car buyers. Buyers who knew more about one attribute, such as fuel economy, were less loss averse for that attribute only. Zeif and Yechiam re-ran those tasks and got the same result in the same layout. Once they balanced the size and order of gains and losses, the small-stake asymmetry vanished. A reply by Bleichrodt and L'Haridon, described in the Zeif note, used a different control and found coefficients of 1.25 to 1.45 at small and high stakes.

## How to use it
- Marketing and sales: stating a true cost of inaction can move more than stating the matching gain. Expect the edge to be small for low stakes and for expert buyers.
- Trials, guarantees and return rights lower the perceived loss of trying. They must be real.
- Retention: people defend what they already hold. A fake deadline or invented scarcity is fabricated proof and out of scope.
- Markets: holders below their reference price are, on average, slower to accept the loss. This is a population tendency with a wide range, not a rule for any trader or asset.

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
