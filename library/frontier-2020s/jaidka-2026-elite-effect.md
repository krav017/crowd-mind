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
status: verified
author_agent: librarian
reviewer_agent: skeptic
skeptic_twin_r5: {date: 2026-12-27, checked: "git diff HEAD: deps line only; the old text said none, and the six citing files now listed equal a fresh grep of the nine folders. Critique section read; its absence lines are dated index searches and no held note answers them. wording_check offline: 0 prose hits.", verdict: pass}
last_checked: 2026-12-27
review:
  verdict: minor
  date: 2026-12-14
  auditor: skeptic
  scope: "gate 5 round 4, new note, checked from scratch against the full text, supplement and OSF record"
  checks:
    - "OpenAlex https://api.openalex.org/works/doi:10.21203/rs.3.rs-9347980/v1 (W7165199207) and Crossref re-opened: title, four authors, posted-content preprint, 2026-06-19, is_retracted false. Crossref v2 and v3 return 404. OpenAlex cites:W7165199207 returns 0."
    - "Full text https://www.researchsquare.com/article/rs-9347980/latest.pdf re-opened (20 pages, CC BY 4.0). N checked: Fig. 1 gives 1,214 baseline (416, 406, 392), 1,140 installed, 648 endline; Methods 4.1 gives 1,214 installed in one sentence; 689 invited with at least 7 active days, 648 completed (Methods 4.1). Supplement Appendix B and Table E5 give 1,140 installed. Age 52.0% 18 to 34 and 64.7% left of centre match Methods 4.1 and Table 1."
    - "Effect sizes checked against Results 2.1 to 2.4: 5.92 and 5.75 pp viewed low-credibility; 13.68 and 14.02 pp viewed partisan; 6.79 pp (p = .002) and 3.44 pp (p = .122) reshared low-credibility; about 20 pp reshared partisan (20.36, 20.33); liking not significant; 586 to 433 and 350 posts a day; 0.479 and 0.324 SD international, 0.282 and 0.239 SD national; 0.416 and 0.423 SD rumours; 0.655 and 0.679 SD image-based; secondary outcomes null. Median 58 against 918 posts filtered (Methods 4.2); 3.2 pp scrubbing difference (Results 2.1). All match."
    - "Four reasons for primary-study, each at an opened location: timing confound (Methods 4.2; supplement K.5, which says the election fell in the treatment window of later recruits but not of most controls; Tables K30 and K31); 7-active-days endline rule (Methods 4.1; Table E5); divergence from registration (OSF https://api.osf.io/v2/registrations/pn8f4/, registered 2024-09-18: four arms, block randomization, 1,200 compliant finishers, weekly-use compliance, phase-clustered standard errors, affective-polarization title); early stopping (supplement Appendix B: attrition near 50%, election end, target set for four arms)."
    - "K.5 numbers checked: calendar-week FE rumours -1.32 SD, 95% CI -2.05 to -0.58; national knowledge p = .172 and .185. Attrition 48.1%, 48.4%, 49.8% (Appendix E.5)."
    - "No 7-word run shared with the abstract or the main text (the only hit is the DOI string). evidence_type primary-study justified by the four reasons."
  fixes:
    - "Method: 'treated participants mostly after' the election was not what K.5 says; reworded to K.5's statement that the election fell inside the later recruits' window but not most controls'."
    - "Method: Fig. 1 arm counts at endline sum to 644, not 648; Table E5 gives different arm counts and more Blocking installs than baseline respondents. Added as a source inconsistency."
    - "Key findings: political share 'near 6.8%' corrected to 6.35% to 6.79%."
    - "Key findings: 'point estimates for beliefs were no larger than Blocking's' was wrong for the three misinformation outcomes, where Scrubbing's estimates are slightly larger; corrected with the numbers."
    - "Replication and critique, recheck after the cross-file pass: the timing-confound line said the election 'fell between' control and treated recruits; reworded to match supplement K.5 and the Method bullet (inside the later recruits' treatment window, not most controls')."
    - "Replication and critique: joint interaction test p = .060 added; the registration comparison corrected (app usage, not affective polarization, is the first research question; the affective-polarization emphasis is in the title and aim) and the weekly-use compliance rule added; the four reasons for primary-study now stated in the note."
librarian_twin_r5: {date: 2026-12-27, changed: "deps line lists the citing files; body unchanged"}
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
- US citizens who were active X users, recruited through CloudResearch between 18 September and 17 or 18 November 2024 (the main text and the supplement give different end days). The baseline survey was completed by 1,214 people (416 control, 406 blocking, 392 scrubbing; Fig. 1). Fig. 1 and the supplement give 1,140 who installed the app; one Methods sentence says 1,214. Of 689 people with at least 7 active days who were invited back, 648 finished the endline survey after about four weeks (Methods 4.1). The arm counts do not reconcile across the source: Fig. 1 gives 227, 213 and 204, which sum to 644 (the K.5 tables use an intent-to-treat N of 644); supplement Table E5 gives 227, 210 and 198 under a total of 648, and its install counts (327, 414, 399) put more installs than baseline respondents in the Blocking arm (414 against 406).
- The sample was young and left-leaning: 52.0% were aged 18 to 34, and 64.7% placed themselves left of centre (Methods 4.1, Table 1).
- Outcomes: shares of low-credibility and partisan posts that people viewed, liked, reshared or clicked, from app logs. Survey measures before and after: knowledge of recent national and international events, susceptibility to text and image-based misinformation, confidence in those judgments, and secondary attitudes (affective polarization, trust, interest, news avoidance).
- Assignment was not simultaneous across arms. The first recruitment phase randomized people between control and a fourth arm that this paper does not analyse. Later phases randomized new recruits between the two elite arms. So the 5 November 2024 election fell inside the treatment window of the later-recruited treated participants but not of most control participants (Methods 4.2; supplement K.5).
- Preregistration: OSF pn8f4. The paper dates a first registration to 2022, with an update in September 2024; the OSF record opened here is dated 18 September 2024 and notes a pilot two years earlier.

