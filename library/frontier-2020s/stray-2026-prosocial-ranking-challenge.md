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
independence_group:
status: draft
author_agent: librarian
reviewer_agent:
last_checked: 2026-12-13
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
- That includes a 1.5-point drop on the 0-100 scale in the gap between in-party and out-party thermometer ratings. In the text, treated users warmed toward the other side and cooled toward their own.
- Active use time fell on Facebook (0.37 min/day) and Reddit (0.2 min/day) and rose on X (0.32 min/day, p < 0.01).
- Reports of negative experiences rose (abstract); the text describes a small drop in an index of positive experiences.
- No effects on well-being, news knowledge, out-group empathy, or perceptions of and support for partisan violence. The text reports a rise in generalized social trust (1.7 points on a 100-point scale).
- By arm: only Uprank Bridging, Downrank Toxic and Add News reduced polarization significantly on their own. Uprank Bridging alone did not. The text says those two bridging arms were not statistically distinguishable from each other.
- Authors' benchmark: the 1.5-point change is close to the 2.1 points they cite for [[piccardi-2025-feed-reranking]], and they compare it with a rise of about 0.6 points per year in US affective polarization.

## Replication and critique
- Preprint, not yet peer reviewed in a journal as of 2026-12-13. No retraction, reply or critique found among 15 citing works in OpenAlex.
- Effects are small. The pooled estimate mixes five different rankers, and individual arms are less certain.
- Endline response was 3,739 of 9,386, so many outcome estimates rest on a subset. Desktop-only users on Chrome, recruited through panels, more Democratic than the US public.
- Independence: Michael Bernstein and Martin Saveski are authors here and on [[piccardi-2025-feed-reranking]], and the extension extends that study's method. The two are not independent tests of feed reranking. Guess, Tucker and Wojcieszak are also authors of the Meta 2020 election studies, such as [[guess-2023-feed-algorithms]]; the data differ.
- There is no time-ordered arm. The toxic-downranking arm is bundled with bridging upranking, so demotion of hostile posts alone was not tested.

## What it changes in the map
It is the largest and longest test of researcher-built feed rankers to date in the library: about 9,400 people, three platforms, months of exposure. It supports a small dip in affective polarization from prosocial ranking, measured after months of exposure, and it undercuts the idea that such ranking must cost engagement. It does not show large effects, and it does not separate demoting hostility from promoting bridging content.

## Cards that depend on it
None yet. Candidates: [[engagement-ranking]]; feeds and polarization in [[frontier-feeds-and-polarization]].
