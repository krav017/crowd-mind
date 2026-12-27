---
id: godinho-de-matos-2016-culling-the-herd
type: source-note
title: "Culling the Herd: Using Real-World Randomized Experiments to Measure Social Bias with Known Costly Goods"
authors: ["Godinho de Matos, Miguel", "Ferreira, Pedro", "Smith, Michael D.", "Telang, Rahul"]
year: 2016
venue: "Management Science, 62(9), 2563-2580"
doi_or_url: 10.1287/mnsc.2015.2258
verified: true
verified_via: https://api.openalex.org/works/doi:10.1287/mnsc.2015.2258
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
    - "record re-fetched by the skeptic at https://api.openalex.org/works/doi:10.1287/mnsc.2015.2258; title, authors, year, venue, pages and every number compared with the opened abstract; no retraction flag; wording is not close to the abstract"
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'absence-triage-T1 X0093 (L-B)'
  opened:
  - 'https://api.openalex.org/works/doi:10.1145/3178876.3186160 (200): Lederrey and West, abstract read; half a standard deviation, 20 or more ratings.'
  changed:
  - 'Replication and critique: sentences added for Lederrey and West 2018, an observational study that found a lasting first-rating effect, with the difference in setting stated.'
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read by the skeptic; fixed in place: \"free ratings of beers there\" became \"ratings of beers on two rating sites there\". Source of the check: Neither the OpenAlex abstract of doi 10.1145/3178876.3186160 nor the lederrey-2018-when-sheep-shop note says the ratings were free. The other Lederrey figures match.", verdict: minor, signature: "signature written 2026-12-27 by the orchestrator on the owner's approval, from the skeptic's verdict recorded in commit 4dd8e51; note unchanged since"}
---
## Thesis
In a real paid market for well-known films, rigged peer ratings move choices at first, then the market corrects.

## Method
A randomized field experiment with a large telecommunications company's video-on-demand service. Movies were artificially moved up or down in peer-rating lists, and later consumer behaviour and ratings were tracked. Movies cost money and were known to consumers. Record and abstract opened on OpenAlex. No sample size is in the abstract.

## Key findings
- Peer ratings influenced consumer behaviour independently of quality.
- There was little evidence of lasting bias from herding.
- Promoted or demoted movies returned to their true quality position fairly quickly.
- The authors suggest, tentatively, that outside information about quality explains the difference from earlier studies.

## Replication and critique
The OpenAlex record opened on 2026-12-13 carries no retraction flag. No replication was found in OpenAlex searches on 2026-12-13. It agrees with [[van-de-rijt-2019-self-correcting]] that manipulated rankings self-correct, and with the recovery of the best songs in [[salganik-2008-leading-herd-astray]]. It stands against lasting effects in [[muchnik-2013-social-influence-bias]], where the items were user comments on a news site, not priced goods. One more note in the library conflicts with the quick correction found here: [[lederrey-2018-when-sheep-shop]], an observational natural experiment that matched the same beers across two rating sites. After a very high first rating the second rating was about half a standard deviation higher than after a very low one, and the effect was still noticeable after 20 or more ratings. The settings differ: ratings of beers on two rating sites there, paid and well-known films here.

## What it changes in the map
It supports the short-run effect of a popularity signal and opposes lasting unpredictability where goods are costly and already known. It marks outside quality information as the boundary condition.

## Cards that depend on it
Cumulative advantage. Self-correcting markets. Social influence bias in ratings.
