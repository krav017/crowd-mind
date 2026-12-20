---
id: time-ordered-feed-leaves-affective-polarization-unchanged
type: claim
claim: "In two US field experiments (Facebook and Instagram in 2020, X in 2023), moving users from the platform's ranked feed to a time-ordered feed for 7 weeks to 3 months produced no statistically significant change in affective polarization"
grade: solid
supporting: [guess-2023-feed-algorithms, gauthier-2026-x-feed-algorithm]
opposing: [piccardi-2025-feed-reranking, stray-2026-prosocial-ranking-challenge, brady-2026-redesigning-algorithms-norms, bagchi-2024-algorithms-curb-misinformation]
status: draft
author_agent: skeptic
reviewer_agent:
last_checked: 2026-12-20
grade_history:
  - {date: 2026-12-20, grade: solid, reason: "first grading, phase 8 ledger gap W4, narrow version split from algorithms-drive-polarization: two verified experiments by teams with no shared author, on different platforms and in different years, report the same null for the same switch and outcome, and the X experiment is large and preregistered; the sentence is cut to what both abstracts state; the Meta leg is read from its abstract and has two unread errata, recorded as the first downgrade trigger"}
skeptic_fix_p8:
  date: 2026-12-20
  agent: skeptic
  task: 'new claim for HANDOFF W4; re-check of the skeptic ruling of 2026-12-13 inside frontier/frontier-feeds-and-polarization.md'
  opened:
  - 'Notes read in full: guess-2023-feed-algorithms, gauthier-2026-x-feed-algorithm, brady-2026-redesigning-algorithms-norms, piccardi-2025-feed-reranking, bagchi-2024-algorithms-curb-misinformation, thorp-2024-context-matters; stray-2026-prosocial-ranking-challenge from Thesis to Key findings. All verified true.'
  - 'https://api.openalex.org/works/doi:10.1126/science.abp9364 (200): abstract rebuilt; consenting users assigned to a reverse-chronological feed; no significant change in affective or issue polarization, in political knowledge or in other main attitudes over 3 months; is_retracted false.'
  - 'https://api.crossref.org/works/10.1126/science.abp9364 (200): two corrections listed, 10.1126/science.adu8261 (2024-12-05) and 10.1126/science.aeh2575 (2026-03-19). Their Crossref, PubMed (PMIDs 39637002, 41855352) and Europe PMC records carry no text; the publisher page answered 403. Content not read.'
  - 'https://api.openalex.org/works/doi:10.1038/s41586-026-10098-2 (200): abstract rebuilt; active US users, ranked or time-ordered feed for 7 weeks; neither switch significantly affected affective polarization or partisanship; is_retracted false.'
  - 'https://www.nature.com/articles/s41586-026-10098-2 (200): results text describes precisely estimated nulls for partisanship and affective polarization in both directions; affective polarization is built from feeling thermometers; the discussion calls the null consistent with the Meta study.'
  - 'Author lists of the two supporting notes compared by script: no shared surname; neither note has a shares_authors_with link; groups are meta-2020-election and none.'
  searched: 'library grep for chronological, time-ordered and newest-first: 11 notes. python3 tools/twins.py --slug for guess-2023-feed-algorithms and gauthier-2026-x-feed-algorithm: no failed replication or retraction of either recorded; critiques recorded are bagchi-2024, freiling-2025 and the two errata.'
  grade_decision: 'solid, for this sentence only. The 2026-12-13 ruling is confirmed with a narrower sentence: it now names the two experiments and says no statistically significant change, which is what both abstracts state.'
  open_check: 'The two errata to the Meta paper are unread. If either changes the affective polarization result, the grade falls to contested.'
---
## Why this grade

Parent claim: [[algorithms-drive-polarization]]

The parent is graded contested. This is the narrow null inside it. It is about a switch, not about feed content in general. Take people who use a platform's own ranked feed. Give them a newest-first feed. Measure their feeling toward the two parties some weeks later. Two teams did that.

