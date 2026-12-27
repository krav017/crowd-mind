---
id: social-media-induced-illness
type: model-card
title: Mass social-media-induced illness
branch: 7
grade: contested
sources: [mueller-vahl-2022-social-media-illness, martino-2022-functional-tic-registry, conelea-2022-call-for-caution, pringsheim-2021-functional-tic-like-behaviors, hull-2021-tics-tiktok, olvera-2021-tiktok-tics, bartholomew-2012-mpi-social-network, arbuckle-2022-functional-tic-vs-provisional, jack-2023-tic-incidence-covid, hartung-2025-msmi-tic-followup]
related: [parasocial-bonds, emotional-contagion-mimicry, prestige-bias, social-proof, simple-versus-complex-contagion, collective-fear, fandoms, engagement-ranking, panic-myth, homophily]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-27
skeptic_carryback_p8: {date: 2026-12-27, checked: "diff against 81371a7 read. All ten cited notes opened; the added sentences on jack-2023 (rates 2.5, 10.3 and 13.1), hartung-2025 and the Hannover patients (first in May 2019, about half male) compared with the notes. Carryback list from score 3, replication sections, the ledger claim mass-social-media-induced-illness and the absence lines tried by grep over library. Grade contested unchanged. wording_check --offline --cross: 0 prose hits.", verdict: pass}
skeptic_recheck_p8: {date: 2026-12-26, checked: "git diff ebc3b01: the first counter-evidence bullet changed, one source added. The old universal about comparison groups is now an absence line scoped to viewing, with its search (the library notes that mention tics or Tourette syndrome). Compared with the arbuckle-2022-functional-tic-vs-provisional note (verified; Method, Key findings, Replication and critique): 89 children with early ordinary tics seen a median of 3.6 months after the first tic, obscene words or gestures in 1 of 89 against over half of reported functional cases, functional side pooled from published case reports that favour striking cases. The card says the comparison is clinical, says nothing about viewing, and supports a distinct presentation, not a cause; that is the note's reach. Grade contested unchanged. Grade labels beside links equal the linked grades (validate.py: no label warning). wording_check --offline --cross: 0 prose hits.", verdict: pass}
glossary:
  mass sociogenic illness: real symptoms with no organic cause that spread through a group by social means
  functional tic-like behaviour: sudden tic-like movements or sounds that fit a functional neurological disorder, not Tourette syndrome
  index case: the first person whose symptoms the others resemble
  motor type: the slow form of outbreak, with movement symptoms that build over weeks under lasting stress
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Grade contested confirmed and equal to the ledger claim mass-social-media-induced-illness. The wave is documented by several clinics; the causal claim has no comparison group."
    - "Abstracts of Mueller-Vahl 2022 and Martino 2022 re-fetched. 294 patients, 87% female, 70% peak within 1 month, 66% anxiety, almost 60% exposure and the social-modelling conclusion all match. 14.2 years, 18.8 years, 29 tics per minute, 15 students, eight clinics in five countries match their verified notes."
    - "Fix: the claim said 'from 2020'; the registry window opens in the last quarter of 2019."
    - "Counter-evidence is stated fairly: no control group, about 40% unexposed, self-report after onset, author overlap, the Conelea letter and the follow-up null on screen time."
theorist_fix_p8:
  date: '2026-12-20'
  agent: theorist
  triage:
  - 'absence-triage-T3: T3-5 (A3588)'
  opened:
  - 'https://api.openalex.org/works/doi:10.12688/f1000research.129252.2 (200): Arbuckle abstract (89 children, median 3.6 months after the first tic, obscene words or gestures in 1 of 89 against over half of published functional cases). Note arbuckle-2022-functional-tic-vs-provisional read in full.'
  - 'Library grep for tic-like, functional tic and Tourette: 11 notes. The population incidence note jack-2023-tic-incidence-covid read: it holds no exposure data.'
  changes:
  - 'Best counter-evidence, first bullet: "No study has a comparison group" was too wide. It is now scoped to exposure (no note compares viewing among affected and unaffected teenagers, with a search record), and the one clinical comparison group in the library is described with its limit. Grade unchanged: the comparison bears on whether the presentation is distinct, not on its cause.'
  sources_added:
  - 'arbuckle-2022-functional-tic-vs-provisional'
  run_check: 'Copied-run check, new sentences, 7 words, against the Arbuckle abstract: no shared run.'
  status_change: 'verified to draft, reviewer_agent cleared; needs the skeptic recheck.'
carryback_p8: {date: 2026-12-27, added: [jack-2023-tic-incidence-covid, hartung-2025-msmi-tic-followup], thin_lines_changed: 0}
---
## Claim
From 2019, specialist clinics in several countries saw a real wave of functional tic-like behaviour in young people, and the proposal that it spread through social media content is plausible but not shown.

## Mechanism
The proposed chain. Steps 1 and 5 are documented. Steps 2 to 4 are inferred.

1. A popular creator shows dramatic tic-like behaviour on video. The content is widely viewed.
2. A young person under lasting stress, often with anxiety, watches it repeatedly. Ranking supplies more of the same ([[engagement-ranking]]).
3. The viewer feels close to the creator ([[parasocial-bonds]]) and takes the behaviour as a template ([[prestige-bias]]).
4. Distress finds expression through that template. The symptoms are involuntary and real. They are not faked.
5. Symptoms start fast and are complex. They resemble the videos and differ from classic tics.

Classic outbreaks shared a school or factory. Here the shared place is an audience.

