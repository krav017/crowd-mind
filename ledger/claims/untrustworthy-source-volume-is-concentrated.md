---
id: untrustworthy-source-volume-is-concentrated
type: claim
claim: "In United States data from 2016 and 2020, a minority of users accounted for most exposure to listed untrustworthy sources: about a fifth or fewer of users on Facebook and Instagram, and 1% or fewer of accounts for exposure and sharing on Twitter"
grade: solid
supporting: [grinberg-2019-fake-news-twitter, bergeron-boutin-2026-untrustworthy-sources-meta, deverna-2024-superspreaders-low-credibility, guess-2020-untrustworthy-websites, baribi-bartov-2024-supersharers]
opposing: [moore-2023-untrustworthy-websites-2020]
status: verified
author_agent: skeptic
reviewer_agent: librarian
last_checked: 2026-12-13
review:
  verdict: minor
  date: 2026-12-13
  fixes:
    - "red-team pass: every number re-read in the opened full texts (PMC13418747, PMC7239673, PLOS XML) and the Grinberg abstract; no number changed. Two caveats tightened: sharing on Facebook has been measured but without a user-share figure, and the Meta data period included platform policy changes."
    - "second red-team pass: abstracts re-fetched on OpenAlex and PubMed; the Meta, DeVerna and Guess numbers in this file re-read in the PMC and PLOS full texts; no number changed and no retraction found. Three caveats added to Limits: the DeVerna tweet sample is not limited to the United States, the Twitter exposure figure rests on one 2016 study, and the Facebook and Instagram figures rest on one study. Grade unchanged."
grade_history:
  - {date: 2026-12-13, grade: solid, reason: "narrow version split from fake-news-exposure-is-concentrated: three first authors with three separate datasets report a user-share statistic, and one of them is a large preregistered whole-platform study"}
---
## Why this grade

Parent claim: [[fake-news-exposure-is-concentrated]]

Three teams with separate data report how volume is spread across users. [[grinberg-2019-fake-news-twitter]]: among registered voters on Twitter in 2016, 1% received 80% of exposures and 0.1% produced nearly 80% of shares. [[bergeron-boutin-2026-untrustworthy-sources-meta]]: among all active adult users in 2020, 23% of Facebook users and 11% of Instagram users accounted for 80% of exposure. It is a large preregistered project and meets the rule. [[deverna-2024-superspreaders-low-credibility]]: in a 10% sample of 2020 tweets, removing the top 1,000 accounts, 0.25% of posters, removed 73 to 78% of retweeted low-credibility content. [[guess-2020-untrustworthy-websites]] adds web browsing in 2016: 62% of visits came from the 20% with the most conservative diets. [[baribi-bartov-2024-supersharers]] repeats the Twitter result for 2020 inside the first group.

Limits. The skew differs by platform by more than a factor of ten. On Facebook it is a fifth of users, not a fringe. The Meta study shares two co-authors with the browsing study and its data cannot be re-run by outsiders. It also lists the senior author of the 2016 Twitter study among its 30 authors (author list opened at https://api.openalex.org/works/doi:10.1126/sciadv.adz6502 by the reviewer). The first authors and the datasets differ, so the rule is still met, and the Indiana Twitter study shares no author with either. The DeVerna unit is accounts, outlets included, not people. Its tweets are a 10% sample of all public tweets, not limited to accounts in the United States. The Twitter exposure figure rests on one study, [[grinberg-2019-fake-news-twitter]], for 2016; the other Twitter sources measure sharing. The Facebook and Instagram figures rest on one study. A user-share figure for sharing exists for Twitter only; [[guess-2019-fake-news-facebook]] measured sharing on Facebook and its abstract gives no such figure. The Meta paper states that Meta changed its policies during the data period, so its levels describe that period. Sources are defined by lists.

Strongest counter-evidence: [[moore-2023-untrustworthy-websites-2020]] found 26.2% of Americans visited an untrustworthy site at least once in 2020. Concentrated volume does not mean rare contact, and it says nothing about harm.

## What would change the grade

Down to contested:
- A study with comparable whole-platform or panel data in which the top fifth of users accounts for less than half of exposure to listed sources.
- Evidence that source lists miss most false content and that item-level false content is spread evenly across users.
- A failed attempt to reproduce the Meta figures from independent data such as a browser or app panel for 2020.

The claim must be narrowed further, not downgraded, if data from another country show a flat distribution. It covers the United States only.

Still untested: closed messaging apps, video platforms, and any year after 2020. No meta-analysis exists. A figure for sharing on Facebook or Instagram would let the sentence cover sharing on all three platforms.
