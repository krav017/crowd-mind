---
id: stray-2026-prosocial-ranking-challenge
type: source-note
title: "The Prosocial Ranking Challenge: Reducing Polarization on Social Media without Sacrificing Engagement"
authors: ["Stray, Jonathan", "Baker, Ian", "Beknazar-Yuzbashev, George", "Budak, Ceren", "Kamin, Julia", "Rutherford, Kylan", "Stalinski, Mateusz", "Acosta, Tin", "Bail, Chris", "Bernstein, Michael", "Brandt, Mark", "Bruckman, Amy", "Chhabra, Anshuman", "De, Soham", "Duskin, Kayla", "Fish, Sara", "Goldberg, Beth", "Guess, Andy", "Hadfield-Menell, Dylan", "Haroon, Muhammed", "Hossain, Safwan", "Inzlicht, Michael", "Jain, Gauri", "Jalan, Zaria", "Jiang, Yanchen", "Landry, Alexander P.", "Lelkes, Yph", "Lu, Hongfan", "Mason, Peter", "McCoy, Jennifer", "Milli, Smitha", "Resnick, Paul", "Saltz, Emily", "Saveski, Martin", "Schirch, Lisa", "Spohn, Max", "Srinivasan, Siddarth", "Tatore, Alexis", "Thorburn, Luke", "Tucker, Joshua A.", "Willer, Robb", "Wojcieszak, Magdalena", "Wüthrich, Manuel", "Zheng, Sylvan"]
year: 2026
venue: "arXiv preprint 2603.19626 (cs.SI), version 2"
doi_or_url: https://arxiv.org/abs/2603.19626
verified: true
verified_via: https://export.arxiv.org/api/query?id_list=2603.19626
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: large-preregistered
independence_group: stanford-feed-reranking
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: minor
  date: 2026-12-13
  checks:
    - "Record re-fetched at the arXiv API (2603.19626v2, first posted 2026-03-20, revised 2026-08-18, 44 authors, no journal reference). Abstract matches: 9,386 users, five rankers, three platforms, six months, -0.03 s.d. index, 1.5-degree thermometer gap, -0.37, -0.2 and +0.32 min/day, rise in negative experiences, nulls listed."
    - "Full text re-opened (arxiv.org/html/2603.19626v2). Checked at their places: Table 1 arm sizes 2,729, 1,312, 1,400, 1,391 and 1,433; 17,095 installs; top 30-50 items; 95 news sources; preregistration on 29 August 2024 with later arms added by amendment; midline 29 October to 5 November (5,700) and endline 10 to 20 January (3,739); no differential attrition (Table S19); sample 65% white, 53% female, 43% college, 62% Democrats or leaners; 0.027 s.d.; social trust +1.7 on 100 points; 2.1 points cited for Piccardi and 0.6 points per year; small drop in positive experiences. Table S1 confirms only Uprank Bridging, Downrank Toxic (-0.042) and Add News (-0.044) were significant on their own."
    - "Independence: confirmed. Bernstein and Saveski are authors here and on piccardi-2025-feed-reranking, and the extension builds on that method. The note says the two are not independent. independence_group set to stanford-feed-reranking on both notes so the tools can see it. Preprint, not peer reviewed: evidence_type large-preregistered is kept for its design, but it cannot count as the independent leg for any claim that rests on piccardi-2025."
  fixes:
    - "Five runs of 7 or more words shared with the full text and abstract (outcome list; 'not statistically distinguishable' sentence; use-time, social-trust and 0.6-points-per-year figures) reworded. The remaining shared run is the arm names."
    - "independence_group was empty; set to stanford-feed-reranking."
    - "skeptic 2026-12-13 (second pass): author overlap with the two Beknazar-Yuzbashev notes added to the Independence bullet. Checked at the arXiv record for 2603.19626: Beknazar-Yuzbashev, Rutherford and Stalinski are among the 44 authors; Crossref and OpenAlex author lists for the 2025 and 2026 papers confirm the overlap. independence_group left at stanford-feed-reranking, since this paper's method descends from Piccardi; the overlap is stated in text."
