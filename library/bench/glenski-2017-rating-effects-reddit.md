---
id: glenski-2017-rating-effects-reddit
type: source-note
title: "Rating Effects on Social News Posts and Comments"
authors: ["Glenski, Maria", "Weninger, Tim"]
year: 2017
venue: "ACM Transactions on Intelligent Systems and Technology, 8(6), 1-19"
doi_or_url: 10.1145/2963104
verified: true
verified_via: https://api.openalex.org/works/doi:10.1145/2963104
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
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
    - "record re-fetched by the skeptic at https://api.openalex.org/works/doi:10.1145/2963104; title, authors, year, venue, pages and every number compared with the opened abstract; no retraction flag; wording is not close to the abstract"
    - "evidence_type changed from replication to primary-study: the full text (https://arxiv.org/pdf/1606.06140v1) presents the work as a new design that differs from Muchnik on four points, and on comments, the item type Muchnik treated, the positive vote had no effect"
    - "added the two sample sizes and the platform name, read in the arXiv full text"
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read by the skeptic; rewording only: every changed sentence and record line compared with the old one; numbers, units, names, dates, direction, comparison group and hedges unchanged; numbers also compared by script", verdict: pass, signature: "signature written 2026-12-27 by the orchestrator on the owner's approval, from the skeptic's verdict recorded in commit 4dd8e51; note unchanged since"}
---
## Thesis
A single random vote on a social news item changes where its score ends up.

## Method
Two large in vivo experiments on a social news platform. Posts and comments received a small random rating treatment, up or down, and their later ratings were compared with untreated controls. Record and abstract opened on OpenAlex. The full text on arXiv (https://arxiv.org/pdf/1606.06140v1, opened by the skeptic on 2026-12-13) names the platform as Reddit and gives the sizes: 93,019 posts in the first experiment and 128,316 comments in the second.

## Key findings
- On posts, positive treatment produced an average rise of 11.02% in the final rating.
- Positive treatment on comments showed no herding effect.
- Negative treatment lowered final ratings: by 5.15% for posts and 37.4% for comments.
- Treated posts were 24.6% more likely to reach a rating of 2,000 or more. Comments given the negative treatment were 46.6% less likely to.

## Replication and critique
The OpenAlex record opened on 2026-12-13 carries no retraction flag. It reuses the random-vote idea of [[muchnik-2013-social-influence-bias]] on another platform with another team. The skeptic retyped it from replication to primary-study. The authors list four ways their design differs from Muchnik's. The result is mixed: a positive push worked on posts, but not on comments, and comments are the item type Muchnik treated. It disagrees on negative pushes: Muchnik saw them corrected, and this study saw them stick. The positive effect is also smaller here than the 25% in Muchnik.

## What it changes in the map
It adds a second platform and lab for the positive early-vote effect, for posts only. For comments it fails to reproduce the positive effect. It also shows the size and the fate of negative pushes vary by platform and by item type.

## Cards that depend on it
Social influence bias in ratings. Cumulative advantage. Herding in online ratings.
