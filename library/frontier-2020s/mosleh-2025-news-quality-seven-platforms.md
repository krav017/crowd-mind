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
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-14
review:
  verdict: minor
  date: 2026-12-13
  checks:
    - "Record re-fetched at Crossref (3 authors, PNAS 122(44) e2425739122, online 30 October 2025, CC BY, no update notice) and OpenAlex (is_retracted false). PsyArXiv 9csy3: OSF API shows version 1 posted 9 December 2024 (https://api.osf.io/v2/preprints/9csy3_v1/) and version 5 as latest."
    - "Full text re-opened at PMC12595477. Checked at location: 10,966,502 posts, collection methods, GETTR and LinkedIn windows, Telegram sampling (Methods); r(5) = -0.929 (Results, Fig. 1A); r(5) = 0.78 (Results, lean); b = -0.011 (SE 0.002) and -0.013 (SE 0.003) (Results, quality); about 7% (Fig. 3B text); X impressions b = -0.003, a fifth of the engagement slope; outlets named; Mastodon chronological and Telegram similar; limits (Discussion)."
    - "SI opened (Europe PMC supplementary files for PMC12595477): Fig. S2 shows post and user counts for seven platforms and no Telegram; Table S3 reports Telegram separately (likes only, quality coefficient -0.021)."
    - "Retraction and comment search: 15 citing works in OpenAlex screened by title; none is a comment, reply or replication."
    - "Close wording: no 7-word run shared with the abstract or the full text. Independence group shared with mosleh-2024-low-quality-news-impressions: correct (same three authors)."
  fixes:
    - "'Observational study of every post' changed to 'the posts the authors could collect', with the collection limits from Methods (search tools or APIs; 345 Mastodon servers)."
    - "'GETTR and LinkedIn windows differ slightly' corrected: GETTR posts were taken regardless of date and LinkedIn to the collection date (Methods)."
    - "Telegram settled: the text does not state it; SI Fig. S2 shows seven platforms only and Telegram sits apart in SI Table S3, so 10,966,502 is read as the seven-platform sample. Telegram sampling details added."
    - "'it is every rated news link posted' changed to the collected posts with rated links."
    - "'the team's withdrawn 2024 preprint' reworded to name the same authors; the PNAS paper does not cite the preprint, so the note does not call one a replacement of the other."
redteam_round4:
  date: 2026-12-14
  verdict: pass
  auditor: skeptic
  checks:
    - "Re-audited from scratch. Crossref (PNAS 122(44) e2425739122, 30 October 2025, three authors, no update notice) and OpenAlex W4415706888 (not retracted; 15 citing works, none a comment or reply) re-fetched. Full text PMC12595477 opened: 10,966,502; 345 servers; 8,599 of 120,979; r(5) = -0.929; 0.78; b = -0.011 and -0.013 with SEs; Q(6) 12.922 and 9.828; about 7%; X impressions b = -0.003; GPT-4o lean validation; platform windows; stated limits. All match."
    - "No 7-word run shared with the abstract except the title. evidence_type and independence_group fit; the withdrawn 2024 preprint is handled in mosleh-2024."
---
## Thesis
On every platform studied, the same user's posts linking to lower-quality news sites drew more engagement than that user's posts linking to higher-quality sites. Partisan lean behaved differently: which side drew more engagement depended on the platform's user base.

## Method
Observational study of the posts the authors could collect on seven platforms that linked to a news domain with a quality rating in January 2024: X/Twitter, Bluesky, Truth Social, Gab, GETTR, Mastodon and LinkedIn. The abstract calls this an exhaustive sample, but collection depended on each platform's search tool or API, and Mastodon covered 345 public servers with at least 1,000 users. Windows differ for two platforms: GETTR posts were taken regardless of date because volume was low, and LinkedIn posts from 1 January 2024 to the collection date (Methods). Telegram was examined only as an extra check: 8,599 channels sampled at random from a published list of 120,979, likes only, with channel rather than user fixed effects (Methods; SI Table S3). Source quality is a 0 to 1 domain rating built from six sets of expert ratings; political lean was rated by GPT-4o and validated against other measures. The outcome is log engagement (reshares plus likes) per post. Each platform gets its own regression with user fixed effects, so the comparison is between one user's own posts; the platform estimates are then meta-analyzed. On X, impressions (views) were also available.

