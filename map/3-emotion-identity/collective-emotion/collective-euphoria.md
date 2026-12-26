---
id: collective-euphoria
type: model-card
title: Collective euphoria
branch: 3
grade: hypothesis
sources: [aliber-2023-manias-panics-crashes, shiller-2015-irrational-exuberance, gric-2023-sentiment-meta-analysis, hopkins-2015-explaining-effervescence, edmans-2007-sports-sentiment, bollen-2011-twitter-mood, greenwood-2019-bubbles-for-fama, garber-2000-famous-first-bubbles, leong-2025-sentiment-replication, fama-2014-two-pillars]
related: [collective-effervescence, minsky-kindleberger-anatomy, narrative-economics, sentiment-measures, noise-traders, feedback-loops, market-reflexivity, meme-stocks, crypto-cycles, sport-crowds]
status: draft
author_agent: theorist
reviewer_agent:
last_checked: 2026-12-26
carryback_p8: {date: 2026-12-26, added: [leong-2025-sentiment-replication, fama-2014-two-pillars], thin_lines_changed: 0}
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Grade hypothesis stands. A proposed test is present and the card does not out-grade the two contested ledger claims it names."
    - "Abstracts of Edmans 2007, Hopkins 2015 and Bollen 2011 (arXiv) re-fetched; numbers match. OpenAlex has no abstract for Gric 2023 or Greenwood 2019; the card repeats only what their verified notes record."
    - "Fix: the Edmans abstract is silent on wins; the sentence that shared joy did not move prices was softened."
    - "Fix: new-era stories are not in the Greenwood study; the trading bullet now limits the crash-risk claim to the three measured traits and cites the dispute."
glossary:
  collective euphoria: A shared positive high in a crowd or market that is said to loosen caution and pull in new participants.
  sentiment index: A number built from surveys or market data that stands in for investor mood.
  mania: The stage of a boom, in narrative crisis histories, when prices detach from what assets can earn.
---
## Claim
Shared positive emotion is proposed to pull people into a crowd or a rising market and lower their caution, but no study has measured the shared joy itself and shown that it changes collective behaviour.

## Mechanism
This is the proposed chain. Each step is a conjecture unless a source is cited.
1. A group has a win: prices rise, a team wins, a movement gains.
2. People who see the group as "us" feel joy and closeness to the others. [[hopkins-2015-explaining-effervescence]]
3. Stories spread that explain why the good run will last. [[shiller-2015-irrational-exuberance]]
4. The stories and the visible gains draw in new participants.
5. Their entry produces more gains, which feed the mood again. See [[feedback-loops]].
6. Caution falls and credit expands. Narrative histories call this the mania stage. [[aliber-2023-manias-panics-crashes]]
7. An event breaks confidence and the mood reverses.

## Boundary conditions
- The joy depends on membership. The same dense gathering is predicted to feel good to members and bad to outsiders. [[hopkins-2015-explaining-effervescence]]
- In markets, the sentiment link is stronger for individual investors than for large institutions, and stronger in the United States than in Europe. [[gric-2023-sentiment-meta-analysis]]
- The stage model describes episodes after the event. It gives no timing. [[aliber-2023-manias-panics-crashes]]

## Evidence
- Crowd joy: a survey of 416 pilgrims at a month-long Hindu festival. Seeing the crowd as sharing one's identity predicted positive experience, through acting out that identity and through closeness to others. Cross-sectional self-report. No effect size verified. [[hopkins-2015-explaining-effervescence]]
- Sentiment and returns: a meta-analysis of 1311 estimates from 30 studies. Higher survey sentiment is followed by lower stock returns. The effect remains after correction for publication bias and is smaller than papers report. Size not verified. [[gric-2023-sentiment-meta-analysis]] For the market-based sentiment index, a replication by a team with no author in common with the original found the cross-stock effect in the original sample, 1963 to 2002, and in a new one, 2002 to 2023. It also reports that the forecasting strength of sentiment measures can shift or reverse over time, and that the effect disappears in China when its preconditions fail. Abstract only. [[leong-2025-sentiment-replication]]
- Price run-ups: in United States industries from 1926 to 2014, a sharp rise did not predict low average returns but did predict a higher chance of a crash. The source note records a later working paper that disputes the crash result. [[greenwood-2019-bubbles-for-fama]]

