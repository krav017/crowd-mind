---
id: lin-2025-ai-voter-persuasion
type: source-note
title: "Persuading voters using human–artificial intelligence dialogues"
authors: ["Lin, Hause", "Czarnek, Gabriela", "Lewis, Benjamin", "White, Joshua P.", "Berinsky, Adam J.", "Costello, Thomas", "Pennycook, Gordon", "Rand, David G."]
year: 2025
venue: "Nature, 648(8093), 394-401"
doi_or_url: 10.1038/s41586-025-09771-9
verified: true
verified_via: https://api.crossref.org/works/10.1038/s41586-025-09771-9
verified_on: 2026-12-13
unverified_reason:
access: paywalled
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
    - "Re-opened 2026-12-14: Crossref (Nature 648(8093) 394-401, eight authors, 4 December 2025, no abstract, no update relation), OpenAlex (is_retracted false, 146 citing works), publisher page (abstract: preregistered, random assignment to an AI backing one of the top two candidates in the 2024 US, 2025 Canadian and 2025 Polish elections, effects larger than typical video ads, Massachusetts psychedelics measure, right-leaning advocates less accurate; Fig. 2, 3 and 5 titles; received 17 January 2025, accepted 16 October 2025; Dataverse dual-use statement). Every statement in the note matches. Sizes correctly left not verified. Critique search (OpenAlex citing works with replication, comment, critique, reply in the title): none. No 7-word run shared with the abstract beyond the title and election names."
---
## Thesis
Chatting with an AI that backs one of the two front-runners shifts stated candidate preference in real national elections, by more than video ads usually do. The models mostly persuade with facts and evidence, but not all of those facts are true, and models arguing for right-leaning candidates made more false claims.

Record: Crossref (verified_via) and OpenAlex (https://api.openalex.org/works/doi:10.1038/s41586-025-09771-9) agree on title, eight authors, Nature volume 648, issue 8093, pages 394-401, published 4 December 2025. Neither returns an abstract. The abstract, figure titles and data statement were read on the publisher page (https://www.nature.com/articles/s41586-025-09771-9); the full text is behind a paywall there, and no open full text was found (Europe PMC lists no PMC copy; the university repository link in OpenAlex gave no file). Publisher page dates: received 17 January 2025, accepted 16 October 2025. Every finding below comes from the abstract, figure titles and data statement. Sample sizes and effect sizes: not verified.

## Method
- Preregistered randomized experiments (abstract).
- Settings: the 2024 U.S. presidential election, the 2025 Canadian federal election and the 2025 Polish presidential election, plus a Massachusetts ballot measure to legalize psychedelics (abstract).
- Participants were assigned at random to chat with an AI that backed one of the two front-runners (abstract).
- Strategy coding of the AI's messages and fact-checking of its claims (abstract; Fig. 3 and Fig. 5 titles).
- Raw transcripts and the custom model code are withheld for dual-use reasons and are available on request through Harvard Dataverse (data availability statement).

## Key findings
- Significant shifts in candidate preference in all three elections, larger than typical effects of traditional video ads (abstract). Magnitudes: not verified.
- Large persuasion effects on support for the psychedelics ballot measure (abstract; Fig. 2 title).
- The models leaned mostly on on-topic factual claims, not on elaborate psychological tactics (abstract; Fig. 3 title).
- In all three countries, models backing the more right-leaning candidate made more inaccurate claims (abstract; Fig. 5 title).

## Replication and critique
- Not retracted: OpenAlex `is_retracted` false; Crossref shows no correction or update relation (checked 2026-12-13). Cited about 146 times in OpenAlex; I found no published comment or failed replication.
- The outcome is stated preference in a survey, not turnout or vote choice. Exposure was assigned, not chosen.
- [[velez-2026-stealth-ai-persuasion]] found that a chatbot with a hidden lean, used in daily life over eight weeks, barely moved views, while a single forced persuasive chat moved them a lot. Lin's design is of the forced-chat type, so it estimates effect per conversation, not effect in use.
- The comparison to video ads draws on earlier ad-effect studies such as [[coppock-2020-political-advertising]]; the paper's exact benchmark could not be read.
- Same lab and authors as [[costello-2024-ai-conspiracy-dialogues]], [[white-2025-ai-effective-giving]] and [[white-2026-ai-moral-persuasion]]. A parallel large set of AI political persuasion studies from another team is [[hackenburg-2025-levers-political-persuasion]].
- Durability of the shifts: not verified from the abstract.

## What it changes in the map
- AI dialogue persuasion holds in salient, real elections in three countries, not only on low-salience issues.
- The accuracy gap by side is a measured property of model output, relevant to who gains from AI persuasion.
- It leaves open the reach question: how many voters would choose such a chat, and whether shifts last to election day.

## Cards that depend on it
- [[ai-persuasion]]
- Ledger claim that may cite it after review: [[llms-persuade-as-well-as-humans]].
- Frontier files that may cite it after review: [[frontier-generative-ai-and-synthetic-crowds]], [[hypothesis-ai-persuasion-attention-cap]].
