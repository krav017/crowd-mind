---
id: ross-arguedas-2022-echo-chambers-review
type: source-note
title: "Echo chambers, filter bubbles, and polarisation: a literature review"
authors: ["Ross Arguedas, Amy", "Robertson, Craig T.", "Fletcher, Richard", "Nielsen, Rasmus Kleis"]
year: 2022
venue: "Reuters Institute for the Study of Journalism, University of Oxford"
doi_or_url: 10.60625/risj-etxj-7k60
verified: true
verified_via: https://reutersinstitute.politics.ox.ac.uk/echo-chambers-filter-bubbles-and-polarisation-literature-review
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: review
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-20
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched; metadata, numbers and wording compared with the opened abstract"
    - "added to Replication and critique: Terren and Borge 2021 systematic review"
    - "red-team 2026-12-13: FAIL on wording, fixed in place. Three Key findings bullets tracked the executive summary closely, one with an unquoted run of eight words, on top of the one allowed quote. Bullets rewritten in own words. Numbers (six to eight percent, 19 January 2022) confirmed on the institute page"
librarian_wording_p8: {date: 2026-12-20, runs: 2, change: "reworded runs shared with the source text; no fact changed"}
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'absence-triage-T1 X0072 (L-A); Appendix A'
  opened:
  - 'https://api.openalex.org/works/doi:10.12840/issn.2255-4165.028 (200): Terren and Borge, abstract read; 55 studies.'
  changed:
  - 'Replication and critique: the name-and-DOI citation of the systematic review became a link to its note; the stale no-note clause was cut.'
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. Links that replace name-and-DOI citations: each target note exists, is verified: true and carries the same DOI; the kept sentence agrees with that note. terren-2021 note holds 55 studies.", verdict: pass}
---
## Thesis
Social science evidence shows online echo chambers are much rarer than public debate assumes. Algorithmic selection tends to widen news diets slightly. The link between media use and polarisation is mixed.

## Method
Narrative literature review published as an institute report on 19 January 2022. It covers work on the existence, causes and effects of echo chambers, and on science discussion online. It is not a meta-analysis and is not a journal article. The executive summary was read on the institute's page.

## Key findings
- Studies in the United Kingdom put 6 to 8% of the public inside echo chambers of politically partisan online news.
- In the United Kingdom, the United States and several other countries, the typical person draws news from a mix of outlets. The share relying on partisan outlets alone is small, often a few percent.
- Algorithmic selection by search engines and social platforms tends to widen the range of news people see, by a small margin. The filter bubble idea predicts the reverse.
- Echo chambers that do exist come mostly from choice: a small group of strong partisans opts in.
- Evidence on polarisation is mixed and thin outside the United States.

## Replication and critique
Not a peer-reviewed article, and no retraction concept applies. Its conclusions match survey work such as [[dubois-2018-echo-chamber-overstated]] and browsing studies such as [[flaxman-2016-filter-bubbles]]; its reference list was not checked. Its focus is news use. Network studies that measure who interacts with whom reach a starker result, see [[cinelli-2021-echo-chamber-effect]]. The gap between the two is mostly definitional: news diet versus interaction network. A peer-reviewed systematic review exists: [[terren-2021-echo-chambers-systematic-review]] reviewed 55 studies. Every study that found clear echo chambers used digital trace data. Every study that found none used self-reports. The method chosen predicts the answer.

## What it changes in the map
It is the main opposing synthesis for the claim that most people live in echo chambers. In one phrase from its summary, they are "much less widespread than is commonly assumed".

## Cards that depend on it
Echo chambers and selective exposure, see also [[nyhan-2023-like-minded-sources]].