Sources opened on 2026-12-13. Record: Crossref (above): 3 authors, PNAS 122(44), e2425739122, 30 October 2025, CC BY, no update notice. Abstract: OpenAlex, https://api.openalex.org/works/doi:10.1073/pnas.2425739122 (is_retracted false). Full text: PMC12595477, read through https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12595477. A preprint of this paper is on PsyArXiv (OSF 9csy3, version 1 posted 9 December 2024; record at https://api.osf.io/v2/preprints/9csy3/).

## Key findings
- Sample: 10,966,502 posts (Methods); the abstract says over 10 million. Telegram: the Methods paragraph describes Telegram collection just before stating this count and does not say in words whether Telegram is included. The count points to SI Fig. S2, whose post and user bars show the seven platforms only, with no Telegram bar, and Telegram results are reported apart in SI Table S3. Read the 10,966,502 as the seven-platform sample, without Telegram.
- Platforms where more conservative news is shared also share lower-quality news on average: r(5) = -0.929 across the seven platforms (Results, first section; Fig. 1A).
- Political lean and engagement: no overall relationship, because platforms differ sharply. On platforms whose content leans right, right-leaning news got more engagement; on left-leaning platforms, left-leaning news did; r(5) = 0.78 between a platform's average lean and its lean-engagement slope (Results, engagement and political lean; Fig. 2).
- Quality and engagement: on all seven platforms, a user's lower-quality posts drew more engagement. Pooled coefficient b = -0.011 (SE 0.002) without and -0.013 (SE 0.003) with a control for lean, both p < 0.001; heterogeneity across platforms was not significant after controlling for lean (Results, engagement and quality; Fig. 3A).
- Size: a user's posts linking to the lowest-quality sites drew roughly 7% more engagement than that user's posts linking to the highest-quality sites (Results; Fig. 3B).
- Views on X: lower-quality posts also drew more impressions within user (b = -0.003, SE 0.001, p < 0.001), but the slope was only about a fifth of the engagement slope (Results, final paragraphs). This differs from the same authors' withdrawn 2024 preprint, [[mosleh-2024-low-quality-news-impressions]], which reported no difference in viewers.
- Higher-quality news is far more common and gets far more engagement in total (abstract; Discussion; SI Fig. S10).
- The pattern was strong on Mastodon, which ranks by time, and similar on Telegram, so the authors argue it is not only an algorithm effect (Discussion).
- Much of the gap comes from low engagement on posts linking to a few big quality outlets, the New York Times or the Wall Street Journal among them, more than from unusually high engagement on low-quality sites (Results; Discussion).

## Replication and critique
No retraction (OpenAlex flag false; no Crossref update). Among 15 citing works in OpenAlex, none has a title marking it as a comment, reply or replication (searched 2026-12-13).

Limits stated by the authors (Discussion): one month; Facebook, Instagram, TikTok and YouTube were not included; observational, so the within-user estimate removes stable user traits but not post-level confounds; users who share only one quality level contribute little to the estimate. Further limits: quality is rated at the domain level, not per article, so a low-quality domain post is not shown to be false; the effect is small (about 7%) and partly reflects a handful of large outlets; engagement counts do not show who saw a post except on X.

Bearing on fact-checker selection. Unlike Vosoughi-type comparisons of fact-checked true and false claims, this sample is not chosen by fact-checkers: it is the posts with rated news links that the authors could collect through each platform's search or API. The authors make this point themselves (Discussion). It still rates sources, not items, and it does not label items blind.

Independence: the withdrawn preprint [[mosleh-2024-low-quality-news-impressions]] has the same three authors and also uses X data. Count the two as one source, independence_group mosleh-rand-news-quality.

## What it changes in the map
It shows that the "low-quality news outperforms" pattern survives two common objections: fact-checker sampling and poster differences. It also shows the pattern is small, per post, and coexists with a much larger total volume of quality news. On X it reaches views as well as engagement, but much more weakly. Platform lean, not a universal right-wing edge, decides which side gets more engagement.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[misinformation-spread]]`; claims: `[[false-news-spreads-faster-than-true]]`; frontier: `[[frontier-misinformation-and-correction]]`, `[[hypothesis-fact-check-selection-spread-gap]]`, `[[review]]`; methods: `[[computational-social-science]]`, `[[networks]]`; other notes: `[[mosleh-2024-low-quality-news-impressions]]`.

[[misinformation-spread]], [[engagement-ranking]], [[echo-chambers]].
