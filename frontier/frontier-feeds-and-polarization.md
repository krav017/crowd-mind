---
id: frontier-feeds-and-polarization
type: note
title: "Frontier review: feeds, ranking and polarization after 2020"
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-13
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Full check run. All 35 source notes and 12 cards and claims opened; grades beside links match the files. Abstracts re-fetched at OpenAlex for piccardi-2025, guess-2023-feed-algorithms, nyhan-2023, milli-2025 and huszar-2022; all match, none retracted."
    - "Shown items kept: each has two independent verified sources or a large preregistered study. Item 2 rests on one group and stays only because nyhan-2023 and allcott-2024 are large preregistered; the reason is now stated."
    - "Fixed in place: item 4 narrowed to the two US panels and years, and the review of 23 studies recorded in the chen-2023 note added as counter-evidence; item 3 scoped to US browsing data; item 5 now says the 2021 sample includes news media and counts out-group words; milli-2025 wording aligned with its abstract; kasper-2025 result marked as stated intention; two Unknown bullets that overstated the library reworded (huszar-2022 covers seven countries); two sentences in What changed softened."
    - "Searches for critiques, failed replications and retractions (OpenAlex citing works, 2026-12-13) found nothing beyond what the notes record. Some OpenAlex citing-work queries returned HTTP 429, so that search is incomplete for guess-2023-feed-algorithms, milli-2025 and huszar-2022."
    - "Open request to the librarian: a source note for Gauthier and colleagues 2026 (doi 10.1038/s41586-026-10098-2), cited here only through the piccardi-2025 note."
---

Scope: ranking algorithms, echo chambers, out-group hostility and polarization. Cards used: [[engagement-ranking]] (contested), [[echo-chambers]] (contested), [[affective-polarization]] (contested), [[group-polarization]] (contested), [[homophily]] (contested), [[moral-outrage]] (contested), [[ingroup-and-outgroup]] (solid). Ledger claims: [[algorithms-drive-polarization]] (contested), [[echo-chambers-enclose-most-users]] (contested), [[moral-outgroup-content-spreads-further]] (contested), [[us-elite-outparty-posts-draw-more-engagement]] (contested), [[identity-first-sorting-by-feeds]] (hypothesis).

## Shown

**1. Ranking changes what people see.** Three teams at two companies agree. In the Meta 2020 experiment, a newest-first feed for 3 months cut time on the platform and raised the share of political and untrustworthy content, while lowering uncivil content on Facebook ([[guess-2023-feed-algorithms]]). Twitter's own experiment kept nearly 2 million accounts on a time-ordered feed. Ranking gave the mainstream right more reach in six of seven countries and did not favour the extremes ([[huszar-2022-algorithmic-amplification-politics]]). A preregistered outside audit found that Twitter's ranking pushed up emotionally charged, hostile out-group posts, and that users did not prefer the political tweets it selected ([[milli-2025-engagement-divisive-content]]). All three results are about exposure and reach, not attitudes.

**2. Changing one person's Meta feed for weeks to months did not move polarization.** A one-third cut in like-minded content for 23,377 users had no measurable effect on eight preregistered outcomes ([[nyhan-2023-like-minded-sources]]). Six weeks of deactivation, with 19,857 Facebook and 15,585 Instagram users, left affective and issue polarization near zero and lowered online participation ([[allcott-2024-deactivation-2020-election]]). Removing reshares cut political news and news knowledge, not attitudes ([[guess-2023-reshares]]). These are one project, one company and one election, so one independent source. The item stays under Shown because two of the papers are large preregistered studies, and it is limited to Meta in the 2020 US election. Known limits: the control feed ran under emergency ranking changes ([[bagchi-2024-algorithms-curb-misinformation]]), the measures rest on company classifiers that outsiders cannot audit ([[freiling-2025-industry-control-reply]]), and the feed paper carries two errata whose content is not verified.

**3. In US browsing data, most people are not sealed in; a small partisan minority is.** Browsing data show moderate, overlapping news diets, with party overlap of nearly 65% in 2015 and roughly 50% in 2016 ([[guess-2021-online-media-diets]]). A study of 50,000 news readers agrees ([[flaxman-2016-filter-bubbles]]). Inside platforms the picture is starker: like-minded clusters dominate interaction on contested topics ([[cinelli-2021-echo-chamber-effect]]), and news audiences among 208 million US Facebook users were highly segregated ([[gonzalez-bailon-2023-ideological-segregation]]). A review of 55 studies found the answer tracks the method: trace data find chambers, self-reports do not ([[terren-2021-echo-chambers-systematic-review]]).

**4. In two US panels of real YouTube users, 2016 to 2020, extremist video viewing followed prior taste more than recommendations.** A panel of more than 300,000 Americans, 2016 to 2019, showed no systematic push to the far right ([[hosseinmardi-2021-radical-content-youtube]]). A second team with 1,181 tracked participants in 2020 found such viewing concentrated among already resentful subscribers ([[chen-2023-youtube-subscriptions]]). The counter-evidence is real. The first note records two audits that point the other way. The second records a systematic review of 23 studies in which 14 implicated the recommender, 7 were mixed and 2 did not; many of those used automated accounts, not real users. None of these has a source note. The first panel saw what people watched, not what was recommended, and the second covers only the period after the company changed its recommender in 2019. Hold this item to these panels and years.

