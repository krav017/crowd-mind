---
id: linvill-2020-troll-factories
type: source-note
title: "Troll Factories: Manufacturing Specialized Disinformation on Twitter"
authors: ["Linvill, Darren L.", "Warren, Patrick L."]
year: 2020
venue: "Political Communication, 37(4), 447-467"
doi_or_url: 10.1080/10584609.2020.1718257
verified: true
verified_via: https://api.openalex.org/works/doi:10.1080/10584609.2020.1718257
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: frontier
evidence_type: primary-study
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-19
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "Record re-fetched at Crossref and OpenAlex: Political Communication 37(4), 447-467, published 2020-02-05, two authors, not retracted. Dates 9 September 2009 to 21 June 2018 and the five account types are in the abstract."
    - "Fixed: one Key findings line followed the abstract's wording too closely; rewritten."
redteam_round3:
  date: 2026-12-14
  verdict: minor
  auditor: skeptic
  scope: "gate 5 red-team round 3, part B (seed 20261219), from scratch"
  checked:
    - "Crossref (Political Communication 37(4), 447-467, online 5 February 2020, two authors, no update-to) and OpenAlex (verified_via; is_retracted false; closed access, so paywalled is right) re-opened. Dates 9 September 2009 to 21 June 2018, the five handle categories, consistent use within types and the interchangeable-parts comparison all match the abstract. evidence_type primary-study is right."
    - "Critique search: 278 OpenAlex citing works, 200 newest read by title and filtered for comment, reply, replication and critique terms; none is a reply to or reanalysis of this paper. Linked notes eady-2023, bail-2020, mueller-2019 and ssci-2019 exist and are verified."
    - "Wording: only the category names and the phrase naming the accounts studied are shared with the abstract (under 7 words outside proper names)."
  fixes:
    - "Key findings said some accounts posed as local news. The opened abstract names a News Feed type but does not say local; narrowed to 'accounts styled as news feeds'."
    - "Replication and critique said linked-data studies found no attitude change among those exposed. Bail 2020 measured interaction, not exposure, and both notes report no meaningful link rather than no change; reworded to match the two notes."
librarian_wording_r6:
  date: 2026-12-19
  agent: librarian
  changed:
    - before: "- Five account types: Right Troll, Left Troll, News Feed, Hashtag Gamer"
      after: "- Five account types: Left Troll, Right Troll, Fearmonger, Hashtag Gamer and"
review_wording_r6:
  date: 2026-12-19
  agent: skeptic
  verdict: pass
  checked: "Rewording only; meaning, numbers and links unchanged against the diff."
  run_check: "OpenAlex abstract re-fetched by DOI; no run of 7 or more tokens in the body is shared with it."
---
## Thesis
The Internet Research Agency (IRA) worked like a factory. It ran distinct types of Twitter account, each with a set job, and used each type in a consistent way.

## Method
A mixed qualitative and quantitative study of Twitter accounts with known IRA affiliation. The activity covered runs from 9 September 2009 to 21 June 2018. The authors coded account handles into types, then compared how each type behaved day to day and around outside events. The record was confirmed at Crossref (volume 37, issue 4, pages 447-467) and the abstract read at OpenAlex. The number of accounts and tweets was not in the abstract and is not verified here.

## Key findings
- Five account types: Left Troll, Right Troll, Fearmonger, Hashtag Gamer and News Feed.
- Accounts of one type behaved alike. Types differed from each other in routine activity and in how they reacted to events.
- The operation ran personas on both political sides at once, plus accounts styled as news feeds.
- The authors compare the operation to an industrial assembly line: each account type was a standard part with one specialised job.

## Replication and critique
No retraction (OpenAlex flag is false). The study describes supply, not effect. It cannot say whether the accounts moved opinion. The typology rests on the authors' coding of accounts that Twitter chose to release, so undetected accounts are missing. Studies with linked user data found no meaningful link between exposure to, or interaction with, IRA accounts and change in attitudes: [[eady-2023-ira-exposure-2016]], [[bail-2020-ira-twitter-attitudes]]. Official accounts of the same operation: [[mueller-2019-russian-interference-report]], [[ssci-2019-russian-social-media]].

## What it changes in the map
It gives a working taxonomy for spotting coordinated inauthentic accounts. A left and a right persona run by one operator is a detection signal.

## Cards that depend on it
Troll farms and opinion change. Fabricated social proof, for detection only. Coordinated inauthentic behaviour.
