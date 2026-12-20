---
id: lederrey-2018-when-sheep-shop
type: source-note
title: "When Sheep Shop: Measuring Herding Effects in Product Ratings with Natural Experiments"
authors: ["Lederrey, Gael", "West, Robert"]
year: 2018
venue: "Proceedings of the 2018 World Wide Web Conference (WWW 2018), 793-802"
doi_or_url: 10.1145/3178876.3186160
verified: true
verified_via: https://api.openalex.org/works/doi:10.1145/3178876.3186160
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
    - "record re-fetched by the skeptic at https://api.openalex.org/works/doi:10.1145/3178876.3186160; title, authors, year, venue, pages and every number compared with the opened abstract; no retraction flag; wording is not close to the abstract"
librarian_wording_p8: {date: 2026-12-20, runs: 2, change: "reworded runs shared with the source text; no fact changed"}
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'fix-skeptic-ledger-handoffs, librarian item 6 (Cards line)'
  opened: []
  changed:
  - 'Cards that depend on it: the files that cite the note now are named (checked by grep on 2026-12-20). No fact changed.'
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits Cards line: citing files re-listed by grep today and compared with the names given. Outside library/ only the ledger claim social-influence-makes-hits-unpredictable cites it; no card.", verdict: pass}
---
## Thesis
The first rating a product happens to get pulls later ratings toward it, and the pull lasts.

## Method
A natural experiment, observational. The same beers were matched across two rating sites. The authors compared cases where a beer's first rating was high on one of the sites and low on the other. This holds product quality roughly constant. Record and abstract opened on OpenAlex.

## Key findings
- After a very high first rating, the second rating averaged half a standard deviation above the second rating that followed a very low first rating for the same beer.
- The effect was still visible after 20 or more ratings.
- The abstract gives no count of beers or ratings.

## Replication and critique
The OpenAlex record opened on 2026-12-13 carries no retraction flag. It is not randomized, so site differences could confound it; the matched design reduces but does not remove that risk. It agrees in direction with the randomized studies [[muchnik-2013-social-influence-bias]] and [[glenski-2017-rating-effects-reddit]]. It conflicts with the quick correction in [[godinho-de-matos-2016-culling-the-herd]].

## What it changes in the map
It extends the early-signal effect to ratings of a physical consumer product, outside any experimenter's platform. Its weight is below the randomized studies.

## Cards that depend on it
Social influence bias in ratings. Herding in online ratings. Cumulative advantage. As of 2026-12-20 the ledger claim [[social-influence-makes-hits-unpredictable]] cites it; no card does.
