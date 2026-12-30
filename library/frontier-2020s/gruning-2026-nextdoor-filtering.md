---
id: gruning-2026-nextdoor-filtering
type: source-note
title: "Filtering Offensive Content Changes Its Visibility but Not User Behavior: Two Randomized Controlled Trials with 200,000 Users on Nextdoor"
authors: ["Grüning, David J.", "Katsaros, Matthew"]
year: 2026
venue: "arXiv preprint 2607.21853 (version 2)"
doi_or_url: https://arxiv.org/abs/2607.21853
verified: true
verified_via: http://export.arxiv.org/api/query?id_list=2607.21853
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
  verdict: minor
  date: 2026-12-13
  checks:
    - "Record re-fetched at the arXiv API: 2607.21853v2, posted 23 July 2026, updated 6 August 2026, cs.HC and cs.SI, two authors, no DOI or journal reference. OpenAlex lists it with is_retracted false."
    - "Every finding checked against the arXiv abstract: two trials of about 100,000 users each; Study 1 (2022) report-triggered comment filter, 12% fewer views, no effect on eleven further measures; Study 2 (2023 to 2024) Perspective API scoring, 95% fewer views, no effect on thirteen further measures; trials differ in content type, mechanism, classifier and country."
    - "Earlier preprints confirmed at Crossref and the OSF API: Katsaros, Grüning and Lou, PsyArXiv nxuqy, 23 January 2024; Grüning and Katsaros, PsyArXiv 5dy97, version 1 13 September 2025, version 2 27 July 2026."
    - "Retraction and comment search: OpenAlex title search; no comment or reply. Preprint, not peer reviewed."
    - "Close wording: no 7-word run shared with the abstract."
  fixes:
    - "Removed an unsourced comparison: the note said, under 'Limits, from the abstract', that Nextdoor carries less political content than X or Facebook. The abstract says only that it is a local platform. Narrowed."
librarian_fix_l4:
  date: 2026-12-20
  agent: librarian
  answers: "Sweep g3 finding F1-1 (work/gate5/sweep-r6-g3.md, file 1): re-read the note from the arXiv HTML; add the viewed-toxicity result and the OSF deposit. The brief also asks for 'the two unreported outcomes'; in the g3 report that request (F1-2) belongs to stray-2026-prosocial-ranking-challenge, which is outside this brief. Here the note records what this paper itself leaves unreported or uncomputed."
  opened:
    - "https://arxiv.org/html/2607.21853v2 (HTTP 200; CC BY 4.0). Read in full: abstract, sections 1 to 6, Data and Ethics, Appendices A to E. Tables 5 to 7 (Study 2 means, ANOVA, Bayes factors) are images in the HTML and were not read; their key values are taken from the text of section 5.2 and Appendix E."
    - "https://export.arxiv.org/api/query?id_list=2607.21853 (HTTP 200): version 2, published 2026-07-23, updated 2026-08-06, comment '9 pages, 3 figures, 7 tables', no DOI or journal reference."
  changes:
    - "Method rewritten from sections 3 to 5: design table, eligibility rules, rollout dates, populations, measure counts, windows, analysis model, power statement."
    - "Key findings: added the one Study 2 consumption measure that moved (average toxicity of comments viewed), the size of the manipulation-check effects, and the subgroup results."
    - "Replication and critique: the earlier preprints are now confirmed as the two studies by the paper's own note; OSF deposits, ethics approval, the Nextdoor collaboration and review terms, and no reported preregistration added; items the paper did not report or compute listed."
  not_confirmed:
    - "The OSF projects (osf.io/3wgqr, osf.io/qfbv6) were not opened; their contents are as the paper states."
    - "The 280-day Study 2 supplement and Tables 5 to 7 were not read."
  wording_check: "Script check against the extracted HTML text: no run of 7 or more words shared outside the title, measure names and section names. No quote."
