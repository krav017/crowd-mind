---
id: engagement-ranking
type: model-card
title: Engagement ranking
branch: 7
grade: contested
sources: [covington-2016-youtube-recommendations, milli-2025-engagement-divisive-content, piccardi-2025-feed-reranking, guess-2023-feed-algorithms, huszar-2022-algorithmic-amplification-politics, hosseinmardi-2021-radical-content-youtube, kleinberg-2023-inconsistent-preferences-engagement, brady-2023-algorithm-mediated-social-learning, bagchi-2024-algorithms-curb-misinformation, gauthier-2026-x-feed-algorithm, stray-2026-prosocial-ranking-challenge, brady-2026-redesigning-algorithms-norms, beknazar-yuzbashev-2025-toxic-content-engagement, freiling-2025-industry-control-reply, nyhan-2023-like-minded-sources, guess-2023-reshares, liu-2025-youtube-filter-bubble, chen-2023-youtube-subscriptions, rathje-2025-unfollowing-hyperpartisan-influencers, bandy-2023-marginally-abusive-exposure, ludwig-2023-news-recommender-polarization, levy-2021-social-media-news-polarization, gonzalez-bailon-2023-ideological-segregation]
related: [attention-economy, moral-outrage, affective-polarization, echo-chambers, virality-drivers, feedback-loops, digital-emotion-contagion, cumulative-advantage]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-27
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 and 884960f read in full. Failed points cured. Compared with the notes: bandy-2023 (0.55% against 0.59%, 19 against 15, 13 million against 630,000, precision 52%, recall 25%, same holdback as huszar-2022), liu-2025 (three slanted arms and one fixed run), the bot follow-up and the two audits as recorded, levy-2021, gonzalez-bailon-2023, ludwig-2023; all match. Grade contested kept, capped by algorithms-drive-polarization. wording_check --offline --cross: 0 prose hits.", verdict: pass}
skeptic_recheck_p8: {date: 2026-12-26, checked: "git diff ebc3b01: one boundary bullet, one new Evidence bullet, the Meta bullet, and two counter-evidence bullets changed; three sources added. X experiment: compared with the gauthier-2026-x-feed-algorithm note (verified true; Method, Key findings, Replication and critique) and with the open full text fetched today (PMC13061628 through NCBI efetch, 200): preregistered, summer 2023, 4,965 completed the post-treatment survey, 7 weeks and 1 day on average, combined index up 0.12 s.d. (95% CI 0.04 to 0.21) when the ranked feed was switched on, no political attitude affected by the reverse switch, no significant effect on affective polarization or partisanship in either direction, compliance reported by most participants themselves, no survey after the post-treatment one. Meta bullet: compared with the bagchi-2024 note (verified, critique, abstract only): temporary emergency ranking changes after the election cut misinformation in the ranked control feed. Reranking bullet: compared with the stray-2026 note (verified, preprint): five rankers on Facebook, Reddit and X, September 2024 to February 2025, pooled index down 0.03 s.d. including 1.5 points on the thermometer gap, shared authors and extension method with the 10-day study, no time-ordered arm, toxic downranking bundled with bridging. Ledger bullet: equals the handoff text in work/fix-skeptic-ledger-3-handoffs.md, item 4, and the claim time-ordered-feed-leaves-affective-polarization-unchanged as it stands today (contested since 2026-12-26; two unread errata; returns to solid if they leave the result unchanged). All other labels match. Card grade contested, capped by algorithms-drive-polarization. wording_check --offline --cross: 1 prose hit, line 95, a scale phrase shared with an unrelated paper, classed generic in work/cross-triage-rest.md.", verdict: pass}
glossary:
  engagement ranking: ordering a feed by a model's prediction of clicks, watch time, likes, replies or shares
  reverse-chronological feed: a feed that shows posts newest first with no predictive ordering
  proxy gap: the distance between the behaviour a system optimizes and what the user would choose on reflection
  reranking audit: an outside tool that reorders a user's real feed to test what ranking does
