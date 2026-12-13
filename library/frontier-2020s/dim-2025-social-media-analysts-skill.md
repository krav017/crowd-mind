---
id: dim-2025-social-media-analysts-skill
type: source-note
title: "Social Media Analysts' Skill: Evidence from Text-Implied Beliefs"
authors: ["Dim, Chukwuma"]
year: 2025
venue: "Journal of Financial and Quantitative Analysis, 60(7), 3081-3115"
doi_or_url: 10.1017/S0022109024000930
verified: true
verified_via: https://api.crossref.org/works/10.1017/S0022109024000930
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-13
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Crossref record re-opened (JFQA 60(7), 3081-3115, single author, online 3 January 2025, CC BY 4.0); abstract at Crossref and OpenAlex matches 56%, 44%, 13%, 61 and 6 bps; open Cambridge PDF section II.A re-read: 280,514 articles, 7.3 million comments, about 11,000 analysts and 300,000 users, about 7,200 stocks, 2005 to 2019, 43% and about 75% tagged, no deletion of accounts, editorial check. All match; is_retracted false."
---
## Thesis
Amateur stock writers on social media are not all noise. Just over half have real skill, a small top group earns sizable short-run returns, and skill goes with specialising in a firm or an industry.

## Method
The platform is Seeking Alpha. The author scraped long-form opinion articles on single US common stocks, January 2005 to December 2019, with authors' stated positions and readers' comments. Since 2018 most articles carry an explicit tag from Very Bullish to Very Bearish. The tagged articles train a machine-learning model that infers each author's belief for the untagged earlier articles. Skill is then estimated from the abnormal returns that follow each author's beliefs.

Sources opened: Crossref record above (title, single author, issue 7 of volume 60, pages 3081-3115, online 3 January 2025, CC BY 4.0). Abstract read in OpenAlex (https://api.openalex.org/works/doi:10.1017/S0022109024000930). Full text read in the open publisher PDF at https://www.cambridge.org/core/services/aop-cambridge-core/content/view/61FB718EADDC61A3D58B2694C30DFE08/S0022109024000930a.pdf/div-class-title-social-media-analysts-skill-evidence-from-text-implied-beliefs-div.pdf

## Key findings
From the abstract:
- 56% of these non-professional analysts are skilled and their stated beliefs are followed by positive abnormal returns; 44% are followed by negative abnormal returns.
- 13% are a high-skill type with a one-week three-factor alpha of 61 basis points; the other 87% produce 6 basis points.
- High-skill analysts mostly specialise by firm and industry.
- Analysts extrapolate and herd, but their expectations are not systematically wrong. Among the more skilled, extrapolation fades faster and herding is lower.

From the full text, section II.A:
- 280,514 articles and 7.3 million comments, from about 11,000 analysts and 300,000 commenting users, on about 7,200 stocks.
- Only 43% of articles before 2018 carry an explicit belief tag, against about 75% after 2018. Most of the belief data are therefore model-inferred.
- Authors cannot delete accounts or past articles, which limits survivorship bias.
- Articles pass an editorial check before publication.

## Replication and critique
- No retraction (OpenAlex is_retracted false). No replication or direct critique found among 39 citing works in OpenAlex (searched 2026-12-13).
- Most beliefs are inferred by a model trained on post-2018 tags, so a shift in how authors write over time could bias the early years.
- Seeking Alpha is edited long-form writing, not a chat forum. Results may not transfer to Reddit or StockTwits.
- The sample ends in 2019, before the 2021 meme-stock surge.
- Fits the older finding in [[chen-2014-stock-opinions-social-media]], also on Seeking Alpha. Contrasts with [[kakhbod-2023-finfluencers]], where most influencer advice lost money.

## What it changes in the map
Retail commentary holds skill, concentrated in a minority of specialists, on an edited platform before the meme era. Herding exists but does not make the crowd's expectations systematically wrong. Describes evidence; not advice.

## Cards that depend on it
None yet. Relevant to finfluencers, wisdom of crowds in markets, and the forum-fame frontier file.
