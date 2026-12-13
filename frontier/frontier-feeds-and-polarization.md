---
id: frontier-feeds-and-polarization
type: note
title: "Frontier review: feeds, ranking and polarization after 2020"
status: draft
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
redteam:
  date: 2026-12-13
  verdict: fail
  auditor: skeptic
  scope: "phase 5 reopen re-audit, from scratch"
  defects:
    - "Missed test that changes a status (1): stray-2026-prosocial-ranking-challenge (now verified) ran researcher-built rankers for 9,386 users on three platforms for months, Sept 2024 to Feb 2025. Pooled affective polarization index fell 0.027 s.d.; the bridging-plus-toxic-demotion arm fell 0.042 s.d. (Table S1). Unknown 'Cumulative effects' (no experiment past 3 months) and Suspected 'Reranking hostile content' (no replication) do not know it. It is the same group as piccardi-2025, so it is not an independent replication, and it measures effects during treatment, not after."
    - "Missed test that changes a status (2): gauthier-2026-x-feed-algorithm (now verified; independent of Meta and of the Stanford group; large preregistered) bears on Shown 1 (the ranked X feed showed 2.5 points more conservative political posts and 15.5 points fewer news posts), on Shown 2 (a second platform with a null on affective polarization over 7 weeks, but issue opinions moved when ranking was switched on), and on Unknown 'Persistence' (accounts followed under ranking were kept after switching off). The file used it only in What changed, through another note."
    - "Absence claim wider than the literature: Unknown 'The supply side' says no source tests whether ranking changes what publishers write. Garz and Szucs 2023, Information Economics and Policy 62, 101020 (doi 10.1016/j.infoecopol.2023.101020; abstract read at OpenAlex, authors at Crossref) used print editions as a counterfactual and found German newspapers posted about 30% more substantive political news on Facebook after its 2013-2014 feed updates. No Unknown bullet carries a (searched: ...) list."
    - "Shown bin: items 1 to 4 did not meet the solid rule (no replication, meta-analysis or large preregistered leg from an independent group). Fixed in place by labelling each 'contested'; whether they stay under Shown is the theorist's call."
  reasons:
    - "Theorist: add stray-2026 and gauthier-2026 where they bear (Shown 1 and 2, Suspected reranking bullet, Unknown cumulative effects and persistence); gauthier-2026 may supply the large preregistered leg that lets item 1 meet solid."
    - "Theorist: rewrite each Unknown bullet as a narrow absence claim ending in (searched: ...); narrow or drop 'The supply side' in light of Garz and Szucs 2023."
    - "Librarian: source notes for Garz and Szucs 2023 (doi 10.1016/j.infoecopol.2023.101020); Liu and colleagues 2025, PNAS (doi 10.1073/pnas.2318127122; four experiments, nearly 9,000 people, YouTube-like platform, limited effects of filter-bubble recommendations on policy attitudes), which bears on Shown 4 and on What changed 1; Ludwig and colleagues 2023, Social Science Computer Review (doi 10.1177/08944393221149290; n = 750 news-recommender experiment; sample country not verified), for Unknown 'Outside the United States'."
  notes:
    - "All 49 wikilinks opened; grade labels beside cards and claims match their files. Numbers re-checked in the notes: 23,377; 19,857 and 15,585; nearly 2 million; six of seven; 208 million; 55 studies; 300,000; 1,181; 23 studies split 14, 7 and 2; 2,730,215; 1,195,844; 1,256; 5.4 points and two weeks; 609; 724 and about 5 points; 12,341; six of twelve. All match. OpenAlex is_retracted false for all 32 DOI-registered sources, gauthier-2026 included."
    - "Lines 70-71 (theorist's final summaries) checked against the two rewritten hypothesis statements: they match."
    - "Fixed in place: What changed 3 now cites [[gauthier-2026-x-feed-algorithm]] at Key findings instead of saying it has no note; the summary of hypothesis-hostility-edge-from-ranking tightened to its 'less than half' threshold; two 7-word runs shared with the guess-2021 and hosseinmardi-2021 abstracts reworded; item 5 now records that its narrow sentence meets the solid rule."
    - "Searched (OpenAlex, from 2023): 'feed algorithm experiment affective polarization'; 'ranking algorithm field experiment polarization social media'; 'browser extension reranking feed experiment'; 'chronological feed experiment political attitudes'; 'TikTok algorithm experiment polarization'; 'short video recommendation experiment political attitudes'; 'Facebook 2018 algorithm change political parties posts negativity'; 'ranking algorithm changes what politicians post'; 'feed experiment polarization outside United States'; 'deactivation social media polarization experiment 2024'. arXiv covered by OpenAlex arXiv records (2603.19626 found)."
    - "No 7-word run shared with the fetched abstracts after fixes; no trading advice; no manipulation recipe."
---

Scope: ranking algorithms, echo chambers, out-group hostility and polarization. Cards used: [[engagement-ranking]] (contested), [[echo-chambers]] (contested), [[affective-polarization]] (contested), [[group-polarization]] (contested), [[homophily]] (contested), [[moral-outrage]] (contested), [[ingroup-and-outgroup]] (solid). Ledger claims: [[algorithms-drive-polarization]] (contested), [[echo-chambers-enclose-most-users]] (contested), [[moral-outgroup-content-spreads-further]] (contested), [[us-elite-outparty-posts-draw-more-engagement]] (contested), [[identity-first-sorting-by-feeds]] (hypothesis).

## Shown

