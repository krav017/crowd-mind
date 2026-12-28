---
id: eady-2023-ira-exposure-2016
type: source-note
title: "Exposure to the Russian Internet Research Agency foreign influence campaign on Twitter in the 2016 US election and its relationship to attitudes and voting behavior"
authors: ["Eady, Gregory", "Paskhalis, Tom", "Zilinsky, Jan", "Bonneau, Richard", "Nagler, Jonathan", "Tucker, Joshua A."]
year: 2023
venue: "Nature Communications, 14(1), 62"
doi_or_url: 10.1038/s41467-022-35576-9
verified: true
verified_via: https://api.crossref.org/works/10.1038/s41467-022-35576-9
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: nyu-csmap
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched at Crossref, OpenAlex, PubMed or arXiv; metadata, numbers and wording compared with the opened abstract"
librarian_wording_r6:
  date: 2026-12-19
  agent: librarian
  changed:
    - before: "(old wording removed 2026-12-20; see git history)"
      after: "Longitudinal survey data on US respondents, joined to the content of their"
    - before: "(old wording removed 2026-12-20; see git history)"
      after: "- Domestic content, from news media and politicians, far outweighed the Russian"
    - before: "(old wording removed 2026-12-20; see git history)"
      after: "- The authors found no evidence that exposure was meaningfully related to"
review_wording_r6:
  date: 2026-12-19
  agent: skeptic
  verdict: fail
  checked: "The reworded sentences are faithful: meaning, numbers and links unchanged against the diff. The note is held back for an older line."
  reasons:
    - "Key findings, the bullet on concentrated exposure (1% and 70%), shares a run of 8 tokens with the abstract, and the whole bullet follows the abstract's clause with a few words dropped. It is older than this batch. The sweep left it out because its label list counts 'of' as a statistic label. Reword and resubmit."
librarian_wording_r6b:
  date: 2026-12-19
  agent: librarian
  check: "Each pair rewords one sentence that shared a run of 7 or more tokens with the OpenAlex abstract. No number, name, scope or meaning was changed. Abstract re-fetched from OpenAlex on 2026-12-19 and the run check re-run."
  changed:
    - before: "(old wording removed 2026-12-20; see git history)"
      after: "- Exposure was heavily concentrated: 70% of all exposures fell on 1% of users."
review_r6sign:
  date: 2026-12-20
  agent: skeptic
  verdict: pass
  opened:
    - "https://api.openalex.org/works/doi:10.1038/s41467-022-35576-9 (200)"
    - "https://api.crossref.org/works/10.1038/s41467-022-35576-9 (200)"
  checked:
    - "Record: Crossref (verified_via) and OpenAlex match title, six authors, Nature Communications 14(1), article 62, 9 January 2023; is_retracted false; CC BY."
    - "Reworded concentration line (r6b): 70% of exposures on 1% of users, as in the before-line and the abstract. Three reworded r6 lines: same meaning."
    - "Held run from review_wording_r6 (8 tokens in the 1% and 70% bullet) is broken. 7-word run check of the body (quoted spans removed) against the OpenAlex and Crossref abstracts re-fetched today: no run of 7 or more; longest is 6 tokens in the Thesis."
    - "evidence_type primary-study, access open, independence_group nyu-csmap: right."
redteam_fix_r1: {date: 2026-12-26, changed: "Sample size and survey design added from the open full text, opened today; the held observational study of contacted users is carried into Replication and critique with what it does and does not measure; dependents line regenerated."}
skeptic_redteam_fix_r1: {date: 2026-12-27, checked: "git diff 81371a7 read. Full text opened at Europe PMC (PMC9829855, 200), Methods: a three-wave longitudinal survey run by YouGov, 1,496 US respondents who consented to give their Twitter account information. The dutta-2021 sentences compared with that held, verified note (Method, baseline and Replication and critique): posting behaviour only, no control for the calendar, contacted users heavier and more political than the baseline. The auditor's finding is cured, and the Dutta study is not made to support or oppose the null. Dependents line matches a grep run today. 7-word scan against the full text: no run.", verdict: pass}
---
## Thesis
Exposure to the Russian influence campaign on Twitter in 2016 was narrow, landed on committed Republicans, was swamped by domestic content, and shows no meaningful link to changed attitudes or votes.

## Method
Longitudinal survey data on US respondents, joined to the content of their own Twitter feeds during the 2016 campaign. The team counted each respondent's exposures to posts from Russian accounts and related exposure to change in attitudes, polarization and vote choice. Abstract read at Crossref. The sample size is not in the abstract. The full text gives it (Europe PMC, PMC9829855, opened 2026-12-26): 1,496 US respondents in a three-wave survey run by YouGov, all of whom agreed to share their Twitter account information.

## Key findings
- Exposure was heavily concentrated: 70% of all exposures fell on 1% of users.
- Exposure was concentrated among strong Republican identifiers.
- Domestic content, from news media and politicians, far outweighed the Russian content in feeds.
- The authors found no evidence that exposure was meaningfully related to change in attitudes, polarization or voting behaviour.

## Replication and critique
No correction listed at Crossref (update filter checked 2026-12-13); OpenAlex shows no retraction. Limits: one platform (Twitter, not Facebook or Instagram, where the campaign also ran); a survey sample that cannot detect very small effects or effects on a tiny subgroup; no measure of indirect routes such as news coverage of the leaks or agenda effects on journalists. The finding matches [[bail-2020-ira-twitter-attitudes]] from a different team and period. It conflicts with the aggregate correlation in [[ruck-2019-ira-twitter-polls]]. A third held study, [[dutta-2021-ira-contact-behavior]], measures posting behaviour among heavily contacted users, not attitudes or votes, and has no control for the election calendar; it does not touch the null here. Its baseline comparison points the same way on selection: the accounts the campaign reached were unusual users to begin with.

## What it changes in the map
It is the most direct test of the popular claim for 2016 and it comes out null. The exposure pattern, few people, already decided, is the reusable lesson.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[propaganda]]`, `[[synthetic-consensus]]`; claims: `[[mass-persuasion-is-easy]]`, `[[troll-farms-shift-opinion]]`; cases: `[[ira-troll-farm-2016]]`; frontier: `[[frontier-generative-ai-and-synthetic-crowds]]`, `[[hypothesis-ai-persuasion-attention-cap]]`, `[[review]]`; other notes: `[[bail-2020-ira-twitter-attitudes]]`, `[[dutta-2021-ira-contact-behavior]]`, `[[eady-2019-political-bubbles]]`, `[[ferrara-2016-rise-social-bots]]`, `[[gonzalez-bailon-2021-bots-less-central]]`, `[[howard-2018-ira-polarization-report]]`, `[[linvill-2020-troll-factories]]`, `[[mueller-2019-russian-interference-report]]`, `[[ruck-2019-ira-twitter-polls]]`, `[[ssci-2019-russian-social-media]]`.
