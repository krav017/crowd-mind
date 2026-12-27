---
id: informational-cascades
type: model-card
title: Informational cascades
branch: 4
grade: contested
sources: [bikhchandani-1992-informational-cascades, welch-2000-herding-security-analysts, anderson-1997-cascades-laboratory, hung-2001-cascades-replication, weizsacker-2010-follow-others, goeree-2007-self-correcting-cascades, ziegelmeyer-2010-fragility-cascades, drehmann-2005-herding-contrarian-internet, cipriani-2005-herd-behavior-laboratory-market, cipriani-2009-herding-professionals, banerjee-1992-herd-behavior, noth-2002-cascades-overconfidence, ziegelmeyer-2013-weizsacker-comment, kubler-2004-limited-depth-reasoning]
related: [reputational-herding, threshold-models, social-proof, informational-conformity, cumulative-advantage, preference-falsification, wisdom-of-crowds, analyst-herding, retail-herding, epistemic-vigilance]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-27
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7: the added sentences on cipriani-2009, banerjee-1992, noth-2002, ziegelmeyer-2013 and kubler-2004, each compared with its note. The count of three laboratories agrees with noth-2002 and the ledger claim. Candidates alevy-2007, celen-2004, bikhchandani-2024 and frey-2021 opened: the card already carries their point or they do not bear on the claim. Ledger grade label matches. Sources verified and cited; wording_check 0 prose hits.", verdict: pass}
carryback_p8: {date: 2026-12-26, added: [cipriani-2009-herding-professionals, banerjee-1992-herd-behavior, noth-2002-cascades-overconfidence, ziegelmeyer-2013-weizsacker-comment, kubler-2004-limited-depth-reasoning], thin_lines_changed: 0}
glossary: {informational cascade: "a run of choices in which each person copies predecessors and ignores the own private signal", private signal: "a noisy piece of evidence that only one decision maker sees", herd: "many people making the same choice, whether or not they ignored private information", cascade fragility: "the prediction that a cascade breaks easily because little information lies under it"}
---
## Claim
People who choose in sequence and see earlier choices, but not earlier evidence, can rationally copy those ahead and ignore their own evidence, so a group can lock onto one option on very little information.

## Mechanism
1. Each person holds a private signal about which option is better. The signal is noisy.
2. People choose one after another. Each sees the earlier choices, not the earlier signals.
3. The first few choices reveal the signals behind them.
4. Once the visible choices outweigh any single signal, copying is the best bet whatever the own signal says.
5. From that point, choices carry no new information. Later people learn nothing from watching more copiers.
6. The group can settle on the wrong option, because the whole run rests on the first few signals.
7. In theory the run is brittle. A small public fact or one better-informed actor should break it ([[bikhchandani-1992-informational-cascades]]).

## Boundary conditions
- It needs sequential choice, visible actions, hidden reasons and a fixed cost of acting.
- A price that moves with the order flow removes the gain from copying. Two laboratories found little or no herding in priced markets ([[drehmann-2005-herding-contrarian-internet]], [[cipriani-2005-herd-behavior-laboratory-market]]). The second laboratory repeated its first treatment with financial market professionals, who also seldom herded when the price adjusted; where uncertainty about an information event made herding possible, it rose by less than theory predicts ([[cipriani-2009-herding-professionals]]). Same lab, new subject pool.
- Payment rules matter. Rewarding group accuracy cut cascades sharply; rewarding agreement raised them ([[hung-2001-cascades-replication]]).
- A herd is not proof of a cascade. Uniform choices can hide people who still use their own signals.

## Evidence
- [[bikhchandani-1992-informational-cascades]]: the founding formal proof. It shows what is possible, with no data. A second, independent derivation appeared in the same year ([[banerjee-1992-herd-behavior]]).
- [[anderson-1997-cascades-laboratory]]: a paid urn-guessing task. When early guesses agreed, later subjects mostly followed, even against their own draw.
- [[hung-2001-cascades-replication]]: a different laboratory replicated the result under individual reward.
- [[noth-2002-cascades-overconfidence]]: a third laboratory also observed cascades, with subjects deciding in random order. Overconfident subjects kept the group from settling into uninformative copying. No sample size in the abstract.
- [[goeree-2007-self-correcting-cascades]]: long sequences. Cascades were short-lived, and switches usually moved toward the correct state.

Formation of cascades in fixed-price sequential tasks has been observed in three laboratories. The full claim, rational herding plus fragility, is not settled. The ledger claim [[rational-herding-and-fragile-cascades]] is graded contested, and this card takes the same grade.

## Best counter-evidence
- [[weizsacker-2010-follow-others]] pooled 13 experiments. Where following others against the own signal paid better, most players did not follow. The average player switched only when the odds against the own signal passed 2:1; rational expectations imply 1:1. A later published comment re-estimated the payoffs with the true information parameters, confirmed the violation and found it significantly smaller ([[ziegelmeyer-2013-weizsacker-comment]]). People under-follow.
- [[kubler-2004-limited-depth-reasoning]]: private signals cost a small amount, so in theory only the first player buys one and the rest herd. Subjects bought far too many signals and reasoned only a few steps about others. It shares an author with the pooled study above, so the two are one voice.
- [[ziegelmeyer-2010-fragility-cascades]] tested fragility directly. Better-informed subjects with contrary information broke only one third of cascades, and 15% after five or more matching guesses. Long cascades were sturdier than theory says.
- All of this is small-stakes laboratory work with a known right answer.

## Rival explanations
- **Independent people responding to the same signal.** A public report or a price change reaches everyone. People act in the order they notice it. The sequence looks like copying, but nobody learned from anybody.
- **Selection, not influence.** People who make the same choice share tastes, training or data sources, and were already grouped together. See [[homophily]].
- **Reward for agreement.** People copy because matching is paid or deviation is punished. Their beliefs do not move. See [[reputational-herding]] and [[normative-conformity]]. The conformity-reward treatment in [[hung-2001-cascades-replication]] produced cascades this way.
- **Payoff links.** Adoption by others raises the value of adopting, as in [[threshold-models]]. No inference about quality is needed.

## Real example
Analyst stock recommendations in the United States. [[welch-2000-herding-security-analysts]] studied sequences of buy, hold and sell calls. One analyst's revision pulled the next two analysts' calls the same way. The consensus pulled no harder when it later proved right. That pattern fits copying on thin information. It does not show motive, and shared news remains a rival reading.

## How to use it
- Analysis: ask how many independent signals lie under a visible consensus. A long line can rest on two or three early choosers.
- Markets: unanimity among actors who watch each other is weak evidence of quality. Priced markets blunt the mechanism; fixed-price settings such as subscriptions, ratings and recommendations do not. This describes a mechanism and gives no direction or timing.
- Marketing and sales: early visible adopters carry extra weight when buyers cannot judge quality themselves. Show real adoption and the reasons behind it. Reasons add information; counts alone do not. Never invent counts.
- Decision design: collect views privately before anyone speaks, or reward group accuracy.

## How it fails or backfires
- Calling every herd a cascade. Most real herds mix information, payoffs and pressure.
- Forecasting a reversal because cascades are "fragile". The fragility evidence is split, and long runs resist.
- Assuming people copy readily. The laboratory record says they lean on their own signal.

## Diagnostic questions
1. Did people choose in sequence, and could each see earlier choices but not the evidence behind them?
2. How many of the choosers had private information of their own, and did any of them reveal it?
3. Does acting have a fixed cost, or a price that rose as people piled in?
4. Are people paid for being right, or for matching the group?
5. Did everyone respond to one public event at about the same time?
6. Did the run break when a single credible fact or informed outsider appeared?