librarian_fix_l5:
  date: 2026-12-20
  agent: librarian
  answers: "work/gate5/sweep-r6-g3.md File 1, F1-2 (orchestrator request, 2026-12-20): record the two preregistered engagement outcomes left unreported and the split between what was preregistered and reported and what is pending."
  opened:
    - "https://arxiv.org/html/2603.19626v2 (HTTP 200, 645,857 bytes): read the Discussion passage on first-order against second-order effects; supplementary text 1.1 to 1.1.3 (preregistration and deviations), 1.2 (results on all outcomes, opening), 1.5 (engagement outcomes); the Methods sentence on 17,095 installs and 16,823 baseline surveys."
    - "https://export.arxiv.org/api/query?id_list=2603.19626 (HTTP 200): still version 2, published 2026-03-20, updated 2026-08-18; no journal reference."
  changes:
    - "Key findings: new bullet on preregistered outcomes not reported, among them the engagement rate on toxic posts and on political or civic posts, and why."
    - "Replication and critique: new bullet on what was preregistered and reported, what changed, and what is promised later; second-order effects outside the design."
    - "status verified to draft; reviewer_agent cleared."
  not_confirmed:
    - "The AEA registry entry (socialscienceregistry.org trial 14274) was not opened; the preregistered outcome list is as the paper states it."
    - "The companion study: no title, date or record found in the text; not searched for elsewhere (scope freeze)."
  wording_check: "Script check of the whole file against the arXiv HTML text: no run of 7 or more words shared apart from the title and the arm names. No quotation added."
review_r6sign:
  date: '2026-12-20'
  verdict: minor
  reviewer: skeptic
  scope: librarian_fix_l5 (preregistered outcomes not reported; preregistered against pending; second-order effects)
  opened:
  - 'https://export.arxiv.org/api/query?id_list=2603.19626 (HTTP 200): version 2, published 2026-03-20, updated 2026-08-18, no journal reference.'
  - 'https://arxiv.org/html/2603.19626v2 (HTTP 200, 645,857 bytes). Read: Discussion passage on first- and second-order effects; supplementary 1.1.1 to 1.1.3, 1.2 opening, 1.5; Methods sentence on installs and baseline surveys.'
  checked:
  - '1.1.1: engagement rate preregistered as primary, view events on Facebook before September compromised, raw engagement events reported instead; five other engagement-based secondary outcomes (political or civic posts seen, mean toxicity seen, mean toxicity of posts created, and two engagement rates, one with toxicity and one with political or civic posts) deferred to a companion study; the same for heterogeneity by baseline exposure. Two experience outcomes merged into the Neely index; trust reported alone and as the two-item index.'
  - '1.5: preregistered engagement measures listed, including total posts seen; measures that depend on view counts could not be computed.'
  - '1.1.2: 3,739 endline completions, below the preregistered upper bound of 80% retention (about 12,000). 1.1.3: 50-item slate changed, slate sizes by platform (Table S11); nuance and other classifiers removed from the two bridging arms.'
  - '1.2: pooled, per-arm, platform and demographic (race, gender, partisanship) results reported as preregistered; heterogeneity by baseline political and toxic exposure omitted from this draft as under construction.'
  - 'Discussion: first-order effects only; second-order effects of changing all users feeds not estimable; network effects expected positive; creator incentives possibly larger.'
  - 'Own words: only the arm names are shared with the text (exempt). No quotation.'
  - 'evidence_type large-preregistered, access open, independence_group stanford-feed-reranking: right.'
  fixes:
  - 'Preregistered outcomes bullet: "views were not logged" narrowed to "views were not reliably logged" (the text says the logging was compromised); "any measure divided by posts seen" changed to "measures that depend on view counts" (1.5 wording, own words).'
  - 'Same bullet: the causal link from the fault to every listed secondary outcome was cut; they are now listed as also not reported. Mean toxicity of posts written does not depend on views, and the text defers it in 1.1.1 without tying it to the fault.'
  - 'Same bullet: the companion-study promise limited to all listed outcomes but the plain count of posts seen, which 1.1.1 does not name.'
  - 'Preregistered against pending bullet: "the retention the registration allowed for" changed to "the registration upper bound of 80% retention", as 1.1.2 states.'
