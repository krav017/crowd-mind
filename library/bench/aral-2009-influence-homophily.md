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
last_checked: 2026-12-26
review:
  verdict: pass
  date: 2026-12-13
librarian_wording_p8: {date: 2026-12-20, runs: 2, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits.", verdict: pass}
---
## Thesis
Much of what looks like contagion in network data is homophily. Matching similar users over time removes most of the apparent peer effect.

## Method
Observational study with a dynamic matched-sample design. The data cover 27.4 million users of an instant messaging network that spans the globe. They record, day by day, who adopted a mobile service application, and add behavioural, demographic and geographic records. Users with adopter friends were matched to similar users without them. Abstract read on OpenAlex.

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
