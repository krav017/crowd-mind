---
id: narrative-economics
type: model-card
title: Narrative economics
branch: 6
grade: contested
sources: [shiller-2019-narrative-economics, shiller-2015-irrational-exuberance, andre-2026-narratives-macroeconomy, bybee-2023-narrative-asset-pricing, roos-2024-narratives-economics, goel-2016-structural-virality, vosoughi-2018-true-false-news, juul-2021-cascade-size-matching, tetlock-2007-media-sentiment, desiderio-2025-gamestop-collective-action, cookson-2026-social-media-bank-run, cinelli-2020-covid-infodemic, drolsbach-2023-community-fact-checked, cipriani-2024-tracing-bank-runs, kelly-2025-rushing-to-judgment]
related: [market-reflexivity, minsky-kindleberger-anatomy, sentiment-measures, attention-driven-trading, virality-drivers, structural-virality, simple-versus-complex-contagion, framing-effects, agenda-setting, collective-action-framing, finfluencers, meme-stocks, crypto-cycles, misinformation-spread]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-30
redteam_fix_r2: {date: 2026-12-30, changed: "Evidence, talk-before-trading bullet: the two held papers that limit the bank-run result added, one on who withdrew and one on the size and order of the Twitter effect (Cipriani abstract and Kelly PDF pp. 29 to 30 opened); grade untouched"}
skeptic_redteam_r2: {date: 2026-12-30, checked: "the talk-before-trading bullet against the Cipriani abstract (OpenAlex) and the note's search for social-media data, and the Kelly PDF printed pp. 28 to 30 opened today: the outflow remark is on p. 29 and concerns the combined exposure, the timing argument is on p. 30 and rests on press quotes; fixed in place: the critique grants that the outflow effect is real, so the sentence says real but small; grade contested unchanged; wording_check --offline --cross: 0 prose hits", verdict: minor}
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 against the notes: tetlock-2007 (one column, fall then reversal, tone not story), desiderio-2025 (forum lead on hourly volume, 13 to 27 January 2021, price not tested), cookson-2026, cinelli-2020, drolsbach-2023, and the older bybee-2023, andre-2026, vosoughi-2018 and juul-2021 lines. Replication and critique sections of all 13 notes, carryback at score 3, sentiment-measures, misinformation-spread and the three linked ledger claims (all contested today) read. Absence lines tried by library grep for narrative, story and epidemic model. wording_check --offline --cross: 0 prose hits.", verdict: pass}
carryback_p8: {date: 2026-12-27, added: [tetlock-2007-media-sentiment, desiderio-2025-gamestop-collective-action, cookson-2026-social-media-bank-run, cinelli-2020-covid-infodemic, drolsbach-2023-community-fact-checked], thin_lines_changed: 1}
skeptic_recheck_p8: {date: 2026-12-26, checked: "git diff ebc3b01: three body passages changed, one source added. (1) Vosoughi bullet: compared with the juul-2021-cascade-size-matching note (verified; Key findings, Replication and critique): structural differences almost entirely explained by false cascades being larger, the size result left standing. (2) Grade paragraph: the untested line is scoped to the library and points to the bybee-2023 note, Replication and critique, which says the result is about priced risk and does not show epidemic spread or price causation; no library note found that tests it (absence_check candidates read: the Shiller book note and one riot-contagion note, neither a test). (3) Real example, experiments sentence; listed in work/fix-theorist-4-handoffs.md as a departure from the triage text: compared with the andre-2026 note, Key findings: the experiments bear on the way households arrive at their expectations and on how they read new information, not on the level expected; the card's wording is the faithful one. Ledger label matches (bubbles-are-identifiable-in-advance, contested). No buy or sell instruction under How to use it. wording_check --offline --cross: 0 prose hits.", verdict: pass}
glossary:
  economic narrative: A shared story that explains an economic situation and suggests what a group should do about it.
  topic: A cluster of words that appear together in text. It shows what is discussed, not what people conclude.
  new-era story: A story that says old valuation rules no longer apply because the world has changed.
  reverse causality: The case where prices move first and the story spreads because of the price move.
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - Abstracts of Andre et al. (2026) and Bybee, Kelly and Su (2023) re-fetched. Sample sizes and findings match.
    - Grade contested stands. Each supporting link rests on one primary study without independent replication, and the contagion claim is untested.
    - No fixes needed.
    - "Red-team re-audit 2026-12-13, verdict minor, two fixes. (1) The Shiller 2015 bullet stated the price-story loop without the caveat in the source note that the book was not opened. Caveat added. (2) The real example described an experimental design (giving people a narrative) that the opened abstract does not state. Reworded to what the abstract says. Abstracts of Andre 2026, Bybee 2023, Roos 2024, Shiller 2017, Goel 2016 and Vosoughi 2018 re-fetched; all other statements match. Ledger grades cited in the card confirmed."
