---
id: short-form-video-shortens-attention
type: claim
claim: "Short-form video shortens attention"
grade: hypothesis
supporting: [nguyen-2025-short-form-video, chiossi-2023-short-form-videos-prospective-memory, barton-2025-context-switching-prospective-memory, yan-2024-short-video-attention-eeg]
opposing: [tang-2026-short-form-video]
status: verified
author_agent: skeptic
reviewer_agent: librarian
last_checked: 2026-12-13
grade_history:
  - {date: 2026-12-13, grade: contested, reason: "seed grade from the build brief"}
  - {date: 2026-12-13, grade: hypothesis, reason: "no study in the library tests a lasting causal effect on attention; support is cross-sectional correlation plus two small experiments on immediate prospective memory, so the causal claim is untested"}
---
## Why this grade
The claim says that watching short video causes a lasting drop in attention. No study in the library tests that.

What exists is of three kinds.

- Correlation. [[nguyen-2025-short-form-video]] pools 71 studies with 98,299 participants and finds r = -0.38 between short-video use and attention. The pooled results are correlations, so they cannot show direction. People with weak attention control may simply watch more.
- Immediate after-effects. [[chiossi-2023-short-form-videos-prospective-memory]] (N = 60) and [[barton-2025-context-switching-prospective-memory]] (N = 45) are experiments by different teams. Both found worse prospective memory minutes after fast clip switching. Prospective memory is not attention span, the effect was measured right after viewing, and both samples are small. Neither is a replication, a meta-analysis of experiments or a large preregistered study.
- A brain correlate. [[yan-2024-short-video-attention-eeg]] found r = -0.395 between an addiction-style questionnaire and an EEG index of executive control in 48 people. Its title claims cause. Its design cannot show it.

The main limit comes from [[tang-2026-short-form-video]]. In that meta-analysis, links with distress came mostly from problematic-use scales; routine use and anxiety gave r = -0.02. Tang covers mental health, not attention, so it qualifies the measures used and does not refute the claim. Such scales share content with self-control items, which can inflate correlations.

The seed grade was `contested`. That grade needs real evidence on both sides of the claim as stated. Here the association is supported and the causal, lasting claim is simply untested. That is the definition of `hypothesis`, and the lower grade stands. No strong opposing primary study was found. One small null experiment outside the library (Meng 2026, sustained attention task, abstract opened at https://api.openalex.org/works/doi:10.70251/hyjr2348.4512981308, student research journal) did not support an immediate effect on attention errors.

## What would change the grade
Proposed test. A preregistered randomized trial with at least 400 adults or older adolescents who use short video daily. One arm cuts short-video use for 4 weeks, checked with device logs. One arm replaces it with the same minutes of long-form video. One arm continues as usual. Measure sustained attention with a standard performance task, such as a continuous performance or sustained attention to response task, at baseline, at 4 weeks and 4 weeks after the trial ends. Do not use self-report or problematic-use scales as the outcome.

- Supports the claim: the reduction arm improves on the attention task relative to both other arms, and the gain is still present at follow-up.
- Refutes the claim: no difference between arms with a confidence interval that excludes a small effect (d = 0.2), or the long-form arm changes as much as the reduction arm, which would point to screen time and not format.
- One such trial with a positive result moves the grade to `contested`. A second independent team confirming it, or a longitudinal cohort with logged use that shows use predicting later task performance and not the reverse, is needed for `solid`.
- A cohort that shows only the reverse path (poor attention predicts later use) would move the causal claim toward `dead`.
