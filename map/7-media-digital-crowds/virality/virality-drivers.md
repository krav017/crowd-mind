---
id: virality-drivers
type: model-card
title: Virality drivers
branch: 7
grade: contested
sources: [berger-2012-viral-content, heath-2001-emotional-selection, brady-2017-moral-contagion, brady-2025-moral-contagion-replication, burton-2021-reconsidering-moral-contagion, rathje-2021-outgroup-animosity, robertson-2023-negativity-news, candia-2026-moral-saturation, martin-2016-limits-prediction]
related: [structural-virality, moral-outrage, digital-emotion-contagion, engagement-ranking, attention-economy, ingroup-and-outgroup, cumulative-advantage, misinformation-spread]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-13
glossary:
  arousal: how activated an emotion makes a person, apart from whether it feels good or bad
  emotional selection: stories survive in circulation because of the feeling they stir, not their truth or use
  moral contagion: the finding that moral-emotional words in a post go with more shares
  XYZ contagion: a deliberately meaningless predictor used as a benchmark for dictionary findings
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "boundary conditions: added the single-site limit of the click result, traced to the robertson note"
    - "how it fails: 'costs trust outside it' and 'reads as preaching' had no source and were softened to what the brady-2017 and candia-2026 notes support"
    - "how it fails: variance statement tied to martin-2016-limits-prediction; slug added to sources"
    - "numbers checked against opened abstracts of brady-2017, brady-2025, rathje-2021, robertson-2023 and berger-2012"
---
## Claim
Content that stirs activating emotion, moral feeling or hostility to an out-group is shared more on average, but the boost is modest, mostly correlational, and leaves most of an item's reach unexplained.

## Mechanism
1. A person meets an item. A click decides whether they read it. A share decides whether it travels. These are two separate acts.
2. Activating emotions (awe, anger, anxiety, disgust) raise the urge to act. Passing the item on is the cheapest act available.
3. Moral and group language adds a second motive. Sharing signals which side the sharer is on ([[moral-outrage]], [[ingroup-and-outgroup]]).
4. Each share exposes new people, who face the same choice. A feed that ranks by reactions adds exposure on top ([[engagement-ranking]]).
5. Small per-item advantages compound across many exposures. Chance and early position compound too ([[cumulative-advantage]]).

## Boundary conditions
- Clicks and shares follow different rules. Negativity raised clicks in one dataset; positivity went with shares in another. The click result comes from one site, and a 2025 preprint covering many news sites found no average effect (see the critique section of [[robertson-2023-negativity-news]]).
- The moral boost works mostly inside a political camp and weakly across camps.
- It has a ceiling. Densely packed moral language goes with less engagement.
- Content traits shift the average. They do not predict which single item will be large.

## Evidence
- Pre-internet root. Three studies of urban legends found people more willing to pass along versions that provoked more disgust, and legends with more disgust motifs appeared on more websites. Two studies measured stated willingness, not real sharing ([[heath-2001-emotional-selection]]).
- Arousal. An observational study of three months of New York Times articles, plus experiments, found high-arousal emotions went with more sharing and sadness with less. Positive articles were shared more than negative ones. The note records no effect sizes ([[berger-2012-viral-content]]).
- Moral-emotional words. In 563,312 tweets on three issues, each extra moral-emotional word went with about 20% more diffusion ([[brady-2017-moral-contagion]]). A preregistered replication with N = 849,266 gave an incidence rate ratio of 1.17. A meta-analysis of 27 studies from 5 labs gave 1.13, 95% interval 1.06 to 1.20 ([[brady-2025-moral-contagion-replication]]). The replication is from the original lab.
- Out-group language. In 2,730,215 posts from news media and members of Congress, each extra out-group term raised the odds of a share by 67% ([[rathje-2021-outgroup-animosity]]).
- Clicks, randomized. In 22,743 headline tests at Upworthy, each extra negative word raised the click-through rate by 2.3% for a headline of average length ([[robertson-2023-negativity-news]]). This is attention, one step before sharing.

The ledger grades [[moral-outgroup-content-spreads-further]] as contested. This card takes the same grade. The only replication-class source shares a lab with the original.

## Best counter-evidence
- A reanalysis using out-of-sample prediction, model comparison and specification curves found the moral contagion model predicted sharing no better than a nonsense model ([[burton-2021-reconsidering-moral-contagion]]). The original lab reports the opposite on the same test. No third party has settled it.
- Moral relevance went with more engagement across Twitter, Reddit and 8chan, but moral density went with less, holding relevance fixed ([[candia-2026-moral-saturation]]). "More moral words, more spread" is wrong as a rule.
- The valence findings conflict. The sharing study favours positive content; the click study favours negative words.
- Nearly all sharing evidence is observational. Wording was not randomized against real shares.
- Ex-ante prediction of cascade size from content and author features stays weak. See [[structural-virality]] and [[social-influence-makes-hits-unpredictable]] (contested).

## Rival explanations
- Independent people responding to the same signal. A scandal or attack makes many accounts post angry content and makes many readers share it. The event drives both wording and shares.
- Selection, not influence. Accounts with large, partisan followings write more moral and hostile posts. Their audience would share them anyway. Topics that draw emotion also draw shares.
- Measurement artefact. Word lists pick up length, topic or style. A nonsense predictor can do the same work.

## Real example
Upworthy tested several headlines for each story on random visitors and kept the winner. The archive of those tests was later analysed: headlines with more negative words drew more clicks, and positive words drew fewer ([[robertson-2023-negativity-news]]). The data show what wins a click. They do not show what gets passed on.

## How to use it
- Marketing: test activating framings of true claims against flat ones, on the outcome that matters. Measure shares and clicks separately. Expect a small average lift, not a hit.
- Trading: angry or alarming posts about an asset travel further than calm ones. Volume of emotional posts measures attention, not information. See [[attention-driven-trading]]. This describes a mechanism only.
- Defence: the lever is indifferent to truth. Treat a strong urge to share as a cue to check ([[misinformation-spread]]).

## How it fails or backfires
- Outrage wins reach inside one camp and travels weakly outside it.
- Densely packed moral language goes with lower engagement.
- Copying a past hit's emotional recipe fails often, because content and author features left more than half of the variance in cascade size unexplained ([[martin-2016-limits-prediction]]).

## Diagnostic questions
1. Which outcome was measured: clicks, shares, stated intention or reactions?
2. Was the wording randomized, or only correlated with spread?
3. Did an outside event raise both the emotional wording and the sharing?
4. Who posted it, and how large and partisan is their audience?
5. Did sharing stay inside one camp or cross into others?
6. Does the finding beat a nonsense predictor on held-out data?