theorist_fix_p8:
  date: '2026-12-20'
  agent: theorist
  triage:
  - 'absence-triage-T1: X0133 (downstream)'
  - 'Second pass: absence-triage-T3: T3-10 (A3522)'
  - 'Pass of 2026-12-26 (R5 wording): work/cross-triage-rest.md (item R5, copied wording): narrative-economics, 1 row (reword)'
  opened:
  - 'https://api.openalex.org/works/doi:10.1073/pnas.2100786118 (200): Juul abstract.'
  - Note juul-2021-cascade-size-matching read.
  - 'Second pass: Note bybee-2023-narrative-asset-pricing, Replication and critique, read: the result concerns priced risk and does not show epidemic spread or a causal effect on prices.'
  - 'Pass of 2026-12-26 (R5 wording): Note andre-2026-narratives-macroeconomy read (Method; Key findings).'
  changes:
  - 'Best counter-evidence, Vosoughi bullet: the reanalysis is now cited by its own note and worded from it (structural differences almost wholly accounted for by size; the size gap stands).'
  - 'Second pass: Grade paragraph: "is untested" scoped to the library, with the note location that says the nearest result does not show it. Grade unchanged.'
  - 'Pass of 2026-12-26 (R5 wording): Real example: the experiments sentence reworded in my own words. Meaning, numbers, names, hedges and links unchanged.'
  run_check: 'Copied-run check, new sentences, lower-case letter-and-digit tokens, 7 words, against every abstract or text listed under opened: no shared run.'
  status_change: verified to draft, reviewer_agent cleared; needs the skeptic recheck.
  sources_added:
  - juul-2021-cascade-size-matching
  run_check_second_pass: 'Wording-only scope change; no sentence taken from a source.'
  run_check_2026_12_26: 'python3 tools/wording_check.py --offline --cross on this file after the edit: no prose hit on a changed line.'
---
## Claim
Popular stories spread from person to person like infections and change what people spend, save and invest, so they help cause booms and slumps.

## Mechanism
1. An event or a price move needs explaining.
2. A simple story supplies a cause and implies an action: buy before it is too late, cut spending, blame a named group.
3. The story spreads through conversation, news and social media.
4. People who hold the story change their expectations and then their choices.
5. The combined choices move prices or activity. The move looks like proof of the story (see [[market-reflexivity]]).
6. The story fades as people tire of it, as events contradict it, or as a rival story replaces it.

Evidence exists for step 4. Steps 3 and 5, contagion and causation, have no direct test in the library. The nearest work follows talk or tone, not stories with a cause: see the last two Evidence bullets.

## Boundary conditions
- Holds best where facts are ambiguous and feedback is slow: valuation of new technology, causes of inflation.
- Weak where a hard constraint binds. A story does not override a margin call.
- A rise in mentions of a word is not a narrative. A narrative needs a causal account, a social setting and an implied action.
- The epidemic picture may not fit. Most popular online content grows through a few large broadcasts, not long person-to-person chains.

## Evidence
- [[shiller-2019-narrative-economics]]: the founding book, grown from a 2017 presidential address. Argument by historical cases, with epidemic models as the frame. No effect sizes. Shiller concedes that narratives are hard to study scientifically.
- [[shiller-2015-irrational-exuberance]]: the earlier price-story-price loop, with new-era stories as the amplifier. The book text was not opened; this is the note's summary, not Shiller's own wording. The loop is not tested directly.
- [[andre-2026-narratives-macroeconomy]]: surveys of more than 10,000 United States households and 100 experts during the recent inflation surge. Open answers were coded as causal graphs. Experiments show that narratives shape inflation expectations and how people read new information. Effect sizes not verified. Outcomes are stated expectations, not spending or prices. The working paper adds that news media are an important source of the narratives.
- [[bybee-2023-narrative-asset-pricing]]: topics extracted from Wall Street Journal text, used as risk factors. They beat standard characteristic-based factor models out of sample. Size of the gain not verified.
- [[tetlock-2007-media-sentiment]]: the daily gloom of one Wall Street Journal column. Very gloomy days were followed by a market fall that then reversed. That fits a passing mood, not new facts. It scores tone, not a story.
- Talk before trading: Reddit discussion of GameStop led trading volume for about two weeks in January 2021 ([[desiderio-2025-gamestop-collective-action]]), and heavy Twitter attention to a bank preceded losses in its share price in the March 2023 runs ([[cookson-2026-social-media-bank-run]]). Both are correlational. Two held papers limit the bank-run half. Payments data show that large institutional depositors, not many small ones, drove those runs; that study has no social-media data ([[cipriani-2024-tracing-bank-runs]]). A later critique, a working paper with no new test, calls the extra deposit outflow that went with Twitter exposure and balance-sheet weakness together real but small beside the crisis. It argues that Twitter trailed the run, on press reports and with no lead-lag test ([[kelly-2025-rushing-to-judgment]], pp. 29 to 30).

