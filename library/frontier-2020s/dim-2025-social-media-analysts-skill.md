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
last_checked: 2026-12-27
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
    - "Table A1, p. 3112: popularity is the mean comment count per belief statement in the 2 days after it is published. Table A2, p. 3113: mean 16.236, median 9.357."
    - "Follower search: one hit, followership, p. 3082, in the description of the platform's pay scheme; following other users is named as a platform feature on p. 3087. No follower variable in Table A1."
  change: "Key findings: one block of five bullets added after the section II.A block. One older bullet in the section II.A block reworded because it shared a run of 8 tokens with the full text (280,514 articles and 7.3 million comments became 280,514 articles, with 7.3 million comments on them); no figure changed. No other line changed."
  status_change: "verified to draft; reviewer_agent cleared for a skeptic re-check."
  changed:
    - before: "- Articles pass an editorial check before publication.\n"
      after: "- Articles pass an editorial check before publication.\n\nFrom the full text, section IV.B (Table 4, Panel B, p. 3094; text, p. 3095):\n- Popularity goes with skill. Among authors above the median for popularity, 15.4% are of the high-skill type; among those below it, 9.7% (0.1538 and 0.0965 in the table). The difference is significant at the 5% level on a one-sided bootstrap test. The model-implied mean ability is also higher for the popular half, 0.0015 against 0.0012 (significant at the 1% level, one-sided).\n- How popularity is defined (Table A1, p. 3112): the average number of comments that an author's belief statements drew in the 2 days after publication. It is a count of comments per article. The median author drew about 9 (9.357; Table A2, p. 3113).\n- Followers are not measured. No variable in Table A1 counts followers (searched: PDF text for follower; the one hit, p. 3082, describes how the platform pays authors).\n- Design of that table: one characteristic at a time, split at the cross-sectional median, among authors with 5 or more belief statements. Each characteristic is computed over the whole sample period, the same period over which skill is estimated. So the result is an association, not a test of whether earlier popularity predicts later skill.\n- The author reads it as readers engaging more with skilled writers (p. 3084).\n"
review_r6sign:
  date: 2026-12-20
  verdict: minor
  reviewer: skeptic
  opened:
    - "https://api.crossref.org/works/10.1017/S0022109024000930 (HTTP 200): title, Dim, JFQA 60(7) 3081-3115, online 3 January 2025, CC BY 4.0, no update relation."
    - "The open publisher PDF named in Method (HTTP 200, 604,931 bytes, 35 pages, printed 3081 to 3115; 1.8k to 6.0k characters per page, none near-empty). Read: pp. 3093 to 3095 with Table 4, p. 3084, p. 3087, p. 3103, Table A1 pp. 3111 to 3112, Table A2 p. 3113; whole text searched for follower with line breaks and hyphens joined."
  checked:
    - "Table 4 Panel B, p. 3094, Popularity: piH 0.0965 and 0.1538 with two asterisks; Mean 0.0012 and 0.0015 with three; table note: one-sided test, bootstrap with 1,000 replications; sample of authors with at least 5 belief statements; split at the cross-sectional median (equation 4, p. 3094); each characteristic measured across the full sample window (p. 3094)."
    - "p. 3095: more popular authors, those receiving more comments, more likely high type. p. 3084: popular authors more likely high type, read as individuals engaging more with skilled authors. Table A1, p. 3112: popularity is the average comment count per belief statement within 2 days. Table A2, p. 3113: mean 16.236, median 9.357."
    - "Section II.A block and abstract bullets unchanged from the signed 2026-12-13 version, apart from the reworded article-count sentence; numbers unchanged."
    - "Own words: no run of 7 or more tokens shared with the PDF in the body. One 8-token run sat in the librarian_fix_r6s confirmed list; reworded (see fixes)."
    - "evidence_type primary-study, access open, empty independence_group: right."
  fixes:
    - "Key findings, follower bullet: the search record said 'the one hit, p. 3082'. The PDF text has a second hit, p. 3103 ('incentive to attract followers', in the herding discussion), missed where the word breaks across lines. Record corrected to 'hits on pp. 3082 and 3103'. The claim that no Table A1 variable counts followers still holds (Table A1 re-read)."
    - "librarian_fix_r6s, confirmed, Table A1 line: an 8-token run shared with Table A1 reworded; meaning unchanged."
