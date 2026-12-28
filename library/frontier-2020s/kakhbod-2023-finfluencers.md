---
id: kakhbod-2023-finfluencers
type: source-note
title: "Finfluencers"
authors: ["Kakhbod, Ali", "Kazempour, Seyed Mohammad", "Livdan, Dmitry", "Schuerhoff, Norman"]
year: 2023
venue: "SSRN working paper; Swiss Finance Institute Research Paper No. 23-30 (March 2023); revised as CEPR Discussion Paper No. 20204 (May 2025)"
doi_or_url: 10.2139/ssrn.4428232
verified: true
verified_via: https://api.crossref.org/works/10.2139/ssrn.4428232
verified_on: 2026-12-14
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
  verdict: minor
  date: 2026-12-14
  scope: "re-sign after the librarian response to the gate 5 red-team round 2 fail"
  checked:
    - "Crossref 10.2139/ssrn.4428232 re-opened (verified_via): title, four authors, posted-content 2023, no update-to or updated-by; its abstract is the 2025 text, identical to CEPR DP20204. OpenAlex W4368249759: preprint, is_retracted false, no abstract, cited_by_count 38."
    - "EconPapers SFI 23-30 (dated 2023-03, 55 pages) re-opened: 28%, 2.6%, 16%, 56%, -2.3%, homophily, more followers and more influence on retail trading, overly optimistic beliefs most times with persistent swings, 1.2% contrarian out of sample all match the March 2023 bullets. EconPapers CEPR DP20204 (dated 2025-05) re-opened: every May 2025 bullet matches; it names engagement-over-skill ranking and gives none of the 2023 figures or homophily."
    - "No journal version: Crossref query 'Finfluencers Kakhbod' and OpenAlex search 'finfluencers kakhbod' (2026-12-14). No critique or reanalysis among the 37 citing works returned."
    - "Linked notes checked: dim-2025-social-media-analysts-skill reports 56% skilled (a majority); bradley-2024-wallstreetbets-research reports research informative before the January 2021 squeeze only."
    - "7-word scan against the 2023, 2025 and Crossref abstracts: no shared run in the body. No quotes."
    - "evidence_type primary-study and empty independence_group are right."
  fixes:
    - "Method: 'one stock-picking platform' changed to 'a popular stock-picking platform', attributed to the 2025 abstract, with the 2023 abstract's wording noted (theorist request via the coordinator)."
    - "Method: 'The 2025 version adds a formal model' narrowed to what the abstracts show; whether the 2023 full text has a model was not read."
    - "Citing-works count corrected: cited_by_count 38, 37 returned by the cites filter."
  history:
    - verdict: pass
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
    - "Method: the phrase describing the tweet-level data shared a 7-word run with the 2023 EconPapers abstract; reworded."
    - "Replication and critique: trading-cost sentence narrowed as above."
  checked:
    - "Crossref record: title, four authors, posted-content, 2023; no update-to, no updated-by. OpenAlex: preprint, is_retracted false, no abstract. Crossref search for a journal version (query 'Finfluencers Kakhbod'): none found. 2023 EconPapers abstract (verified_via) re-opened: 28%, 2.6%, 16%, 56%, -2.3%, more followers and more effect on retail trading, too optimistic most times, 1.2% contrarian out of sample all match the Key findings. evidence_type primary-study is right. No critique or failed replication found."
  resolved: "2026-12-14, skeptic: both reasons resolved. (1) Key findings are split into the March 2023 and May 2025 versions, homophily is attributed to 2023 only, the engagement-first mechanism of 2025 is stated, the dropped figures are listed and labelled as March 2023 figures, and What it changes in the map is rewritten to match; all checked against both EconPapers abstracts and the Crossref record. (2) The trading-cost sentence now says neither abstract states it. Re-signed with three minor fixes (see review). Theorist follow-ups on map/6-markets/retail-era/finfluencers.md stay open."
  requests:
    - "Librarian (blocking for this note): mark the Key findings as from the March 2023 version (SFI Research Paper 23-30); add the May 2025 version (CEPR DP20204) and the current SSRN abstract with what it reports; state that the revision explains the pattern by engagement-first ranking, not homophily, and that its abstract drops the shares and the contrarian figure; rewrite 'What it changes in the map' to match. Then the theorist should re-check map/6-markets/retail-era/finfluencers.md (Mechanism step 2 cites homophily) and the link in cookson-2023-echo-chambers."
