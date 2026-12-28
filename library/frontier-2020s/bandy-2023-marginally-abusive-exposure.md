---
id: bandy-2023-marginally-abusive-exposure
type: source-note
title: "Exposure to Marginally Abusive Content on Twitter"
authors: ["Bandy, Jack", "Lazovich, Tomo"]
year: 2023
venue: "Proceedings of the International AAAI Conference on Web and Social Media (ICWSM), 17(1), 24-33"
doi_or_url: 10.1609/icwsm.v17i1.22123
verified: true
verified_via: https://api.crossref.org/works/10.1609/icwsm.v17i1.22123
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: twitter-timelines-holdback
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: minor
  date: 2026-12-14
  notes:
    - "Record re-opened at Crossref (title, Bandy and Lazovich, ICWSM 17(1), 24-33) and OpenAlex (is_retracted false, 10 citing works). Full text re-opened at the AAAI OJS PDF and every figure checked at its page: employee footnote p. 24; 65,711 and 56,003 validation sets, 98% accuracy, 75% and 77% flagged as toxic, precision 52% and recall 25%, impression rule 50% for 0.5 s, p. 26; 200 million accounts, 188 billion impressions, 630,000 and 13 million accounts, 842 million and 24 billion impressions, 71% and 87%, 142 or more, Gini 0.88 and 0.94, p. 27; top 1% with 28% and 45%, 6.3%, 0.9% against 0.4%, 0.55% against 0.59%, drop clearest at 10 to 1,000 impressions a day and not significant for light users, medians 95 and 116, p. 28; 15 against 19, p. 29; bots not removed, no demographic analysis, chronological feed does not clearly improve exposure, p. 30."
    - "Fixed in place: the 15 against 19 locator now gives the text page (29) and the Figure 5 caption page (30)."
    - "Independence from huszar-2022 stated correctly (same holdback). Own words; no run of 7 words shared with the abstract. No trading advice."
redteam_round2:
  date: 2026-12-14
  verdict: minor
  auditor: skeptic
  scope: "gate 5 red-team round 2, part B, from scratch"
  checked:
    - "Crossref (https://api.crossref.org/works/10.1609/icwsm.v17i1.22123): title, Bandy and Lazovich, ICWSM 17, pp. 24-33, 2023; no update-to or updated-by; Crossref filter updates: returns 0. OpenAlex: is_retracted false. Bibliographic fields and verified_via correct."
    - "AAAI OJS PDF re-downloaded and every number checked at its page: employee footnote p. 24; 65,711 and 56,003, five annotators, 98%, 75% and 77%, precision 52% and recall 25%, 50% for 0.5 s, p. 26; 200 million and 188 billion, 630,000 and 13 million, 842 million and 24 billion, rare switching, demotion models mainly for out-of-network content, 71%, 87%, 142 or more, Gini 0.88 and 0.94, p. 27; 28% and 45%, 6.3%, 0.9% against 0.4%, 0.55% against 0.59%, larger drop at 10 to 1,000 a day and not significant for light users, medians 95 and 116, about 500, p. 28; 15 against 19, p. 29; no bot control and no demographic analysis, p. 30. All match."
    - "evidence_type primary-study is right (randomized platform holdback, not preregistered). OpenAlex citing works (10) and letter, erratum and retraction filters: no critique, comment or replication."
  fixes:
    - "Method, RQ1 data: 'account with at least one impression on an English' shared a 7-word run with the full text (p. 27); reworded. No 7-word run with the abstract."
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits.", verdict: pass}
librarian_twin_r4: {date: 2026-12-27, changed: "deps line now lists the files that cite the note; body unchanged"}
skeptic_twin_r4: {date: 2026-12-27, checked: "Diff against HEAD: only the deps line and the status fields changed. The line equals a grep of map, ledger, cases, mind, frontier, synthesis, exams, methods and applications for links to the note and its slug in source lists; two more frontier files name it only in change records, as not cited. OpenAlex record opened: title, authors, volume and pages match, not retracted. Findings not re-read; no finding changed.", verdict: pass}
---
## Thesis

Insults and targeted cursing that break no platform rule ("marginally abusive" content) reach Twitter users very unevenly. Ranking the home timeline by algorithm lowers the share of such posts in what a user sees, but it also makes users see more posts overall. The net result is more such posts seen per account, not fewer.

## Method