## Boundary conditions
- The reported cases are mostly adolescent and young adult females seen at specialist tic centres between late 2019 and mid 2022. The German clinic is an exception on both counts: its first patient came in May 2019, and about half of its patients were male ([[mueller-vahl-2022-social-media-illness]], Key findings).
- The wave overlapped with the COVID-19 pandemic. Exposure and lockdown stress cannot be separated in these data.
- Exposure is not necessary: a large minority of patients reported none.
- Exposure is not sufficient: no source reports how many unaffected teenagers watched the same content.

## Evidence
- Precursor. An essay on the 2011 school outbreak in Le Roy, New York, asked whether social networks were changing such outbreaks. Fifteen students were diagnosed with conversion disorder. They shared a school ([[bartholomew-2012-mpi-social-network]]).
- The label. Clinicians at a German Tourette clinic described teenagers whose movements and phrases matched one very popular YouTube creator. They named it mass social media-induced illness ([[mueller-vahl-2022-social-media-illness]]). A later reply by the authors counts 32 patients analysed so far, half of them male, with Tourette syndrome also diagnosed in 47%. The reply marks these as unpublished figures (same note, Replication and critique).
- Case series. Six girls, mean age of onset 14.2 years, with explosive onset. All six reported exposure to one social media personality before symptoms ([[hull-2021-tics-tiktok]]).
- The content. An analysis of the most-viewed TikTok tic creators found a mean age of 18.8 years, mostly arm movements, and an average of 29 tics per minute. The pattern looked functional ([[olvera-2021-tiktok-tics]]). It studied videos, not patients.
- Cross-country picture. Clinicians from eight clinics in five countries reported the same presentation in patients aged 12 to 25 ([[pringsheim-2021-functional-tic-like-behaviors]]).
- Registry. Ten centres pooled 294 patients. 87% were female. Severity peaked within 1 month in 70%. Anxiety was present in 66%. Almost 60% reported exposure to tic-related content. The authors name social modelling as the main contributing factor ([[martino-2022-functional-tic-registry]]).
- Population check. Primary care records of 3,867,709 children and young people show the rise outside specialist clinics. First tic records in girls aged 12 to 18 went from 2.5 per 10,000 person-years in 2015 to 2019 to 10.3 in 2020 and 13.1 in 2021. Boys of that age did not change in 2020 ([[jack-2023-tic-incidence-covid]], Key findings). The monthly rate peaked in March 2021 and then fell. The study measured no social media exposure and could not separate functional tics from others, so it shows timing, not cause.

## Best counter-evidence
- No note in the library compares viewing among affected and unaffected teenagers, so the exposure figure cannot become a risk (searched: the 11 library notes that mention tics or Tourette syndrome, 2026-12-20). The one comparison group held is clinical and says nothing about viewing. It sets published functional cases beside 89 children with ordinary early tics, seen a median of 3.6 months after their first tic: obscene words or gestures had occurred in 1 of the 89, against over half of the functional cases ([[arbuckle-2022-functional-tic-vs-provisional]], Method and Key findings). That supports a distinct presentation, not a cause. Its functional side is drawn from published reports, which favour striking cases (same note, Replication and critique).
- About 40% of registry patients reported no exposure to tic content.
- Exposure was self-reported after onset.
- A letter from Tourette researchers, clinicians and people with tics accepts the wave and rejects the mass-illness label. It says the label went beyond the data and that the wording implies attention seeking ([[conelea-2022-call-for-caution]]).
- The registry shares authors with the German report and the viewpoint. A 2026 systematic review of 39 studies warns that many draw on the same data repositories (Gary and colleagues, recorded in the martino-2022 note; no source note of its own).
- The German clinic saw 30 patients again a mean of 26.3 months later. Of these, 19 reported improvement and 7 full remission. A change in daily social media time made no difference to outcome, which weakens a simple dose account ([[hartung-2025-msmi-tic-followup]]). There was no control group.
- The ledger grades [[mass-social-media-induced-illness]] as contested. The wave is well documented. The cause is not.

## Rival explanations
- Independent people responding to the same signal. The pandemic put millions of teenagers under the same stress and isolation at once. Functional symptoms could rise everywhere with no transmission.
- Selection, not influence. Young people who already have tics, anxiety or early symptoms search for tic content. Viewing follows symptoms. See [[homophily]].
- Referral and labelling. News coverage may have sent more such patients to specialist centres. Part of the rise may be detection.
- Recall bias. Patients asked about tic videos after onset may over-report them.

## Real example
In October 2011, girls at a high school in Le Roy, New York, developed tics and twitching. By January 2012 the state health department had diagnosed 15 students with conversion disorder, and the diagnosis was fought over in national media and on Twitter ([[bartholomew-2012-mpi-social-network]]). Nine years later, clinics reported a similar picture in patients who shared no school, only content ([[hull-2021-tics-tiktok]], [[mueller-vahl-2022-social-media-illness]]). Did the screen replace the school, or did the pandemic act on each patient separately?

## How to use it
- Analysis: use it as a template for any claim that a behaviour "spread online". Demand a comparison group and the timing of exposure against onset.
- Forecasting: under the exposure account, cases track the supply of such content. Under the stress account, they track stressors.
- Marketing and platforms: do not use symptom display to sell. Health communicators can place accurate clinical information beside such content.
- Communication: say the symptoms are real and involuntary.
- Trading: not relevant.

## How it fails or backfires
- The label stigmatises patients and people with Tourette syndrome, and can delay care.
- Blaming one creator hides the anxiety and depression common in these patients.
- Diagnosing people from edited videos is unreliable.

## Diagnostic questions
1. Did exposure come before the first symptom, and who recorded it?
2. How common is the same exposure among unaffected peers?
3. Do the symptoms copy one specific model in form and wording?
4. What shared stressor hit this population at the same time?
5. Do cases rise and fall with the content, or with the stressor?
6. Are the reporting clinics and authors independent of each other?