review_r6sign:
  date: 2026-12-20
  agent: skeptic
  verdict: minor
  opened:
    - "https://arxiv.org/html/2607.21853v2 (200; read in full: abstract, sections 1 to 6, Data and Ethics, Appendices A to E)"
    - "https://export.arxiv.org/api/query?id_list=2607.21853 (200)"
  checked:
    - "Record: arXiv API gives the title, Grüning and Katsaros, published 2026-07-23, updated 2026-08-06; the HTML header shows v2, cs.HC, CC BY 4.0."
    - "Method: 100,000 per study, 50k per arm (3.1, Table 1); merger of the two earlier preprints, no new data (note under the abstract); Study 1 waves 10 Aug, 13 Aug, 7 Sep, 30 Sep, 12 Oct 2022, 10,000 per arm per wave, report-plus-model eligibility, enrolment on visiting a thread, twelve measures, 30 days, Appendix A up to 103 and 113 days (4.1); Study 2 four countries, 28 November to 2 December 2023, Perspective at 0.70, notifications suppressed, fifteen measures including mean toxicity viewed, 60 days (5.1); mixed ANOVA, d = .02 at power .95, Bayesian ANOVA on 1,000-user subsamples (3.2). All match."
    - "Key findings: F(1, 99998) = 101.934 and 12%, one week at the 98th percentile (4.2); Study 1 interactions p .160 to .935 across sessions, consumption and production, Bayes factors for the null (4.2, Tables 3 and 4); Study 2 F = 635.725 (95%) and 603.446 (5.2); toxicity of comments viewed F = 7.779, p = .005, eta squared 4.07e-6, 4.8% against 2.6%, other five p .081 to .954; production p .243 to .985; sessions p = .45 (5.2); four of seven cohorts and the high-visit cohort for posts (Appendix C); no Study 1 heterogeneity (Appendix B). All match."
    - "Replication and critique: OSF 3wgqr and qfbv6 and Yale approvals (Data and Ethics); Nextdoor role and review terms (Conflicts of interest; Researcher independence); no preregistration in the text (search for preregist, registered: none); Appendix D Bayes factor not computed, p = .909; bridging scores and no attitude measure (6.1). All match."
    - "Own words: no 7-word run shared with the HTML text (script); longest runs are 6 tokens. No quote. evidence_type primary-study, access open, independence_group empty: right."
  fixes:
    - "Method, Study 1: 'Users could switch the filter off per post; fewer than 1% did.' The paper (4.1) gives the under-1% figure per showing of the toggle, not per user. Narrowed to 'the switch was used in under 1% of the times it was shown'."
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read by the skeptic; rewording only: every changed sentence and record line compared with the old one; numbers, units, names, dates, direction, comparison group and hedges unchanged; numbers also compared by script", verdict: pass, signature: "signature written 2026-12-27 by the orchestrator on the owner's approval, from the skeptic's verdict recorded in commit 4dd8e51; note unchanged since"}
---
## Thesis
On the neighbourhood platform Nextdoor, filtering offensive but rule-compliant content cut how often it was seen, in one trial almost to zero, but did not change how users visited, read or posted. The authors conclude that hidden, visibility-only moderation moves exposure, not behaviour.

## Method
Source: arXiv HTML of version 2, read in full on 2026-12-20. Section names below are the paper's.
- Two randomized controlled trials run inside Nextdoor, each with 100,000 users, half assigned to test and half to control (3.1, Table 1). The paper says it merges and replaces two earlier preprints, one per study, with no new data (note under the abstract).
- Study 1 (4.1): United States, staggered rollout in five waves starting 10 August, 13 August, 7 September, 30 September and 12 October 2022; 10,000 users sampled per arm per wave. A comment was hidden in post threads only after at least one member reported it as hurtful or harmful and a Nextdoor model predicting moderator removal scored it above a threshold. Users could switch the filter off per post; the switch was used in under 1% of the times it was shown. Enrolment came on visiting a thread with an eligible comment. Twelve measures; 30 days before and after enrolment (Appendix A reruns it on up to 103 days pre and 113 post).
- Study 2 (5.1): English-language members in the United States, Canada, the United Kingdom and Australia, enrolled on any visit from 28 November to 2 December 2023. Posts and comments were scored at creation with the Perspective API toxicity attribute; content at 0.70 or above was hidden from the test group's newsfeed and its notifications were suppressed. Fifteen measures, among them the mean Perspective score of posts viewed and of comments viewed; 60 days before and after enrolment.
- Analysis (3.2): two-way mixed ANOVA, condition by time, with the interaction as the effect. The authors state that with alpha .05 and power of at least .95, effects as small as d = .02 are detectable. Each test is paired with a Bayesian ANOVA on random subsamples of 1,000 users.

