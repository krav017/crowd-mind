---
id: muchnik-2013-social-influence-bias
type: source-note
title: "Social Influence Bias: A Randomized Experiment"
authors: ["Muchnik, Lev", "Aral, Sinan", "Taylor, Sean J."]
year: 2013
venue: "Science, 341(6146), 647-651"
doi_or_url: 10.1126/science.1240466
verified: true
verified_via: https://api.crossref.org/works/10.1126/science.1240466
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: bench
evidence_type: primary-study
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-20
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'absence-triage-T1 X0109 (L-B)'
  opened:
  - 'https://api.openalex.org/works/doi:10.1287/mnsc.2015.2258 (200): Godinho de Matos and colleagues, abstract read.'
  - 'https://api.openalex.org/works/doi:10.1145/3178876.3186160 (200): Lederrey and West, abstract read.'
  changed:
  - 'Replication and critique: two sentences added on persistence, one field experiment that found quick correction and one natural experiment that found a lasting first-rating effect.'
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line. Two added sentences checked against the cached OpenAlex abstracts of doi 10.1287/mnsc.2015.2258 (experiment in a video-on-demand market with paid films, randomized per its title and open text; little lasting bias, quick return to true rank) and doi 10.1145/3178876.3186160 (observational natural experiment, two beer-rating sites, effect seen after 20 or more ratings). wording_check offline: 0 prose hits, 0 quote-rule hits", verdict: pass}
---
## Thesis
One arbitrary early vote shifts the later rating of online content, and the shift is lopsided: a push upward sticks, a push downward is mostly corrected.

## Method
A randomized field experiment run with a social news aggregation site where readers vote on comments. Newly posted comments were randomly given an initial up-vote, a down-vote or nothing. The Crossref record carries the journal's editorial summary, which states that more than 100,000 items were treated; it calls them posts. No preregistration is mentioned on the pages I opened, so this is filed as a large randomized primary study, not as a preregistered one.

## Key findings
- A false positive first vote inflated later scores.
- A false negative first vote had only small long-term effects.
- Effects varied with the topic and with the relationship between commenter and voter.
- The Crossref summary gives no effect sizes. The authors' abstract on OpenAlex (https://api.openalex.org/works/doi:10.1126/science.1240466, opened by the skeptic on 2026-12-13) does: a positive first vote raised the chance of a positive next rating by 32% and raised final ratings by 25% on average.

## Replication and critique
Crossref lists no retraction. The record links a published exchange in Science (doi 10.1126/science.342.6164.1315-b, the authors' response to a comment); I did not open it. The experiment ran on one site whose name is not given in the summary. It is independent of the Music Lab group and agrees with [[salganik-2006-music-lab]] and [[salganik-2008-leading-herd-astray]] that early signals move later choices. The asymmetry also supports the self-correction argument in [[van-de-rijt-2019-self-correcting]]: crowds repair unfair negatives. [[van-de-rijt-2014-success-breeds-success]] finds similar effects on other platforms. Two later field studies bear on whether such a bias lasts. [[godinho-de-matos-2016-culling-the-herd]], a randomized experiment in a paid video-on-demand market, found little lasting bias: films pushed up or down the rating lists went back to their true rank fairly quickly. [[lederrey-2018-when-sheep-shop]], an observational natural experiment on two beer-rating sites, found that the pull of a first rating could still be seen once a beer had 20 ratings or more.

## What it changes in the map
It moves the popularity claim from an artificial market to a live one, at scale, with random assignment. It adds a direction: herding is stronger upward than downward on rating systems.

## Cards that depend on it
Social influence bias in ratings. Cumulative advantage. Positive herding asymmetry.
