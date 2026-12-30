---
id: collective-euphoria
type: model-card
title: Collective euphoria
branch: 3
grade: hypothesis
sources: [aliber-2023-manias-panics-crashes, shiller-2015-irrational-exuberance, gric-2023-sentiment-meta-analysis, hopkins-2015-explaining-effervescence, edmans-2007-sports-sentiment, bollen-2011-twitter-mood, greenwood-2019-bubbles-for-fama, garber-2000-famous-first-bubbles, leong-2025-sentiment-replication, fama-2014-two-pillars, novelli-2013-crowdedness-identification, neville-2011-experience-collective-participation, goetzmann-2015-bubble-investing, sibley-2016-information-content-sentiment, da-costa-2023-collective-behavior-review, gorton-2020-good-booms-bad-booms, pizarro-2022-collective-effervescence-meta, goetzmann-2026-bubbles-booms-crashes]
related: [collective-effervescence, minsky-kindleberger-anatomy, narrative-economics, sentiment-measures, noise-traders, feedback-loops, market-reflexivity, meme-stocks, crypto-cycles, sport-crowds]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-30
redteam_fix_r2: {date: 2026-12-30, changed: "Evidence, crowd-joy bullet: the festival questionnaire separated from the interviews, with its link running only through closeness and total effects not significant; grade untouched"}
skeptic_redteam_r2: {date: 2026-12-30, checked: "crowd-joy bullet against the Neville note: interviews split from the questionnaire, 98 people, link through closeness only, total effects not significant: match", verdict: pass}
skeptic_o3_p8: {date: 2026-12-27, checked: "git diff HEAD: two changed bullets (Evidence, price run-ups; How to use it, trading) against the goetzmann-2026 note and the abstract opened today at api.openalex.org/works/doi:10.3386/w34903. Both now give both statements of the abstract: the 2019 industry findings repeated on 1871 to 1938 data without being named, and booms no reliable sign of a crash but of higher volatility, large rises and large falls both likelier. Abstract only said at both places; no number added; the weight is scoped to the 2019 finding on crash chances. The half result in the trading bullet is cured. Crossref author lists: no shared author with the 2019 paper; same first author as the 2015 count, whose abstract was re-opened (national markets from the start of the 20th century, crash only slightly more likely). Impact bullets L7, L51, L73 cured; L53 left as ruled: the absence line was tried again by library grep over the six terms, and the five new notes it reaches measure prices, weight or roommates' mental health, not shared joy followed by collective behaviour. Units 16 before and 16 after. Hypothesis stands, with its proposed test; both linked claims are contested today. No signal to buy or sell. wording_check --offline --cross: 0 prose hits.", verdict: pass}
o3_p8: {date: 2026-12-27, added: [goetzmann-2026-bubbles-booms-crashes], changed: "Evidence, price run-ups bullet: the 2026 working paper is linked, with the years of the older data, the point that the repeated findings are not named, and its weight scoped to the 2019 finding on crash chances; How to use it, trading bullet: the paper is linked and given with both statements of its abstract"}
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 and 0345544 against the notes: novelli-2013, neville-2011, pizarro-2022, goetzmann-2015, sibley-2016, da-costa-2023, gorton-2020, edmans-2007, bollen-2011, and greenwood-2019 for the 2026 working paper (abstract also opened on OpenAlex, 10.3386/w34903). The absence line was tried by library grep and holds. Replication and critique sections, carryback at score 3 and the two linked ledger claims read. Fixed in place: the pooled study by another team stood under connected authors; it now has its own bullet. No buy or sell instruction. wording_check --offline --cross: 0 prose hits.", verdict: minor}
carryback_p8: {date: 2026-12-26, added: [leong-2025-sentiment-replication, fama-2014-two-pillars], thin_lines_changed: 0, r2_sign34: {date: 2026-12-27, added: [novelli-2013-crowdedness-identification, neville-2011-experience-collective-participation, goetzmann-2015-bubble-investing, sibley-2016-information-content-sentiment, da-costa-2023-collective-behavior-review, gorton-2020-good-booms-bad-booms, pizarro-2022-collective-effervescence-meta], thin_lines_changed: 3, changed: "claim limited to this library, with the search on record; 2026 working paper: both halves, counted neither way; the crowd studies are now three, not one"}}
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
Shared positive emotion is proposed to pull people into a crowd or a rising market and lower their caution, but no study in this library has measured the shared joy itself and shown that it changes collective behaviour.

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
- Crowd joy, connected authors: two small surveys, 48 people recalling a beach concert more than eight years later and 112 at a protest march. Those who identified with the crowd felt less crowded, or stood nearer its centre, and through that reported more positive emotion. [[novelli-2013-crowdedness-identification]] Interviews with football fans and with student protesters link shared identity to closeness with strangers and to stronger, more positive feeling. In a festival questionnaire (98 people) shared identity was linked to that feeling only through closeness; the total effects were not significant. [[neville-2011-experience-collective-participation]]
- Crowd joy, pooled by another team: a meta-analysis of 50 studies ties intense shared emotion in gatherings to positive feeling, later social integration and a sense of collective power, all as correlations between self-reports. [[pizarro-2022-collective-effervescence-meta]]
- Sentiment and returns: a meta-analysis of 1311 estimates from 30 studies. Higher survey sentiment is followed by lower stock returns. The effect remains after correction for publication bias and is smaller than papers report. Size not verified. [[gric-2023-sentiment-meta-analysis]] For the market-based sentiment index, a replication by a team with no author in common with the original found the cross-stock effect in the original sample, 1963 to 2002, and in a new one, 2002 to 2023. It also reports that the forecasting strength of sentiment measures can shift or reverse over time, and that the effect disappears in China when its preconditions fail. Abstract only. [[leong-2025-sentiment-replication]]
- Price run-ups: in United States industries from 1926 to 2014, a sharp rise did not predict low average returns but did predict a higher chance of a crash. [[greenwood-2019-bubbles-for-fama]] Another team tested that analysis in a 2026 working paper, not peer reviewed and read in abstract only. [[goetzmann-2026-bubbles-booms-crashes]] Its abstract says two things: the industry findings were repeated on data outside the sample, from 1871 to 1938, without saying which findings; and booms predict higher volatility afterwards, not reliably a crash. Here it counts neither as a confirmation nor as a refutation of the 2019 finding on crash chances. An earlier count by the first author of that paper, over national stock markets since the early 20th century, found that a boom raised the chance of a crash only a little. [[goetzmann-2015-bubble-investing]]

