---
id: rathje-2021-outgroup-animosity
type: source-note
title: "Out-group animosity drives engagement on social media"
authors: ["Rathje, Steve", "Van Bavel, Jay J.", "van der Linden, Sander"]
year: 2021
venue: "Proceedings of the National Academy of Sciences"
doi_or_url: 10.1073/pnas.2024292118
verified: true
verified_via: https://api.openalex.org/works/doi:10.1073/pnas.2024292118
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-20
librarian_wording_r6:
  date: 2026-12-19
  agent: librarian
  changed:
    - before: "(old wording removed 2026-12-20; see git history)"
      after: "... as often as those about the in-group."
    - before: "(old wording removed 2026-12-20; see git history)"
      after: "- As a predictor, out-group language had about 4.8 times the strength"
review_wording_r6:
  date: 2026-12-19
  agent: skeptic
  verdict: pass
  checked: "Rewording only; meaning, numbers and links unchanged against the diff."
  run_check: "OpenAlex abstract re-fetched by DOI; no run of 7 or more tokens in the body is shared with it."
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'absence-triage-T1 Appendix A'
  opened:
  - 'library notes marks-2025-ingroup-solidarity-crises (DOIs match the ones named here; statements compared with each note).'
  changed:
  - 'Studies named by DOI or record address are now links to their notes: marks-2025-ingroup-solidarity-crises. No fact changed.'
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. Links that replace name-and-DOI citations: each target note exists, is verified: true and carries the same DOI; the kept sentence agrees with that note. marks-2025 note holds 62,118 posts and 484 accounts. Stored old wording replaced by pointers: not checked, as the brief allows.", verdict: pass}
---
## Thesis
Posts about the political enemy travel further than posts about one's own side. The authors argue that this gives platforms and posters a perverse reason to produce hostile content.

## Method
Observational analysis of 2,730,215 posts on Facebook and Twitter from news media accounts and members of the United States Congress. Published in volume 118, issue 26, article e2024292118. Word lists flag in-group, out-group, negative and moral-emotional language. Models predict shares, retweets and reactions. Abstract read on OpenAlex.

## Key findings
- Posts about the out-group were shared about twice as often as those about the in-group.
- Each extra out-group term raised the odds of a share by 67%.
- As a predictor, out-group language had about 4.8 times the strength of negative affect words and about 6.7 times the strength of moral-emotional words.
- Out-group language predicted angry reactions. In-group language predicted love reactions.
- The pattern held across party and platform, and was stronger for politicians than for media accounts.

## Replication and critique
- No retraction on the OpenAlex record.
- A later preregistered study of 62,118 posts by 484 partisan accounts found that out-group hostility usually dominates, but in-group solidarity led engagement after the July 2024 crises of each party ([[marks-2025-ingroup-solidarity-crises]]). The effect has a boundary.
- The sample is elite accounts in one country. Ordinary users were not studied.
- Engagement is correlational here. The study does not separate what users choose from what ranking shows them. That step is in [[milli-2025-engagement-divisive-content]].
- It extends [[brady-2017-moral-contagion]].

## What it changes in the map
It shows that the strongest known predictor of sharing is a group-identity marker, not information quality. That is the engagement signal an identity-first feed would learn from.

## Cards that depend on it
Out-group animosity; moral contagion; engagement incentives; identity-first sorting.
