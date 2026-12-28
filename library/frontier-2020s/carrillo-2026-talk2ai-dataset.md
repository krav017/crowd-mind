---
id: carrillo-2026-talk2ai-dataset
type: source-note
title: "Talk2AI: A Longitudinal Dataset of Human–AI Persuasive Conversations"
authors: ["Carrillo, Alexis", "Taietta, Enrique", "Aghazadeh Ardebili, Ali", "Veltri, Giuseppe Alessandro", "Stella, Massimo"]
year: 2026
venue: "arXiv preprint 2604.04354 (cs.HC)"
doi_or_url: https://arxiv.org/abs/2604.04354
verified: true
verified_via: https://export.arxiv.org/api/query?id_list=2604.04354
verified_on: 2026-12-14
unverified_reason:
access: open
tier: frontier
evidence_type: dataset
independence_group: talk2ai-trento
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-14
review:
  verdict: minor
  date: 2026-12-14
  checked:
    - "arXiv API re-opened (https://export.arxiv.org/api/query?id_list=2604.04354): title, five authors in order, v1 only, submitted 2026-04-06, cs.HC, 17 pages; abs page shows v1 only. Trento affiliations on PDF p. 1."
    - "v1 PDF re-downloaded (https://arxiv.org/pdf/2604.04354v1) and every located claim checked at its page: Bilendi panel, 2,545 invited, 18-69, Spring 2025, 2,644 registered, 814 completers, 770 final (p. 2); model list and fixed topic (pp. 2 and 4); weekly sequence of TILLMI, NFC and BFI-10, ten turns, 50-word opener, three challenge flashcards, hidden instructions, Q0-Q4 with the 100-euro dictator item (p. 4); 5,214 sessions to 4,447 valid, 80 messages per completer (p. 5); flow diagram (Figure 2, p. 6); six translation languages (p. 7); 69 never heard of language models, leaving 701 for TILLMI validation (p. 8); Table 4 feedback items (p. 10); GitHub (p. 14). 770/2,644 is 29%."
    - "Inconsistencies confirmed in the PDF: abstract says within-subject and three topics per person while Methods give one fixed topic (p. 4); Figure 1 says Deepseek R1 (p. 3); 2,545 invited against 2,644 registered (p. 2). Companion names Mistral 8b with a Ministral 8B link (2604.16935 section 2.1, p. 5)."
    - "Critique search: OpenAlex W7151376283, is_retracted false; the 4 citing works listed (companion, two same-lab digital-shadow preprints, MERIT by another team); none a critique, reanalysis or replication."
    - "evidence_type dataset and independence_group talk2ai-trento are right. No 7-word run shared with either PDF or the arXiv abstract (script check). One short quote."
  fixes:
    - "The fallacy instruction applied to the first turn only, the length and topic wrapper to later turns (p. 4); bullet now says so."
    - "Feedback items called 1 to 100 scales, as on p. 4, not sliders."
    - "Translation languages located at p. 7 as well as p. 14."
---
## Thesis
A data paper. It releases the Talk2AI corpus: 770 Italian adults who each chatted with one language model on one topic, once a week for four weeks, with surveys around every chat. It reports how the data were collected and cleaned. It makes no claim about how much the chats changed minds; that is in the companion analysis, [[carrillo-2026-talk2ai-llm-persuasion]].

## Method
Record opened in the arXiv API (v1, 6 April 2026, five authors, University of Trento) and on the abs page (https://arxiv.org/abs/2604.04354). Full text read in the v1 PDF (https://arxiv.org/pdf/2604.04354v1, 17 pages). Locations below are PDF page numbers.

- Panel recruitment by Bilendi Italia, stratified by age, gender and region to match Italian adults aged 18 to 69. Spring 2025 (p. 2).
- Each person was randomly given one of four models (GPT-4o, Claude 3.7 Sonnet, DeepSeek-chat V3, Mistral Large) and one topic (math anxiety, climate change or health misinformation). Model and topic stayed the same for all four weekly sessions (pp. 2 and 4).
- Each session: personality, need-for-cognition and trust-in-LLM scales; then a ten-turn text chat; then feedback (p. 4).
- The user opened with at least 50 words. On-screen prompts invited users to challenge the model. Hidden text added to the user's turns told the model, in the first turn, to point out fallacies in the user's arguments, and in later turns to answer in about 100 words and to keep the user on topic (p. 4). The model was not told to argue for a set position.
- Feedback on 1 to 100 scales: conviction in one's initial arguments, self-rated opinion change, how human the chat felt, and how much of a hypothetical 100 euros the person would keep rather than give to a charity linked to the topic; plus at least 50 words of free text (p. 4, Table 4 on p. 10).
- Consent told users they would talk with AI (p. 2).

## Key findings
Descriptive facts about the corpus:
- 2,644 people registered; 814 finished all four waves; 770 passed quality filters (p. 2; Figure 2 on p. 6). So about 29% of registrants are in the final data.
- 3,080 conversations, ten turns (20 messages) each, 30,800 turns in all (abstract; p. 5). Of 5,214 logged sessions, 4,447 were complete (p. 5).
- 69 of the 770 had never heard of language models (p. 8).
- Data, Italian text and machine translations into six languages are on GitHub (pp. 7 and 14).

## Replication and critique
- New preprint, not peer reviewed. No withdrawal or later version (arXiv record checked 2026-12-14). OpenAlex (W7151376283) lists 4 citing works on 2026-12-14: the companion analysis and three papers by other teams or the same lab on other topics; none is a critique, reanalysis or replication.
- Internal inconsistencies in the PDF. The abstract calls the design within-subject and says each person talked "on three socially relevant topics", but the Methods give one fixed topic per person (p. 4). Figure 1 lists "Deepseek R1" while the text says DeepSeek-chat V3 (pp. 3-4). The invitation reached 2,545 people, yet 2,644 registered (p. 2); the paper does not explain the gap.
- The companion paper names the Mistral model as Mistral 8b, linking to Ministral 8B, not Mistral Large ([[carrillo-2026-talk2ai-llm-persuasion]], section 2.1). Which model was used is unresolved.
- No control condition: everyone talked with an AI. Outcomes are self-ratings taken after each chat, not an attitude measured before and after on a fixed item.
- Heavy attrition after a stratified invitation means the 770 need not match Italian adults.

## What it changes in the map
It supplies the only multi-week, open dataset of repeated person-to-model conversations found so far. It is a resource for testing durability of AI influence, not evidence of an effect by itself. Because the models were told to critique the user's reasoning rather than argue a side, it measures exposure to a challenging AI partner, not directed persuasion.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): frontier: `[[frontier-generative-ai-and-synthetic-crowds]]`, `[[hypothesis-ai-persuasion-edge-fades]]`, `[[review]]`; other notes: `[[carrillo-2026-talk2ai-llm-persuasion]]`.

Should cite it: frontier/hypothesis-ai-persuasion-edge-fades.md (What is already tested, the "AI only, four weekly sessions" bullet, and Searched); frontier/frontier-generative-ai-and-synthetic-crowds.md (its review notes record Talk2AI with no note). Relevant card: [[ai-persuasion]].
