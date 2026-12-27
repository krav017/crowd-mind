---
id: virality-drivers
type: model-card
title: Virality drivers
branch: 7
grade: contested
sources: [berger-2012-viral-content, heath-2001-emotional-selection, brady-2017-moral-contagion, brady-2025-moral-contagion-replication, burton-2021-reconsidering-moral-contagion, rathje-2021-outgroup-animosity, robertson-2023-negativity-news, candia-2026-moral-saturation, martin-2016-limits-prediction, yu-2024-partisanship-social-media, milli-2025-engagement-divisive-content, marks-2025-ingroup-solidarity-crises, martin-gutierrez-2024-in-party-love, rebasso-2026-moral-content-selection, kasper-2025-ingroup-outgroup-sharing, klinger-2023-campaigns-uglier, kyrychenko-2024-social-identity-ukraine]
related: [structural-virality, moral-outrage, digital-emotion-contagion, engagement-ranking, attention-economy, ingroup-and-outgroup, cumulative-advantage, misinformation-spread]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-27
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 and 884960f read in full. Failed points cured. Compared with the notes: klinger-2023 (14,293 posts, 12 countries, set against all other posts), kyrychenko-2024 (reversal after the invasion; one author shared with rathje-2021), martin-gutierrez-2024, burton-2021, yu-2024, rathje-2021; design, sample, numbers and direction match. Agrees with the ledger claim moral-outgroup-content-spreads-further. Grade kept. wording_check --offline --cross: 0 prose hits.", verdict: pass}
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
carryback_p8: {date: 2026-12-27, added: [yu-2024-partisanship-social-media, milli-2025-engagement-divisive-content, marks-2025-ingroup-solidarity-crises, martin-gutierrez-2024-in-party-love, rebasso-2026-moral-content-selection, kasper-2025-ingroup-outgroup-sharing], thin_lines_changed: 1, r2_sign58: {date: 2026-12-27, added: [klinger-2023-campaigns-uglier, kyrychenko-2024-social-identity-ukraine], thin_lines_changed: 1, changed: "the three tests from outside the United States now stand together, one for, one against, one that reverses under crisis; grade line says what the second team confirms; the word-list doubt extended to the out-group figure as its note does; grade untouched"}}
---
## Claim
Content that stirs activating emotion, moral feeling or hostility to an out-group is shared more on average, but the boost is modest, mostly correlational, and leaves most of an item's reach unexplained.

## Mechanism
1. A person meets an item. A click decides whether they read it. A share decides whether it travels. These are two separate acts.
2. Activating emotions (awe, anger, anxiety) raise the urge to act. Whether disgust belongs on this list is disputed (see Evidence). Passing the item on is the cheapest act available.
3. Moral and group language adds a second motive. Sharing signals which side the sharer is on ([[moral-outrage]], [[ingroup-and-outgroup]]).
4. Each share exposes new people, who face the same choice. A feed that ranks by reactions adds exposure on top ([[engagement-ranking]]).
5. Small per-item advantages compound across many exposures. Chance and early position compound too ([[cumulative-advantage]]).

## Boundary conditions
- Clicks and shares follow different rules. Negativity raised clicks in one dataset; positivity went with shares in another. The click result comes from one site, and a 2025 preprint covering many news sites found no average effect (see the critique section of [[robertson-2023-negativity-news]]).
- The moral boost works mostly inside a political camp and weakly across camps.
- It has a ceiling. Densely packed moral language goes with less engagement.
- Content traits shift the average. They do not predict which single item will be large.

