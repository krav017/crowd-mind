---
id: aral-2009-influence-homophily
type: source-note
title: "Distinguishing influence-based contagion from homophily-driven diffusion in dynamic networks"
authors: ["Aral, Sinan", "Muchnik, Lev", "Sundararajan, Arun"]
year: 2009
venue: "Proceedings of the National Academy of Sciences, 106(51), 21544-21549"
doi_or_url: 10.1073/pnas.0908800106
verified: true
verified_via: https://api.crossref.org/works/10.1073/pnas.0908800106
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: primary-study
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-13
review:
  verdict: pass
  date: 2026-12-13
---
## Thesis
Much of what looks like contagion in network data is homophily. Matching similar users over time removes most of the apparent peer effect.

## Method
Observational study with a dynamic matched-sample design. The data cover a global instant messaging network of 27.4 million users and the day-by-day adoption of a mobile service application, plus behavioural, demographic and geographic records. Users with adopter friends were matched to similar users without them. Abstract read on OpenAlex.

## Key findings
- Earlier methods overestimated peer influence on adoption in this network by 300% to 700%.
- Homophily explained more than 50% of the apparent behavioural contagion.
- Some influence remained after matching, so the result is a shrinkage, not a null.

## Replication and critique
No retraction listed. Matching only removes bias from measured traits; [[shalizi-2011-homophily-contagion]] shows that hidden traits can still confound. Later work by the same authors uses randomized designs, which avoid the problem ([[aral-2012-influential-susceptible]], [[muchnik-2013-social-influence-bias]]). The outcome is adoption of one app on one platform, so the size of the bias need not transfer to obesity or mood. It is independent of the Framingham and Add Health teams and supports the critics' side of the debate over [[christakis-2007-spread-obesity]]: naive estimates of spread are inflated several times over.

## What it changes in the map
It puts a number on the homophily problem in one large network. Default assumption for observational contagion estimates: discount heavily.

## Cards that depend on it
Homophily versus influence. Network contagion of health behaviour. Influencer marketing claims.