librarian_wording_p8: {date: 2026-12-20, runs: 2, change: "reworded runs shared with the source text; no fact changed"}
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'fix-theorist-2-handoffs, For the librarian (stale Cards line)'
  opened: []
  changed:
  - 'Cards that depend on it: the None-yet line is replaced by the card and claims that cite the note now (checked by grep on 2026-12-20).'
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. The reordered list keeps the same five secondary outcomes. Cards line re-listed by grep today. Fixed in place: the ledger claim time-ordered-feed-leaves-affective-polarization-unchanged, drafted today, also cites the note and was added to the line.", verdict: minor}
redteam_fix_r1: {date: 2026-12-26, changed: "Preprint-status line re-dated from the arXiv record opened today; three further author overlaps with held notes added to the Independence bullet from the arXiv author list; the earlier field experiment the full text names as a similar result is linked with the figure the full text gives."}
redteam_refix_r1: {date: 2026-12-27, changed: "Independence bullet: the author overlap is now complete for the held notes (six more authors, not three, with all of their notes), re-checked by script against the arXiv author list today; preprint status re-dated; dependents line regenerated"}
skeptic_redteam_refix_r1: {date: 2026-12-27, checked: "Whole diff against 81371a7. arXiv record opened today: 44 authors, version 2 of 18 August 2026, no journal reference. The author list was matched by script against the authors field of every library note: the six added authors and all their notes are named, and no other author with a held note is missing. Full text (arXiv HTML version 2) opened for the 2.1 and 0.96 point comparison. No run of 7 words shared with the text.", verdict: pass}
---
## Thesis
Feeds that push up bridging and constructive posts, or push down toxic ones, can cut affective polarization a little without cutting the time people spend on the platform. The effect held across three platforms over months, but it is small.

## Method
Preregistered field experiment during and after the 2024 US presidential election, September 2024 to February 2025. A browser extension intercepted the top 30 to 50 items served by Facebook, Reddit and X on desktop Chrome and reordered, removed or added items in real time. Each participant was randomly assigned to control (platform default) or one of five rankers:
1. Uprank Bridging (1,312 people): reorder by bridging attributes from Jigsaw's Perspective API.
2. Uprank Bridging, Downrank Toxic (1,400): the same, minus toxic and outrage attributes.
3. Challenging Stereotypes (1,391): replace political posts with posts that cut against party stereotypes.
4. Diverse Approval (1,433): replace civic posts with ones a language model rates as valued by both parties.
5. Add News: insert topic-matched posts from 95 ideologically diverse news sources.
Control had 2,729 people. Arms 3 to 5 came from a peer-reviewed competition and started later than arms 1 and 2.

