---
id: mass-social-media-induced-illness
type: claim
claim: Tic-like behaviours spread through social media as a new form of mass sociogenic illness
grade: contested
supporting: [mueller-vahl-2022-social-media-illness, hull-2021-tics-tiktok, olvera-2021-tiktok-tics, martino-2022-functional-tic-registry]
opposing: [conelea-2022-call-for-caution, pringsheim-2021-functional-tic-like-behaviors, hartung-2025-msmi-tic-followup]
status: draft
author_agent: skeptic
reviewer_agent:
last_checked: 2026-12-20
grade_history:
  - {date: 2026-12-13, grade: contested, reason: "seed grade from the build brief"}
skeptic_fix_p8:
  date: 2026-12-20
  agent: skeptic
  triage:
  - 'absence-triage-T1: S-B mass-social-media-induced-illness (line 45)'
  opened:
  - 'library/frontier-2020s/hartung-2025-msmi-tic-followup.md, read in full (verified: true; independence_group hannover-tourette-clinic).'
  - 'https://api.openalex.org/works/doi:10.1002/mdc3.70384 (200): abstract rebuilt; 30 patients, mean 26.3 months, 19 improved, 7 in remission, 4 unchanged, social media time without influence; is_retracted false.'
  changes:
  - 'Counter-evidence, fourth bullet: the follow-up is cited by its own note, with sample, interval and outcome counts.'
  - 'Last line: the request for a Hartung note is replaced by a link to it; the request for the reply to Conelea stands.'
  lists: 'hartung-2025-msmi-tic-followup added to opposing: its null for social media time runs against a simple exposure cause. It shares a clinic with mueller-vahl-2022 on the supporting side.'
  grade_effect: none; contested stands.
  twins: 'python3 tools/twins.py --slug hartung-2025-msmi-tic-followup: copies in cases/digital/tiktok-tics-2021.md, frontier/hypothesis-tic-wave-recedes-with-restrictions.md, frontier/review.md and frontier/frontier-pandemic-collective-behaviour.md; no other ledger copy.'
  status_change: verified to draft; reviewer_agent cleared; needs the librarian countersign.
---
## Why this grade

The claim joins two statements. The wave of cases is solid. The cause, spread through social media, is not shown. The joined claim is contested.

The wave. Independent clinics in several countries reported the same picture from 2020: teenage girls and young women with sudden, complex tic-like behaviours that do not fit Tourette syndrome. See [[mueller-vahl-2022-social-media-illness]] (Hannover), [[hull-2021-tics-tiktok]] (six girls, mean onset 14.2 years), the eight-clinic viewpoint [[pringsheim-2021-functional-tic-like-behaviors]], and the ten-centre registry [[martino-2022-functional-tic-registry]] with 294 patients, 87% female.

The cause. The support is weaker:
- All six patients in [[hull-2021-tics-tiktok]] reported exposure to one online personality before onset.
- [[olvera-2021-tiktok-tics]] analysed popular videos, not patients. The tics shown looked functional.
- In [[martino-2022-functional-tic-registry]] almost 60% of patients reported exposure to tic content. The authors name social modelling as the main contributing factor.
- [[bartholomew-2012-mpi-social-network]] raised the idea of online spread in 2012. It is an essay on one school outbreak, so it is background.

No source has a comparison group. None gives the rate of the same viewing among unaffected teenagers. Exposure was self-reported after onset. No study is a replication, a meta-analysis or a large preregistered design, and the registry shares authors with the Hannover paper and the viewpoint. The grade cannot be solid.

Counter-evidence, stated fairly:
- About 40% of registry patients reported no exposure to tic content.
- [[pringsheim-2021-functional-tic-like-behaviors]] ties the wave to the COVID-19 pandemic. Pandemic stress and isolation are a rival cause. The registry found anxiety disorders in 66% of patients.
- [[conelea-2022-call-for-caution]] accepts the wave and disputes the mass-illness label. It says the label went beyond the data and questions a clean line between functional tics and Tourette tics.
- [[hartung-2025-msmi-tic-followup]] followed 30 patients from the Hannover clinic a mean of 26.3 months later. Change in daily social media time made no difference to outcome; 19 reported improvement and a further 7 full remission (note, Method; Key findings). It has no control group and is not independent of the Hannover paper.

## What would change the grade

Up to solid:
- A case-control study that compares prior exposure to tic content in patients and matched unaffected teenagers and finds a clear difference, repeated by a second team.
- Clinic incidence data that track the rise and fall of tic content views, across countries, after allowing for pandemic timing.

Down to dead:
- A controlled study finding equal exposure in patients and controls.
- Incidence that stayed high after tic content faded, or fell while it stayed popular.

Needed in the library: a note for the Hannover reply to Conelea (10.1093/brain/awac029). The 2025 follow-up now has one: [[hartung-2025-msmi-tic-followup]].