Grade: hypothesis. The market evidence measures sentiment indexes and prices, not shared joy. The one crowd study is cross-sectional. The nearest ledger claims are both contested: [[investor-sentiment-predicts-returns]] and [[collective-effervescence-bonds-ritual-crowds]]. This card may not out-grade them and has less direct evidence than either.

Proposed test. Pick events that lift a group's mood without changing fundamentals, such as national tournament wins. Preregister. Measure felt emotion in a panel by experience sampling before and after. Measure a behaviour in the same people: retail trading volume, new account openings, spending. Compare with matched people who do not identify with the winning group. The hypothesis is refuted if joy rises and the behaviour does not move, or if identifiers and non-identifiers respond alike.

## Best counter-evidence
- The best natural experiment finds the wrong sign. National stock indexes fell after international soccer losses, by 49 basis points the day after a World Cup elimination loss. The abstract reports no matching rise after wins. Shared gloom moved prices; no effect of shared joy is reported. The source note records one peer-reviewed follow-up by another team, which reports below-average United States market returns across World Cup periods. It is an extension with a different design, not a direct replication, and has no source note. [[edmans-2007-sports-sentiment]]
- The founding claim that online mood forecasts the market reported 87.6% accuracy for daily direction. The source note records a failed reproduction that found no out-of-sample value, and that the mood dimension that mattered was calm, not happiness. [[bollen-2011-twitter-mood]]
- The classic early manias have a fundamentals reading. On that account, calling an episode a mania replaces explanation with a label. [[garber-2000-famous-first-bubbles]]
- Sentiment indexes may track the business cycle and risk, not mood. See [[sentiment-measures]].

## Rival explanations
- Independent people responding to the same signal. Low interest rates, easy credit or good earnings news reach every investor at once. Each buys for that reason. No shared emotion is needed.
- Selection, not influence. Optimists enter rising markets and pessimists leave. The crowd looks euphoric because of who stayed. Pilgrims who enjoy crowds are the ones who attend.
- Reverse causation. Gains cause the joy. The mood is a result of the boom, not its engine.

## Real example
The United States stock boom of the late 1990s. In 1996 the chairman of the Federal Reserve used the phrase "irrational exuberance". In March 2000 Shiller published a book of that name arguing that stocks were overvalued. The episode is the standard case for the feedback account. It also shows the limit: the warning phrase came years before the book, so valuation said nothing about timing. Whether mood or fundamentals drove prices is the open question. [[shiller-2015-irrational-exuberance]] The efficient-markets reply uses the same episode: Shiller's own warning dates from December 1996, when the index stood at 1518, and at the March 2003 low after the fall it stood at 1739, about 15% above that level. The lecture chose the two cases it checks. [[fama-2014-two-pillars]]

## How to use it
- Trading: treat "euphoria" as a label for a set of observables: fast price rise, high turnover, share issuance, new-era stories. The first three go with higher crash risk in one study, which a later working paper disputes, and not with a date. [[greenwood-2019-bubbles-for-fama]] Probabilities only; nothing here is a signal to buy or sell.
- Marketing: real, visible wins shared with an existing community may deepen attachment. This rests on [[collective-effervescence]], which is contested.

## How it fails or backfires
- The label is applied after the crash, so it explains everything and predicts nothing.
- Calling a top from mood alone is unreliable. High valuations lasted for years.

## Diagnostic questions
1. Is there any direct measure of how people feel, or only prices and an index?
2. Did the mood rise before the gains, or after them?
3. What common cause, such as credit or rates, reached everyone at once?
4. Who entered and who left during the rise?
5. Do non-members exposed to the same event behave the same way?
