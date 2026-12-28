---
id: mitts-2022-anti-vaccine-removal
type: source-note
title: "Removal of Anti-Vaccine Content Impacts Social Media Discourse"
authors: ["Mitts, Tamar", "Pisharody, Nilima", "Shapiro, Jacob"]
year: 2022
venue: "Proceedings of the 14th ACM Web Science Conference 2022 (WebSci '22), pp. 319-326, ACM"
doi_or_url: 10.1145/3501247.3531548
verified: true
verified_via: https://api.crossref.org/works/10.1145/3501247.3531548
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
skeptic_redteam_fix_r1: {date: 2026-12-27, checked: "Diff against 81371a7. Crossref record and OpenAlex abstract opened; no update, not retracted. The new paragraph compared with the held horta-ribeiro-2023 note and that paper's OpenAlex abstract: panel users followed across sites after Parler went offline, movement to other fringe sites, no significant net change in fringe activity; rightly marked as another event and outcome and not a replication. Citing works searched again for replies: only the SSRN paper the note already names. ACM full text not opened, as the note says. Dependents line matches grep.", verdict: pass}
review:
  verdict: minor
  date: 2026-12-13
  checks:
    - "Record re-fetched at Crossref (3 authors, 14th ACM Web Science Conference 2022, pages 319-326, 26 June 2022, no update notice) and OpenAlex (W4283448514, is_retracted false). ACM full text not opened; the note limits findings to the abstract."
    - "Every finding checked against the abstract: 160 Facebook groups, removals tracked April to September 2021, Twitter users who cited the groups, stacked difference-in-differences, 10% to 33% more anti-vaccine keywords in the month after removal, cross-platform reading."
    - "Retraction and comment search: 24 citing works in OpenAlex screened by title; no comment, reply or replication."
    - "Links checked: mccabe-2024-deplatforming-january-6 exists in library/frontier-2020s."
  fixes:
    - "One 7-word run shared with the abstract (the 10-33% sentence) reworded."
librarian_fix:
  date: 2026-12-14
  agent: librarian
  reason: "Replication and critique now links the new note thomas-2023-disrupting-hate-deplatforming (PNAS 10.1073/pnas.2214080120, full text read via Europe PMC PMC10268571) and states how its same-platform result relates to this cross-platform one. Status set to draft for skeptic re-check."
review_gate5_recheck:
  verdict: minor
  date: 2026-12-19
  reviewer: skeptic
  scope: "Full skeptic check from scratch after the librarian added the link to thomas-2023-disrupting-hate-deplatforming."
  checks:
    - "Sources opened 2026-12-19: Crossref (verified_via: three authors, WebSci '22, pages 319-326, 26 June 2022, no update-to, updated-by or relation); OpenAlex W4283448514 (is_retracted false; abstract read). ACM full text: one request, HTTP 403, not retried. The note stays abstract-only and says so."
    - "Every Method and Key findings statement checked against the abstract: 160 Facebook groups, April to September 2021, Twitter users who cited the groups, stacked difference-in-differences, 10% to 33% more anti-vaccine keywords in the month after removal. All supported."
    - "The new paragraph on Thomas and Wahedi checked against that paper's full text (Europe PMC PMC10268571): same-platform measurement, less hate seen and posted on average, short backlash among the closest users that reversed in the 73-day data, no data from other platforms. Accurate."
    - "Critique search: titles of all 24 OpenAlex citing works (cites:W4283448514) screened; no comment, reply, correction or replication. The SSRN paper 10.2139/ssrn.5093800 is in that list; SSRN returns 403, so it stays unopened and uncited as support."
    - "evidence_type primary-study is right. independence_group empty is right: no other library note shares these authors' data."
    - "Copying: no 7-word run shared with the abstract."
  fixes:
    - "The linking paragraph said the two results 'fit together'. The two studies differ in target (hate organizations' core members against anti-vaccine groups), in outcome and in users, and neither measures both platforms. The sentence now says the fit is a reading, not a tested link."
redteam_r7:
  date: '2026-12-20'
  auditor: skeptic
  part: gate 5 red-team round 7, part C
  verdict: minor
  opened:
  - 'Crossref and OpenAlex records re-fetched: no update notice, is_retracted false, bronze open access (access: open is right). The ACM PDF returned 403 once and was not retried. Abstract matches the note.'
  - '24 citing works screened by title. A related study was missing: Broniatowski et al. 2023, Science Advances 9(37) eadh2132, record and abstract read on OpenAlex.'
  - '7-word shingle check: no overlap.'
  fixes:
  - 'Added Broniatowski et al. 2023 to Replication and critique as an outside find (not a library note, not support): Facebook removed some anti-vaccine content, but overall engagement with anti-vaccine content on Facebook did not fall. This cuts against the reading that removal cleans up the acting platform, for vaccine content.'
  - last_checked moved from 2026-12-19 to 2026-12-20.