librarian_fix_l5:
  date: 2026-12-20
  agent: librarian
  answers: "work/gate5/sweep-r6-g4.md F4-1 and F4-2 (Requests): SA Experience (tenure) result in Table 4 Panel B; section IV.A high-skill share over time; Table 1 Panels A and B; reason for 5-day returns."
  opened:
    - "The open Cambridge PDF named in Method (HTTP 200, 604,931 bytes, application/pdf; 35 pages, printed 3081-3115, 2.8k to 8.1k characters per page, none near-empty). Read: Table 1 and text, p. 3089; p. 3090 with footnote 9; section IV.A with Figure 1 caption, p. 3093; Table 4 and equation 4, p. 3094; p. 3095; Table A1 (SA Experience row), Table A2 (SA Experience row)."
  changes:
    - "Key findings: new block with Table 1 Panels A and B (belief shares, 236,250 statements, stock-level 5- and 21-day abnormal returns and their standard deviations), footnote 9 reason for 5-day returns, section IV.A high-skill share by half-period, and the SA Experience result with its definition and summary values."
    - "status verified to draft; reviewer_agent cleared (substance added)."
  computed_by_note: "Ratio of 21-day to 5-day mean stock-level abnormal return: 0.0013 / 0.0006 = about 2.2 (CAPM) and 0.0014 / 0.0006 = about 2.3 (three-factor); with four-decimal rounding the ratio could lie between about 2 and 2.5. Stated as this note's arithmetic."
  not_confirmed:
    - "Figure 1 bars were not read by eye; the 8%, 13%, 0.57% and 0.68% are from the text on p. 3093."
    - "Negative signs in Table 1 Panel B minimum and lower percentiles are lost in text extraction; only the mean and SD rows are used."
  wording_check: "Script check of the whole file against the PDF text: no run of 7 or more words shared. No quotation added."
review_r6sign_l5:
  date: '2026-12-20'
  verdict: minor
  reviewer: skeptic
  scope: librarian_fix_l5 (Table 1, footnote 9, section IV.A, SA Experience)
  opened:
  - 'https://api.crossref.org/works/10.1017/S0022109024000930 (HTTP 200): title, Dim, JFQA 60(7) 3081-3115, online 3 January 2025, no update relation.'
  - 'The open Cambridge PDF named in Method (HTTP 200, 604,931 bytes, application/pdf; 35 pages, printed 3081-3115; 1.8k to 6.0k characters per page, none near-empty). Read: Table 1 and text p. 3089; p. 3090 with footnote 9; p. 3093 with Figure 1 caption; Table 4 and equation 4 p. 3094; p. 3095; Table A1 p. 3112; Table A2 p. 3113. Follower search re-run with line breaks and hyphens joined.'
  checked:
  - 'Table 1 Panel A, p. 3089: 117,271 stated, 118,979 extracted, 236,250 all; bullish 0.81, bearish 0.16, neutral 0.04; stated 0.82/0.13/0.05 and extracted 0.79/0.18/0.03, so similar shares.'
  - 'Table 1 Panel B, p. 3089: mean ABR(5) 0.0006 (CAPM and FF3), ABR(21) 0.0013 (CAPM) and 0.0014 (FF3); SD 0.0641, 0.1201, 0.0631, 0.1184. Text p. 3089: average ABRs positive. Stock-level, following belief statements; signing by call appears only in the skill measure (p. 3090, equation 3).'
  - 'Ratio arithmetic: 0.0013/0.0006 = 2.2 and 0.0014/0.0006 = 2.3; four-decimal rounding allows about 1.9 to 2.6, which the note calls roughly 2 to 2.5 and labels its own arithmetic. Accepted as roughly.'
  - 'Footnote 9, p. 3090: 5-day ABR for comparability with professional-analyst work and because longer horizons may reflect later developments; window t+1 to t+6, three-factor, signed by call.'
  - 'Section IV.A, p. 3093: high-type share 8% (2005-2012) to 13% (2013-2019); average ABR 0.57% to 0.68%; 1,444 and 3,090 authors (Figure 1 caption); 5-day ABRs.'
  - 'Table 4 Panel B, p. 3094, SA Experience: piH 0.2023 below and 0.0837 above the median, two asterisks; Mean 0.0015 and 0.0010, two asterisks; one-sided bootstrap, 1,000 replications. p. 3095: 12-percentage-point lower probability; read as skilled people joining as the platform grew. p. 3094: the characteristics are computed across the whole sample period.'
  - 'Table A1, p. 3112: SA Experience is years between first and last publication. Table A2, p. 3113: mean 2.811, median 1.956.'
  - Follower hits on pp. 3082 and 3103 only; no follower variable in Table A1.
  - 'Own words: no run of 7 or more words shared with the PDF or abstract in the body (title exempt). No quotation.'
  - 'evidence_type primary-study, access open, independence_group empty (single first author, no shared lab in the library): right.'
  fixes:
  - 'Key findings, Table 1 Panel B bullet heading: "Size of the average signal" narrowed to "Average stock return after a statement". The figures are unsigned stock-level returns, not a signed signal; numbers unchanged.'
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. Wording-only change.", verdict: pass}
librarian_twin_r1: {date: 2026-12-27, changed: "Map line: skill is now given as held by a majority of authors (56%), with the high-skill 13% as the minority that specialises and earns 61 basis points in a week against 6; written from the OpenAlex abstract opened today; deps line lists citing files"}
skeptic_twin_r1: {date: 2026-12-27, checked: "git diff HEAD read, map line against the OpenAlex abstract and the open Cambridge PDF, both opened today: 56% skilled, 13% high-skill, 61 against 6 basis points as a one-week three-factor alpha. Mostly specialised holds: Table 4 Panel A, p. 3094, high-type share 0.41 above the median for industry specialisation and 0.006 below it. Deps line matches a grep. Fixed in place: the 61 and 6 basis points are now called an abnormal return, as in Key findings.", verdict: minor}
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
- Followers are not measured. No variable in Table A1 counts followers (searched: PDF text for follower; hits on pp. 3082 and 3103).
- Design of that table: one characteristic at a time, split at the cross-sectional median, among authors with 5 or more belief statements. Each characteristic is computed over the whole sample period, the same period over which skill is estimated. So the result is an association, not a test of whether earlier popularity predicts later skill.
- The author reads it as readers engaging more with skilled writers (p. 3084).

