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
status: draft
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-14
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
OpenAlex is_retracted false. No direct replication or critique was found (OpenAlex search of works citing it, queries "deplatforming" and "spillover", 2026-12-13). Related work found in that search: a 2023 PNAS study of deplatforming hate groups on Facebook, now opened in full and noted as [[thomas-2023-disrupting-hate-deplatforming]]; and a 2025 SSRN paper on multihoming users and moderation (doi 10.2139/ssrn.5093800), not opened and not cited as support. Thomas and Wahedi measure the same platform that did the removing and find that the audience saw and posted less hate, with a short backlash among the closest users that faded within the 73-day window. They do not observe other platforms, which is exactly where this paper finds the rise. The two results fit together: removal can clean up the platform that acts while part of the talk moves elsewhere.

Limits visible from the abstract. Group removal was not random; Facebook chose what to remove, so removed and kept groups may differ in ways the design does not absorb. The outcome is keyword counts, not exposure or belief. The window is one month. The treated users are those who already linked the groups on Twitter, a cross-platform minority. Contrast [[mccabe-2024-deplatforming-january-6]], where removals on Twitter cut the spread of misinformation on Twitter itself; the two do not conflict, since one measures the same platform and the other a second one.

## What it changes in the map
It is a direct, if small, sign of supply substitution across platforms after moderation: the content does not vanish, part of it relocates. It is relevant to [[hypothesis-superspreader-supply-substitution]], which asks whether hiding top sources is offset by other supply. It measures production by linked users, not consumption by an audience.

## Cards that depend on it
None yet. Candidate: [[misinformation-spread]] (moderation side effects).
