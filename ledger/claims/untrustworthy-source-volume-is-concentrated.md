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
last_checked: 2026-12-27
librarian_countersign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read; two small rewordings and one new block (Outside the sentence). Rewordings: 23% of users on Facebook and 11% on Instagram for 80% of exposure; a one-in-ten sample of public tweets. Same figures and meaning. New block against its notes. altay-2026: 443 studies, almost no logged exposure data for video or messaging platforms (pp. 11-12), 5 of 19 concentration studies state the top 1%, median 70%, range 37% to 80% (pp. 1, 9), Twitter/X in 13 of 19 (p. 4), single author, preprint, examples drawn from grinberg-2019 and guess-2020: match. dahlke-2026: 1,069 US adults (p. 25), 16.5% against 26.1% in 2020 (p. 7), 46.0 against 22.8 visits among the exposed with interval 23.4 to 68.6 and a one-tailed test (p. 8), same team and panel design as moore-2023, preprint, no top-group share of volume: match; the note itself records that the 2023 abstract gives 26.2% where this paper gives 26.1%, and the claim attributes each figure to its own paper. chen-2023: 1,181 people, 1.7% (0.0 to 5.6) and 0.6% (0.0 to 4.6) of participants supplied 80% of minutes on alternative and extremist channels (Results, Fig. 2), channels sorted by type: match. Lists: 6 slugs exist, all verified true (guess-2020-untrustworthy-websites reads draft pending the g-k signatures). Grade solid re-applied in units. The validator gives 4 supporting units, one of them large and preregistered. A stricter count that joins notes sharing any author (the Meta paper lists Guess and Nyhan, who wrote the browsing study, and Lazer, senior author of the 2016 Twitter study; those links are not recorded as shares_authors_with) gives 2 units: the joined one with the large preregistered study, and deverna-2024, which shares no author with the other four. Still at least two independent units, so the rule is met either way. Unread-erratum rule: Crossref records for all five supporting DOIs opened today; none lists a correction or retraction. Unchanged since 2026-12-13; no history row owed. wording_check offline cross: 0 prose hits.", verdict: pass}
review:
  verdict: minor
  date: 2026-12-13
  fixes:
    - "red-team pass: every number re-read in the opened full texts (PMC13418747, PMC7239673, PLOS XML) and the Grinberg abstract; no number changed. Two caveats tightened: sharing on Facebook has been measured but without a user-share figure, and the Meta data period included platform policy changes."
    - "second red-team pass: abstracts re-fetched on OpenAlex and PubMed; the Meta, DeVerna and Guess numbers in this file re-read in the PMC and PLOS full texts; no number changed and no retraction found. Three caveats added to Limits: the DeVerna tweet sample is not limited to the United States, the Twitter exposure figure rests on one 2016 study, and the Facebook and Instagram figures rest on one study. Grade unchanged."
grade_history:
  - {date: 2026-12-13, grade: solid, reason: "narrow version split from fake-news-exposure-is-concentrated: three first authors with three separate datasets report a user-share statistic, and one of them is a large preregistered whole-platform study"}
