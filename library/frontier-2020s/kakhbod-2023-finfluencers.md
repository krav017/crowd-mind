---
id: kakhbod-2023-finfluencers
type: source-note
title: "Finfluencers"
authors: ["Kakhbod, Ali", "Kazempour, Seyed Mohammad", "Livdan, Dmitry", "Schuerhoff, Norman"]
year: 2023
venue: "Swiss Finance Institute Research Paper No. 23-30 (SSRN working paper)"
doi_or_url: 10.2139/ssrn.4428232
verified: true
verified_via: https://econpapers.repec.org/paper/chfrpseri/rp2330.htm
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: 
status: draft
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-14
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Abstract re-fetched on EconPapers (the verified_via URL): 28%, 2.6%, 16%, 56%, -2.3% and 1.2% all match. DOI, title and four authors confirmed on Crossref. OpenAlex holds no abstract and no journal version. Working-paper status is stated in the note; treat as unreviewed evidence."
redteam_round2:
  date: 2026-12-14
  verdict: fail
  auditor: skeptic
  scope: "gate 5 red-team round 2, part B, from scratch"
  reasons:
    - "Superseded version and changed mechanism, not recorded. The note's own DOI (10.2139/ssrn.4428232) now carries on Crossref (https://api.crossref.org/works/10.2139/ssrn.4428232, opened 2026-12-14) the revised abstract, which matches the May 2025 version, CEPR Discussion Paper 20204 (https://econpapers.repec.org/paper/cprceprdp/20204.htm, opened 2026-12-14). That version explains the pattern with a model in which social media rewards engagement over skill; it does not mention homophily. It adds that unskilled and antiskilled finfluencers draw more engagement and post overly optimistic tweets that come before price reversals. Its abstract gives none of the March 2023 figures (28%, 16%, 56%, 2.6%, -2.3%, 1.2%). The note says 'The mechanism offered is homophily' and ties the paper to cookson-2023-echo-chambers on that basis, and it reports the 2023 figures as the paper's findings without saying they come from the earlier version. It records only that 'EconPapers lists a 2025 version'. This is a published revision that changes a claim the map uses."
    - "Untraceable statement: 'Abnormal returns are before trading costs' is in neither abstract opened (2023 EconPapers, 2025 CEPR, Crossref). Fixed in place to say the abstracts do not state it."
  fixes:
    - "Method: 'tweet-level data from a social media platform' shared a 7-word run with the 2023 EconPapers abstract; reworded."
    - "Replication and critique: trading-cost sentence narrowed as above."
  checked:
    - "Crossref record: title, four authors, posted-content, 2023; no update-to, no updated-by. OpenAlex: preprint, is_retracted false, no abstract. Crossref search for a journal version (query 'Finfluencers Kakhbod'): none found. 2023 EconPapers abstract (verified_via) re-opened: 28%, 2.6%, 16%, 56%, -2.3%, more followers and more effect on retail trading, too optimistic most times, 1.2% contrarian out of sample all match the Key findings. evidence_type primary-study is right. No critique or failed replication found."
  requests:
    - "Librarian (blocking for this note): mark the Key findings as from the March 2023 version (SFI Research Paper 23-30); add the May 2025 version (CEPR DP20204) and the current SSRN abstract with what it reports; state that the revision explains the pattern by engagement-first ranking, not homophily, and that its abstract drops the shares and the contrarian figure; rewrite 'What it changes in the map' to match. Then the theorist should re-check map/6-markets/retail-era/finfluencers.md (Mechanism step 2 cites homophily) and the link in cookson-2023-echo-chambers."
---
## Thesis
Most financial influencers give advice that loses money, and the worst ones have the largest audiences. Popularity selects against skill.

## Method
Observational study of single tweets posted on one social media platform. The authors score each influencer's stock advice against later abnormal returns, sort influencers into skilled, unskilled and negatively skilled, and relate skill to follower counts, retail trading, follower beliefs and prices. Abstract and series record opened on EconPapers; the DOI was confirmed on Crossref. This is a 55-page working paper dated March 2023. EconPapers lists a 2025 version; no journal publication was confirmed.

## Key findings
- 28% of influencers are skilled, with monthly abnormal returns of 2.6%.
- 16% are unskilled.
- 56% have negative skill, with monthly abnormal returns of -2.3%.
- Negatively skilled influencers have more followers and more effect on retail trading than skilled ones.
- Their advice makes followers too optimistic most of the time.
- Betting against influencer advice earned 1.2% a month out of sample.

## Replication and critique
No retraction notice found. Not peer reviewed in the version opened, and no independent replication was found. Skill labels come from a statistical model, so the three shares depend on its assumptions. The abstracts opened do not say whether returns are net of trading costs. One platform and one period are covered. Opposing evidence: [[chen-2014-stock-opinions-social-media]] found social-media stock opinions predicted returns, and [[bradley-2024-wallstreetbets-research]] found forum research informative until 2021. A related paper by Dim on social-media analysts' skill (Journal of Financial and Quantitative Analysis, 2025) was seen on Crossref; its abstract was not opened.

## What it changes in the map
It names the field and gives the core claim for the card: audience size and accuracy are negatively related. The mechanism offered is homophily, followers choosing voices that match their optimism, which ties to [[cookson-2023-echo-chambers]]. Descriptive; the contrarian result is not advice.

## Cards that depend on it
Finfluencers. Meme stocks.
