---
id: jaidka-2026-elite-effect
type: source-note
title: "The Elite Effect: Blocking Political Leaders on X Decreases Misinformation Susceptibility and Low-credibility Content Sharing"
authors: ["Jaidka, Kokil", "Lelkes, Yphtach", "Mukerjee, Subhayan", "Aneja, Harshit"]
year: 2026
venue: "Research Square preprint (Social Sciences), version 1, posted 19 June 2026"
doi_or_url: 10.21203/rs.3.rs-9347980/v1
verified: true
verified_via: https://api.openalex.org/works/doi:10.21203/rs.3.rs-9347980/v1
verified_on: 2026-12-14
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group:
status: draft
author_agent: librarian
reviewer_agent:
last_checked: 2026-12-14
---
## Thesis
Hiding political leaders from people's X timelines, without touching whom they follow, cut how much low-credibility and partisan material they saw and passed on. Over about a month, it also made them better at telling true political claims from false ones. The authors read this as evidence that elite visibility is a lever platforms could pull.

## Method
Records and texts opened on 2026-12-14:
- OpenAlex, https://api.openalex.org/works/doi:10.21203/rs.3.rs-9347980/v1 (W7165199207): title, four authors, preprint, posted 2026-06-19, not retracted, abstract.
- Crossref, https://api.crossref.org/works/10.21203/rs.3.rs-9347980/v1: same title, authors and date; type posted-content, subtype preprint.
- Full text, https://www.researchsquare.com/article/rs-9347980/latest.pdf (20 pages, CC BY 4.0).
- Supplementary file TwillyEchoChamberEffectssupp.pdf, https://assets-eu.researchsquare.com/files/rs-9347980/v1/2dfa90e013cec0ad101b19a1.pdf.
- OSF registration, https://api.osf.io/v2/registrations/pn8f4/ (registered 18 September 2024).

Design, as read in the main text (Fig. 1; Methods 4.1 to 4.5) and the supplement (Appendix B; Appendix E; K.5):
- Field experiment on X with a custom phone client, Twilly, that filtered the live timeline on the device. Follow lists were left alone.
- Three arms. Control saw an unfiltered feed. Elite Blocking hid posts written by a list of political elite accounts. Elite Scrubbing also hid posts that mentioned those elites. The second arm contains the first, so the two breadths are nested.
- US citizens who were active X users, recruited through CloudResearch between 18 September and 17 or 18 November 2024 (the main text and the supplement give different end days). The baseline survey was completed by 1,214 people (416 control, 406 blocking, 392 scrubbing; Fig. 1). Fig. 1 and the supplement give 1,140 who installed the app; one Methods sentence says 1,214. Of 689 people with at least 7 active days who were invited back, 648 finished the endline survey after about four weeks (227, 213 and 204 by arm).
- The sample was young and left-leaning: 52.0% were aged 18 to 34, and 64.7% placed themselves left of centre (Methods 4.1, Table 1).
- Outcomes: shares of low-credibility and partisan posts that people viewed, liked, reshared or clicked, from app logs. Survey measures before and after: knowledge of recent national and international events, susceptibility to text and image-based misinformation, confidence in those judgments, and secondary attitudes (affective polarization, trust, interest, news avoidance).
- Assignment was not simultaneous across arms. The first recruitment phase randomized people between control and a fourth arm that this paper does not analyse. Later phases randomized new recruits between the two elite arms. So most control participants started before the 5 November 2024 election and the treated participants mostly after (Methods 4.2; supplement K.5).
- Preregistration: OSF pn8f4. The paper dates a first registration to 2022, with an update in September 2024; the OSF record opened here is dated 18 September 2024 and notes a pilot two years earlier.

## Key findings
Numbers as read in the full text, Results 2.2 and 2.3. Effects compare each arm with control.
- Exposure: the share of viewed posts from low-credibility sources fell by 5.92 percentage points under Blocking and 5.75 under Scrubbing. The share of viewed partisan posts fell by about 14 points in both arms (13.68 and 14.02).
- Resharing: the share of reshared low-credibility posts fell by 6.79 points under Blocking (p = .002); the 3.44-point fall under Scrubbing was not significant (p = .122). The share of reshared partisan posts fell by about 20 points in both arms. Liking hardly changed.
- Feed volume: daily posts seen fell, for left-leaning users from 586 to 433 (Blocking) and 350 (Scrubbing), while the political share of the feed stayed near 6.8% (Results 2.1).
- Beliefs: knowledge of international events rose by 0.48 SD (Blocking) and 0.32 SD (Scrubbing); national events by 0.28 and 0.24 SD. Susceptibility to political rumours fell by about 0.42 SD in both arms, and to image-based misinformation by about 0.66 to 0.68 SD.
- Secondary outcomes, including affective polarization, institutional trust and media trust, showed no significant change (Results 2.4).
- Scrubbing removed far more posts than Blocking (a median of 918 against 58 political posts filtered per person; Methods 4.2). It cut low-credibility posts from followed accounts by 3.2 points more (Results 2.1), but its point estimates for beliefs were no larger than Blocking's, and its effect on resharing low-credibility posts was smaller.

## Replication and critique
- Retraction and versions: OpenAlex shows no retraction. Crossref returns 404 for version 2 and version 3 of this DOI, so version 1 is the only one found. An OpenAlex title search found no journal version. Checked 2026-12-14.
- Citing works: OpenAlex cites:W7165199207 returned 0 works on 2026-12-14. No replication or critique exists yet in that index.
- Timing confound, stated by the authors: control and treated participants were not recruited at the same time, and the US election fell between them. In supplement K.5 they run four checks. Adding calendar-week fixed effects keeps the misinformation effects significant but makes them larger and much less precise (for example, rumours about -1.32 SD with a confidence interval about 1.5 SD wide), and the national-knowledge effects lose significance. A treatment-by-start-day interaction is significant for political rumours (Table K31). The design is closer to two randomized cohorts compared across time than to one three-arm randomized trial.
- Selection into the endline: only people with at least 7 active days were invited back. The supplement reports similar endline attrition across arms (48.1%, 48.4% and 49.8%), but staying in depends on use after treatment.
- Registration versus paper, as read on OSF: the registration plans four conditions (no political keywords, elites blocked, hidden metrics, control) with block randomization, a target of 1,200 compliant finishers, and standard errors clustered by phase. It lists affective polarization first among many research questions and does not single out knowledge and misinformation as primary, while the paper does. The supplement (Appendix B) explains the early stop: attrition near 50%, the end of the election, and a sample target set for four arms. Whether Elite Scrubbing matches the registered keyword arm was not settled by what was read.
- Scale and setting: one platform, one month, a US election season, mostly left-leaning young users, and survey knowledge items written by the team.

## What it changes in the map
It is a direct field test of the top-down account of misinformation: a few prominent accounts drive much of what people see and share. Removing them, not reranking the whole feed, moved exposure, resharing and stated beliefs. It sits beside [[piccardi-2025-feed-reranking]] and [[gauthier-2026-x-feed-algorithm]], which change feeds by other means, and fits observational work on concentrated supply such as [[grinberg-2019-fake-news-twitter]]. Given the timing confound and a single preprint, it should be read as suggestive, not settled.

## Cards that depend on it
None yet. Candidate uses: cards on elite cues and misinformation supply, feed-level interventions, and the frontier theme on misinformation and correction.