theorist_fix_r6:
  date: 2026-12-20
  agent: theorist
  scope: "Pass T-D, gate 5 round 6: r6-fixlist item 11, checked against hosseinmardi-2021-radical-content-youtube as extended (verified, status verified, last_checked 2026-12-19). Scope freeze: no new notes."
  changes:
    - "Best counter-evidence, Hosseinmardi bullet. Old: 2016 to 2019; viewing followed tastes shown across the web; panel logged what people watched on desktop, not recommendations; no locator. New: January 2016 to December 2019; 'mostly followed' (the note's Thesis wording); locators Method and Key findings; adds the note's recorded limits (observational; desktop, one country; data stop December 2019; no systematic effect does not rule out effects on a few users), the two audits on the other side named as having no notes and not cited, and the Yesilada and Lewandowsky review marked as not separate evidence (all hosseinmardi-2021, Replication and critique). The original sentences matched the note; nothing was wrong, only incomplete."
recheck_r6:
  date: 2026-12-20
  verdict: minor
  auditor: skeptic
  scope: "Recheck of theorist_fix_r6 (pass T-D) under work/gate5/recheck-r6.md: r6-fixlist item 11 (hosseinmardi-2021 as extended)."
  checked:
    - "Best counter-evidence, Hosseinmardi bullet, against hosseinmardi-2021 (verified true, status verified, last_checked 2026-12-19): over 300,000 US panel members, January 2016 to December 2019 (Method); no evidence that recommendations systematically cause far-right viewing (Key findings); viewing mostly follows tastes shown across the web (Thesis); observational, not an experiment (Method); desktop, one country, what was watched not what was recommended, data stop December 2019, no systematic effect does not rule out effects on a few users (Replication and critique); two audits on the other side with no notes; the 23-study review counts the preprint among its 2 and names this panel and one other as its only real-user studies (Replication and critique). Number, scope and direction match. Item 11 resolved."
    - "Grade contested unchanged and consistent with the ledger claims named. All eight sources verified true and status verified; every wikilink resolves."
    - "Copying: no 7-word run shared with the Hosseinmardi abstract (OpenAlex), the Piccardi arXiv abstract, the Chen full text or the Yesilada and Lewandowsky PDF after the fix below (script check)."
    - "Twins: frontier-feeds-and-polarization Shown 4 and frontier-movements-and-mobilization Shown 5 agree. frontier/review.md line 407 (T-R) still describes the review as counter-evidence with many automated accounts."
  opened:
    - "https://api.openalex.org/works/doi:10.1073/pnas.2101967118"
    - "https://export.arxiv.org/api/query?id_list=2411.14652"
    - "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=PMC10468121"
    - "https://policyreview.info/pdf/policyreview-2022-1-1652.pdf"
  fixes:
    - "Locators: 'mostly followed tastes' now cites Thesis, Method and Key findings; 'observational' now cites Method as well as Replication and critique."
    - "'A panel of more than 300,000 Americans' shared a 7-token run with the PNAS abstract; reworded to 'A US panel of over 300,000 adults'."
