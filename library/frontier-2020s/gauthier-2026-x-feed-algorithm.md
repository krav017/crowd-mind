---
id: gauthier-2026-x-feed-algorithm
type: source-note
title: "The political effects of X's feed algorithm"
authors: ["Gauthier, Germain", "Hodler, Roland", "Widmer, Philine", "Zhuravskaya, Ekaterina"]
year: 2026
venue: "Nature, 652(8109), 416-423"
doi_or_url: 10.1038/s41586-026-10098-2
verified: true
verified_via: https://api.crossref.org/works/10.1038/s41586-026-10098-2
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: large-preregistered
independence_group:
status: draft
author_agent: librarian
reviewer_agent:
last_checked: 2026-12-13
---
## Thesis
Turning on X's ranked feed moved users' views on current political issues to the right within seven weeks. Turning it off did not move them back. Neither switch changed affective polarization or party identity. The authors trace the one-way effect to the accounts people began to follow while on the ranked feed.

## Method
Field experiment run without the platform's cooperation, in summer 2023. Active US users of X were recruited from the YouGov panel and paid to stay on a randomly assigned feed: the ranked "For you" tab or the time-ordered "Following" tab. Because some started on each feed, the design tests both switching the algorithm on and switching it off. Surveys before and after measured political attitudes; a Chrome extension and public account data measured feed content and following.

Sources opened on 2026-12-13. Record: Crossref (above): authors, Nature volume 652, issue 8109, pages 416-423, published 18 February 2026, licence CC BY-NC-ND 4.0. Abstract: OpenAlex, https://api.openalex.org/works/doi:10.1038/s41586-026-10098-2 (is_retracted false). Full text: the open-access article page, https://www.nature.com/articles/s41586-026-10098-2.

Design facts from the full text:
- Preregistered in the AEA RCT Registry (AEARCTR-0011464).
- YouGov contacted 13,265 people; 6,043 completed the pre-treatment survey; 4,965 completed the post-treatment survey and form the main sample.
- Before the study 76% used the ranked feed and 24% the time-ordered feed.
- Treatment averaged 7 weeks and 1 day (s.d. 3 days), July to September 2023.
- Compliance: 85.38% self-reported compliance in the full sample; 89.15% observed compliance among the extension users (784 ran it at baseline).
- Outcomes were grouped into seven standardized indices, including engagement, partisanship and affective polarization (built from feeling thermometers toward Democrats and Republicans), conservative policy priorities, views on the Trump investigations, and pro-Kremlin views on the war in Ukraine.

## Key findings
From the abstract and the full text (results section):
- Switching the ranked feed on raised the engagement index by 0.14 s.d. (95% CI 0.03 to 0.25). Switching it off lowered it by 0.06 s.d., not significant at 5%.
- Switching it on moved policy priorities toward the conservative agenda by 0.11 s.d., raised the view that the Trump investigations were unacceptable by 0.08 s.d., and raised pro-Kremlin views by 0.12 s.d. The combined index of policy and current-event views rose 0.12 s.d. (95% CI 0.04 to 0.21).
- Switching it off had no comparable effect on any of these.
- Affective polarization and partisanship: the text describes precisely estimated nulls in both directions. No point estimate for this index was read; the exact figures sit in Supplementary Table 2.16, which was not opened.
- Feed content: among political posts, conservative content was 2.5 percentage points more likely in the ranked feed. Posts from news organizations appeared 15.5 points (58.1%) less often and posts from political activists 5.9 points more often. Posts in the ranked feed carried several times more likes, reposts and comments.
- Mechanism: users moved onto the ranked feed became more likely to follow conservative accounts (3.7 points) and political activist accounts (2.3 points, P = 0.061), and kept following them after the switch. The authors use this to explain why switching off did not reverse the effect.
- Engagement here is a user-level index. The paper does not split engagement by hostile versus friendly post type.

## Replication and critique
- No retraction, correction or matters-arising reply found (OpenAlex citing works and a Crossref search, 2026-12-13). Too recent for a replication.
- Consistent with [[guess-2023-feed-algorithms]] on affective polarization: on Facebook and Instagram, a time-ordered feed for three months also left polarization unchanged. It differs on issue attitudes, which moved here but not there. The authors argue the asymmetry matters: Meta's test only switched the algorithm off.
- Differs from [[piccardi-2025-feed-reranking]], which moved out-party feeling by about 2 points in 10 days by reranking hostile posts. The two designs answer different questions: the presence of a platform's own ranker versus a targeted change in hostile content.
- Limits stated by the authors: one platform, one period, an owner whose preferences shape the ranker; the platform can change its algorithm mid-study without notice; compliance is self-reported for most participants; active users only, so effects may be smaller among light users. Recruited from an online panel; how far the sample matches X users is not established in the text read.

## What it changes in the map
It is the first independent test of a platform's own ranked feed against a time-ordered feed on X, and it gives a second platform for the null on affective polarization. It shows that issue attitudes can move even when affective polarization does not, and that an on switch and an off switch need not be mirror images. For feed hypotheses, the time-ordered arm has now been run on X for seven weeks, with no change in affective polarization.

## Cards that depend on it
None yet. Candidates: [[engagement-ranking]]; feeds and polarization in [[frontier-feeds-and-polarization]].