## Evidence
- Pre-internet root. Three studies of urban legends found people more willing to pass along versions that provoked more disgust, and legends with more disgust motifs appeared on more websites. Two studies measured stated willingness, not real sharing ([[heath-2001-emotional-selection]]). Later tests by other teams disagree, all recorded in that note and none with a source note of its own. One team found the disgust advantage in the choice to pass a story on, but in a later paper it appeared among Americans and not among Indians (Eriksson and colleagues 2014, 2016). Two preregistered experiments in the United Kingdom, with 1,080 and 1,200 people, found no disgust advantage; negative content did have one (Acerbi 2022). A third team found calm, pleasant vignettes picked more often in two of its studies (van Leeuwen and colleagues 2018).
- Arousal. An observational study of three months of New York Times articles, plus experiments, found high-arousal emotions went with more sharing and sadness with less. Positive articles were shared more than negative ones. The note records no effect sizes ([[berger-2012-viral-content]]). A direct replication on a German news magazine recovered some of the effects and not all; its authors judge the overall picture in line (Heimbach and Hinz 2016, recorded in that note; no source note of its own). In political news on Facebook in Mexico, sadness went with more sharing, not less (De León and Trilling 2021, same note).
- Moral-emotional words. In 563,312 tweets on three issues, each extra moral-emotional word went with about 20% more diffusion ([[brady-2017-moral-contagion]]). A preregistered replication with N = 849,266 gave an incidence rate ratio of 1.17. A meta-analysis of 27 studies from 5 labs gave 1.13, 95% interval 1.06 to 1.20 ([[brady-2025-moral-contagion-replication]]). The replication is from the original lab.
- Out-group language. In 2,730,215 posts from news media and members of Congress, each extra out-group term raised the odds of a share by 67% ([[rathje-2021-outgroup-animosity]]). A different team found the same direction in 1,195,844 tweets from 564 US political figures: attacks on the other party drew more likes and shares than praise of one's own ([[yu-2024-partisanship-social-media]]). Part of the gap may come from the feed. In an audit of Twitter, the engagement ranking amplified emotional posts hostile to the out-group, and users did not prefer the political posts it chose ([[milli-2025-engagement-divisive-content]]).
- Clicks, randomized. In 22,743 headline tests at Upworthy, each extra negative word raised clicks by 2.3% (as a rate) for a headline of average length ([[robertson-2023-negativity-news]]). This is attention, one step before sharing.

The ledger grades [[moral-outgroup-content-spreads-further]] as contested. This card takes the same grade. For moral words, the only replication-class source with a note shares a lab with the original. For out-group posts, a second team confirms that they beat posts about one's own side, but only among US political elites. The three tests from outside the United States are mixed (see the next section).

## Best counter-evidence
- A reanalysis using out-of-sample prediction, model comparison and specification curves found the moral contagion model predicted sharing no better than a nonsense model ([[burton-2021-reconsidering-moral-contagion]]). The original lab reports the opposite on the same test. No third party has settled it. By the source note's reading, the same doubt reaches the 67% figure for out-group words, which comes from the same kind of word list; the second team there used another classifier.
- Moral relevance went with more engagement across Twitter, Reddit and 8chan, but moral density went with less, holding relevance fixed ([[candia-2026-moral-saturation]]). "More moral words, more spread" is wrong as a rule.
- The out-group edge has limits. After the July 2024 crises of each US party, in-group solidarity posts led instead ([[marks-2025-ingroup-solidarity-crises]]). Outside the United States, three tests disagree. In 12 European countries, party posts that attacked opponents drew more engagement than other posts (14,293 Facebook posts, European Parliament campaigns of 2014 and 2019; independent team). The comparison is with all other posts, not with praise of one's own side ([[klinger-2023-campaigns-uglier]]). On Ukrainian news pages, mentions of the out-group went with engagement before the 2022 invasion; after it, posts of in-group solidarity led ([[kyrychenko-2024-social-identity-ukraine]]). There the out-group was partly a foreign state, and one author also co-wrote the 67% study. On Spanish Twitter, communities sharing in-party content spread it more efficiently than hostile ones ([[martin-gutierrez-2024-in-party-love]]; a community measure, not shares per post).
- What wins in engagement data is not what the typical user picks. In three preregistered US studies people did not choose moral-emotional content over neutral content ([[rebasso-2026-moral-content-selection]]). In three experiments with 609 US partisans, people preferred to share posts that praised their own party over posts that ran down the other ([[kasper-2025-ingroup-outgroup-sharing]]). Ranking, elites and a loud minority may explain the gap.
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
- Copying a past hit's emotional recipe fails often, because content and author features explained less than half of the spread in cascade sizes ([[martin-2016-limits-prediction]]).

## Diagnostic questions
1. Which outcome was measured: clicks, shares, stated intention or reactions?
2. Was the wording randomized, or only correlated with spread?
3. Did an outside event raise both the emotional wording and the sharing?
4. Who posted it, and how large and partisan is their audience?
5. Did sharing stay inside one camp or cross into others?
6. Does the finding beat a nonsense predictor on held-out data?
