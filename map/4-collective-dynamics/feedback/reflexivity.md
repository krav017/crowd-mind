---
id: reflexivity
type: model-card
title: Reflexivity (beliefs that change what they describe)
branch: 4
grade: contested
sources: [soros-1987-alchemy-finance, merton-1948-self-fulfilling-prophecy, heemeijer-2009-expectations-feedback, hommes-2013-reflexivity-expectations-feedback, mackenzie-2003-constructing-market, cross-2013-reflections-soros, salganik-2008-leading-herd-astray, van-de-rijt-2019-self-correcting, bond-2012-real-effects-financial-markets, muchnik-2013-social-influence-bias, van-de-rijt-2014-success-breeds-success, notturno-2013-soros-popper, godinho-de-matos-2016-culling-the-herd, epstein-2021-local-trends, stott-1998-how-conflict-escalates, jiang-2024-bank-fragility-2023, kelly-2025-rushing-to-judgment]
related: [feedback-loops, market-reflexivity, cumulative-advantage, informational-cascades, narrative-economics, minsky-kindleberger-anatomy, noise-traders, limits-to-arbitrage, social-proof, pluralistic-ignorance, forecasting-and-calibration, lippmann-pseudo-environment]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-27
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 and 0345544 against the notes: heemeijer-2009, epstein-2021, godinho-de-matos-2016, stott-1998, jiang-2024, kelly-2025, salganik-2008, merton-1948. Opened on OpenAlex: Fehr and Tyran 2008 (10.1111/j.1468-0262.2008.00836.x; fast adjustment under substitutes, slow under complements) and the Jiang working-paper abstract (10.3386/w31048; survival depends on beliefs, a run equilibrium becomes possible). The no-replication line tried by grep for reflexiv and self-fulfil: 15 notes, none of the three types. Replication and critique sections, carryback at score 3 and labels of linked files read. No buy or sell instruction. wording_check --offline --cross: 0 prose hits.", verdict: pass}
carryback_p8: {date: 2026-12-26, added: [bond-2012-real-effects-financial-markets, muchnik-2013-social-influence-bias, van-de-rijt-2014-success-breeds-success, notturno-2013-soros-popper], thin_lines_changed: 0, r2_sign34: {date: 2026-12-27, added: [godinho-de-matos-2016-culling-the-herd, epstein-2021-local-trends, stott-1998-how-conflict-escalates, jiang-2024-bank-fragility-2023, kelly-2025-rushing-to-judgment], thin_lines_changed: 2, changed: "one laboratory group: a convergent result from a second laboratory, recorded in the heemeijer-2009 note, now stated"}}
glossary: {reflexivity: "a two-way loop in which beliefs about a situation change the situation itself", self-fulfilling prophecy: "a belief, possibly false at first, that causes the behaviour which makes it true", performativity: "the case where using a theory or model moves the world toward what the model says", self-defeating belief: "a belief that causes behaviour which makes it false"}
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Abstracts of heemeijer-2009, hommes-2013, mackenzie-2003, cross-2013 and salganik-2008 re-opened; the 12,207 figure traced."
    - "Fix: 'learning is slow' is not in the Cross abstract; reworded to 'uncertain'."
    - "Fix: one sentence in Real example sat close to the MacKenzie abstract; reworded."
    - "Grade contested confirmed: one laboratory group, one same-lab review, one cultural-market experiment, one historical case."
    - "hommes-2013 source note is verified: true but still status: draft; its abstract was re-opened and supports the card's sentence."
---
## Claim
In social systems a widely held belief can change the facts it is about, so a belief can make itself partly true for a time, or defeat itself.

## Mechanism
1. People form a view of a situation: a bank is unsafe, a price will rise, a song is popular.
2. They act on the view. They withdraw, buy or download.
3. The action changes the situation. Withdrawals drain the bank. Buying lifts the price.
4. The changed situation looks like proof. More people adopt the view.
5. In markets the loop can also reach fundamentals. Higher collateral values unlock more credit, which supports higher prices ([[soros-1987-alchemy-finance]]). Mainstream finance studies a narrower loop, in which decision makers learn rationally from prices and prices then affect real decisions; it needs no biased belief and does not by itself imply mispricing ([[bond-2012-real-effects-financial-markets]], a review; abstract only).
6. The loop runs until beliefs and facts drift too far apart. It then works in reverse.
7. Some beliefs are self-defeating instead. A forecast of a shortage that brings new supply cancels itself. This is the negative-loop case in [[feedback-loops]].

Reflexivity is a lens. It says where to look for a loop, not when the loop starts or ends.

## Boundary conditions
- The belief must be shared widely enough, or backed by enough money, to move the outcome.
- The outcome must depend on behaviour.
- The loop sustains itself only under positive feedback. Under negative feedback, beliefs converge on the fundamental value ([[heemeijer-2009-expectations-feedback]]).
- Hard facts set a limit. Where quality or cash flow is clear and checked often, false beliefs are corrected ([[van-de-rijt-2019-self-correcting]]).

