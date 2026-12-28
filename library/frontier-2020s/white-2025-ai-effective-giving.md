---
id: white-2025-ai-effective-giving
type: source-note
title: "Increasing the effectiveness of charitable giving with AI-generated persuasion"
authors: ["White, Joshua Paul", "Allen, Carter", "Caviola, Lucius", "Costello, Thomas", "Rand, David Gertler"]
year: 2025
venue: "PsyArXiv preprint (Center for Open Science), version 3 of 6 May 2026; first posted 2 September 2025"
doi_or_url: 10.31234/osf.io/6cyn4
verified: true
verified_via: https://api.crossref.org/works/10.31234/osf.io/6cyn4
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: pennycook-rand-ai-dialogues
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-14
review:
  verdict: pass
  date: 2026-12-14
  notes:
    - "Re-opened 2026-12-14: Crossref v3 record and abstract (N = 1,949; 45.9% and 28.7%), OpenAlex (v1 title and abstract, is_retracted false), OSF v3 PDF via api.osf.io. Checked at the stated pages: p. 5 (12.37 cents from 26.53 to 38.90, a 45.9% rise over the arm's own baseline; 7.73 cents, 28.7%; control 0.43; ATE 11.87, 7.27 and 4.60 cents; belief 1.28 points, d = 0.043; clicks 9.10%, 9.39%, 6.86%), p. 10 (mean accuracy 93.2), p. 13 (call for field tests with own money), pp. 13-14 (2,270 recruited, 1,949 analysed, 2.25 dollars, AsPredicted x3c6-yrvn), three-round GPT-4o chat. The note's point that 45.9% is a within-arm rise is right even though the v3 abstract says 'in comparison to control'. No critique found. No 7-word run shared with either abstract."
---
## Thesis
Evidence-based persuasion written by a language model can move people to give more of a small donation to a highly cost-effective charity instead of their favourite one. A three-round chat moved allocations more than a single static AI message, and both beat a neutral chat.

Record and correction: Crossref (verified_via) resolves the unversioned DOI to version 3 (6 May 2026) with the title above and five authors. Version 1 (Crossref https://api.crossref.org/works/10.31234/osf.io/6cyn4_v1, 2 September 2025) had the title "Increasing the effectiveness of charitable giving using human-AI dialogues", which OpenAlex still shows (https://api.openalex.org/works/doi:10.31234/osf.io/6cyn4). The year field uses the first posting, 2025. The version 1 abstract said only that the chat beat the static message and control; the version 3 abstract and text add that the static message also had a significant effect. Full text of version 3 read (file Effective_Giving_LLM_persuasion_V3.pdf via the OSF API, https://api.osf.io/v2/preprints/6cyn4_v3/). Page numbers are pages of that PDF. Not peer reviewed.

## Method
- Preregistered online experiment, AsPredicted x3c6-yrvn (p. 14).
- 2,270 U.S. adults recruited from a CloudResearch panel described as nationally representative; 1,949 in the final analysis after pre-randomization withdrawals, attention-check failures, post-randomization withdrawals and technical errors (pp. 13-14).
- Participants were told the researchers would donate $1 for them and asked to divide it between their own favourite charity and the Against Malaria Foundation, once before and once after treatment. Pay was $2.25 (p. 14).
- Three arms: a three-round GPT-4o chat arguing for the malaria charity using the person's stated reasons; a static GPT-4o persuasive message that was not tailored; a control chat on an unrelated topic (pp. 4, 14-15).

## Key findings
- Chat arm: allocation to the malaria charity rose 12.37 cents, from about 26.5 to 38.9 cents, a 45.9% rise over the pre-treatment level (p. 5).
- Static message arm: rose 7.73 cents, a 28.7% rise over its pre-treatment level (p. 5).
- Control: no significant change, 0.43 cents (p. 5).
- Against control, the chat added 11.87 cents and the static message 7.27 cents; the chat beat the static message by 4.60 cents. All differences significant (p. 5).
- Moral belief that not giving is wrong rose only slightly with the chat: 1.28 points on a 100-point scale, d = 0.043 (p. 5).
- Clicks through to the malaria charity's website: 9.10% chat, 9.39% static, 6.86% control; no significant differences (p. 5).
- A post-hoc check rated factual claims in the chats as mostly accurate, mean 93.2 on a 0-100 scale (p. 10).

## Replication and critique
- Not retracted: OpenAlex `is_retracted` false; no Crossref update relation (checked 2026-12-13). Preprint, not peer reviewed. OpenAlex lists 3 citing works; no published critique or replication found.
- The money was the researchers' $1, not the participant's own, and the choice was a one-shot split in a survey. The authors call for field tests with donors' own money (p. 13).
- The 45.9% and 28.7% figures are within-arm rises over each arm's baseline, not effects against control; the against-control effects are the cent figures.
- The chat arm was tailored and the static arm was not, so dynamic dialogue and tailoring are confounded; the authors argue, citing other work, that tailoring adds little (p. 13).
- Same lab and authors as [[white-2026-ai-moral-persuasion]] and [[lin-2025-ai-voter-persuasion]], and part of the dialogue programme of [[costello-2024-ai-conspiracy-dialogues]]. These are not independent confirmations of one another.
- No check of persistence: allocations were measured once, right after treatment.

## What it changes in the map
- AI persuasion reaches incentivized choices, not only stated attitudes, in a lab-style task with small stakes.
- A static AI message got about 60% of the chat's effect against control (7.27 vs 11.87 cents) with no per-user conversation, which matters for scale arguments.
- It does not show effects on people's own giving over time.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): frontier: `[[frontier-generative-ai-and-synthetic-crowds]]`, `[[review]]`; other notes: `[[caffier-2026-llm-donation-appeals]]`, `[[lin-2025-ai-voter-persuasion]]`, `[[white-2026-ai-moral-persuasion]]`.

- [[ai-persuasion]]
- Frontier file that may cite it after review: [[frontier-generative-ai-and-synthetic-crowds]].