skeptic_fix_p8:
  date: 2026-12-20
  agent: skeptic
  triage:
  - 'absence-triage-T3: T3-12 (A1203)'
  opened:
  - 'library/frontier-2020s/dahlke-2026-ai-untrustworthy-websites-2024.md, read in full (verified: true; note status draft after a wording pass; group moore-dahlke-hancock-yougov-pulse, shared with moore-2023 in the opposing list).'
  - 'https://api.crossref.org/works/10.31234/osf.io/qtdmg_v1 (200) and the PDF https://osf.io/download/jnakm/ (200): 16.5%, 26.1% and 44.3% on printed p. 7; 22.8 to 46.0 with interval 23.4 to 68.6, one-tailed, on p. 8. Text search of the PDF for a top-share statistic (top 1, top 10, account for, gini): none in the main text.'
  - 'library/frontier-2020s/altay-2026-misinformation-prevalence-review.md, read in full (verified: true, status verified, evidence_type review).'
  - 'PDF https://osf.io/download/6aad58a2b9bb74b5ddebb275/ (200): abstract p. 1 (median 70% for the top 1%); results section and Figure 5 caption (5 studies give exactly the top 1%, range 37-80%); discussion (video and messaging platforms almost without logged exposure data).'
  - 'library/frontier-2020s/chen-2023-youtube-subscriptions.md, read in full (verified: true; note status draft after a wording pass).'
  - 'https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10468121 (200): Results, Fig. 2 paragraph: 1.7% (0.0 to 5.6) and 0.6% (0.0 to 4.6) of participants for 80% of time.'
  changes:
  - 'What would change the grade, last paragraph: the lines that video platforms and every year after 2020 were untested, and that no meta-analysis exists, are replaced by four dated bullets that say what the library holds for messaging apps, for 2024, for video and for pooling, each with its limit.'
  - 'Why this grade: two runs of 7 or more tokens shared with the bergeron-boutin-2026 and deverna-2024 full texts reworded (user shares on the two Meta platforms; the tweet sample); no fact changed.'
  lists: 'unchanged. dahlke-2026 is a 2024 wave, outside the years in the claim sentence, and reports no user share. chen-2023 classes channels by type, not sources by a trust list. altay-2026 summarises primary studies that are already listed. All three are cited in the body only.'
  grade_effect: 'none; solid stands. Rule re-applied from the note frontmatter on 2026-12-20: five supporting notes, all verified true; deverna-2024 shares no author with the others; bergeron-boutin-2026 is typed large-preregistered; grinberg-2019 and baribi-bartov-2024 are one group. At least two independent units and one large preregistered study.'
  twins: 'python3 tools/twins.py for the three slugs: copies in frontier/frontier-misinformation-and-correction.md and frontier/review.md already carry the 2024 wave, the review and the YouTube shares; no other ledger file cites dahlke-2026 or altay-2026. ledger/claims/fake-news-exposure-is-concentrated.md line 51 holds for its own measure and was not changed.'
  status_change: verified to draft; reviewer_agent cleared; needs the librarian countersign.
carryback_p8: {date: 2026-12-27, added: [altay-2023-misinformation-on-misinformation], thin_lines_changed: 2}
librarian_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 read. grinberg, bergeron-boutin, deverna, guess-2020, baribi-bartov, moore-2023, guess-2019, dahlke-2026 and altay-2023 notes opened; the published Dahlke abstract re-opened (16.5%, 46.0 visits, 6.5%): match. Units: 4 for by the validator; 2 on a strict author count, with Meta, Guess, Grinberg and Baribi-Bartov joined through Guess, Nyhan and Lazer, and DeVerna apart. One is large and preregistered, so solid holds on both counts. 1 against. wording_check --offline --cross: 0 prose hits.", verdict: pass}
---
## Why this grade

Parent claim: [[fake-news-exposure-is-concentrated]]

Three teams with separate data report how volume is spread across users. [[grinberg-2019-fake-news-twitter]]: among registered voters on Twitter in 2016, 1% received 80% of exposures and 0.1% produced nearly 80% of shares. [[bergeron-boutin-2026-untrustworthy-sources-meta]]: among all active adult users in 2020, 23% of users on Facebook and 11% on Instagram accounted for 80% of exposure. It is a large preregistered project and meets the rule. [[deverna-2024-superspreaders-low-credibility]]: in a 10% sample of 2020 tweets, removing the top 1,000 accounts, 0.25% of posters, removed 73 to 78% of retweeted low-credibility content. [[guess-2020-untrustworthy-websites]] adds web browsing in 2016: 62% of visits came from the 20% with the most conservative diets. [[baribi-bartov-2024-supersharers]] repeats the Twitter result for 2020 inside the first group.

