---
id: ibrahim-2026-tiktok-partisan-skew
type: source-note
title: "Systematic partisan content skews in TikTok during the 2024 US elections"
authors: ["Ibrahim, Hazem", "Jang, HyunSeok Daniel", "Aldahoul, Nouar", "Kaufman, Aaron R.", "Rahwan, Talal", "Zaki, Yasir"]
year: 2026
venue: "Nature, 654(8120), 1004-1011"
doi_or_url: 10.1038/s41586-026-10447-1
verified: true
verified_via: https://api.crossref.org/works/10.1038/s41586-026-10447-1
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-26
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Record re-fetched at Crossref (6 authors, Nature 654(8120) 1004-1011, online 6 May 2026, print 25 June 2026, CC BY 4.0, no update notice) and OpenAlex (W7160402440, is_retracted false). Abstract matches: 323 audits, over 280,000 recommendations, 27 weeks, about 11.5% and 7.5%, high-reach Republican channels, topic list."
    - "Full text re-opened at PMC13293873. Checked at location: 21 accounts a week, seven conditions, Neutral only in Georgia, 30 April to 4 November 2024, AsPredicted preregistration, 323 runs, 284,093 (176,252 unique) (Experimental setup); 1 day conditioning and 6 days recommendations, up to 400 and 1,200 videos (Main); 40,264 transcripts, 22.8% and 26.2%, majority vote of three LLMs (Measuring political content); 11.8% in Results against 11.5% in abstract and Discussion; 48 counterfactual models (Political recommendation rates); tone (Discussion); 8 of 12 Democratic seeds from office holders, ages 22 to 24, bot detection after 11 November (Limitations)."
    - "Retraction and comment search: 48 citing works in OpenAlex screened by title; one related audit, no comment or failed replication."
    - "Close wording: the only 7-word run shared with the full text is a list of three state names."
librarian_wording_r6:
  date: 2026-12-19
  agent: librarian
  changed:
    - before: "(old wording removed 2026-12-20; see git history)"
      after: "Democratic-seeded bots got more cross-partisan content, by about 7.5%, mostly anti-Democratic."
review_wording_r6:
  date: 2026-12-19
  agent: skeptic
  verdict: pass
  checked: "Rewording only; meaning, numbers and links unchanged against the diff."
  run_check: "OpenAlex abstract re-fetched by DOI; no run of 7 or more tokens in the body is shared with it."
librarian_wording_p8: {date: 2026-12-20, runs: 3, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read by the skeptic; rewording only: every changed sentence and record line compared with the old one; numbers, units, names, dates, direction, comparison group and hedges unchanged; numbers also compared by script", verdict: pass, signature: "signature written 2026-12-27 by the orchestrator on the owner's approval, from the skeptic's verdict recorded in commit 4dd8e51; note unchanged since"}
---
## Thesis
On TikTok's For You feed during the 2024 US campaign, bot accounts trained on Republican videos were fed more same-side content than bots trained on Democratic videos, and the Democratic bots were fed more opposing content, mostly attacks on Democrats. Engagement metrics that the authors could observe do not explain the gap.

## Method
Record opened at Crossref (https://api.crossref.org/works/10.1038/s41586-026-10447-1): six authors, Nature volume 654 issue 8120, pages 1004-1011, published 6 May 2026, no update or retraction notice. OpenAlex (https://api.openalex.org/works/doi:10.1038/s41586-026-10447-1, W7160402440) agrees, is_retracted false, open access. Abstract read on both. Full text read in PubMed Central, PMC13293873, fetched through NCBI efetch (https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13293873) on 2026-12-13.

Design (full text, section Experimental setup). A sock-puppet audit. Each week from 30 April to 4 November 2024 the team opened 21 new TikTok accounts in seven conditions: Democratic, Republican or no seeding, crossed with one of three locations (New York, Texas, Georgia; unseeded accounts in Georgia only). A run lasted one week: one day in which the bot watched up to 400 party-aligned seed videos, then six days of watching up to 1,200 For You recommendations. Videos were coded for political content and stance by majority vote of three large language models, using English transcripts. The study was preregistered on AsPredicted before analysis.

## Key findings
- Scale (Experimental setup): 323 successful runs over 27 weeks; 284,093 recommended videos watched (176,252 unique). 40,264 videos had transcripts, which covered 22.8% of the unique videos and 26.2% of all recommendations (section Measuring political content).
- Asymmetry (abstract and Discussion): Republican-seeded bots received about 11.5% more same-side content than their Democratic-seeded counterparts; Democratic-seeded bots got more cross-partisan content, by about 7.5%, mostly anti-Democratic. The Results section (Political recommendation rates, text after Fig. 2) states the co-partisan gap as about 11.8% rather than 11.5%; the paper uses both figures.
- Drift (Political recommendation rates): both seeded groups received more same-side content as the campaign went on, and the rise was larger for Republican bots in all three states.
- Engagement checks (Political recommendation rates; Supplementary Note 3 not opened): 48 counterfactual models built only on observable likes, comments, plays and follower counts predicted a smaller Republican skew than observed.
- Tone (Discussion): recommendations held more videos that attack the other side than videos that support the viewer's own side.
- The abstract places the asymmetry mainly in high-reach Republican channels and in certain topics: immigration, crime and foreign policy on the Democratic side, abortion on the Republican side.

## Replication and critique
OpenAlex is_retracted false; Crossref lists no correction. No formal comment or failed replication was found (OpenAlex search of citing works, queries "comment", "critique" and "audit", 2026-12-13). Related audits found there, not opened: an arXiv preprint on differential visibility of political content on TikTok (arXiv 2607.17356) and an ICWSM 2026 paper on personalisation in TikTok comment sections.

Limits stated by the authors (section Limitations). Bots are not people and cannot reproduce private engagement signals. Coding relies on English transcripts and LLM stance labels, missing visual cues and non-English content. Each bot is a new account aged 22 to 24, so results describe the first week of a user's life on the app, not long-term feeds. Seed sources differed: eight of the 12 Democratic seed accounts belonged to office holders, while Republican seeds leaned to independent creators, which could itself drive the gap. The design cannot separate platform rules from patterns learned from real user behaviour. TikTok stepped up bot detection after 11 November, ending collection. The study measures exposure, not attitudes or votes.

## What it changes in the map
It is the strongest test in the library of a recommendation-only feed, where self-selection is small. It shows that such a feed can deliver unequal partisan exposure to accounts given matched training. It does not show any effect on beliefs or behaviour. It fills part of the short-video gap noted in [[frontier-feeds-and-polarization]] and contrasts with the Facebook and Instagram experiments where user choice dominated, such as [[guess-2023-feed-algorithms]].

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[engagement-ranking]]`; claims: `[[identity-first-sorting-by-feeds]]`; frontier: `[[frontier-feeds-and-polarization]]`, `[[review]]`; methods: `[[computational-social-science]]`; other notes: `[[haroon-2023-youtube-audit]]`.

Earlier plan: Candidates: [[engagement-ranking]], [[echo-chambers]].
