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
status: draft
author_agent: librarian
reviewer_agent:
last_checked: 2026-12-19
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Crossref record re-opened (JFQA 60(7), 3081-3115, single author, online 3 January 2025, CC BY 4.0); abstract at Crossref and OpenAlex matches 56%, 44%, 13%, 61 and 6 bps; open Cambridge PDF section II.A re-read: 280,514 articles, 7.3 million comments, about 11,000 analysts and 300,000 users, about 7,200 stocks, 2005 to 2019, 43% and about 75% tagged, no deletion of accounts, editorial check. All match; is_retracted false."
librarian_fix_r6s:
  date: 2026-12-19
  agent: librarian
  trigger: "Red-team read: Key findings lacked the popularity result (Table 4, Panel B)."
  opened:
    - "Open publisher PDF, https://www.cambridge.org/core/services/aop-cambridge-core/content/view/61FB718EADDC61A3D58B2694C30DFE08/S0022109024000930a.pdf/div-class-title-social-media-analysts-skill-evidence-from-text-implied-beliefs-div.pdf (HTTP 200, 604,931 bytes, 35 pages, printed 3081 to 3115). Read: p. 3084; section IV.B, pp. 3093 to 3095 with Table 4; Table A1, pp. 3111 to 3112; Table A2, p. 3113. The whole text was searched for popular and follower."
  confirmed:
    - "Table 4, Panel B, p. 3094, Popularity columns: high-type share 0.0965 below the median and 0.1538 above it, marked with two asterisks; the table note defines two asterisks as 5% on a one-sided test, bootstrap with 1,000 replications. Mean 0.0012 and 0.0015, three asterisks."
    - "Text, p. 3095: more popular authors, meaning those who get more comments, are more likely to be high type. Text, p. 3084: the author's reading that people engage more with skilled authors."
    - "Table A1, p. 3112: popularity is the average number of comments on each belief statement within 2 days of publication. Table A2, p. 3113: mean 16.236, median 9.357."
    - "Follower search: one hit, followership, p. 3082, in the description of the platform's pay scheme; following other users is named as a platform feature on p. 3087. No follower variable in Table A1."
  change: "Key findings: one block of five bullets added after the section II.A block. One older bullet in the section II.A block reworded because it shared a run of 8 tokens with the full text (280,514 articles and 7.3 million comments became 280,514 articles, with 7.3 million comments on them); no figure changed. No other line changed."
  status_change: "verified to draft; reviewer_agent cleared for a skeptic re-check."
  changed:
    - before: "- Articles pass an editorial check before publication.\n"
      after: "- Articles pass an editorial check before publication.\n\nFrom the full text, section IV.B (Table 4, Panel B, p. 3094; text, p. 3095):\n- Popularity goes with skill. Among authors above the median for popularity, 15.4% are of the high-skill type; among those below it, 9.7% (0.1538 and 0.0965 in the table). The difference is significant at the 5% level on a one-sided bootstrap test. The model-implied mean ability is also higher for the popular half, 0.0015 against 0.0012 (significant at the 1% level, one-sided).\n- How popularity is defined (Table A1, p. 3112): the average number of comments that an author's belief statements drew in the 2 days after publication. It is a count of comments per article. The median author drew about 9 (9.357; Table A2, p. 3113).\n- Followers are not measured. No variable in Table A1 counts followers (searched: PDF text for follower; the one hit, p. 3082, describes how the platform pays authors).\n- Design of that table: one characteristic at a time, split at the cross-sectional median, among authors with 5 or more belief statements. Each characteristic is computed over the whole sample period, the same period over which skill is estimated. So the result is an association, not a test of whether earlier popularity predicts later skill.\n- The author reads it as readers engaging more with skilled writers (p. 3084).\n"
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
- 280,514 articles, with 7.3 million comments on them, from about 11,000 analysts and 300,000 commenting users, on about 7,200 stocks.
- Only 43% of articles before 2018 carry an explicit belief tag, against about 75% after 2018. Most of the belief data are therefore model-inferred.
- Authors cannot delete accounts or past articles, which limits survivorship bias.
- Articles pass an editorial check before publication.

From the full text, section IV.B (Table 4, Panel B, p. 3094; text, p. 3095):
- Popularity goes with skill. Among authors above the median for popularity, 15.4% are of the high-skill type; among those below it, 9.7% (0.1538 and 0.0965 in the table). The difference is significant at the 5% level on a one-sided bootstrap test. The model-implied mean ability is also higher for the popular half, 0.0015 against 0.0012 (significant at the 1% level, one-sided).
- How popularity is defined (Table A1, p. 3112): the average number of comments that an author's belief statements drew in the 2 days after publication. It is a count of comments per article. The median author drew about 9 (9.357; Table A2, p. 3113).
- Followers are not measured. No variable in Table A1 counts followers (searched: PDF text for follower; the one hit, p. 3082, describes how the platform pays authors).
- Design of that table: one characteristic at a time, split at the cross-sectional median, among authors with 5 or more belief statements. Each characteristic is computed over the whole sample period, the same period over which skill is estimated. So the result is an association, not a test of whether earlier popularity predicts later skill.
- The author reads it as readers engaging more with skilled writers (p. 3084).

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
