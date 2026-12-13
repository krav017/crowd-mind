---
id: hackenburg-2024-llm-microtargeting
type: source-note
title: "Evaluating the persuasive influence of political microtargeting with large language models"
authors: ["Hackenburg, Kobi", "Margetts, Helen"]
year: 2024
venue: "Proceedings of the National Academy of Sciences, 121(24), e2403116121"
doi_or_url: 10.1073/pnas.2403116121
verified: true
verified_via: https://api.crossref.org/works/10.1073/pnas.2403116121
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: large-preregistered
independence_group: hackenburg-oxford-aisi
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-13
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched at Crossref, OpenAlex, PubMed or arXiv; metadata, numbers and wording compared with the opened abstract"
---
## Thesis
Messages written by GPT-4 shift political attitudes. Tailoring them to the reader's demographic and political profile adds nothing measurable.

## Method
A preregistered randomized controlled experiment, n = 8,587. A custom web app fed each participant's self-reported demographic and political data into GPT-4 prompts in real time, producing a unique message on one of four political issues. Tailored messages were compared with generic GPT-4 messages. The type and number of attributes used for tailoring were also varied. Abstract read at Crossref.

## Key findings
- GPT-4 messages were persuasive, in some cases raising support for a stance by up to 12 percentage points.
- Microtargeted messages moved attitudes by 4.83 points and generic ones by 6.20 points; the difference was not significant (P = 0.226).
- The null for tailoring held across attribute types and counts.
- The authors released the dataset as GPTarget2024.

## Replication and critique
No correction listed at Crossref (update filter checked 2026-12-13). The study has no human-written comparison, so it does not test whether models match humans. It tests single static messages, not dialogue. A different team reported a targeting advantage for AI-written ads matched to personality (Simchon and colleagues, PNAS Nexus 2024, 10.1093/pnasnexus/pgae035; abstract read at OpenAlex). So the tailoring question is contested. The corrected result in [[salvi-2025-conversational-persuasiveness-gpt4]] sides with this paper.

## What it changes in the map
It moves the risk estimate from personalized manipulation to cheap generic persuasion at volume. Scale, not tailoring, is the lever.

## Cards that depend on it
Microtargeting. LLM persuasion at scale. Minimal-effects baseline, see [[kalla-2018-minimal-persuasive-effects]].
