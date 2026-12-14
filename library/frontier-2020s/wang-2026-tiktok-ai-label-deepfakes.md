---
id: wang-2026-tiktok-ai-label-deepfakes
type: source-note
title: "Understanding the Impact of AI Label Disclosure on Engagement with Deepfakes Videos"
authors: ["Wang, Qinhui", "Bao, Chenzhang", "Delen, Dursun", "Okçular, Emre"]
year: 2026
venue: "Proceedings of the 59th Hawaii International Conference on System Sciences (HICSS)"
doi_or_url: 10.24251/hicss.2026.352
verified: true
verified_via: https://api.crossref.org/works/10.24251/hicss.2026.352
verified_on: 2026-12-14
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group:
status: draft
author_agent: librarian
reviewer_agent:
last_checked: 2026-12-14
---
## Thesis
On TikTok, videos that are less authentic draw less liking and sharing, and an AI label changes how strong that penalty is. The authors use the result to judge whether platform AI-labelling policies work.

## Method
Only the record and the abstract could be read. This note keeps to the abstract.

Record opened at Crossref (title, four authors, HICSS 59 proceedings, 2026, proceedings article). Abstract read at OpenAlex (https://api.openalex.org/works/doi:10.24251/hicss.2026.352, W7154372069); Crossref and Semantic Scholar carry no abstract. Full text not read: the ScholarSpace PDF listed by OpenAlex (https://scholarspace.manoa.hawaii.edu/bitstreams/45602533-def1-431b-85f3-913c3e2ed312/download) and the handle page (https://hdl.handle.net/10125/111748) both returned a browser-check page on 2026-12-14, which was not bypassed. OpenAlex marks the paper open access under CC BY-NC-ND.

Design from the abstract: an observational analysis of 787 TikTok videos posted by 30 creators between 12 November 2024 and 14 April 2025, framed by the Elaboration Likelihood Model. The abstract does not say how inauthenticity was measured, who applied the AI labels (the platform, the creator or a detector), which engagement counts were used or how they were scaled, or what model was fitted. Not verified.

## Key findings
From the abstract only:
- Greater video inauthenticity went with lower engagement, such as likes and shares.
- AI-label disclosure had a positive moderating role on that negative relation. The abstract does not state the sign convention, so whether the label shrinks or deepens the penalty is not verified. A positive interaction on a negative slope would usually mean a smaller penalty for labelled videos.

## Replication and critique
- No replication found. No retraction or correction (searched 2026-12-14: OpenAlex `is_retracted` false; Crossref record has no `updated-by`). OpenAlex lists one citing work, a paper on short-form AI aesthetics, not a critique.
- Limits visible from the abstract alone: 30 creators is a small and probably non-random set; videos are nested in creators; labels were not randomized, so labelled and unlabelled videos may differ in many ways; one platform over five months. Association, not effect.
- A conference paper; HICSS papers are peer reviewed but short.

## What it changes in the map
It is one small observational sign that AI labels on a live platform interact with how audiences reward synthetic video. It does not show that labels cut the reach or persuasive effect of synthetic content. The causal test of deployed labels is still missing.

## Cards that depend on it
Should cite it: frontier/frontier-generative-ai-and-synthetic-crowds.md (Unknown, whether detection works on live platforms; its review block records this paper with no note); frontier/review.md (section 6 Unknown, live-platform detection). Relevant cards: [[source-credibility]]; [[ai-persuasion]].
