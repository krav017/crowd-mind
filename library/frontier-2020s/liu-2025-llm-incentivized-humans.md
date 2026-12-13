---
id: liu-2025-llm-incentivized-humans
type: source-note
title: "When Large Language Models are More Persuasive Than Incentivized Humans, and Why"
authors: ["Liu, Jiacheng", "Salvi, Francesco", "Schoenegger, Philipp", "Nan, Xiaoli", "Debnath, Ramit", "Fasolo, Barbara", "Leivada, Evelina", "Recchia, Gabriel", "Günther, Fritz", "Zarifhonarvar, Ali", "Kwon, Joe", "Islam, Zahoor Ul", "Dehnert, Marco", "Lee, Daryl Y. H.", "Reinecke, Madeline G.", "Kamper, David G.", "Kobaş, Mert", "Sandford, Adam", "Kgomo, Jonas", "Hewitt, Luke", "Kapoor, Shreya", "Oktar, Kerem", "Kucuk, Eyup Engin", "Feng, Bo", "Jones, Cameron R.", "Gainsburg, Izzy", "Olschewski, Sebastian", "Heinzelmann, Nora", "Cruz, Francisco", "Tappin, Ben M.", "Ma, Tao", "Park, Peter S.", "Onyonka, Rayan", "Hjorth, Arthur", "Slattery, Peter", "Zeng, Qingcheng", "Finke, Lennart", "Grossmann, Igor", "Salatiello, Alessandro", "Karger, Ezra"]
year: 2025
venue: "arXiv preprint 2505.09662 (version 4)"
doi_or_url: https://arxiv.org/abs/2505.09662
verified: true
verified_via: https://arxiv.org/abs/2505.09662
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: 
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
A language model can out-persuade people who are paid to persuade, but the advantage depends on the model, on whether the push is toward truth or falsehood, and it fades with repeated contact.

## Method
A preprint with 40 authors. The arXiv record (version 4, August 2026) lists Liu first; the work is often cited under Schoenegger, who is third. Persuaders, human or model, chatted in real time with people answering an online quiz for a reward, and tried to steer them to an assigned answer, correct or incorrect. Human persuaders had incentives. Experiment 1 used Claude 3.5 Sonnet; a follow-up used DeepSeek v3. Abstract read at arXiv; no sample size appears in it.

## Key findings
- Claude was more persuasive than incentivized humans in both truthful and deceptive directions.
- Truthful persuasion raised quiz accuracy; deceptive persuasion lowered it.
- With DeepSeek, the accuracy effects replicated, but the model beat humans only when deceiving.
- The model advantage waned over repeated interactions; human persuasiveness did not.
- Text analysis suggests models express more conviction.

## Replication and critique
Not peer reviewed in the record opened. Author Salvi also led [[salvi-2025-conversational-persuasiveness-gpt4]], so the two are not fully independent. Quiz answers with a right response differ from political attitudes. The fading advantage is a caution against projecting a one-off lab edge onto long campaigns.

## What it changes in the map
It adds the strongest human benchmark so far, paid persuaders, and still finds a model edge, with stated limits.

## Cards that depend on it
LLM versus human persuasion. Deceptive persuasion. Decay of persuasion with repeated exposure.