theorist_fix_p8:
  date: '2026-12-20'
  agent: theorist
  triage:
  - 'absence-triage-T1: X0124 (downstream)'
  - 'Second pass: absence-triage-T3: T3-3 (A3573, A3570)'
  - 'Pass of 2026-12-26 (ledger-3 handoff): work/fix-skeptic-ledger-3-handoffs.md, For the theorist, item 4'
  opened:
  - 'https://export.arxiv.org/api/query?id_list=2403.17095,2409.18393 (200): Ardia and Bagchi abstracts.'
  - Note bagchi-2024-algorithms-curb-misinformation read.
  - 'Second pass: https://api.openalex.org/works/doi:10.1038/s41586-026-10098-2 (200): Gauthier abstract. https://www.nature.com/articles/s41586-026-10098-2 (200, 440,905 bytes): full text; 4,965 in the main sample, 7 weeks and 1 day on average, combined index 0.12 standard deviations (95% interval 0.04 to 0.21), AEARCTR-0011464, no follow-up survey after the treatment phase.'
  - 'Second pass: https://export.arxiv.org/api/query?id_list=2603.19626 (200): Stray abstract (9,386 users, five rankers, three platforms, 0.03 s.d., 1.5 points). Dates, arms and the shared-author record are from the note (Method; Replication and critique); the arXiv full text was not re-opened.'
  - 'Second pass: Notes gauthier-2026-x-feed-algorithm and stray-2026-prosocial-ranking-challenge read in full; both verified true, note status draft.'
  - 'Pass of 2026-12-26 (ledger-3 handoff): ledger/claims/time-ordered-feed-leaves-affective-polarization-unchanged.md read as it stands (contested since 2026-12-26, status draft): Why this grade; What would change the grade; Cards line for this card.'
  changes:
  - 'Meta 2020 feed bullet: added the critique that temporary emergency ranking changes cut misinformation in the ranked feed during the study, so the untrustworthy-content gap may not hold in ordinary periods.'
  - 'Second pass: Boundary conditions: "not established" replaced. An attitude effect of a deployed ranker is shown once, for issue views only, measured at the end of the trial.'
  - 'Second pass: Evidence: new bullet for the X feed experiment (issue views moved when the ranked feed was switched on, not when switched off; affective polarization and partisanship unchanged; one platform, one team, not repeated in the library).'
  - 'Second pass: Best counter-evidence: "small, short and unreplicated" replaced. Small still holds; short no longer holds for reranking as a class (months-long prosocial ranking trial); no independent replication, since that trial shares authors and method with the 10-day study and does not isolate hostile-post demotion.'
  - 'Second pass: For the skeptic: grade kept at contested (ledger cap). The null on affective polarization from a ranked-against-time-ordered switch now rests on two independent trials on different platforms (guess-2023, gauthier-2026, the second large and preregistered).'
  - 'Pass of 2026-12-26 (ledger-3 handoff): Best counter-evidence, ledger bullet: the narrow null now links its own ledger claim with its grade, the reason (two unread errata to the Meta paper) and the condition for a return to solid. Card grade unchanged (contested).'
  run_check: 'Copied-run check, new sentences, lower-case letter-and-digit tokens, 7 words, against every abstract or text listed under opened: no shared run.'
  status_change: verified to draft, reviewer_agent cleared; needs the skeptic recheck.
  sources_added:
  - bagchi-2024-algorithms-curb-misinformation
  - gauthier-2026-x-feed-algorithm
  - stray-2026-prosocial-ranking-challenge
  run_check_second_pass: 'Copied-run check, new sentences, lower-case letter-and-digit tokens, 7 words, against the Gauthier abstract and full text and the Stray abstract: no shared run.'
  run_check_2026_12_26: 'python3 tools/wording_check.py --offline --cross on this file after the edit: no prose hit on a changed line.'
carryback_p8: {date: 2026-12-27, added: [brady-2026-redesigning-algorithms-norms, beknazar-yuzbashev-2025-toxic-content-engagement, freiling-2025-industry-control-reply, nyhan-2023-like-minded-sources, guess-2023-reshares, liu-2025-youtube-filter-bubble, chen-2023-youtube-subscriptions, rathje-2025-unfollowing-hyperpartisan-influencers], thin_lines_changed: 1, r2_sign58: {date: 2026-12-27, added: [bandy-2023-marginally-abusive-exposure, ludwig-2023-news-recommender-polarization, levy-2021-social-media-news-polarization, gonzalez-bailon-2023-ideological-segregation], thin_lines_changed: 1, changed: "claim: usually; the holdback test of abusive posts added, share against number of views; YouTube-like site: three of four tests were slanted; the 2024 bot follow-up and the two audits worded as recorded in the panel note; cross-cutting news and a German recommender test added; one unsourced marketing line replaced; grade untouched"}}
---
## Claim
Feeds ordered by predicted engagement usually show more emotional and out-group-hostile content than a time-ordered feed would, and this changes exposure strongly while its effect on attitudes is small or undetected.

