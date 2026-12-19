---
id: baribi-bartov-2024-supersharers
type: source-note
title: "Supersharers of fake news on Twitter"
authors: ["Baribi-Bartov, Sahar", "Swire-Thompson, Briony", "Grinberg, Nir"]
year: 2024
venue: "Science, 384(6699), 979-982"
doi_or_url: 10.1126/science.adl4435
verified: true
verified_via: https://api.openalex.org/works?search=Supersharers%20of%20fake%20news%20on%20Twitter&per-page=1
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: frontier
evidence_type: primary-study
independence_group: lazer-twitter-voter-panel
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-19
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched; metadata, numbers and wording compared with the opened abstract"
librarian_wording_r6:
  date: 2026-12-19
  agent: librarian
  changed:
    - before: "... the fake news shared on Twitter by a panel of hundreds of"
      after: "... the fake news that a Twitter panel of hundreds of thousands shared."
    - before: "- 2,107 voters accounted for 80% of the fake news shared by"
      after: "- 2,107 voters accounted for 80% of all fake news that the"
    - before: "- These supersharers reached 5.2% of registered voters on the platform."
      after: "- These supersharers reached 5.2% of the platform's registered voters."
review_wording_r6:
  date: 2026-12-19
  agent: skeptic
  verdict: pass
  checked: "Rewording only; meaning, numbers and links unchanged against the diff."
  run_check: "OpenAlex abstract re-fetched by DOI; no run of 7 or more tokens in the body is shared with it."
---
## Thesis
In the 2020 election, a few thousand ordinary voters produced most of the fake news that a Twitter panel of hundreds of thousands shared. They did it by hand, through persistent retweeting.

## Method
Observational study of a panel of 664,391 registered United States voters on Twitter during the 2020 presidential election. The authors identified the accounts responsible for most fake news sharing and described their reach and traits. Record and abstract opened on OpenAlex.

## Key findings
- 2,107 voters accounted for 80% of all fake news that the whole panel shared.
- These supersharers reached 5.2% of the platform's registered voters.
- Women, older adults and registered Republicans were overrepresented among them.
- Their volume did not appear automated; it came from manual, persistent retweeting.

## Replication and critique
No retraction (OpenAlex). Two of the three authors also wrote [[grinberg-2019-fake-news-twitter]], and the method is the same, so this is a second election from one line of work, not independent confirmation. Independent support comes from [[guess-2019-fake-news-facebook]] and [[guess-2020-untrustworthy-websites]]. The reach figure matters: a tiny set of sharers can still put content before a much larger audience.

## What it changes in the map
It shows the concentration of sharing persisted from 2016 to 2020, and that concentrated supply does not mean negligible reach.

## Cards that depend on it
Exposure concentration. Humans versus bots as amplifiers, see also [[monsted-2017-twitter-bots]].
