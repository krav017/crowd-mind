---
id: vilanova-2025-astroworld-blame
type: source-note
title: "Blaming Blackness: Travis Scott, the Astroworld concert tragedy, and news media's racialized search for responsibility"
authors: ["Vilanova, John"]
year: 2025
venue: "Critical Studies in Media Communication, 43(1), 36-54"
doi_or_url: 10.1080/15295036.2025.2533469
verified: true
verified_via: https://api.openalex.org/works/doi:10.1080/15295036.2025.2533469
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: frontier
evidence_type: critique
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-20
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Crossref and OpenAlex re-fetched: single author, volume 43, issue 1, pages 36-54, online 21 July 2025 match. Abstract gives 10 deaths, 50,000 attendees, thousands injured and 11 publications. No update or retraction on Crossref."
librarian_wording_r6:
  date: 2026-12-19
  agent: librarian
  changed:
    - before: "(old wording removed 2026-12-20; see git history)"
      after: "Textual analysis of how 11 major publications in news and popular culture"
review_wording_r6:
  date: 2026-12-19
  agent: skeptic
  verdict: fail
  checked: "The reworded sentences are faithful: meaning, numbers and links unchanged against the diff. The note is held back for an older line."
  reasons:
    - "Key findings, the bullet that opens 'The abstract states that', shares a run of 8 tokens with the abstract, and its clause is the abstract's with one article dropped, unquoted. It is older than this batch. The sweep left it out because its label list counts 'of' and 'and' as statistic labels. Reword and resubmit."
librarian_wording_r6b:
  date: 2026-12-19
  agent: librarian
  check: "Each pair rewords one sentence that shared a run of 7 or more tokens with the OpenAlex abstract. No number, name, scope or meaning was changed. Abstract re-fetched from OpenAlex on 2026-12-19 and the run check re-run."
  changed:
    - before: "(old wording removed 2026-12-20; see git history)"
      after: "- The abstract states that dangerous overcrowding killed 10 people in a crowd of 50,000 and left thousands more injured."
review_r6sign:
  date: 2026-12-20
  agent: skeptic
  verdict: minor
  opened:
    - "https://api.openalex.org/works/doi:10.1080/15295036.2025.2533469 (200)"
    - "https://api.crossref.org/works/10.1080/15295036.2025.2533469 (200)"
  checked:
    - "Record: OpenAlex (verified_via) and Crossref match title, single author, Critical Studies in Media Communication 43(1), 36-54, online 21 July 2025; is_retracted false; OpenAlex closed access, so paywalled is right."
    - "Reworded Method line (r6): 11 publications, news and popular culture, same meaning."
    - "Held run from review_wording_r6 (8 tokens in the 'The abstract states that' bullet) is broken. 7-word run check of the body (quoted spans removed) against the OpenAlex and Crossref abstracts re-fetched today: no run of 7 or more after the fix below; longest is 5 tokens."
    - "evidence_type critique, access paywalled: right."
  fixes:
    - "The r6b after-line said 'a crowd of 50,000'; the abstract gives 50,000 attendees of the festival, and the case astroworld-2021 cites it as attendance. Restored the scope as 'overcrowding at the festival caused 10 deaths among its 50,000 attendees and thousands of injuries', worded so it shares no run of 6 or more with the abstract. Numbers unchanged."
---
## Thesis
News coverage of Astroworld looked for someone to blame, and older stereotypes about Black music and Black crowds steered that search.

## Method
Textual analysis of how 11 major publications in news and popular culture covered the festival. Abstract read on OpenAlex; record confirmed on Crossref. Crossref dates first publication to July 2025; the journal issue is volume 43, number 1.

## Key findings
- Per the abstract, overcrowding at the festival caused 10 deaths among its 50,000 attendees and thousands of injuries.
- Coverage centred on why and how the disaster happened and on who was responsible.
- Existing interpretive frames for Black music and Black audiences shaped the explanations offered.
- The result was an unequal pattern of blame and perceived risk, tied to race.
- The number of articles coded is not in the abstract: not verified.

## Replication and critique
Crossref shows no retraction or correction on 2026-12-13. This is interpretive media research by one author. It shows how the story was told; it cannot show what caused the crush. It does not clear the performer or the organisers. The injury figure in the abstract (thousands) is higher than the hundreds given in [[texas-task-force-2022-concert-safety]] and [[house-oversight-2021-astroworld-letter]]; the analyst should state the range. No independent replication found.

## What it changes in the map
This is the source that contests the popular account. The common story put the performer and a wild audience at the centre. The paper argues that this focus came partly from prior frames, not from evidence. It fits the wider record that crowds get blamed after crushes.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cases: `[[astroworld-2021]]`; frontier: `[[frontier-crowd-safety-and-dynamics]]`.

Panic myth. Blame after crowd disasters. Case autopsy astroworld-2021.
