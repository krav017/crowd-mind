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
last_checked: 2026-12-27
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
redteam_fix_r1: {date: 2026-12-26, changed: "Replication and critique: the held Reddit experiment glenski-2017 added as a partial failure to reproduce the comment result and the asymmetry; map line limited to this site; deps line lists citing files"}
skeptic_redteam_fix_r1: {date: 2026-12-27, checked: "git diff 81371a7 read line by line. OpenAlex abstract of glenski-2017 (doi 10.1145/2963104) opened today: posts up 11.02% on average after a positive treatment, no such effect on comments, final ratings down 5.15% for posts and 37.4% for comments after a negative one, contrary to related work. All figures and directions agree; authors differ from this paper's. The OpenAlex abstract and Crossref record of this paper opened: 32% and 25%, asymmetric herding, one site, no update notice. The omission is cured and not over-corrected: the positive effect on posts is stated first. Minor fix in place: the card reflexivity has cited the note since commit 6693a36 and is added to the deps line.", verdict: minor}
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
Crossref lists no retraction. The record links a published exchange in Science (doi 10.1126/science.342.6164.1315-b, the authors' response to a comment); I did not open it. The experiment ran on one site whose name is not given in the summary. It is independent of the Music Lab group and agrees with [[salganik-2006-music-lab]] and [[salganik-2008-leading-herd-astray]] that early signals move later choices. The asymmetry also supports the self-correction argument in [[van-de-rijt-2019-self-correcting]]: crowds repair unfair negatives. [[van-de-rijt-2014-success-breeds-success]] finds similar effects on other platforms. A later randomized test on Reddit by another team, [[glenski-2017-rating-effects-reddit]], reproduced only part of the result. A small random up-vote raised the final rating of posts by 11.02% on average, but did nothing for comments, and comments are the item type treated here. Down-votes stuck: final ratings fell by 5.15% for posts and 37.4% for comments, which its authors note runs contrary to related work. So the upward-only asymmetry found here did not carry over to that platform. Two later field studies bear on whether such a bias lasts. [[godinho-de-matos-2016-culling-the-herd]], a randomized experiment in a paid video-on-demand market, found little lasting bias: films pushed up or down the rating lists went back to their true rank fairly quickly. [[lederrey-2018-when-sheep-shop]], an observational natural experiment on two beer-rating sites, found that the pull of a first rating could still be seen once a beer had 20 ratings or more.

## What it changes in the map
It moves the popularity claim from an artificial market to a live one, at scale, with random assignment. It adds a direction: on this site herding was stronger upward than downward. A Reddit test found that down-votes stuck, so the asymmetry is not a general property of rating systems.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[cumulative-advantage]]`, `[[feedback-loops]]`, `[[reflexivity]]`, `[[social-proof]]`; claims: `[[social-influence-makes-hits-unpredictable]]`; other notes: `[[aral-2009-influence-homophily]]`, `[[bol-2018-matthew-effect-funding]]`, `[[cai-2009-observational-learning-restaurant]]`, `[[glenski-2017-rating-effects-reddit]]`, `[[godinho-de-matos-2016-culling-the-herd]]`, `[[lederrey-2018-when-sheep-shop]]`, `[[salganik-2008-leading-herd-astray]]`, `[[van-de-rijt-2014-success-breeds-success]]`, `[[van-de-rijt-2019-self-correcting]]`.