**1. Ranking changes what people see.** Three teams at two companies agree. In the Meta 2020 experiment, a newest-first feed for 3 months cut time on the platform and raised the share of political and untrustworthy content, while lowering uncivil content on Facebook ([[guess-2023-feed-algorithms]]). Twitter's own experiment kept nearly 2 million accounts on a time-ordered feed. Ranking gave the mainstream right more reach in six of seven countries and did not favour the extremes ([[huszar-2022-algorithmic-amplification-politics]]). A preregistered outside audit found that Twitter's ranking pushed up emotionally charged, hostile out-group posts, and that users did not prefer the political tweets it selected ([[milli-2025-engagement-divisive-content]]). All three results are about exposure and reach, not attitudes. Grade by the rule: contested. None of the three notes is a replication, a meta-analysis or a large preregistered study, so the item does not yet meet solid.

**2. Changing one person's Meta feed for weeks to months did not move polarization.** A one-third cut in like-minded content for 23,377 users had no measurable effect on eight preregistered outcomes ([[nyhan-2023-like-minded-sources]]). Six weeks of deactivation, with 19,857 Facebook and 15,585 Instagram users, left affective and issue polarization near zero and lowered online participation ([[allcott-2024-deactivation-2020-election]]). Removing reshares cut political news and news knowledge, not attitudes ([[guess-2023-reshares]]). These are one project, one company and one election, so one independent source. It is limited to Meta in the 2020 US election. Grade by the rule: contested. Two of the papers are large preregistered studies, but they share one group, and solid needs two independent sources. Known limits: the control feed ran under emergency ranking changes ([[bagchi-2024-algorithms-curb-misinformation]]), the measures rest on company classifiers that outsiders cannot audit ([[freiling-2025-industry-control-reply]]), and the feed paper carries two errata whose content is not verified.

**3. In US browsing data, most people are not sealed in; a small partisan minority is.** Browsing data show moderate, overlapping news diets, with the two parties' diets overlapping by close to two thirds in 2015 and about half in 2016 ([[guess-2021-online-media-diets]]). A study of 50,000 news readers agrees ([[flaxman-2016-filter-bubbles]]). Inside platforms the picture is starker: like-minded clusters dominate interaction on contested topics ([[cinelli-2021-echo-chamber-effect]]), and news audiences among 208 million US Facebook users were highly segregated ([[gonzalez-bailon-2023-ideological-segregation]]). A review of 55 studies found the answer tracks the method: trace data find chambers, self-reports do not ([[terren-2021-echo-chambers-systematic-review]]). Grade by the rule: contested. The two browsing studies are independent primary studies; neither is a replication, a meta-analysis or a large preregistered study, and the review pools no effect.

**4. In two US panels of real YouTube users, 2016 to 2020, extremist video viewing followed prior taste more than recommendations.** A browsing panel of over 300,000 US adults, 2016 to 2019, showed no systematic push to the far right ([[hosseinmardi-2021-radical-content-youtube]]). A second team with 1,181 tracked participants in 2020 found such viewing concentrated among already resentful subscribers ([[chen-2023-youtube-subscriptions]]). The counter-evidence is real. The first note records two audits that point the other way. The second records a systematic review of 23 studies in which 14 implicated the recommender, 7 were mixed and 2 did not; many of those used automated accounts, not real users. None of these has a source note. The first panel saw what people watched, not what was recommended, and the second covers only the period after the company changed its recommender in 2019. Hold this item to these panels and years. Grade by the rule: contested. Two independent primary studies, neither preregistered nor a replication.

**5. US politicians' posts about the other party are shared more than posts about their own.** One study of 2,730,215 posts by news media and members of Congress, which counted out-group words ([[rathje-2021-outgroup-animosity]]), and a preregistered study of 1,195,844 tweets by an independent team ([[yu-2024-partisanship-social-media]]) agree. This is an association in engagement counts, limited to US elites. The wider ledger sentence, which adds partisan accounts and likes, is contested. This narrow sentence meets the solid rule (two independent teams, one large preregistered study), as the review in [[us-elite-outparty-posts-draw-more-engagement]] records, but no ledger claim grades it.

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
3. The question moved from "algorithm or not" to "which content". Switching ranking off did little to attitudes on Meta; in one unreplicated 10-day experiment, moving hostile posts shifted feelings a little. A 7-week X experiment found that neither switching the ranked feed on nor switching it off changed affective polarization, while switching it on moved issue opinions to the right ([[gauthier-2026-x-feed-algorithm]], Key findings).
4. Stated and revealed preference diverged. Engagement signals reward content users say they do not want ([[kleinberg-2023-inconsistent-preferences-engagement]], theory; [[milli-2025-engagement-divisive-content]], audit).
5. Platform-dependent science became a named limit, with errata and a dispute over the control condition.
6. [[affective-polarization]] itself lost some weight as a causal hub.

Working rule: when someone says "the algorithm polarized them", ask which content, at what dose, for how long, and whether the people chose it first.

## Open hypotheses

- [[hypothesis-hostile-content-dose]]: demoting hostile out-party posts alone, with nothing promoted, warms out-party feeling at 26 weeks, more at full dose than at half dose.
- [[hypothesis-network-level-feed-effects]]: demoting hostile posts for a whole cluster warms out-party feeling more per treated person than doing it for a few scattered members.
- [[hypothesis-hostility-edge-from-ranking]]: under a time-ordered feed, the engagement edge of out-party attacks is less than half its size under ranking.
- Already in the ledger: [[identity-first-sorting-by-feeds]] (hypothesis).