redteam_round2_response:
  date: 2026-12-14
  agent: librarian
  opened:
    - "https://api.crossref.org/works/10.2139/ssrn.4428232 (record for the note's DOI: title, four authors, SSRN posted-content 2023; abstract is the 2025 text)"
    - "https://econpapers.repec.org/paper/cprceprdp/20204.htm (CEPR DP20204, dated 2025-05; same abstract as Crossref)"
    - "https://econpapers.repec.org/paper/chfrpseri/rp2330.htm (SFI 23-30, dated 2023-03, 55 pages; the 2023 abstract with all six figures)"
    - "https://api.openalex.org/works/doi:10.2139/ssrn.4428232 (preprint, is_retracted false, no abstract, 38 citing works)"
    - "cepr.org/publications/DP20204 and papers.ssrn.com abstract 4428232 both returned 403; full texts not read"
  changes:
    - "verified_via moved to the Crossref record for the DOI; venue names both versions."
    - "Key findings split into the March 2023 version, the May 2025 version and a list of what changed."
    - "Homophily is now attributed to the 2023 version only; the 2025 mechanism (engagement-first platform) stated; the link to cookson-2023 recast as a candidate cause, not the paper's mechanism."
    - "What it changes in the map and Cards that depend on it rewritten."
    - "Opposing evidence now links dim-2025-social-media-analysts-skill, which has its own note."
librarian_wording_p8: {date: 2026-12-20, runs: 0, change: "quoted source spans in records cut to one, under 15 words; no fact changed"}
redteam_fix_r1: {date: 2026-12-26, changed: "Dependents line rewritten as a plain list of the files that cite the note; the instructions to the card, which the card has already carried out, are removed."}
redteam_refix_r1: {date: 2026-12-27, changed: "Replication and critique and map: dim-2025 corrected from the publisher PDF (it has no follower counts, but writers with more comments were more often high-skill), so the audience-against-skill result is marked as holding on one platform"}
skeptic_redteam_refix_r1: {date: 2026-12-27, checked: "Whole diff against 81371a7. Dim 2025 publisher PDF opened today: Table 4 Panel B gives 0.1538 against 0.0965 high-type for popularity above and below the median, 5% level, one-sided bootstrap test; popularity is average comments within 2 days (Table A1); no follower counts; an editorial team checks the articles. Both EconPapers abstracts re-opened and match. No run of 7 words shared with the Dim text.", verdict: pass}
---
## Thesis
On a finance social-media platform, audience size runs against skill. Most stock-picking influencers show no skill or negative skill, and these accounts draw bigger followings than the skilled minority. Both versions of the paper make this claim. They give different reasons for it (see Key findings).

## Method
Observational. The authors take advice from single tweets on a popular stock-picking platform (2025 abstract; the 2023 abstract says only a social media platform), score each influencer's calls against later abnormal returns, and sort influencers into skilled, unskilled and negatively skilled ("antiskilled") groups. They then relate skill to followers, engagement, retail trading, follower beliefs and prices. The 2025 abstract refers to a formal model; the 2023 abstract does not mention one.

