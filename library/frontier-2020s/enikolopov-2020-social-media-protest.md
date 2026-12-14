---
id: enikolopov-2020-social-media-protest
type: source-note
title: "Social Media and Protest Participation: Evidence From Russia"
authors: ["Enikolopov, Ruben", "Makarin, Alexey", "Petrova, Maria"]
year: 2020
venue: "Econometrica, 88(4), 1479-1514"
doi_or_url: 10.3982/ecta14281
verified: true
verified_via: https://api.openalex.org/works/doi:10.3982/ecta14281
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: enikolopov-petrova
status: draft
author_agent: librarian
reviewer_agent:
last_checked: 2026-12-14
critscan_fix:
  date: 2026-12-14
  found: "Online corrigendum (doi 10.3982/ecta20824, Econometrica 91(3), 2023) read in full at https://www.econometricsociety.org/publications/econometrica/2023/05/01/Online-Corrigendum-to-Social-Media-and-Protest-Participation-Evidence-From-Russia/file/ecta200553.pdf. Wrong coordinates for 58 of 625 cities miscomputed two distance controls; with corrected spherical distances the first stage collapses (effective F about 0.7 against 10.97); the authors' preferred fix (driving distances) restores a strong first stage and estimates close to the original."
  changed: "Key findings now say the published numbers come from the original specification and give the corrected protest and Putin-vote coefficients. Replication and critique describes the corrigendum, its weak-first-stage episode and that the fix is the authors' own choice. Absence claims narrowed with searched lists. Status lowered to draft for skeptic re-check."
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched at OpenAlex, Crossref, PubMed, GOV.UK, Open Library or the publisher page; metadata, numbers and wording compared with the opened record"
    - "2023 corrigendum record confirmed at OpenAlex; its text could not be opened, so its effect on the estimates stays unknown"
  signoff:
    - verdict: pass
      date: 2026-12-13
      scope: "library sign-off, phase 5"
      checks:
        - "Edited channel bullet re-checked against the OpenAlex abstract: the coordination-cost reading is presented there as a suggestion from additional results, as the note says. 4.6% and 19% re-confirmed. Corrigendum record 10.3982/ecta20824 re-fetched on OpenAlex (erratum, 2023); its text remains unread, as the note says."
---
## Thesis
Wider use of the social network VK caused more protest in Russian cities in 2011. The channel was cheaper coordination, not exposure to criticism of the government.

## Method
Instrumental variable design across Russian cities. The instrument is the home city of students who studied with VK's founder, with students from the same university a few years earlier or later as controls. The outcome is protest during the 2011 wave. Abstract read on OpenAlex. The 2023 online corrigendum was read in full in the Econometric Society PDF (24 pages); locators below are its sections and tables.

## Key findings
- A 10% increase in VK penetration raised the probability of a protest by 4.6% and the number of protesters by 19%. These are the published figures from the original specification. The 2023 corrigendum does not restate them as percentages; under the authors' preferred corrected specification the coefficient on protest incidence moves from 0.466 to 0.430 and stays significant (Section 2; Table VIII, column 1).
- The corrigendum also lowers the coefficient on the 2012 Putin vote from 0.152 to 0.100, still significant (Section 2; Table IX, column 1).
- VK penetration also raised pro-government support. No sign of more polarisation.
- Cities where users were split between VK and Facebook had fewer protests.
- The effect shows threshold behaviour.
- On the channel, the abstract is explicit (re-read on OpenAlex 2026-12-13): the authors' further results suggest VK raised protest by lowering the cost of coordination, not by spreading information critical of the government. The abstract presents this as a suggestion from additional results, not a separately identified estimate.

## Replication and critique
- No retraction (OpenAlex `is_retracted` false, checked 2026-12-14).
- Online corrigendum, 2023 (doi 10.3982/ecta20824), written by the same three authors and read in full. A coding error truncated the coordinates of 58 of the 625 cities, so two baseline controls, the spherical distances to Moscow and to Saint Petersburg, were wrong (Section 1). Corrected, the two distances correlate at 0.98. With both in the model, the first-stage coefficient on the instrument falls from 0.1323 to 0.0287 and the effective F-statistic from 10.97 to about 0.7, so every instrumental-variable estimate in that version is weak (Section 1; Tables I and III). The reduced-form link between founder-cohort students and protest stays similar (Section 1; Table II).
- The authors read the collapse as a technical near-collinearity problem, not a sign that the instrument fails. They show that adding noise to one distance, or keeping one distance, their mean, principal component, minimum or maximum, restores an F-statistic near 10 (Section 1; Tables IV-VI). Their preferred fix swaps in road distances. That gives a first-stage coefficient of 0.1415 and an effective F of 14.41, and estimates close to the original in size and significance (Section 2; Tables VII-X; Conclusion). The choice among fixes is the authors' own; no outside team has re-run it (searched: OpenAlex works citing the 2020 paper, 541 records, titles scanned for replication, reanalysis and comment on 2026-12-14; OpenAlex search for replication of the paper's title).
- The estimate rests on one instrument, one country and one protest wave. The corrigendum shows how sensitive that instrument is to control choices.
- [[zhuravskaya-2020-political-effects-internet]] is a review by the same authors and is not independent. Independent designs that agree on direction: [[manacorda-2020-liberation-technology]] and [[qin-2024-social-media-china]]. [[hassanpour-2014-media-disruption]] finds that cutting connectivity spread protest.

## What it changes in the map
The strongest single causal estimate for the claim. It also shows the limits: the same network raised support for the government.

## Cards that depend on it
Social media and protest coordination. Coordination versus information. Critical mass.