Limits. The skew differs by platform by more than a factor of ten. On Facebook it is a fifth of users, not a fringe. The Meta study shares two co-authors with the browsing study and its data cannot be re-run by outsiders. It also lists the senior author of the 2016 Twitter study among its 30 authors (author list opened at https://api.openalex.org/works/doi:10.1126/sciadv.adz6502 by the reviewer). The first authors and the datasets differ, so the rule is still met, and the Indiana Twitter study shares no author with either. The DeVerna unit is accounts, outlets included, not people. Its tweets are a one-in-ten sample of public tweets, not limited to accounts in the United States. The Twitter exposure figure rests on one study, [[grinberg-2019-fake-news-twitter]], for 2016; the other Twitter sources measure sharing. The Facebook and Instagram figures rest on one study. A stated user-share figure for sharing exists for Twitter only. On Facebook in 2016, 1,090 of 1,191 linked respondents shared no article from a fake news domain. By the library note's own arithmetic, 13 people made between about 40% and 69% of the shares ([[guess-2019-fake-news-facebook]], Replication and critique). The paper's main text states no such figure, and 13 people is a small base. The Meta paper states that Meta changed its policies during the data period, so its levels describe that period. Sources are defined by lists, and results hinge on that choice, as [[altay-2023-misinformation-on-misinformation]] argues without new data.

Strongest counter-evidence: [[moore-2023-untrustworthy-websites-2020]] found 26.2% of Americans visited an untrustworthy site at least once in 2020. Concentrated volume does not mean rare contact, and it says nothing about harm.

## What would change the grade

Down to contested:
- A study with comparable whole-platform or panel data in which the top fifth of users accounts for less than half of exposure to listed sources.
- Evidence that source lists miss most false content and that item-level false content is spread evenly across users.
- A failed attempt to reproduce the Meta figures from independent data such as a browser or app panel for 2020.

The claim must be narrowed further, not downgraded, if data from another country show a flat distribution. It covers the United States only.

Outside the sentence, as of 2026-12-20:

- Closed messaging apps: no note in the library measures who accounts for the volume there. A systematic review of 443 studies found almost no logged exposure data for video or messaging platforms ([[altay-2026-misinformation-prevalence-review]], Key findings, pp. 11-12).
- After 2020: the library holds one browsing panel, from the 2024 election. It comes from the team behind the 2020 panel in the opposing list, so it is not an independent leg. Of 1,069 US adults (p. 25), 16.5% visited an untrustworthy site, sites written by AI not counted (those reached 6.5%, p. 16), against 26.1% in the 2020 wave, and the exposed made 46.0 visits on average, up from 22.8 ([[dahlke-2026-ai-untrustworthy-websites-2024]], Key findings, pp. 7-8). The interval on 46.0 runs from 23.4 to 68.6 and the test is one-tailed. The authors read the pattern as heavier use by fewer people. The note records no share of volume held by a top group of users, so the 2024 wave cannot be set beside the user shares in the claim sentence. The study appeared in Nature Communications on 19 December 2026 (doi 10.1038/s41467-026-80223-2). The figures and pages here come from the version 1 preprint; the note finds the main ones unchanged in the published abstract.
- Video: the nearest measure sorts channels by type, not by a trust rating of sources. In a 2020 US panel of 1,181 people, 1.7% of participants supplied 80% of the minutes on alternative-channel videos and 0.6% on extremist-channel videos, with intervals of 0.0 to 5.6 and 0.0 to 4.6 ([[chen-2023-youtube-subscriptions]], Key findings; Results, Fig. 2). No note applies a source list to video viewing.
- Pooling: no pooled meta-analysis is in the library. The systematic review reports study-level medians. Across the 5 studies that state a share for exactly the top 1% of users, the median share of exposure or sharing is 70%, range 37% to 80% ([[altay-2026-misinformation-prevalence-review]], Key findings, pp. 1, 9). 13 of its 19 concentration studies use Twitter/X (p. 4). It is a single-author preprint, and its examples draw on [[grinberg-2019-fake-news-twitter]] and [[guess-2020-untrustworthy-websites]], which are already in this claim (note, Replication and critique). It agrees with the Twitter half of the sentence and adds no independent leg.

A stated user-share figure for sharing on Facebook and on Instagram, from a sample larger than 1,191 people, would let the sentence cover sharing on all three platforms.