Added 2026-12-20 from the full text (Table 1, p. 3089; pp. 3090, 3093-3095; Tables A1 and A2):
- **Belief mix** (Table 1, Panel A). 236,250 belief statements, half stated by authors (117,271) and half inferred by the model (118,979). 81% are bullish, 16% bearish and 4% neutral; stated and inferred beliefs have similar shares.
- **Average stock return after a statement** (Table 1, Panel B). Time-series averages of stock-level abnormal returns after belief statements, not signed by the direction of the call: 0.06% over the next 5 trading days and 0.13% (CAPM) or 0.14% (three-factor) over 21 days. The standard deviation is about 6.4% (CAPM) or 6.3% (three-factor) at 5 days and about 12.0% or 11.8% at 21 days. By this note's arithmetic, the 21-day mean is roughly 2 to 2.5 times the 5-day mean, not 4 times.
- **Why 5 days** (p. 3090, footnote 9). Skill is measured on 5-day three-factor abnormal returns, signed by the call, for comparison with work on professional analysts and because later news may move longer-horizon returns.
- **More skilled authors arrived later** (section IV.A, p. 3093). Re-estimated on each half of the sample, the high-skill share rose from 8% (2005-2012, 1,444 authors) to 13% (2013-2019, 3,090 authors), and their average 5-day abnormal return from 0.57% to 0.68%.
- **Tenure** (Table 4, Panel B, p. 3094; p. 3095). Authors above the median for time on Seeking Alpha were less often high-skill: 8.37% against 20.23% (0.0837 and 0.2023 in the table), with mean ability 0.0010 against 0.0015; both gaps significant at the 5% level on the same one-sided bootstrap test. The author reads this as about a 12-point lower chance of being high-skill, and takes it, with section IV.A, as skilled people joining as the site grew rather than authors learning.
- **What tenure measures** (Table A1, p. 3112; Table A2, p. 3113). Years between an author's first and last article on the site: mean 2.811, median 1.956. It is an activity span over the whole sample, not a join date, split at the median one trait at a time; an association, not a causal test.

## Replication and critique
- No retraction (OpenAlex is_retracted false). No replication or direct critique found among 39 citing works in OpenAlex (searched 2026-12-13).
- Most beliefs are inferred by a model trained on post-2018 tags, so a shift in how authors write over time could bias the early years.
- Seeking Alpha is edited long-form writing, not a chat forum. Results may not transfer to Reddit or StockTwits.
- The sample ends in 2019, before the 2021 meme-stock surge.
- Fits the older finding in [[chen-2014-stock-opinions-social-media]], also on Seeking Alpha. Contrasts with [[kakhbod-2023-finfluencers]], where most influencer advice lost money.

## What it changes in the map
Retail commentary holds some skill, on one edited platform before the meme era. A majority of the authors (56%) show it. The minority is the high-skill type: 13% of authors, mostly specialised by firm and industry, whose calls earn an abnormal return of 61 basis points in a week against 6 for the other 87%. Herding exists but does not make the crowd's expectations systematically wrong. Describes evidence; not advice.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[finfluencers]]`; frontier: `[[frontier-retail-investors-and-social-finance]]`, `[[hypothesis-finfluencer-audience-ignores-accuracy]]`, `[[hypothesis-forum-fame-dilutes-signal]]`, `[[review]]`; other notes: `[[chen-2014-stock-opinions-social-media]]`, `[[jin-2026-learning-digital-crowd]]`, `[[kakhbod-2023-finfluencers]]`.
