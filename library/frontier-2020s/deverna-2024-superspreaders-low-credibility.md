---
id: deverna-2024-superspreaders-low-credibility
type: source-note
title: "Identifying and characterizing superspreaders of low-credibility content on Twitter"
authors: ["DeVerna, Matthew", "Aiyappa, Rachith", "Pacheco, Diogo", "Bryden, John", "Menczer, Filippo"]
year: 2024
venue: "PLoS ONE, 19(5), e0302201"
doi_or_url: 10.1371/journal.pone.0302201
verified: true
verified_via: https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0302201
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
  fixes:
    - "record re-fetched at Crossref and OpenAlex; every number re-read in the PLOS article XML; no change needed"
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. Wording-only change.", verdict: pass}
---
## Thesis
A very small set of Twitter accounts starts most of the low-credibility content that gets reshared. These accounts can be picked out months ahead with simple measures of past behaviour.

## Method
Observational study by the Indiana University group. The data are a 10% sample drawn from all public tweets, January to October 2020. The authors kept every tweet linking to one of 738 low-credibility sources on a list compiled by fact-checkers: 2,397,388 tweets from 448,103 users. Accounts were ranked on January and February data, then removed one by one from the retweet network of the next eight months to see how much low-credibility resharing disappeared. Record and abstract opened on OpenAlex; the full article was read on the publisher page.

## Key findings
- Removing the 10 top-ranked accounts removed about 34% of retweeted low-credibility content in the following eight months. The authors put these 10 at 0.003% of active accounts.
- Removing the top 1,000 accounts, 0.25% of those who posted, removed 73 to 78%.
- 52% of the superspreader accounts reviewed by hand were political.
- Superspreaders included pundits with large followings, low-credibility outlets and accounts tied to them.
- Prominent superspreaders were less often suspended than obscure ones.

## Replication and critique
No retraction (OpenAlex). No citing replication or critique was found in an OpenAlex search of citing titles. This is a third research group, with different data, a different year and a different source list from [[grinberg-2019-fake-news-twitter]] and [[guess-2020-untrustworthy-websites]]. It names the 2016 Twitter result as the hypothesis it confirms. It is not a direct replication. The unit is an account, not a registered voter, so outlets and pundits are counted next to ordinary people. The measure is retweets of posts an account originated, not exposures and not a user-share of all shares. The study period ends before the November 2020 election. Fake news is again defined by source lists. It was not preregistered as far as the text shows.

## What it changes in the map
It adds an outside team to the finding that sharing of listed low-credibility sources on Twitter is extremely top-heavy. It also shows the heavy accounts are stable over months, which the earlier studies did not test.

## Cards that depend on it
Exposure concentration. Supersharers and superspreaders, see [[baribi-bartov-2024-supersharers]].
