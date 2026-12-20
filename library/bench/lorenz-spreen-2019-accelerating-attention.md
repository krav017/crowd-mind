---
id: lorenz-spreen-2019-accelerating-attention
type: source-note
title: "Accelerating dynamics of collective attention"
authors: ["Lorenz-Spreen, Philipp", "Mønsted, Bjarke", "Hövel, Philipp", "Lehmann, Sune"]
year: 2019
venue: "Nature Communications"
doi_or_url: 10.1038/s41467-019-09311-w
verified: true
verified_via: https://www.nature.com/articles/s41467-019-09311-w
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: primary-study
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-20
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "replaced an unread-results bullet with the article's own statement that knowledge systems show a much weaker trend; added that peak heights stayed stable"
librarian_wording_p8: {date: 2026-12-20, runs: 2, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits", verdict: pass}
---
## Thesis
Popular topics now rise faster and fade faster than before. The authors argue that the cause is supply: more content competes for a fixed amount of public attention, so each topic is used up sooner.

## Method
Longitudinal analysis of several data sets in volume 10, article 1759. The article text lists Twitter hashtags (2013 to 2016), Google Books (100 years), sales of movie tickets (40 years), citations of scientific papers (25 years), Google Trends (2010 to 2018), Reddit (2010 to 2015) and Wikipedia (2012 to 2017). The Twitter corpus held about 43 billion tweets. For each item the authors measure how steeply attention climbs and falls. A simple model of topics competing for finite attention is fitted. Abstract and article text read on the publisher page.

## Key findings
- In 2013 the average hashtag spent 17.5 hours in the hourly top 50; in 2016 it spent 11.9 hours.
- Across domains, gains and losses of attention grew steeper and peaks grew shorter over time.
- The model reproduces the data when the rate of content production and consumption rises.
- The article text says the trend is much weaker in knowledge systems, meaning paper citations and Wikipedia (read by the skeptic on the publisher page). Per-domain numbers were not read. Not verified.
- Peak heights stayed stable in nearly all data sets. What changed is the speed of rise and fall.

## Replication and critique
- No retraction on the OpenAlex record (https://api.openalex.org/works/doi:10.1038/s41467-019-09311-w).
- No independent replication was found in this search. One team, one paper.
- The Twitter series ends in 2016 and the others by 2018. Nothing covers the short-video period.
- Top-50 turnover also depends on platform growth and on how trending lists are built.
- Earlier work measured the shape of decay but not its change across years: [[wu-2007-novelty-collective-attention]] and [[candia-2019-decay-collective-memory]].

## What it changes in the map
It is the single direct test of the shorter-half-life claim, and it supports it up to 2018. With one study and no replication, the claim cannot be graded solid. A fresh test needs the same turnover measure on post-2018 data.

## Cards that depend on it
Collective attention; news cycle speed; attention economy; hype cycle timing.