Grade: hypothesis. The market evidence measures sentiment indexes and prices, not shared joy. The crowd studies are self-report surveys and interviews, so they cannot show that joy changed what anyone did. No held study measures shared joy and then a change in collective behaviour (searched 2026-12-27: `library/` for euphoria, excitement, joy, happiness, positive emotion and positive mood). The nearest ledger claims are both contested: [[investor-sentiment-predicts-returns]] and [[collective-effervescence-bonds-ritual-crowds]]. This card may not out-grade them and has less direct evidence than either.

Proposed test. Pick events that lift a group's mood without changing fundamentals, such as national tournament wins. Preregister. Measure felt emotion in a panel by experience sampling before and after. Measure a behaviour in the same people: retail trading volume, new account openings, spending. Compare with matched people who do not identify with the winning group. The hypothesis is refuted if joy rises and the behaviour does not move, or if identifiers and non-identifiers respond alike.

## Best counter-evidence
- The best natural experiment finds the wrong sign. National stock indexes fell after international soccer losses, by 49 basis points the day after a World Cup elimination loss. The abstract reports no matching rise after wins. Shared gloom moved prices; no effect of shared joy is reported. The source note records one peer-reviewed follow-up by another team, which reports below-average United States market returns across World Cup periods. It is an extension with a different design, not a direct replication, and has no source note. [[edmans-2007-sports-sentiment]]
- The founding claim that online mood forecasts the market reported 87.6% accuracy for daily direction. The source note records a failed reproduction that found no out-of-sample value, and that the mood dimension that mattered was calm, not happiness. [[bollen-2011-twitter-mood]]
- The classic early manias have a fundamentals reading. On that account, calling an episode a mania replaces explanation with a label. [[garber-2000-famous-first-bubbles]]
- Sentiment indexes may track the business cycle and risk, not mood. In one critique, ordinary business-cycle and risk variables explained about 63% of the variation in the best-known index, and that part carried most of its power to predict returns. [[sibley-2016-information-content-sentiment]] See [[sentiment-measures]].
- A review of 16 systematic reviews and meta-analyses reports that studies contradict the picture of crowds as generally excited. [[da-costa-2023-collective-behavior-review]]

## Rival explanations
- Independent people responding to the same signal. Low interest rates, easy credit or good earnings news reach every investor at once. Each buys for that reason. No shared emotion is needed. One cross-country study explains credit booms, and why only some end in crisis, by productivity and by how closely lenders check collateral, with no role for mood. [[gorton-2020-good-booms-bad-booms]]
- Selection, not influence. Optimists enter rising markets and pessimists leave. The crowd looks euphoric because of who stayed. Pilgrims who enjoy crowds are the ones who attend.
- Reverse causation. Gains cause the joy. The mood is a result of the boom, not its engine.

## Real example
The United States stock boom of the late 1990s. In 1996 the chairman of the Federal Reserve used the phrase "irrational exuberance". In March 2000 Shiller published a book of that name arguing that stocks were overvalued. The episode is the standard case for the feedback account. It also shows the limit: the warning phrase came years before the book, so valuation said nothing about timing. Whether mood or fundamentals drove prices is the open question. [[shiller-2015-irrational-exuberance]] The efficient-markets reply uses the same episode: Shiller's own warning dates from December 1996, when the index stood at 1518, and at the March 2003 low after the fall it stood at 1739, about 15% above that level. The lecture chose the two cases it checks. [[fama-2014-two-pillars]]

## How to use it
- Trading: treat "euphoria" as a label for a set of observables: fast price rise, high turnover, share issuance, new-era stories. The first three go with higher crash risk in one study, and not with a date. [[greenwood-2019-bubbles-for-fama]] A 2026 working paper by another team tested that study and was read in abstract only. It says two things. It repeated the study's industry findings on data from 1871 to 1938, without saying which findings. And booms are no reliable sign of a crash; they point to higher volatility, with large rises and large falls both more likely. [[goetzmann-2026-bubbles-booms-crashes]] Probabilities only; nothing here is a signal to buy or sell.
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