Grade: contested. The evidence supports two weaker links: a story, once held, moves stated expectations, and news themes relate to priced risk. Each rests on one primary study with no independent replication. The strong claim, that stories spread like epidemics and cause price moves, is not tested by any note in the library; the news-theme study does not show it ([[bybee-2023-narrative-asset-pricing]], Replication and critique). No ledger claim covers narratives; the nearest, [[bubbles-are-identifiable-in-advance]], is graded contested.

## Best counter-evidence
- [[roos-2024-narratives-economics]]: a survey of the field. It finds no theory and no agreed definition of an economic narrative. Only part of the literature treats stories as causes. Topic models measure topics, not narratives. The household surveys above meet part of this objection, because they coded causal accounts.
- Reverse causality. A story may spread because prices moved. The historical cases are chosen after the fact, when the winning story is known.
- The news-topic result is about priced risk. News may report risks investors already price. That is information, not contagion.
- [[goel-2016-structural-virality]]: across a billion diffusion events on Twitter, structural virality was typically low. Popularity came mostly from the largest broadcast. That undercuts the person-to-person epidemic picture. Epidemic models have been fitted to social media posts, on COVID-19 topics and with no economic outcome ([[cinelli-2020-covid-infodemic]]). The related ledger claims [[influencers-start-cascades]] and [[false-news-spreads-faster-than-true]] are both graded contested.
- [[vosoughi-2018-true-false-news]]: among fact-checked stories on Twitter, false ones out-travelled true ones, so reach does not track truth. The sign depends on which posts are checked: among posts checked by the platform's own users, misleading ones drew fewer retweets ([[drolsbach-2023-community-fact-checked]]). A reanalysis found that the structural differences between false and true cascades are almost wholly accounted for by false cascades being larger; the size gap itself stands ([[juul-2021-cascade-size-matching]], Key findings; Replication and critique).

## Rival explanations
- Independent people responding to the same signal. Prices at the shop rise. Each household sees it and expects more inflation. The shared story is a by-product.
- Selection, not influence. People pick the story that fits what they already believe or already own. Holders of an asset adopt its bullish story after they buy.
- Broadcast, not contagion. A few large outlets push one frame to everyone at once (see [[agenda-setting]]).

## Real example
The United States inflation surge of the early 2020s, as studied in [[andre-2026-narratives-macroeconomy]]. Households explained inflation in their own words. Households stressed supply-side causes more than demand-side causes and often gave politically charged explanations. A series of experiments showed that narratives change the way households arrive at their inflation expectations. This documents step 4. It does not show the stories spreading by contagion or moving prices.

## How to use it
- Trading analysis: list the stories now used to justify a price. For each, write the causal claim and the action it implies. Then ask what observable fact would contradict it. Story prevalence is context, not a signal with a known probability.
- Marketing: a product spreads more easily with a short causal story that tells the buyer what to do. The story must be true and the proof real.
- Defence: when a story says act now, check who broadcasts it and what they hold (see [[finfluencers]]).

## How it fails or backfires
- Story-telling about stories. Any price move can be assigned a narrative afterwards.
- Counting words and calling it a narrative.
- A marketing story that outruns the product fails when buyers test it.

## Diagnostic questions
- Is this a story with a cause and an implied action, or only a topic?
- Did the story spread before the price moved, or after?
- Did it travel through many small chains or one large broadcast?
- Who holds it, and did they hold the asset before they held the story?
- What fact would end the story, and is anyone watching for it?