## Evidence
- [[merton-1948-self-fulfilling-prophecy]]: the founding essay, with no data. The library note rests on a secondary description of the essay, not on its full text. The note records the main empirical critique, which has no source note: a review of 35 years of research on teacher expectations concluded that self-fulfilling effects in classrooms are real but usually small, may fade more often than they build, and may be stronger for students from stigmatised groups.
- [[soros-1987-alchemy-finance]]: a practitioner's book. It states the market version in words, with cases and the author's own trading record. No formal model, no statistical test.
- [[heemeijer-2009-expectations-feedback]]: a laboratory experiment where forecasts set the price they forecast. Prices swung widely only when the feedback was positive. The note records an experiment from another laboratory, with no source note (Fehr and Tyran 2008), that points the same way on a price-setting task: prices adjusted very fast where people's actions offset each other and slowly where they reinforced each other. That is a different task, not a replication.
- [[hommes-2013-reflexivity-expectations-feedback]]: a review from the same Amsterdam group. In positive-feedback markets participants settle on trend-following beliefs that are wrong but nearly confirm themselves. Not independent of the experiment above. The note records a later experiment from the same laboratory with markets of 21 to 32 people, in which large bubbles formed in six of seven; it has no source note.
- [[salganik-2008-leading-herd-astray]]: a web experiment with 12,207 people. Displayed download counts were inverted. Most songs kept their false rank. The best songs climbed back. The parent experiment has a small replication with images, which tests whether social signals make hits unpredictable, not whether a false signal fulfils itself ([[epstein-2021-local-trends]]). Field tests of a planted early signal by other teams exist ([[muchnik-2013-social-influence-bias]], [[van-de-rijt-2014-success-breeds-success]]); see [[feedback-loops]]. They do not all agree on how long such a signal lasts: films pushed up or down the lists of a paid video service soon returned to their true rank ([[godinho-de-matos-2016-culling-the-herd]]).
- [[mackenzie-2003-constructing-market]]: one historical case, described below.
- Two neighbouring cases. At the 1990 World Cup, police treated all England fans as a threat, and fans who had at first rejected violence came into conflict with them; one qualitative case by authors committed to the model it supports ([[stott-1998-how-conflict-escalates]]). A revaluation of United States bank assets in 2023 argues that a bank with large losses, thin capital and many uninsured depositors can face a run that fulfils itself; there weak balance sheets and belief work together ([[jiang-2024-bank-fragility-2023]]). A rival working paper puts the runs down to the banks' crypto and venture-capital clients, which picks out the affected banks better than those ratios do ([[kelly-2025-rushing-to-judgment]]).

Grade reasoning. No replication, meta-analysis or large preregistered study of reflexivity is in the library (searched 2026-12-26: library grep for reflexiv and self-fulfilling; no note of those three types). The support is one laboratory group, with one convergent result from another on a different task, one cultural market experiment with field tests of planted signals beside it, one historical case and two neighbouring ones. The founding texts are theory. That is contested at best. No ledger claim covers reflexivity itself. Neighbouring claims [[social-influence-makes-hits-unpredictable]], [[limits-to-arbitrage-let-mispricing-persist]] and [[bubbles-are-identifiable-in-advance]] are all graded contested.

## Best counter-evidence
- [[cross-2013-reflections-soros]] rejects reflexivity as a clean line between social and physical science. A failed prediction does not show which assumption was wrong, so what can be learned from failure is uncertain. It keeps the dynamic claim, supported by simulation only.
- [[notturno-2013-soros-popper]], in the same journal issue, argues that reflexivity may also occur outside the social sciences, so it cannot mark the boundary between the two kinds of science. It is a critique of framing and leaves the feedback loop standing. Only the abstract was read.
- [[van-de-rijt-2019-self-correcting]]: with real quality differences and many choices, false early signals washed out and the better option won.
- In [[salganik-2008-leading-herd-astray]] the prophecy held only in part, and the authors call their results partial.
- The theory does not predict the turning point. A boom that continues and a boom that reverses both fit it.

## Rival explanations
- **Independent people responding to the same signal.** Depositors may all read the same bad balance sheet. The bank then fails because it is weak, not because of the belief.
- **Selection, not influence.** We remember prophecies that came true. Rumours that died leave no record, so belief looks more powerful than it is.
- **Accurate forecasting.** A belief can be confirmed because it was right from the start. The test is whether it was false, or undetermined, before people acted.

## Real example
The Chicago Board Options Exchange, studied in [[mackenzie-2003-constructing-market]]. Option pricing theory came to fit option prices. The authors argue that it did not simply find patterns that were already there. Traders used the theory in arbitrage, and the market shifted toward the conditions the theory assumes. The authors state that this effect has limits. It is a single case. The note records a later critique, with no source note, which concludes that research so far does not support the strong form of the thesis, that a theory can be made true by construction; it supports only the looser claim that economics takes an active part in building markets.

## How to use it
- Analysis: for any shared belief, ask whether acting on it moves the outcome, and in which direction.
- Markets: where price changes alter fundamentals, through credit, collateral or the ability to raise capital, wide and lasting departures from value become more likely. The lens gives no timing and no direction. See [[market-reflexivity]] and [[minsky-kindleberger-anatomy]].
- Forecasting: a published forecast can change its own target. Say so, and widen the range. See [[forecasting-and-calibration]].
- Marketing and sales: true evidence of adoption can start a real loop, because seeing users creates users. The evidence must be real. Invented demand is fraud, and [[salganik-2008-leading-herd-astray]] found that distorted signals cut total downloads.

## How it fails or backfires
- Used after the fact, it explains every boom and every bust and predicts neither.
- Treating belief as all-powerful. Fundamentals bound the loop, and the reversal is steep.
- Confidence campaigns. Public reassurance can signal that there is something to fear.

## Diagnostic questions
1. Does the outcome depend on what people expect it to be?
2. Was the belief false or undetermined before people acted on it?
3. By what channel does action change the facts: price, credit, visibility, legitimacy?
4. Is the feedback positive or negative?
5. Would the outcome have been the same if nobody had held the belief?