## Mechanism
1. The platform holds more items than a user can see ([[attention-economy]]).
2. A model predicts a behaviour for each item and user: a click, minutes watched, a reply, a share.
3. The feed sorts by that prediction. The metric is a design choice and is tuned by live A/B tests.
4. Users react more to some content types. Emotional, moral and out-group-hostile posts draw more reactions ([[moral-outrage]]).
5. The model learns this and ranks such posts higher.
6. Behaviour in the moment can differ from what the user wants on reflection. The model sees only the behaviour, so the gap is invisible to it.

## Boundary conditions
- It holds where the feed is sorted by a behavioural prediction and supply exceeds viewing time.
- The amplified content depends on the metric. Clicks reward bait. Watch time rewards holding power. Replies reward conflict.
- Ranking objectives are documented first-hand only for YouTube in 2016. Systems change often.
- User choice still dominates in places: subscriptions, searches and outside links bypass ranking.
- The step from exposure to attitude change is shown once for a deployed ranker, and only for issue views; feeling toward the other party did not move. That trial measured attitudes at its end, not later. See Evidence, deployed ranker.

## Evidence
- What the system optimizes. YouTube engineers describe a two-stage recommender whose ranking is mostly a function of expected watch time per impression. They moved away from clicks because click ranking promoted videos people opened and abandoned ([[covington-2016-youtube-recommendations]]).
- What gets amplified. A preregistered audit compared each participant's engagement-ranked Twitter timeline with a time-ordered baseline. Ranking raised emotionally charged posts hostile to the out-group. Users did not prefer the political posts the algorithm chose ([[milli-2025-engagement-divisive-content]]). A second team ran a Registered Report on Bluesky with 2,000 people over 8 weeks around the 2024 US election. Its engagement-ranked feed carried more group-related, moralized, emotional and toxic posts than its newest-first feed. Its users also came to see the parties as more hostile to each other, but the abstract reports no rise in their own engagement with such posts. The researchers built the ranker, so it is no platform's live system ([[brady-2026-redesigning-algorithms-norms]], Method and Key findings; main text not read). Both results are about the make-up of the feed, the share of posts of each kind. They are not counts of how often such posts were seen; see the first point under Best counter-evidence.
- Why the metric favours it. A preregistered browser-extension experiment with 742 users hid toxic text on Facebook, Twitter and YouTube for 6 weeks. A broad engagement index fell by 0.054 standard deviations, and the narrower preregistered index by 0.032 ([[beknazar-yuzbashev-2025-toxic-content-engagement]], Key findings; working paper).
- Political mix. Twitter's own randomized experiment, with a control group of nearly 2 million accounts, found more amplification for the mainstream right than the mainstream left in six of seven countries, and no extra amplification for the extremes ([[huszar-2022-algorithmic-amplification-politics]]).
- News from the other side. On Facebook, ranking narrows the mix. In a field experiment that handed out subscriptions to news outlets, the algorithm was less likely to pass on posts when the outlet leaned the other way from the user ([[levy-2021-social-media-news-polarization]]). In data on 208 million US users in 2020, conservative and liberal audiences were further apart in the news the feed showed them than in the news they could have seen ([[gonzalez-bailon-2023-ideological-segregation]]; descriptive, and part of the Meta project below).
- Effect of exposure. A preregistered 10-day field experiment on X (3 baseline days, then 7 days of reranking) with 1,256 participants moved hostile political posts down or up. Out-party feeling shifted by roughly 2 points out of 100, in opposite directions. In the preprint both 95% intervals come close to zero ([[piccardi-2025-feed-reranking]], Key findings). It tests what ranked content does. It does not test engagement ranking as deployed.
- Effect of a deployed ranker. A preregistered field experiment paid active US users of X to stay on a randomly assigned feed for about 7 weeks in summer 2023; 4,965 completed the final survey. Moving people from the time-ordered feed to the ranked one raised a combined index of policy and current-event views by 0.12 standard deviations (95% interval 0.04 to 0.21), toward conservative positions. Moving people from the ranked feed to the time-ordered one had no detectable effect on these views. Affective polarization and partisanship did not shift under either move ([[gauthier-2026-x-feed-algorithm]], Method and Key findings). It is one platform, one period and one team, and most participants reported their own compliance (same note, Replication and critique). No second platform or team has repeated it in the library.
- Theory. A formal model shows when optimizing engagement lowers user welfare ([[kleinberg-2023-inconsistent-preferences-engagement]]). A review argues that ranking exploits social-learning biases toward prestigious, in-group, moral and emotional information ([[brady-2023-algorithm-mediated-social-learning]]). Neither reports data.

