---
id: papasavva-2022-gospel-according-to-q
type: source-note
title: "The Gospel according to Q: Understanding the QAnon Conspiracy from the Perspective of Canonical Information"
authors: ["Papasavva, Antonis", "Aliapoulios, Max", "Ballard, Cameron", "De Cristofaro, Emiliano", "Stringhini, Gianluca", "Zannettou, Savvas", "Blackburn, Jeremy"]
year: 2022
venue: "Proceedings of the International AAAI Conference on Web and Social Media, 16, 735-746"
doi_or_url: 10.1609/icwsm.v16i1.19330
verified: true
verified_via: https://api.openalex.org/works?search=The%20Gospel%20According%20to%20Q%3A%20Understanding%20the%20QAnon%20Conspiracy%20from%20the%20Perspective%20of%20Canonical%20Information&per-page=2
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record and abstract re-fetched at https://api.openalex.org/works/doi:10.1609/icwsm.v16i1.19330 (volume 16, pages 735-746, not retracted); full text re-opened at https://arxiv.org/pdf/2101.08750 and 30,320, 4,961, 4,949, 1.4 million, 546 thousand, 28 October 2017, December 2018, August 2019, November 2019, six tripcode changes in nine months and the five most used tripcodes all found there"
    - "flag strengthened: the December 2018 date for the move to 8chan conflicts with the paper's own statement that a tripcode was active on 8chan from August 2018"
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits", verdict: pass}
redteam_fix_r1: {date: 2026-12-26, changed: "Date of the move to 8chan corrected from the arXiv full text re-opened today: November 2017 per Table 5 and section 5.3, with the section 2.2 date marked as a likely slip; the line that awaited a second source now cites the two held notes with their limits; dependents line regenerated."}
skeptic_redteam_fix_r1: {date: 2026-12-27, checked: "git diff 81371a7 read line by line. arXiv 2101.08750 version 3 opened: Table 5 dates the first 8chan post to 2017-11, section 5.3 gives growth from November 2017 and more than 10,000 posts a day in January 2018, section 2.2 prints December 2018, August 2019 and November 2019, and one tripcode is active from August 2018 until 8chan went down. The two sentences on the second sources compared with the held notes zadrozny-2018 and dezeeuw-2020. Dependents line compared with grep. No run of 7 or more words shared with the paper.", verdict: pass}
---
## Thesis
QAnon can be studied from its source texts, the drops signed Q. The archive of drops is inconsistent across curating sites, and the writing style suggests more than one author.

## Method
Measurement study. The authors drew on six aggregation sites, from which they collected 30,320 drops, 4,961 of them unique; they added the 4chan and 8chan/8kun threads where Q had posted, 1.4 million Reddit posts and 546 thousand Voat posts. They measured agreement between sites, style across tripcodes, topics, and spread on Reddit. Abstract opened on OpenAlex; the timeline and counts below were read in the arXiv full text (arxiv.org/pdf/2101.08750).

## Key findings
- First post: 28 October 2017, on 4chan's /pol/ board, by a user claiming high security clearance.
- The canonical set is 4,949 drops found on at least five sites. Agreement between sites is low, so some drops are doubtful.
- Move to 8chan: November 2017, on the paper's own data. Table 5 dates Q's first 8chan post to 2017-11, and section 5.3 says posting on 8chan's /qresearch/ board grew from November 2017 and passed 10,000 posts a day in January 2018. Section 2.2 says December 2018 instead; that date conflicts with the table and with section 5.3 and is most likely a slip (arXiv full text re-opened 2026-12-26).
- 8chan went down in August 2019 and returned as 8kun in November 2019 (section 2.2; Table 5).
- The Q tripcode changed six times in the first nine months. Style differs between the five most used tripcodes.
- On Reddit, drops first spread inside a few communities. Bans cut the volume but did not remove the material.

## Replication and critique
No retraction (OpenAlex). Stylometry on short, cryptic posts is weak evidence of authorship; the paper claims plural authorship, not identities. The December 2018 date in section 2.2 should not be used. It conflicts with Table 5 and section 5.3 of the same paper, and it sits badly with the paper's account of a tripcode that was active from August 2018 until 8chan went down. The library's second source, [[zadrozny-2018-three-conspiracy-theorists-qanon]], places the move "in November"; its sentence prints no year, and that note reads the year as 2017 from context. [[dezeeuw-2020-tracing-normiefication]] gives archive evidence that 8chan was Q's home soon after the start, with no date. So the November 2017 reading rests on this paper's own table, one news article read in context, and an order of events. Companion work from the same lab covers Voat (10.1145/3442381.3450036).

## What it changes in the map
It fixes the start date and the platform path (4chan in October 2017, 8chan from November 2017, 8kun from November 2019), and shows the single-insider story fails on the texts themselves.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cases: `[[qanon-2017-2021]]`; other notes: `[[dezeeuw-2020-tracing-normiefication]]`, `[[zadrozny-2018-three-conspiracy-theorists-qanon]]`.
