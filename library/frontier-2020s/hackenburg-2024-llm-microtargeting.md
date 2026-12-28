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
last_checked: 2026-12-26
critscan_fix:
  date: 2026-12-14
  found: "Published PNAS letter exchange, both read in full at Europe PMC. Teeny and Matz, 'We need to understand when not if generative AI can enhance personalized persuasion', PNAS 121(43) e2418005121, doi 10.1073/pnas.2418005121 (PMC11513910): a reanalysis of this paper's data finds the personalization manipulation check weak (two-thirds of comparisons non-significant, all small), and argues demographic traits are shallow targets. Hackenburg and Margetts, 'Reply to Teeny and Matz', PNAS 121(43) e2418817121, doi 10.1073/pnas.2418817121 (PMC11513937): the authors accept that personalization was only marginally perceptible and say the paper does not conclude that tailoring cannot work; they call the result a lower bound for current models."
  changed: "Thesis narrowed from 'adds nothing measurable' to no measurable gain from this form of demographic tailoring with barely perceptible personalization. Replication and critique now records the exchange. What it changes in the map no longer says tailoring is not a lever in general. Status lowered to draft for skeptic re-check."
  resolved: "2026-12-14, skeptic, verdict minor. Both letters re-read in full through the Europe PMC full-text service (PMC11513910, PMC11513937; PNAS 121(43), dated 17 October 2024). Teeny and Matz: overcorrection by the prompt that told GPT-4 to hide the targeting, Fig. 1 reanalysis over one to nine traits, two-thirds non-significant and all small, demographics shallow versus personality or moral values; all match. Reply: agrees personalization was insufficient, points to SI Fig. S11, quotes its own lower-bound sentence, defends demographic and partisan targets as what campaigns hold, contrasts its design with refs. 10 and 11 (Matz, Simchon); all match. Fixed in place: the reply calls the personalization evidence marginal but statistically significant, now stated; three runs shared with the 2024 abstract reworded; correction line given a searched list."
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched at Crossref, OpenAlex, PubMed or arXiv; metadata, numbers and wording compared with the opened abstract"
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'absence-triage-T1 Appendix A'
  opened:
  - 'No page: link-only change; each DOI in the sentence was matched to the doi_or_url field of the linked note.'
  changed:
  - 'Appendix A (absence-triage-T1): study named by DOI now linked to its note; no fact changed.'
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read by the skeptic; link-only change: Each DOI in the old sentence equals the doi_or_url of the linked note (script, then read). No number dropped or added (script).", verdict: pass, signature: "signature written 2026-12-27 by the orchestrator on the owner's approval, from the skeptic's verdict recorded in commit 4dd8e51; note unchanged since"}
---
## Thesis
Messages written by GPT-4 shift political attitudes. In this test, tailoring them to the reader's demographic and political profile added no measurable persuasion. Readers barely noticed the tailoring, so the null speaks to this form of tailoring with one model and one prompt, not to tailoring in general.

## Method
A preregistered randomized controlled experiment, n = 8,587. A purpose-built web app passed each participant's own answers on demographics and politics into GPT-4 prompts live, so each person got a unique message on one of four political issues. Tailored messages were compared with generic GPT-4 messages. Which attributes were used for tailoring, and how many, were also varied. Abstract read at Crossref.

## Key findings
- GPT-4 messages were persuasive. In some cases they lifted support for a position by as much as 12 percentage points.
- Microtargeted messages moved attitudes by 4.83 points and generic ones by 6.20 points; the difference was not significant (P = 0.226).
- The null for tailoring held across attribute types and counts.
- The authors released the dataset as GPTarget2024.

## Replication and critique
No correction or retraction (searched: Crossref update relations and OpenAlex `is_retracted` field for the DOI, 2026-12-14). The study has no human-written comparison, so it does not test whether models match humans. It tests single static messages, not dialogue. A different team reported a targeting advantage for AI-written ads matched to personality ([[simchon-2024-ai-political-microtargeting]]). So the tailoring question is contested. The corrected result in [[salvi-2025-conversational-persuasiveness-gpt4]] sides with this paper.

Published exchange (both letters read in full at Europe PMC, PMC11513910 and PMC11513937):
- Teeny and Matz, PNAS 121(43), e2418005121, 17 October 2024, doi 10.1073/pnas.2418005121. Matz leads one of the teams that found a matching gain, [[matz-2024-generative-ai-personalized-persuasion]]. They reanalysed this paper's data on the manipulation check, where participants rated how personalized a message felt. Across one to nine targeted traits, two-thirds of the comparisons were not significant and all effects were small (their Fig. 1). They argue the prompt told GPT-4 to hide the targeting, which may have removed most of it. They also argue that demographic traits are shallow targets compared with personality or moral values.
- Hackenburg and Margetts, reply, PNAS 121(43), e2418817121, same date, doi 10.1073/pnas.2418817121. They agree the personalization was only marginally perceptible; their own manipulation-check figure in the supplement (Fig. S11) shows it as marginal though statistically significant. They say the paper does not claim that tailoring is ineffective or that AI cannot improve it, and quote their own text calling the result a lower bound for current models. They defend demographic and partisan traits as the ones campaigns actually hold and use. They note that, unlike the Matz and Simchon studies, theirs measured attitude change directly in a large randomized experiment.
- Net effect: the null result stands as reported. What it shows is narrower than "tailoring adds nothing": tailoring on demographic and partisan traits, by one model with one prompt, and with weak perceived personalization, gave no gain.

## What it changes in the map
It moves the risk estimate from personalized manipulation toward cheap generic persuasion at volume. With current models and the data campaigns hold, scale did more than tailoring in this test. Whether stronger or more perceptible tailoring adds persuasion is open; both sides of the exchange agree on that.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[ai-persuasion]]`; claims: `[[llms-persuade-as-well-as-humans]]`; frontier: `[[frontier-generative-ai-and-synthetic-crowds]]`, `[[hypothesis-ai-persuasion-attention-cap]]`, `[[review]]`; other notes: `[[hackenburg-2025-levers-political-persuasion]]`, `[[lin-2025-ai-voter-persuasion]]`, `[[matz-2024-generative-ai-personalized-persuasion]]`, `[[salvi-2025-conversational-persuasiveness-gpt4]]`, `[[simchon-2024-ai-political-microtargeting]]`.

Microtargeting. LLM persuasion at scale. Minimal-effects baseline, see [[kalla-2018-minimal-persuasive-effects]].