## Best counter-evidence
- On one kind of hostile post, Twitter's own experiment points the other way. For November 2021 it compares 13 million accounts on the ranked feed with 630,000 held at random on a time-ordered one. English posts with insults or targeted cursing that break no rule had a slightly lower share in the ranked arm, 0.55% against 0.59%. Ranking also raised total viewing. So the ranked arm still saw more such posts, about 19 a month per account against about 15. Say which one you mean, share or number of views. Limits: the classifier is weak (precision 52%, recall 25%), it covers one month and English only, the ranked arm included models that demote such posts, and the authors worked at Twitter. It is the same experiment as the political-mix study above, so the two count as one source ([[bandy-2023-marginally-abusive-exposure]], Method and Key findings).
- A large field experiment on Facebook and Instagram in 2020 replaced the ranked feed with a time-ordered one for 3 months. Time on platform fell substantially. Polarization, knowledge and other attitudes did not change significantly. On Facebook the time-ordered feed showed less uncivil content, but both platforms showed more political content and more content from untrustworthy sources ([[guess-2023-feed-algorithms]]). A critique argues that temporary emergency ranking changes after the election cut misinformation in the ranked feed while the study ran, so the gap in untrustworthy content may not hold in ordinary periods ([[bagchi-2024-algorithms-curb-misinformation]], Key findings; abstract only). A later letter says the team's reply accepts that other ranking choices might have given other results; the reply itself has not been read ([[freiling-2025-industry-control-reply]]). Two companion experiments, one that cut posts from like-minded sources and one that removed reshares, also changed exposure without a detectable change in attitudes ([[nyhan-2023-like-minded-sources]], [[guess-2023-reshares]]). The project counts as one source.
- Four randomized experiments on a YouTube-like site had nearly 9,000 people in total. Three of them slanted the recommendations toward one side. In those, choices moved, by 6 percentage points for liberals and 12 for conservatives, and policy views barely did. The fourth tested the rabbit hole: a fixed run of videos, with no choice, that either kept one level or grew more extreme. Growing more extreme made no difference to views. Each test was a single session ([[liu-2025-youtube-filter-bubble]], Method and Key findings; one author is shared with the Meta project). In Germany, 750 people used one of three news recommenders or a random selection for one session. No recommender changed any of three kinds of polarization on average. People who stayed longer with the one weighted toward negative news showed more dislike of the other parties, but they chose how long to stay ([[ludwig-2023-news-recommender-polarization]]).
- A US panel of over 300,000 people, January 2016 to December 2019, found no evidence that YouTube recommendations systematically cause far-right viewing. Viewing mostly followed tastes shown across the web ([[hosseinmardi-2021-radical-content-youtube]], Thesis, Method and Key findings). Limits recorded in the same note (Method; Replication and critique): it is observational, not an experiment; it logged what people watched on desktop browsers in one country, not what was recommended to them; its data stop in December 2019, so they say little about the recommender after that; and finding no systematic effect does not rule out effects on a few users. The note records three more studies that have no notes of their own, so they carry no weight here. Two audits point the other way. One read comments on 349 channels and reports that users moved over time from milder to more extreme channels (2020). The other ran 100,000 automated accounts: problem channels were at most 2.5% of recommendations but reached more than 36.1% of the accounts (2023). The third is a follow-up by the panel's own lead author (2024). Bots that followed only the recommender ended with less partisan viewing, on average, than bots that replayed real users' histories. It covers YouTube after its 2019 changes, which fills part of the gap in dates. A second team covered July to December 2020, after YouTube changed its recommender in 2019, and set out to replicate and extend the panel. It tracked 1,181 US browsers. Subscribers to the channel made 61% of the views of alternative channels and 55% of those of extremist ones. Clicks on a recommendation that led non-subscribers to a more extreme channel were 0.01% of video visits, which the authors call a lower bound ([[chen-2023-youtube-subscriptions]], Method and Key findings; also observational and desktop only). A 2022 review that counts this panel's preprint among its 2 of 23 studies that did not implicate the recommender is not separate evidence: by its own account, its only studies of real users are this panel and one other (same note, Replication and critique).
- The reranking effect is small, and no independent team has repeated the reranking itself in the library. The nearest outside test paid X users to unfollow hyperpartisan accounts for a month. Out-party feeling warmed (beta = 0.14), but that changes whom people follow, not the order of the feed ([[rathje-2025-unfollowing-hyperpartisan-influencers]], Key findings; preprint). The 10-day study found about 2 points. A longer preregistered trial ran five researcher-built rankers on Facebook, Reddit and X from September 2024 to February 2025. Pooled over the five, the affective polarization index fell 0.03 s.d., which includes 1.5 points on the 100-point thermometer gap ([[stray-2026-prosocial-ranking-challenge]], Method and Key findings). That trial is a preprint and shares authors and its browser-extension method with the 10-day study. It has no time-ordered arm, and its toxic-downranking arm also upranks bridging posts, so it does not isolate the demotion of hostile posts (same note, Replication and critique).
- The ledger grades [[algorithms-drive-polarization]] as contested, [[moral-outgroup-content-spreads-further]] as contested and [[identity-first-sorting-by-feeds]] as hypothesis. This card cannot out-grade them. The null on affective polarization is graded separately in the ledger. [[time-ordered-feed-leaves-affective-polarization-unchanged]] covers the switch from a platform's ranked feed to a time-ordered feed in the Meta 2020 and X 2023 experiments. It is contested since 2026-12-26, because two errata to the Meta paper are unread and that leg is not yet counted; it returns to solid if they leave the result unchanged. This card's claim is wider and stays contested under the broad claim either way.