## Key findings
Numbers as read in the full text, Results 2.2 and 2.3. Effects compare each arm with control.
- Exposure: the share of viewed posts from low-credibility sources fell by 5.92 percentage points under Blocking and 5.75 under Scrubbing. The share of viewed partisan posts fell by about 14 points in both arms (13.68 and 14.02).
- Resharing: the share of reshared low-credibility posts fell by 6.79 points under Blocking (p = .002); the 3.44-point fall under Scrubbing was not significant (p = .122). The share of reshared partisan posts fell by about 20 points in both arms. Liking hardly changed.
- Feed volume: daily posts seen fell, for left-leaning users from 586 to 433 (Blocking) and 350 (Scrubbing), while the political share of the feed stayed between 6.4% and 6.8% (6.79%, 6.79% and 6.35%; Results 2.1).
- Beliefs: knowledge of international events rose by 0.48 SD (Blocking) and 0.32 SD (Scrubbing); national events by 0.28 and 0.24 SD. Susceptibility to political rumours fell by about 0.42 SD in both arms, and to image-based misinformation by about 0.66 to 0.68 SD.
- Secondary outcomes, including affective polarization, institutional trust and media trust, showed no significant change (Results 2.4).
- Scrubbing removed far more posts than Blocking (a median of 918 against 58 political posts filtered per person; Methods 4.2). It cut low-credibility posts from followed accounts by 3.2 points more (Results 2.1), but its belief effects were about the same as Blocking's: smaller for both knowledge measures (international 0.32 against 0.48 SD; national 0.24 against 0.28), slightly larger for rumours, image-based misinformation and confidence (Results 2.3). Its effect on resharing low-credibility posts was smaller.

## Replication and critique
- Retraction and versions: OpenAlex shows no retraction. Crossref returns 404 for version 2 and version 3 of this DOI, so version 1 is the only one found. An OpenAlex title search found no journal version. Checked 2026-12-14.
- Citing works: OpenAlex cites:W7165199207 returned 0 works on 2026-12-14. No replication or critique exists yet in that index.
- Timing confound, stated by the authors: control and treated participants were not recruited at the same time, so the 5 November 2024 election fell inside the treatment window of the later-recruited treated participants but not of most control participants (Methods 4.2; supplement K.5). In supplement K.5 they run four checks. Adding calendar-week fixed effects keeps the misinformation effects significant but makes them larger and much less precise (for example, rumours about -1.32 SD with a confidence interval about 1.5 SD wide), and the national-knowledge effects lose significance. A treatment-by-start-day interaction is significant for political rumours in each arm (Table K31), though the joint test is p = .060 in the intent-to-treat sample. The design is closer to two randomized cohorts compared across time than to one three-arm randomized trial.
- Selection into the endline: only people with at least 7 active days were invited back. The supplement reports similar endline attrition across arms (48.1%, 48.4% and 49.8%), but staying in depends on use after treatment.
- Registration versus paper, as read on OSF: the registration plans four conditions (no political keywords, elites blocked, hidden metrics, control) with block randomization, a target of 1,200 compliant finishers, and standard errors clustered by phase. Its title and stated aim centre on affective polarization; knowledge and misinformation are one block among six research-question blocks and are not named primary, while the paper names them primary. It defines compliance as using the app at least once a week, while the paper invited to the endline only people with at least 7 active days. The supplement (Appendix B) explains the early stop: attrition near 50%, the end of the election, and a sample target set for four arms. Whether Elite Scrubbing matches the registered keyword arm was not settled by what was read.
- Why primary-study and not large-preregistered, although about 1,200 people were preregistered: (1) control and treated arms were recruited at different times around the election (Methods 4.2; supplement K.5); (2) the endline sample was filtered on post-treatment use, at least 7 active days (Methods 4.1; Table E5); (3) the paper diverges from the OSF registration in arms, primary outcomes and compliance rule (OSF pn8f4); (4) recruitment stopped before the registered target of 1,200 compliant finishers (supplement Appendix B).
- Scale and setting: one platform, one month, a US election season, mostly left-leaning young users, and survey knowledge items written by the team.

## What it changes in the map
It is a direct field test of the top-down account of misinformation: a few prominent accounts drive much of what people see and share. Removing them, not reranking the whole feed, moved exposure, resharing and stated beliefs. It sits beside [[piccardi-2025-feed-reranking]] and [[gauthier-2026-x-feed-algorithm]], which change feeds by other means, and fits observational work on concentrated supply such as [[grinberg-2019-fake-news-twitter]]. Given the timing confound and a single preprint, it should be read as suggestive, not settled.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[affective-polarization]]`; claims: `[[algorithms-drive-polarization]]`; frontier: `[[frontier-feeds-and-polarization]]`, `[[frontier-misinformation-and-correction]]`, `[[hypothesis-hostile-content-dose]]`, `[[hypothesis-network-level-feed-effects]]`, `[[hypothesis-superspreader-supply-substitution]]`, `[[review]]`; methods: `[[computational-social-science]]`; synthesis: `[[unified-model]]`; other notes: `[[stray-2026-prosocial-ranking-challenge]]`.