Sources opened on 2026-12-13. Record and abstract: the arXiv API (above), entry 2603.19626v2, first posted 20 March 2026, revised 18 August 2026, 44 authors, no journal reference. OpenAlex lists it as an arXiv preprint (https://api.openalex.org/works?search=Prosocial%20Ranking%20Challenge%20reducing%20polarization), is_retracted false. Full text: https://arxiv.org/html/2603.19626v2.

Design facts from the full text:
- 17,095 people installed the extension; 9,386 kept it for at least one week and form the sample.
- Midline survey 29 October to 5 November 2024 (5,700 responses); endline 10 to 20 January 2025 (3,739 responses). The authors report no differential attrition by arm.
- Sample: 65% white, 53% female, 43% with a college degree, 62% Democrats or Democratic leaners.
- Preregistered in the AEA RCT Registry on 29 August 2024, before interventions began; arms 3 to 5 were added by amendment before they started. Analysis is difference-in-differences, as preregistered; some deviations are listed.

## Key findings
From the arXiv abstract, cross-checked in the full text:
- Pooled across arms, the preregistered affective polarization index fell by 0.03 s.d. (abstract; the text gives 0.027 s.d.), significant at p < 0.05. The index combines feeling thermometers and comfort with out-party friends.
- That includes a 1.5-point drop on the 0-100 scale in the in-party versus out-party gap in thermometer ratings. In the text, treated users warmed toward the other side and cooled toward their own.
- Daily active use fell by 0.37 minutes on Facebook and by 0.2 minutes on Reddit, and rose by 0.32 minutes on X (p < 0.01).
- Reports of negative experiences rose (abstract); the text describes a small drop in an index of positive experiences.
- No detectable change in well-being, out-group empathy, news knowledge, or views on and backing for partisan violence. The text reports that trust in people in general rose by 1.7 points on a 0-100 scale.
- By arm: only Uprank Bridging, Downrank Toxic and Add News reduced polarization significantly on their own. Uprank Bridging alone did not. The text adds that the two bridging arms could not be told apart statistically.
- **Preregistered outcomes not reported** (supplementary text 1.1.1 and 1.5). A software fault meant views were not reliably logged on Facebook before September 2024, so measures that depend on view counts could not be computed. That removed the preregistered engagement rate, which the authors replace with a raw count of engagement events. Several preregistered secondary outcomes are also not reported: posts seen, political or civic posts seen, the mean toxicity of what was shown, the engagement rate on toxic posts, the engagement rate on political or civic posts, and the toxicity of posts people wrote. The paper says all of these but the plain count of posts seen will appear in a companion study. Engagement by post type is therefore not yet reported.
- Authors' benchmark: the 1.5-point change is close to the 2.1 points they cite for [[piccardi-2025-feed-reranking]], and they set it against US affective polarization growing by roughly 0.6 points a year.

## Replication and critique
- Preprint, not yet peer reviewed in a journal as of 2026-12-27: the arXiv record still shows version 2 of 18 August 2026 and no journal reference (arXiv API re-opened 2026-12-27). No retraction, reply or critique found among 15 citing works in OpenAlex.
- Effects are small. The pooled estimate mixes five different rankers, and individual arms are less certain.
- Endline response was 3,739 of 9,386, so many outcome estimates rest on a subset. Desktop-only users on Chrome, recruited through panels, more Democratic than the US public.
- Independence: Michael Bernstein and Martin Saveski are authors here and on [[piccardi-2025-feed-reranking]], and the extension extends that study's method. The two are not independent tests of feed reranking. Guess, Tucker and Wojcieszak are also authors of the Meta 2020 election studies, such as [[guess-2023-feed-algorithms]]; the data differ. Guess and Tucker are on many other notes too, for example both on [[guess-2019-fake-news-facebook]] and [[eady-2019-political-bubbles]]. Six more of the 44 authors are named in other library notes (arXiv author list against the author fields of the notes, 2026-12-27). Smitha Milli: [[milli-2025-engagement-divisive-content]]. Chris Bail: [[bail-2018-opposing-views-polarization]], [[bail-2020-ira-twitter-attitudes]] and [[bail-2021-social-media-prism]]. Yphtach Lelkes: [[iyengar-2012-affect-not-ideology]], [[holliday-2025-depolarization-hard]] and [[jaidka-2026-elite-effect]]. Ceren Budak: [[budak-2015-spirit-of-gezi]] and [[budak-2024-misinformation-harms]]. Beth Goldberg: [[roozenbeek-2022-inoculation-videos]] and [[maertens-2025-booster-shots]]. Robb Willer: [[van-bavel-2020-covid-response]], [[ruggeri-2024-covid-synthesis]] and [[bai-2025-llm-messages-policy]]. The data differ in each case, but where those notes are counted beside this one on feeds and polarization, they are not from fully separate teams. George Beknazar-Yuzbashev, Kylan Rutherford and Mateusz Stalinski are also authors here. Beknazar-Yuzbashev and Stalinski are authors of [[beknazar-yuzbashev-2025-toxic-content-engagement]], and all three of [[beknazar-yuzbashev-2026-toxicity-mental-health]]; both are desktop browser-extension field experiments that hide toxic content. Where those notes are counted beside this one on toxicity or ranking, they share authors and method and are not fully independent.
- Similar earlier result named in the full text (Discussion, arXiv HTML version 2, re-opened 2026-12-26): the authors set their mean shift of 1.5 points beside 2.1 points for the Piccardi study and 0.96 points for [[levy-2021-social-media-news-polarization]], a field experiment in which users subscribed to counter-attitudinal news outlets. They say the line of work may be producing replicable results. The Levy study is by a different author with a different intervention, so it is a comparison, not a replication.
- **Preregistered against pending** (supplementary text 1.1 to 1.2). Reported as preregistered: the pooled and per-arm effects, platform and demographic splits (party, gender, race), and the survey outcomes, with two changes the authors list: two experience outcomes merged into one index, and trust reported both alone and as the preregistered two-item index. Changed in practice: the 50-item reranking slate (slate sizes varied by platform) and some classifiers dropped from the two bridging arms. Pending: the view-based engagement outcomes above, and the preregistered splits by baseline exposure to political and toxic content, which the draft says are still being built. Endline response (3,739) fell well short of the registration's upper bound of 80% retention (about 12,000).
- Scope of the design: it estimates the effect on the people whose feeds changed. The authors say it cannot estimate second-order effects of changing everyone's feed on a platform, such as network and creator responses, which they expect would enlarge the effect (Discussion).
- There is no time-ordered arm. The toxic-downranking arm is bundled with bridging upranking, so demotion of hostile posts alone was not tested.

## What it changes in the map
It is the largest and longest test of researcher-built feed rankers to date in the library: about 9,400 people, three platforms, months of exposure. It supports a small dip in affective polarization from prosocial ranking, measured after months of exposure, and it undercuts the idea that such ranking must cost engagement. It does not show large effects, and it does not separate demoting hostility from promoting bridging content.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[affective-polarization]]`, `[[digital-emotion-contagion]]`, `[[engagement-ranking]]`; claims: `[[algorithms-drive-polarization]]`, `[[emotional-contagion-through-feeds]]`, `[[identity-first-sorting-by-feeds]]`, `[[time-ordered-feed-leaves-affective-polarization-unchanged]]`, `[[trust-migration-from-institutions-to-in-groups]]`, `[[us-elite-outparty-posts-draw-more-engagement]]`; cases: `[[facebook-emotional-contagion-2014]]`, `[[meta-election-studies-2020]]`; frontier: `[[frontier-feeds-and-polarization]]`, `[[frontier-misinformation-and-correction]]`, `[[hypothesis-hostile-content-dose]]`, `[[hypothesis-hostility-edge-from-ranking]]`, `[[hypothesis-network-level-feed-effects]]`, `[[hypothesis-science-trust-fall-is-partisan]]`, `[[review]]`; methods: `[[computational-social-science]]`; other notes: `[[beknazar-yuzbashev-2025-toxic-content-engagement]]`, `[[beknazar-yuzbashev-2026-toxicity-mental-health]]`, `[[eady-2019-political-bubbles]]`, `[[guess-2023-feed-algorithms]]`, `[[haroon-2023-youtube-audit]]`, `[[piccardi-2025-feed-reranking]]`.
