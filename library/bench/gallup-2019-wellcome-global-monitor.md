---
id: gallup-2019-wellcome-global-monitor
type: source-note
title: "Wellcome Global Monitor 2018: How does the world feel about science and health?"
authors: ["Gallup"]
year: 2019
venue: "Wellcome Trust (report commissioned by Wellcome, fieldwork by Gallup)"
doi_or_url: https://wellcome.org/insights/reports/wellcome-global-monitor-2018
verified: true
verified_via: https://wellcome.org/insights/reports/wellcome-global-monitor-2018
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: report
independence_group: wellcome-global-monitor
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-26
review:
  verdict: pass
  date: 2026-12-13
  signoff:
    - verdict: pass
      date: 2026-12-13
      scope: "library sign-off, phase 5"
      checks:
        - "Wellcome report page and full PDF (cms.wellcome.org) opened. CC-BY statement, the suggested citation Gallup (2019), the April-December 2018 fieldwork, June 2019 publication, 140,000+ interviews in 140+ countries, people aged 15 and over, face-to-face interviews: all confirmed."
        - "Every number checked against the PDF summary of key findings (p.6-7) or the report page: 72%, 18/54/14/13%, a third versus one in ten, 73% doctor or nurse, 79% safe and 84% effective, 72% Northern America, 59% Western Europe, 50% Eastern Europe, one in three in France disagree, 32% in Central Africa. All match."
        - "evidence_type report and the not-peer-reviewed caveat are right."
librarian_independence_p8:
  date: '2026-12-20'
  agent: librarian
  scope: frontmatter only; body unchanged
  set: 'independence_group: wellcome-global-monitor'
  why: 'This report is the first wave of the Wellcome Global Monitor (its own Method section). ireland-2026-science-versus-scientists-trust analyses the same survey family (2018, 2020 and 2025 waves) and already carries this group. The two are one data family, not independent confirmation. HANDOFF.md section 5a.'
  opened:
  - 'https://wellcome.org/insights/reports/wellcome-global-monitor-2018 (200): report page for the 2018 wave.'
  - 'https://api.osf.io/v2/preprints/sbgjq_v1/ (200): Ireland 2026 abstract names Wellcome Global Monitor microdata for 2018 and 2025.'
  status_change: 'verified to draft, reviewer_agent cleared (was skeptic); the skeptic re-signs.'
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read by the skeptic; independence_group: Wellcome report page (200) is the 2018 wave; OpenAlex abstract of doi 10.31235/osf.io/sbgjq_v1 names Wellcome Global Monitor microdata for 2018 and 2025; ireland-2026 carries the same group. The OSF API record returned 403 to me.", verdict: pass, signature: "signature written 2026-12-27 by the orchestrator on the owner's approval, from the skeptic's verdict recorded in commit 4dd8e51; note unchanged since"}
---
## Thesis
Most people worldwide trust scientists at least moderately, but high trust is uncommon and varies sharply by region. Trust in science goes with trust in national institutions.

## Method
First wave of the Wellcome Global Monitor. Nationally representative surveys of people aged 15 and over in more than 140 countries, over 140,000 interviews in more than 140 languages, many face to face. Fieldwork April to December 2018; findings published June 2019. The report asks to be cited as Gallup (2019), Wellcome Global Monitor, First Wave Findings, and is released under a CC-BY licence (images excepted). Read: the Wellcome report page (which shows a later web publication date of 18 September 2020) and the full report PDF at https://cms.wellcome.org/sites/default/files/wellcome-global-monitor-2018.pdf (foreword, page 5 timeline, summary of key findings). The title above is the report's page title; the PDF's own pages carry the running head Wellcome Global Monitor 2019.

## Key findings
From the summary of key findings in the PDF and the report page:
- 72% of people worldwide trust scientists (report page).
- By the report's trust index: 18% high trust, 54% medium, 14% low, 13% don't know.
- High trust ranges from about a third in Australia and New Zealand, Northern Europe and Central Asia to about one in ten in Central and South America.
- Science education and confidence in national institutions such as government, military and courts are the strongest positive correlates of trust in scientists, though most of the variation is unexplained.
- 73% would trust a doctor or nurse over other sources of health advice.
- 79% agree vaccines are safe and 84% that they are effective. Agreement on safety is 72% in Northern America, 59% in Western Europe, 50% in Eastern Europe, and about a third of people in France disagree.

## Replication and critique
A survey report, not peer reviewed. Cross-sectional, one wave, 2018, before COVID-19. Question wording on trust and on what counts as a scientist does not travel evenly; the report itself found that in Central Africa 32% did not recognise any offered definition of science or scientists. A later 68-country survey with a different design, [[cologna-2025-trust-scientists-68-countries]], also finds majority trust in scientists. US trend data: [[kennedy-2023-trust-scientists-decline]].

## What it changes in the map
It is the pre-pandemic world baseline for trust in science. Any claim of post-2020 decline outside the US needs comparison against it.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): claims: `[[trust-migration-from-institutions-to-in-groups]]`; frontier: `[[frontier-pandemic-collective-behaviour]]`, `[[hypothesis-science-trust-fall-is-partisan]]`; other notes: `[[ireland-2026-science-versus-scientists-trust]]`.

Trust in science. Institutional trust. Vaccine confidence.