**5. US politicians' posts about the other party are shared more than posts about their own.** One study of 2,730,215 posts by news media and members of Congress, which counted out-group words ([[rathje-2021-outgroup-animosity]]), and a preregistered study of 1,195,844 tweets by an independent team ([[yu-2024-partisanship-social-media]]) agree. This is an association in engagement counts, limited to US elites. The wider ledger sentence, which adds partisan accounts and likes, is contested.

## Suspected

- **Reranking hostile content moves feelings.** A preregistered 10-day experiment on X with 1,256 people moved out-party warmth by roughly 2 points on a 100-point scale, in both directions ([[piccardi-2025-feed-reranking]]). No replication exists and persistence was not shown. For scale, short depolarization treatments average 5.4 points on a 101-point scale and fade within two weeks ([[holliday-2025-depolarization-hard]]).
- **Leaving the platform lowers polarization.** Found in 2018 ([[allcott-2020-welfare-effects-social-media]]), not repeated in the larger 2020 study.
- **Cross-cutting exposure helps or backfires.** Counter-attitudinal news lowered hostility on Facebook ([[levy-2021-social-media-news-polarization]]). Following opposing elites on Twitter made Republicans more conservative ([[bail-2018-opposing-views-polarization]]). Content type differs: news outlets against partisan elites.
- **Typical users do not prefer hostile content.** In three experiments with 609 partisans, people said they would rather share posts favouring their own side ([[kasper-2025-ingroup-outgroup-sharing]]). That is stated intention, not behaviour. Two observational studies show the hostile edge has limits but do not measure preference. After party crises, in-group solidarity led engagement ([[marks-2025-ingroup-solidarity-crises]]). In Spain, hostile communities were retweeted less efficiently ([[martin-gutierrez-2024-in-party-love]]).
- **Same-party talk polarizes.** A preregistered experiment with 724 English partisans found one 30-minute same-party discussion raised affective polarization by about 5 points on a scale from -100 to +100, relative to mixed groups ([[hobolt-2023-partisan-echo-chambers]]). One country, one issue, no follow-up.
- **Feelings may not drive the feared harms.** Five experiments with 12,341 participants shifted out-party warmth without changing support for norm violations ([[broockman-2022-affective-polarization-norms]]). The manipulations were brief and survey-based, and the note records correlational survey evidence that points the other way.
- **Digital media use goes with more polarization in established democracies** ([[lorenz-spreen-2022-digital-media-democracy]]), yet affective polarization fell in six of twelve OECD countries ([[boxell-2024-cross-country-affective-polarization]]) and US polarization grew fastest among the oldest, least-online groups ([[boxell-2017-internet-use-polarization]]).

## Unknown

- **Cumulative effects.** No feed experiment cited here runs longer than 3 months.
- **Network-level effects.** Every experiment treats individuals whose friends, politicians and news outlets stay untreated.
- **The supply side.** No source tests whether ranking changes what politicians and publishers write.
- **Persistence** of the reranking effect after treatment ends.
- **Who produces the hostile engagement:** ranking, a vocal few, or typical users. No source separates them.
- **Outside the United States.** The feed experiments cited here that measure attitudes are all US samples.
- **Short-video feeds.** No note tests a recommendation-only feed against polarization outcomes.
- **Behaviour.** Vote choice, violence and norm-breaking are barely measured.

## What changed since 2020

The classic map held three linked ideas: filters enclose users ([[pariser-2011-filter-bubble]]), like-minded enclaves push members to extremes ([[sunstein-2009-going-to-extremes]], [[group-polarization]]), and feeds are therefore a main engine of division. After 2020 the chain broke at specific links.

1. Exposure and attitude came apart. Ranking moves exposure strongly; attitude effects are small or undetected ([[engagement-ranking]]).
2. Enclosure shrank to a minority. Sorting is real and owes more to users' own choices than to ranking ([[homophily]], [[echo-chambers]]).
3. The question moved from "algorithm or not" to "which content". Switching ranking off did little to attitudes on Meta; in one unreplicated 10-day experiment, moving hostile posts shifted feelings a little. A 7-week X experiment recorded in the [[piccardi-2025-feed-reranking]] note, which has no source note of its own, reports no change in affective polarization but a shift in opinions.
4. Stated and revealed preference diverged. Engagement signals reward content users say they do not want ([[kleinberg-2023-inconsistent-preferences-engagement]], theory; [[milli-2025-engagement-divisive-content]], audit).
5. Platform-dependent science became a named limit, with errata and a dispute over the control condition.
6. [[affective-polarization]] itself lost some weight as a causal hub.

Working rule: when someone says "the algorithm polarized them", ask which content, at what dose, for how long, and whether the people chose it first.

## Open hypotheses

- [[hypothesis-hostile-content-dose]]: demoting hostile out-party posts alone, with nothing promoted, warms out-party feeling at 26 weeks, more at full dose than at half dose.
- [[hypothesis-network-level-feed-effects]]: demoting hostile posts for a whole cluster warms out-party feeling more per treated person than doing it for a few scattered members.
- [[hypothesis-hostility-edge-from-ranking]]: the engagement edge of out-party attacks shrinks under a time-ordered feed.
- Already in the ledger: [[identity-first-sorting-by-feeds]] (hypothesis).
