---
id: mosleh-2025-news-quality-seven-platforms
type: source-note
title: "Divergent patterns of engagement with partisan and low-quality news across seven social media platforms"
authors: ["Mosleh, Mohsen", "Allen, Jennifer", "Rand, David G."]
year: 2025
venue: "Proceedings of the National Academy of Sciences, 122(44), e2425739122"
doi_or_url: 10.1073/pnas.2425739122
verified: true
verified_via: https://api.crossref.org/works/10.1073/pnas.2425739122
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: mosleh-rand-news-quality
status: draft
author_agent: librarian
reviewer_agent:
last_checked: 2026-12-13
---
## Thesis
On every platform studied, the same user's posts linking to lower-quality news sites drew more engagement than that user's posts linking to higher-quality sites. Partisan lean behaved differently: which side drew more engagement depended on the platform's user base.

## Method
Observational study of every post on seven platforms that linked to any news domain with a quality rating in January 2024: X/Twitter, Bluesky, Truth Social, Gab, GETTR, Mastodon and LinkedIn (GETTR and LinkedIn windows differ slightly; Methods). Telegram was examined as an extra check. Posts were collected with platform search or APIs. Source quality is a 0 to 1 domain rating built from six sets of expert ratings; political lean was rated by GPT-4o and validated against other measures. The outcome is log engagement (reshares plus likes) per post. Each platform gets its own regression with user fixed effects, so the comparison is between one user's own posts; the platform estimates are then meta-analyzed. On X, impressions (views) were also available.

Sources opened on 2026-12-13. Record: Crossref (above): 3 authors, PNAS 122(44), e2425739122, 30 October 2025, CC BY, no update notice. Abstract: OpenAlex, https://api.openalex.org/works/doi:10.1073/pnas.2425739122 (is_retracted false). Full text: PMC12595477, read through https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12595477. A preprint of this paper is on PsyArXiv (OSF 9csy3, version 1 posted 9 December 2024; record at https://api.osf.io/v2/preprints/9csy3/).

## Key findings
- Sample: 10,966,502 posts (Methods); the abstract says over 10 million.
- Platforms where more conservative news is shared also share lower-quality news on average: r(5) = -0.929 across the seven platforms (Results, first section; Fig. 1A).
- Political lean and engagement: no overall relationship, because platforms differ sharply. On platforms whose content leans right, right-leaning news got more engagement; on left-leaning platforms, left-leaning news did; r(5) = 0.78 between a platform's average lean and its lean-engagement slope (Results, engagement and political lean; Fig. 2).
- Quality and engagement: on all seven platforms, a user's lower-quality posts drew more engagement. Pooled coefficient b = -0.011 (SE 0.002) without and -0.013 (SE 0.003) with a control for lean, both p < 0.001; heterogeneity across platforms was not significant after controlling for lean (Results, engagement and quality; Fig. 3A).
- Size: a user's posts linking to the lowest-quality sites drew roughly 7% more engagement than that user's posts linking to the highest-quality sites (Results; Fig. 3B).
- Views on X: lower-quality posts also drew more impressions within user (b = -0.003, SE 0.001, p < 0.001), but the slope was only about a fifth of the engagement slope (Results, final paragraphs). This differs from the team's withdrawn 2024 preprint, [[mosleh-2024-low-quality-news-impressions]], which reported no difference in viewers.
- Higher-quality news is far more common and gets far more engagement in total (abstract; Discussion; SI Fig. S10).
- The pattern was strong on Mastodon, which ranks by time, and similar on Telegram, so the authors argue it is not only an algorithm effect (Discussion).
- Much of the gap comes from low engagement on posts linking to a few big quality outlets, the New York Times or the Wall Street Journal among them, more than from unusually high engagement on low-quality sites (Results; Discussion).

## Replication and critique
No retraction (OpenAlex flag false; no Crossref update). Among 15 citing works in OpenAlex, none has a title marking it as a comment, reply or replication (searched 2026-12-13).

Limits stated by the authors (Discussion): one month; Facebook, Instagram, TikTok and YouTube were not included; observational, so the within-user estimate removes stable user traits but not post-level confounds; users who share only one quality level contribute little to the estimate. Further limits: quality is rated at the domain level, not per article, so a low-quality domain post is not shown to be false; the effect is small (about 7%) and partly reflects a handful of large outlets; engagement counts do not show who saw a post except on X.

Bearing on fact-checker selection. Unlike Vosoughi-type comparisons of fact-checked true and false claims, this sample is not chosen by fact-checkers: it is every rated news link posted. The authors make this point themselves (Discussion). It still rates sources, not items, and it does not label items blind.

Independence: the withdrawn preprint [[mosleh-2024-low-quality-news-impressions]] has the same three authors and also uses X data. Count the two as one source, independence_group mosleh-rand-news-quality.

## What it changes in the map
It shows that the "low-quality news outperforms" pattern survives two common objections: fact-checker sampling and poster differences. It also shows the pattern is small, per post, and coexists with a much larger total volume of quality news. On X it reaches views as well as engagement, but much more weakly. Platform lean, not a universal right-wing edge, decides which side gets more engagement.

## Cards that depend on it
[[misinformation-spread]], [[engagement-ranking]], [[echo-chambers]].