second_key_r7:
  agent: librarian
  date: '2026-12-20'
  scope: 'Second key on the redteam_r7 addition (Replication and critique: Broniatowski et al. 2023 as an outside find).'
  opened:
  - 'https://api.openalex.org/works/doi:10.1126/sciadv.adh2132 (HTTP 200): title, five authors, Science Advances 2023, is_retracted false; abstract rebuilt and read.'
  - 'https://api.crossref.org/works/10.1126/sciadv.adh2132 (HTTP 200): volume 9, issue 37, article eadh2132, published 15 September 2023; no update-to or relation.'
  items:
  - 'Authors Broniatowski, Simons, Gu, Jamison, Abroms; title; Science Advances 9(37) eadh2132; 2023; doi: all match.'
  - 'Comparative interrupted time-series design; Facebook removed some anti-vaccine content; no decrease observed in overall engagement with anti-vaccine content: matches the abstract. The note says removal did not lower engagement; the abstract says no decrease was observed. Same meaning at abstract level.'
  - 'The abstract also reports that pro-vaccine content was removed and that remaining anti-vaccine content grew more misinformative, more polarized and more visible in newsfeeds. Not in the note; omission is not an error.'
  - 'Contrast with thomas-2023 (target, outcome and users differ; neither measures both platforms): fair.'
  - 'Marked as not a library note and not support: right. Wording: one 6-word run with the abstract, the design name (comparative interrupted time-series design); a technical term.'
  verdict: pass
  corrected: none
redteam_fix_r1: {date: 2026-12-26, changed: "A held study of cross-platform displacement after a platform shutdown is linked in Replication and critique, with the statement that it is a different event and outcome and not a replication; stale dependents line replaced by the citing files."}
---
## Thesis
When Facebook removed groups that pushed anti-vaccine content, the Twitter users linked to those groups posted more anti-vaccine language on Twitter afterwards. Moderation on one platform can push the same talk onto another.

## Method
Record opened at Crossref (https://api.crossref.org/works/10.1145/3501247.3531548): three authors, conference paper, pages 319-326, no update or retraction notice. OpenAlex (https://api.openalex.org/works/doi:10.1145/3501247.3531548, W4283448514) gives the same authors, is_retracted false, and the abstract, which was read. The ACM full text returned 403 to this client, so everything below comes from the abstract only.

Design, from the abstract. The authors watched 160 Facebook groups that discussed COVID-19 vaccines and recorded which ones Facebook took down between April and September 2021. They then found Twitter accounts that cited these groups and followed their posts over time. A stacked difference-in-differences design compared accounts that cited removed groups with accounts that cited groups left up.

## Key findings
All from the abstract (OpenAlex record above).
- In the month after a removal, accounts that had cited the removed group posted between 10% and 33% more anti-vaccine terms in their tweets than accounts citing groups that stayed up.
- The authors read this as cross-platform spillover: a takedown on one site can raise similar output on another.
- Sample size in accounts, the keyword list and the size of each estimate within the 10-33% range: not verified (full text not opened).

## Replication and critique
OpenAlex is_retracted false. No direct replication or critique was found (OpenAlex search of works citing it, queries "deplatforming" and "spillover", 2026-12-13). Related work found in that search: a 2023 PNAS study of deplatforming hate groups on Facebook, now opened in full and noted as [[thomas-2023-disrupting-hate-deplatforming]]; and a 2025 SSRN paper on multihoming users and moderation (doi 10.2139/ssrn.5093800), not opened and not cited as support. Thomas and Wahedi measure the same platform that did the removing and find that the audience saw and posted less hate, with a short backlash among the closest users that faded within the 73-day window. They do not observe other platforms, which is exactly where this paper finds the rise. The two results can be read together: removal may clean up the platform that acts while part of the talk moves elsewhere. That reading is not tested by either study. A further outside find, recorded by the skeptic on 2026-12-20 (not a library note, not cited as support), cuts against the first half of that reading for vaccine content: Broniatowski, Simons, Gu, Jamison and Abroms, "The efficacy of Facebook's vaccine misinformation policies and architecture during the COVID-19 pandemic", Science Advances 9(37), eadh2132, 2023, doi 10.1126/sciadv.adh2132 (record and abstract read on OpenAlex). In a comparative interrupted time-series design, they report that Facebook removed some anti-vaccine content but that this did not lower overall engagement with anti-vaccine content on Facebook itself. Thomas and Wahedi study the removal of core members of hate organizations; this paper studies the removal of anti-vaccine groups. The outcomes and the users differ, and neither study measures both platforms for the same people.

One more held study measures displacement directly. [[horta-ribeiro-2023-parler-deplatforming]] follows panel users across sites after Parler lost its hosting in January 2021 and finds that prior Parler users moved to other fringe sites, with no significant net change in their fringe activity. It is a different event, a whole platform going offline, and a different outcome, daily visits. It is not a replication of this paper.

Limits visible from the abstract. Group removal was not random; Facebook chose what to remove, so removed and kept groups may differ in ways the design does not absorb. The outcome is keyword counts, not exposure or belief. The window is one month. The treated users are those who already linked the groups on Twitter, a cross-platform minority. Contrast [[mccabe-2024-deplatforming-january-6]], where removals on Twitter cut the spread of misinformation on Twitter itself; the two do not conflict, since one measures the same platform and the other a second one.

## What it changes in the map
It is a direct, if small, sign of supply substitution across platforms after moderation: the content does not vanish, part of it relocates. It is relevant to [[hypothesis-superspreader-supply-substitution]], which asks whether hiding top sources is offset by other supply. It measures production by linked users, not consumption by an audience.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): frontier: `[[frontier-misinformation-and-correction]]`, `[[frontier-movements-and-mobilization]]`, `[[hypothesis-superspreader-supply-substitution]]`, `[[review]]`; other notes: `[[thomas-2023-disrupting-hate-deplatforming]]`.