## Key findings
- Study 1 filter check: views of comments flagged as offensive fell 12% against control (F(1, 99998) = 101.9; 4.2). The authors blame the report-first rule: at the 98th percentile a comment took a week to be filtered.
- Study 1, eleven other measures (sessions, four consumption and six production measures): no significant interaction, p from .160 to .935; Bayes factors favoured no effect (4.2, Tables 3 and 4). The full-window rerun in Appendix A gave the same pattern.
- Study 2 manipulation check: views of offensive posts fell 95% against control (F = 635.7); views of offensive comments also fell (F = 603.4) (5.2).
- Study 2 consumption: one of six measures moved. The average toxicity of comments users viewed fell more in the test group, by 4.8% against 2.6% from before to after enrolment (F = 7.779, p = .005, eta squared about 4 in a million). The other five, including posts, comments and ads viewed, did not (p from .081 to .954) (5.2).
- Study 2 production and sessions: no significant interaction for any of six production measures (p from .243 to .985), including offensive posts and comments created; none for sessions (p = .45) (5.2).
- Subgroups: in Study 2 the toxicity of comments viewed fell in four of seven cohorts, and heavy prior visitors also saw slightly less toxic posts; no cohort showed a shift in visits, reading or posting (Appendix C). Study 1 subgroups showed no clear differences (Appendix B).

## Replication and critique
- Preprint, not peer reviewed as of 2026-12-20; no DOI or journal reference on the arXiv record. No retraction or reply found (arXiv record; OpenAlex title search in an earlier check).
- Data and code: two OSF projects, one per study (osf.io/3wgqr and osf.io/qfbv6; Data and Ethics). Not opened. Yale's review board approved both studies (Data and Ethics).
- Independence: Nextdoor built the filters and supplied de-identified data. The authors say they kept control of analysis and publication and that Nextdoor checked the manuscript only for facts about the platform and for confidential data (Conflicts of interest; Researcher independence). The trials cannot be re-run by outsiders.
- No preregistration is mentioned anywhere in the text.
- What the paper does not report or compute:
  - The Bayes factor for one Study 2 measure, viewed posts the user reported, was not computed because the measure is too sparse; its frequentist test showed no effect (Appendix D).
  - Perspective's newer bridging scores were not used, because they covered too little of the observation window (6.1).
  - No attitude, well-being or perception outcome was measured (6.1).
- Interval estimates for the interactions are not given in the text; the figures show daily means with 95% intervals.
- Limits from the paper: both filters were hidden from users; the measures track volume more than quality; subgroup checks were not exhaustive (6.1).
- The same authors' earlier single-study preprints (PsyArXiv doi 10.31234/osf.io/nxuqy and 10.31234/osf.io/5dy97_v1) are now confirmed by the paper itself as reports of Study 1 and Study 2. They are not independent of this paper.
- Tension to note: [[beknazar-yuzbashev-2025-toxic-content-engagement]] found that hiding toxic content on Facebook, Twitter and YouTube lowered engagement. Platform, classifier, threshold, sample and design differ, so the two results do not directly conflict, but they do not agree on whether toxicity drives engagement.

## What it changes in the map
It is the largest field test found of content filtering. Exposure to offensive content fell; activity and offensive posting did not, and the content people read became only slightly less toxic. That weakens the idea that offensive content is a main driver of engagement on every platform. It does not test political attitudes.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): claims: `[[outrage-is-socially-reinforced-online]]`; frontier: `[[frontier-feeds-and-polarization]]`, `[[hypothesis-hostile-content-dose]]`, `[[hypothesis-hostility-edge-from-ranking]]`, `[[hypothesis-network-level-feed-effects]]`, `[[review]]`.

[[engagement-ranking]], [[moral-outrage]].