Two versions exist under one title and the same four authors:
- March 2023: Swiss Finance Institute Research Paper No. 23-30, 55 pages. Abstract read on EconPapers (https://econpapers.repec.org/paper/chfrpseri/rp2330.htm).
- May 2025: CEPR Discussion Paper No. 20204. Abstract read on EconPapers (https://econpapers.repec.org/paper/cprceprdp/20204.htm).

The note's DOI (10.2139/ssrn.4428232) is the SSRN record. Crossref lists it as an SSRN preprint posted in 2023, but the abstract it now holds is the 2025 text, word for word the CEPR one. The CEPR and SSRN pages returned 403, so neither full text was read. No journal version was found (Crossref bibliographic query and OpenAlex title search, 2026-12-14). OpenAlex holds no abstract for the DOI.

## Key findings
### March 2023 version (SFI Research Paper 23-30), from its abstract
- 28% of influencers are skilled, with monthly abnormal returns of 2.6%.
- 16% are unskilled.
- 56% have negative skill, with monthly abnormal returns of -2.3%.
- Negatively skilled influencers have more followers and more effect on retail trading than skilled ones.
- Their advice makes followers too optimistic most of the time, and the followers' bias swings and persists.
- Betting against influencer advice earned 1.2% a month out of sample.
- Mechanism stated: homophily. The abstract reads the larger audiences of antiskilled accounts as a sign that like-minded people cluster in influencers' networks.

### May 2025 version (CEPR Discussion Paper 20204; same text on the Crossref record for the DOI), from its abstract
- Most influencers are unskilled or antiskilled, with negative abnormal returns. A minority are skilled. No shares are given.
- Unskilled and antiskilled accounts draw more engagement and larger followings than skilled ones.
- Their tweets are overly optimistic and come before price reversals.
- The paper frames the danger as low-skill accounts posting more and drawing more followers.
- Mechanism stated: a model in which the platform rewards engagement rather than skill. Bad advice then spreads and the crowd's pooled belief is distorted. Homophily is not mentioned.

### What changed between versions
- Mechanism: from homophily (followers choosing like-minded voices) to an engagement-first platform (the platform favouring accounts that draw reactions).
- Dropped from the abstract: the 28%, 16% and 56% shares, the 2.6% and -2.3% monthly returns, the 1.2% contrarian result, and the effect on retail trading.
- Added to the abstract: engagement as an outcome, optimistic tweets followed by price reversals, and the model.
- Whether the 2025 full text still reports the dropped figures is not verified. Cite them as figures of the March 2023 version.

## Replication and critique
No retraction notice found (OpenAlex is_retracted false; no Crossref update notice). Neither version is peer reviewed, and no independent replication was found. The authors themselves changed the stated mechanism between versions. That is a reason to treat the association as the finding and both mechanisms as readings of it: neither abstract describes a causal test of homophily or of ranking. Skill labels come from a statistical model, so the group shares depend on its assumptions. Neither abstract says whether returns are net of trading costs. One platform is covered. Opposing evidence: [[chen-2014-stock-opinions-social-media]] found social-media stock opinions predicted returns; [[bradley-2024-wallstreetbets-research]] found forum research informative until 2021; [[dim-2025-social-media-analysts-skill]], a peer-reviewed study of Seeking Alpha writers, found a majority skilled (56%). It has no follower counts, but on its own measure of popularity the link runs the other way. That measure is the average number of comments a writer draws within two days. Writers above the median were more often of the high-skill type than those below it (15.4% against 9.7%; Table 4, Panel B, p. 3094; 5% level, one-sided bootstrap test; publisher PDF opened 2026-12-27). That is an association across the whole sample, on an edited site for long articles. Titles of the citing works listed by OpenAlex (cited_by_count 38; 37 returned by the cites filter, 2026-12-14) showed no critique or reanalysis.

## What it changes in the map
It gives the core association for finfluencers: on one platform, accounts with no skill or negative skill have larger audiences than skilled ones. Both versions report this, so the association can be cited from either. It is a result from one platform: on Seeking Alpha popularity went with skill, not against it ([[dim-2025-social-media-analysts-skill]]). Do not state it for social media in general. The cause is open. The 2023 version points to homophily, which [[cookson-2023-echo-chambers]] measures directly as selective following on StockTwits; the 2025 version points to engagement-first ranking, the subject of [[engagement-ranking]]. A card may name both as candidate causes, attributed to their versions, and must not call either one the paper's settled mechanism. The optimistic tweets followed by price reversals in the 2025 version bear on the price-pressure-then-reversal step. The group shares, the returns and the contrarian figure must be labelled as March 2023 figures. Descriptive; the contrarian result is not advice.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[finfluencers]]`; frontier: `[[frontier-retail-investors-and-social-finance]]`, `[[hypothesis-finfluencer-audience-ignores-accuracy]]`, `[[hypothesis-forum-fame-dilutes-signal]]`, `[[review]]`; other notes: `[[bradley-2024-wallstreetbets-research]]`, `[[chen-2014-stock-opinions-social-media]]`, `[[cookson-2023-echo-chambers]]`, `[[dim-2025-social-media-analysts-skill]]`.
