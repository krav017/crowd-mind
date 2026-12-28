---
id: milli-2025-engagement-divisive-content
type: source-note
title: "Engagement, user satisfaction, and the amplification of divisive content on social media"
authors: ["Milli, Smitha", "Carroll, Micah", "Wang, Yike", "Pandey, Sashrika", "Zhao, Sebastian", "Dragan, Anca D."]
year: 2025
venue: "PNAS Nexus"
doi_or_url: 10.1093/pnasnexus/pgaf062
verified: true
verified_via: https://api.openalex.org/works/doi:10.1093/pnasnexus/pgaf062
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-14
redteam_round2:
  date: 2026-12-14
  verdict: minor
  auditor: skeptic
  scope: "gate 5 red-team round 2, part B, from scratch"
  checked:
    - "Crossref (PNAS Nexus 4(3), pgaf062, 27 February 2025, six authors; no update-to or updated-by) and OpenAlex (verified_via; is_retracted false; arXiv 2305.16941) re-opened. Every claim checked against the abstract: preregistered audit against a reverse-chronological baseline; emotional, out-group-hostile content amplified; users say it makes them feel worse about the out-group; the political tweets chosen are not the ones users prefer; stated-preference ranking cuts angry, partisan and hostile content but may reinforce pro-attitudinal content. All supported."
    - "Full text opened (PMC11894805 through NCBI efetch): n = 806, 11 to 27 February 2023, CloudResearch Connect, Chrome extension, 10 plus 10 tweets; stated-preference ranking exploratory; sample younger and more Democratic than 2020 ANES Twitter users. evidence_type primary-study is right (one audit period, 806 people)."
    - "Critique search: OpenAlex citing works with comment, critique, reply and replication in the title (one theory essay, no critique of this paper); Crossref title search (no comment or correction). Linked notes piccardi-2025, guess-2023 and rathje-2021 say what the note claims. No 7-word run with the abstract or full text."
  fixes:
    - "Thesis said the ranking pushed up hostile posts 'that users themselves did not prefer'; the abstract's preference result is about the political tweets the algorithm chose. Separated the two findings."
    - "Method: replaced 'number of participants not verified' with the sample, dates and design read in the full text; labelled the stated-preference ranking exploratory in Key findings; added the sample limits from the Discussion."
redteam_round3:
  date: 2026-12-14
  verdict: minor
  auditor: skeptic
  scope: "gate 5 red-team round 3, part A (seed 20261219), from scratch"
  checked:
    - "Crossref (PNAS Nexus 4(3), pgaf062, 27 February 2025, six authors; no update-to, updated-by or relation) and OpenAlex (verified_via; is_retracted false; 500 citing works) re-opened. arXiv API: 2305.16941, latest version v6 of 7 December 2024, before the journal version, so no later revision. Every Thesis, Method and Key findings claim checked against the abstract and the PMC full text (efetch PMC11894805): 806 users, 11 to 27 February 2023, CloudResearch Connect, Chrome, 10 plus 10 tweets, exploratory stated-preference re-ranking of about 20 tweets, ANES comparison 53% against 33% and 56% against 43%. All supported."
    - "Critique search: OpenAlex cites:W4408138635 with comment, reply, critique, replication and response in the title (no critique of this paper); Crossref bibliographic search for a comment or reply (none); PubMed 40070432 carries no CommentsCorrections entry. Linked notes piccardi-2025, guess-2023 and rathje-2021 say what this note claims of them."
  fixes:
    - "Method and Replication said 'one-time audit' and '20 tweets per person'. The Results split the period into four waves and let a person take part once per wave. Reworded to one audit period, with snapshots per session."
    - "The round 2 block shared a 7-word run with the abstract, in its sentence on preferred political tweets; reworded. Body text has no 7-word run with the abstract or full text."
---
## Thesis
Ranking by engagement follows what users click and share, not what they say they want. The authors show that on Twitter this ranking pushed up emotional, out-group-hostile posts, and that users did not prefer the political posts it chose.

## Method
A preregistered audit in volume 4, issue 3, article pgaf062. Each participant's engagement-ranked timeline was compared with a reverse-chronological baseline. Participants rated the tweets. The authors also simulated a ranking built on stated preferences. Abstract read on OpenAlex. Full text opened by the skeptic on 2026-12-14 through NCBI efetch (https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11894805, PMC11894805). From its Results: 806 US Twitter users, recruited on CloudResearch Connect from 11 to 27 February 2023, installed a Chrome extension that collected the first 10 tweets of their engagement-ranked timeline and the 10 latest tweets from accounts they follow. The stated-preference ranking is an exploratory re-ranking of the roughly 20 tweets each user rated, not a live feed (Results, Ranking by stated preferences). The study period was split into four waves (11-14, 16-19, 21-23 and 25-27 February), and a participant could take part once in each wave, so one person could give up to four snapshots; Table S1, not opened, gives the distribution (Results, footnote to the study dates). One audit period with 806 people is filed as a primary study.

## Key findings
- The engagement algorithm amplified emotionally charged content hostile to the out-group.
- Users said that content made them feel worse about the other political side.
- Users did not prefer the political tweets that the algorithm chose.
- In the exploratory re-ranking, ranking by stated preference cut angry, partisan and hostile content, but may raise content that agrees with the user.

## Replication and critique
- No retraction on the OpenAlex record.
- The brief dated this work 2023; the journal record is 2025.
- A different team and method reached a compatible result for X: [[piccardi-2025-feed-reranking]].
- The Meta 2020 experiments found that removing algorithmic ranking did not change attitudes over three months: [[guess-2023-feed-algorithms]]. Amplified exposure and changed attitudes are different outcomes.
- The audit covers one platform at one period: snapshots of 20 tweets per session, up to one session per wave, in February 2023.
- Sample (Discussion): Chrome users on a crowd-work site; younger and more Democratic than Twitter users in the 2020 ANES (53% against 33% aged 18 to 34; 56% against 43% Democrat).

## What it changes in the map
It links ranking to group identity directly: what engagement ranking selects for is out-group hostility, the content that [[rathje-2021-outgroup-animosity]] found most shared. It supports the first half of the identity-first claim, that feeds select on identity signals. It does not show that users end up sorted into groups.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[affective-polarization]]`, `[[digital-emotion-contagion]]`, `[[engagement-ranking]]`, `[[virality-drivers]]`; claims: `[[algorithms-drive-polarization]]`, `[[identity-first-sorting-by-feeds]]`, `[[moral-outgroup-content-spreads-further]]`, `[[time-ordered-feed-leaves-affective-polarization-unchanged]]`, `[[us-elite-outparty-posts-draw-more-engagement]]`; frontier: `[[frontier-feeds-and-polarization]]`, `[[hypothesis-hostile-content-dose]]`, `[[hypothesis-hostility-edge-from-ranking]]`, `[[review]]`; mind: `[[04-rival-explanations]]`; methods: `[[computational-social-science]]`; other notes: `[[bandy-2023-marginally-abusive-exposure]]`, `[[brady-2023-algorithm-mediated-social-learning]]`, `[[brady-2026-redesigning-algorithms-norms]]`, `[[covington-2016-youtube-recommendations]]`, `[[huszar-2022-algorithmic-amplification-politics]]`, `[[kasper-2025-ingroup-outgroup-sharing]]`, `[[kleinberg-2023-inconsistent-preferences-engagement]]`, `[[rathje-2021-outgroup-animosity]]`, `[[stray-2026-prosocial-ranking-challenge]]`.

Algorithmic amplification; out-group animosity; engagement ranking; identity-first sorting.