## Rival explanations
- Selection, not influence. Users choose whom to follow and what to watch. Hostile content reaches people who already want it.
- Independent people responding to the same signal. An election or scandal makes many users post and react to hostile content at once, with or without ranking.
- Social reinforcement. Likes and shares teach posters to express more outrage; the ledger grades [[outrage-is-socially-reinforced-online]] as contested.

## Real example
In 2016 YouTube published its recommender design. The engineers reported that ranking by click-through had promoted clickbait, so they ranked by expected watch time instead. The objective is a human choice, and each proxy has its own failure.

## How to use it
- Marketing: learn which behaviour each platform's feed rewards, and check that it matches your goal. High reach is not proof of liking: Twitter users did not prefer the political posts an engagement ranker picked for them ([[milli-2025-engagement-divisive-content]]). Use real proof and honest claims.
- Trading: ranked feeds concentrate notice on few tickers and stories. Treat a trending asset as evidence of attention, not of value. See [[attention-driven-trading]] and [[finfluencers]]. This is a mechanism, not a signal to act on.
- Analysis: before blaming an algorithm, split exposure from attitude, and ranking from user choice.

## How it fails or backfires
- Inferring belief change from exposure change. The large experiment found the first without the second.
- Assuming extremes are favoured. The Twitter experiment found that far-left and far-right groups were not.
- Optimizing a proxy until users quit. The formal model predicts rising engagement followed by abrupt exit.

## Diagnostic questions
1. What behaviour does this feed predict and sort by, and who documented it?
2. Compared with a time-ordered feed for the same user, which content types rise?
3. Did users reach the content by ranking, or by subscription, search or outside link?
4. Is the outcome measured exposure, feeling, belief or behaviour, and over how many weeks?
5. Would users pick the same items if asked what they want to see?
