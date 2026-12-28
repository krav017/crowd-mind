---
id: arbuckle-2022-functional-tic-vs-provisional
type: source-note
title: "Functional tic-like presentations differ strikingly from Provisional Tic Disorder"
authors: ["Arbuckle, Amanda L.", "Bihun, Emily C.", "Schlaggar, Bradley L.", "Black, Kevin J."]
year: 2022
venue: "F1000Research, 11, 1566 (version 2, 2023)"
doi_or_url: 10.12688/f1000research.129252.2
verified: true
verified_via: https://api.openalex.org/works/doi:10.12688/f1000research.129252.2
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-20
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Crossref and OpenAlex re-fetched: four authors, F1000Research 11:1566, version 2 dated 2023-04-17, peer reports attached. Not retracted."
    - "89 children, median 3.6 months, 1 of 89, over half, six features above 90% at a 50% prior all found in the abstract."
    - "Limits are stated: the functional side is pooled from published reports and the prior is assumed. No independent replication found."
redteam_round2:
  date: 2026-12-14
  verdict: pass
  auditor: skeptic
  notes:
    - "Gate 5 red-team round 2, part A (seed 20261217), from scratch. Crossref (10.12688/f1000research.129252.2): four authors, F1000Research 11:1566, 2023-04-17, update-to new_version of .1, has-review relation, CC BY 4.0. OpenAlex (verified_via): same, is_retracted false. Abstract re-read: referral centre, 89 children, median 3.6 months, nearly all later chronic, coprophenomena in over half of FND-tic reports vs 1 of 89, six features with PPV over 90% at a 50% prior. All match."
    - "evidence_type primary-study is right (comparison of new cohort data with pooled published reports). Critique search: all 8 OpenAlex citing works read by title; none is a comment or failed replication. Nearest: Cavanna and colleagues 2025 (doi 10.3390/brainsci15050435), 63 Tourette patients with added functional tic-like behaviours, which confirms red flags such as coprolalia and shows the two can co-occur, the overlap the note already names via conelea-2022. A later paper by the same team (doi 10.1016/j.comppsych.2024.152510) describes the same 89-child cohort as fewer than half from clinical sources; the note quotes no recruitment source, so no fix. No 7-word run shared with the abstract; no quote. No change."
redteam_r7:
  date: 2026-12-20
  verdict: pass
  auditor: skeptic
  opened:
    - "https://api.crossref.org/works/10.12688/f1000research.129252.1 and .2: version 1 (22 December 2022) and version 2 (17 April 2023, update-to version 1); no version 3. Crossref peer-review records: version 1, one approved and one approved with reservations; version 2, two approved."
    - "https://api.openalex.org/works/doi:10.12688/f1000research.129252.2 (not retracted; 8 citing works screened by title; no critique or reply)."
    - "Abstract: 89 patients; 3.6 months; 1 of 89; over half; six features with positive predictive value above 90% at a 50% prior. All match the note."
  checked:
    - "evidence_type, access open and independence_group fit. 7-word shingle check against the abstract: no shared run. Citing sentences consistent: cases/digital/tiktok-tics-2021.md, frontier/review.md:484, the pandemic theme line 254."
  fixes: []
  notes:
    - "The version 2 peer-review status (two approved) is not stated in the note; it changes nothing the note supports."
---
## Thesis
Some authors doubted that the new wave of sudden tic-like illness in teenagers differs from ordinary early tic disorder. This study tests that doubt and rejects it: the two look very different at the same stage of illness.

## Method
Earlier comparisons set new functional cases, months after onset, against Tourette patients years after onset. This study removes that mismatch. It compares features of functional cases taken from published reports with new data on 89 children from a longitudinal study of Provisional Tic Disorder. Those children were seen a median of 3.6 months after their first tic, and nearly all later met criteria for a chronic tic disorder. Abstract read at OpenAlex; record and version history confirmed at Crossref.

## Key findings
- Obscene words or gestures appear at or soon after onset in over half of reported functional cases. They had occurred in 1 of the 89 children with ordinary early tics.
- Six clinical features each give a positive predictive value above 90% for the functional diagnosis, assuming a 50% prior probability.
- The authors conclude that the functional diagnosis is valid and distinct from Tourette syndrome.

## Replication and critique
F1000Research publishes first and reviews openly afterwards; Crossref shows this record is a second version with peer reports attached. The functional side of the comparison is pooled from published case reports, which favour striking cases. The 50% prior is an assumption; real clinic priors differ. The result answers part of the worry in [[conelea-2022-call-for-caution]] about diagnostic validity, but not its worry about stigma. It is independent of the Hannover and Calgary groups.

## What it changes in the map
The phenomenon is a distinct clinical entity, not relabelled Tourette syndrome. That leaves cause, not existence, as the contested part.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[social-media-induced-illness]]`; claims: `[[mass-social-media-induced-illness]]`; cases: `[[tiktok-tics-2021]]`; frontier: `[[frontier-pandemic-collective-behaviour]]`, `[[review]]`.

Mass sociogenic illness. Tic-like behaviours case. Diagnostic validity.