- [[guess-2023-feed-algorithms]]: Facebook and Instagram during the 2020 US election, run by academics together with Meta researchers. Consenting users were randomly assigned to a reverse-chronological feed in place of the default ranked feed, for 3 months. They spent less time on the platforms and saw different content. Affective polarization did not change significantly, and neither did issue polarization (note, Method; Key findings; abstract only, with no sample size and no interval).
- [[gauthier-2026-x-feed-algorithm]]: X in summer 2023, run without the platform's cooperation and preregistered. The main sample is 4,965 active US users from a survey panel, paid to stay on a randomly assigned feed for about 7 weeks. 76% had used the ranked feed before the study. Moving off the ranked feed did not significantly change affective polarization, which was built from feeling thermometers. The paper's text calls the estimate a precise null (note, Method; Key findings). The point estimate sits in a supplementary table that was not opened.

The rule. Two verified sources. The author lists share no name. The platforms, companies, years and data differ. The X experiment is large and preregistered. That meets the rule for this sentence and for nothing wider.

Limits. Each one narrows what the sentence may be used for.

- A null means not detected. The Meta abstract says the change was not significant, and the note holds no interval. Small effects are not ruled out by anything on record here.
- Each platform has one test. The X study repeats the Meta result with another ranker, another company and another year. It is not a rerun on the same platform.
- The Meta leg is read from its abstract. Science published two errata for the paper, dated 2024-12-05 and 2026-03-19. Their text could not be opened on 2026-12-20, so what they change is not verified.
- In the Meta experiment the ranked control feed may not have been the everyday ranker. A critique reports temporary emergency ranking changes after the election, which the paper did not account for ([[bagchi-2024-algorithms-curb-misinformation]], Key findings; abstract only). That bears on what "ranked" meant in that leg. The critique reports no effect on attitudes.
- One person's feed changed. Everyone else's stayed ranked. The result says nothing about a whole network switching at once.
- Length: 7 weeks and 3 months. Nothing here covers years.
- People: users in the United States, consenting on Meta, paid and active on X.
- Outcome: feeling toward the parties. On X, switching the ranked feed on moved a combined index of policy and current-event views by 0.12 s.d. (95% CI 0.04 to 0.21), and switching it off did not move those views back (gauthier-2026 note, Key findings). So this claim does not cover issue attitudes, and it does not cover switching ranking on, which has one test.

Strongest counter-evidence, stated fairly. No source in the library finds that this switch changes affective polarization (searched: library grep 2026-12-20 for chronological, time-ordered and newest-first; 11 notes; the two supporting notes are the only ones that randomly assign a platform's own ranked feed against a time-ordered feed and measure the user's own affective polarization). Three results show the null does not carry over from the switch to what a feed contains.

- [[piccardi-2025-feed-reranking]]: a preregistered 10-day experiment with 1,256 X users. Moving hostile political posts down or up shifted feeling toward the other party by about 2 points on a 100-point thermometer, in opposite directions (note, Key findings).
- [[stray-2026-prosocial-ranking-challenge]]: a preprint that shares authors with the Piccardi study, so the two are one line of evidence. Five researcher-built rankers on Facebook, Reddit and X ran from September 2024 to February 2025. Pooled, the affective polarization index fell by 0.03 s.d. (note, Method; Key findings).
- [[brady-2026-redesigning-algorithms-norms]]: a Registered Report on Bluesky with 2,000 people enrolled, over 8 weeks around the 2024 election. Users on a researcher-built engagement feed perceived more animosity between the parties than users on a reverse-chronological feed (note, Key findings; abstract). That is a belief about how much the parties dislike each other. It is not the user's own feeling. The note, written without the paywalled main text, records no thermometer measure (searched: note, Method and Key findings). The ranker was built by the authors, not by a platform.

How these fit. A time-ordered feed is not a low-hostility feed. In the Meta experiment it raised political and untrustworthy content while lowering uncivil content on Facebook (guess-2023 note, Key findings). The switch changes many things at once, and a null on the bundle does not show that each part is inert.

## What would change the grade

Down to contested:
- Either erratum to the Meta paper, once read, changes the affective polarization result or its significance.
- A preregistered experiment that assigns a platform's own ranked feed against a time-ordered feed for 7 weeks or more and finds a significant change in affective polarization.
- An independent reanalysis of the Meta data that overturns its null.

Wider versions, none granted today:
- "Feed ranking has no effect on affective polarization." This claim does not say that, and the reranking results above speak against it.
- Beyond 3 months, or for a whole network: no test in the library.
- Switching ranking on: one test, on X.

Needed in the library: a full-text reading of the Meta feed paper with the interval for affective polarization and the text of both errata, and Supplementary Table 2.16 of the X paper for its point estimates.