- Record confirmed at Crossref (title, two authors, ICWSM volume 17, issue 1, pages 24-33, AAAI). OpenAlex record W4380363214 (https://api.openalex.org/works/doi:10.1609/icwsm.v17i1.22123) gives the same record, `is_retracted: false`, diamond open access. Full text opened at the AAAI OJS PDF (https://ojs.aaai.org/index.php/ICWSM/article/download/22123/21902).
- Both authors did the work while employed by Twitter (title-page footnote, p. 24). The data are internal Twitter impression logs.
- An impression counts when at least half of a tweet is on screen for at least 0.5 seconds (Methods, Data, p. 26).
- Classifier: a BERT model fine-tuned on human-labelled tweets, the same model used in an earlier Twitter prompt-before-posting study (Methods, p. 26). Only English-language tweets are scored. Categories include calls to cost someone their job, targeted cursing, and claims of mental or moral inferiority (Table 1, p. 26).
- Classifier validation on a disjoint set of 56,003 tweets from February 2022, each labelled by five annotators: 98% overall accuracy, but precision 52% and recall 25% (Methods, p. 26). On a 65,711-tweet November 2021 subset, 75% of flagged tweets were called toxic by at least one annotator (p. 26).
- RQ1 data (descriptive): all accounts that registered one or more impressions of English tweets in November 2021: 188 billion impressions spread over more than 200 million accounts (Table 2 and Data, pp. 26-27).
- RQ2 data (experimental): Twitter's long-running "timelines quality holdback". A random set of accounts is kept on a reverse-chronological feed. In November 2021 this held 630,000 reverse-chronological accounts (842 million impressions) and 13 million ranked accounts (24 billion impressions) (Table 2 and Data, p. 27). This is the same experiment used by [[huszar-2022-algorithmic-amplification-politics]].
- The reverse-chronological arm sees only followed accounts and their retweets. The ranked arm adds out-of-network "recommended" tweets and includes some models meant to demote marginal content, mainly from out-of-network accounts (Data, p. 27). Randomization is per account, and ranked users may switch to chronological, which the authors say is rare (p. 27).
- Metrics: marginal impression rate (marginal English impressions divided by all English impressions), volume, Gini coefficient and top 1% share. Confidence intervals by bootstrap, 1,000 iterations, 99% level (Metrics, p. 27; figure captions, pp. 28-29).

## Key findings

Concentration (RQ1, pp. 27-28):
- 71% of accounts saw no marginally abusive tweet in the month and 87% saw fewer than five. The 99th percentile saw 142 or more.
- Gini coefficient 0.88 for all English impressions and 0.94 for marginal impressions. The top 1% of accounts took 28% of all impressions and 45% of marginal impressions (Figure 1).
- At the 99th percentile of rate, about 1 in 16 impressions (6.3%) was marginally abusive.
- Heavier users saw a higher rate, not only a higher volume. Accounts averaging 100-1,000 impressions a day had a mean rate of 0.9%, against 0.4% for accounts under one a day (Figure 2, p. 28).

Ranked versus chronological (RQ2, pp. 28-29):
- Mean marginal impression rate: 0.55% in the ranked arm, 0.59% in the chronological arm. The drop is clearest for accounts with 10-1,000 impressions a day and not significant for light users (Figure 3).
- Ranking raised total activity. Median English impressions for the month: 116 ranked, 95 chronological. The mean gap was roughly 500 impressions per account (Table 4, Figure 4).
- Net volume: about 19 marginally abusive impressions per account per month in the ranked arm, against about 15 in the chronological arm (p. 29; Figure 5 caption, p. 30).
- The authors' reading: a chronological feed does not clearly improve a user's exposure to this content (Discussion, p. 30).

## Replication and critique

- No retraction. OpenAlex `is_retracted: false` on 2026-12-13.
- No direct replication found. OpenAlex listed 10 citing works on 2026-12-13; screened by title, none is a comment, reply or replication. Citers include [[milli-2025-engagement-divisive-content]] (a different data source and design).
- Limits the authors state (Limitations, pp. 29-30): low recall (25%) means much abusive content is missed, and low precision (52%) means many flagged tweets are false positives. Only English text is scored, so users who read other languages are measured partly. Bots are not removed. The ranked arm bundles many models, so no single ranking component is isolated. No demographic breakdown.
- Design limits worth stating for crowd claims: one month only (November 2021); the arms are very unequal in size (630,000 versus 13 million); the study measures exposure, not posting, engagement with hostile posts, or harm. Authors were platform employees analysing platform data that outside teams cannot re-run.
- Independence: shares the holdback experiment and platform data with [[huszar-2022-algorithmic-amplification-politics]]. It should not count as an independent replication of any result that rests on that experiment.

## What it changes in the map

- It is a randomized, platform-scale test of ranked versus chronological feeds on hostile exposure. It cuts against the simple story that ranking raises the share of hostile content: here the per-impression share fell slightly.
- It also shows that ranking raises total consumption, and that this volume effect can outweigh a lower rate. Any claim about "more hostility from ranking" must say whether it means rate or volume.
- Exposure to hostile content is heavily concentrated in the most active accounts. This fits a vocal, highly exposed minority, though the paper measures exposure, not who posts.
- It does not test whether ranking rewards attack posts over praise posts with engagement. That claim remains untested in this source.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[engagement-ranking]]`; claims: `[[algorithms-drive-polarization]]`, `[[us-elite-outparty-posts-draw-more-engagement]]`; frontier: `[[frontier-feeds-and-polarization]]`, `[[hypothesis-hostility-edge-from-ranking]]`, `[[hypothesis-network-level-feed-effects]]`, `[[review]]`.
