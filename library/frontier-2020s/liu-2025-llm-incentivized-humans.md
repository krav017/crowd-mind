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
last_checked: 2026-12-14
redteam_round5:
  date: 2026-12-14
  verdict: minor
  auditor: skeptic
  checked:
    - "Gate 5 red-team round 5, part B (seed 20261221), from scratch. arXiv API record re-fetched (https://export.arxiv.org/api/query?id_list=2505.09662): v4 of 2026-08-13, 40 authors with Liu first, title as in the note (the record runs 'Persuasive' and 'Than' together). Submission history on the abs page: v1 2025-05-14, v2 2025-05-21, v3 2026-03-01, v4 2026-08-13; v1, v2 and v3 API records list Schoenegger first; v1 and v2 have the earlier title, and the v1 abstract covers only the Claude study. OpenAlex (W4415198176, preprint, 99 citing works): no journal version found by title search."
    - "Every Thesis and Key findings line checked against the v4 abstract; all supported. v4 PDF opened (https://arxiv.org/pdf/2505.09662v4, 48 pages): N = 1,242 (p. 6, p. 47), 29 minutes (p. 47), 10 questions, 13 points and 1.0 per question, human p = .927 (p. 13)."
    - "evidence_type primary-study kept: Study 1 is preregistered with 1,242 people, but the note's distinctive findings (the DeepSeek study and the waning edge) are not preregistered (the waning analysis is labelled exploratory, p. 13), and the work is an unreviewed preprint. Recording it as large-preregistered would overstate those findings."
    - "Critique search: OpenAlex cites:W4415198176 (99 works, titles screened for comment, reply, critique, replication, reanalysis, correction, retraction): none. No retraction."
    - "Citing files checked: hypothesis-ai-persuasion-edge-fades (full text p. 13, 10 questions, one sitting), frontier/review.md (within one sitting, 10 quiz questions), frontier-generative-ai-and-synthetic-crowds, ledger/claims/llms-persuade-as-well-as-humans, holbling-2025 note. All agree with the note as now worded."
  fixes:
    - "Key findings bullet 1 shared a 7-word run with the full text (the phrase on incentivized humans in truthful and deceptive contexts); reworded."
    - "Key findings: the waning edge now says it was measured across 10 questions in one session, with the p. 13 figures, so the note matches the files that cite its full text. Method: added the opened full-text facts (preregistered Study 1, N = 1,242, 29 minutes) and the version history."
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched at Crossref, OpenAlex, PubMed or arXiv; metadata, numbers and wording compared with the opened abstract"
---
## Thesis
A language model can out-persuade people who are paid to persuade, but the advantage depends on the model, on whether the push is toward truth or falsehood, and it fades with repeated contact.

## Method
A preprint with 40 authors. The arXiv record (version 4, August 2026) lists Liu first; the work is often cited under Schoenegger, who is third. Persuaders, human or model, chatted in real time with people answering an online quiz for a reward, and tried to steer them to an assigned answer, correct or incorrect. Human persuaders had incentives. Experiment 1 used Claude 3.5 Sonnet; a follow-up used DeepSeek v3. Abstract read at arXiv; no sample size appears in it. The v4 PDF was opened on 2026-12-14 for three facts: Study 1 was preregistered, with 1,242 US participants recruited on Prolific (PDF p. 6 and p. 47); sessions averaged 29 minutes (p. 47). Earlier arXiv versions (v1 and v2, May 2025; v3, March 2026) list Schoenegger first, v1 and v2 carry the title "Large Language Models Are More Persuasive Than Incentivized Human Persuaders", and the v1 abstract reports only the Claude study.

## Key findings
- Claude out-persuaded the paid human persuaders whether it steered quiz takers toward the right answer or the wrong one.
- Truthful persuasion raised quiz accuracy; deceptive persuasion lowered it.
- With DeepSeek, the accuracy effects replicated, but the model beat humans only when deceiving.
- The model advantage waned over repeated interactions; human persuasiveness did not. The full text shows these interactions were the 10 quiz questions of one session with one persuader: Claude started roughly 13 points ahead of the humans on the first question and gave back about 1.0 point with each later one, while the human trend was flat (p = .927) (arXiv v4 PDF, p. 13, an analysis the authors call exploratory).
- Text analysis suggests models express more conviction.

## Replication and critique
Not peer reviewed in the record opened. Author Salvi also led [[salvi-2025-conversational-persuasiveness-gpt4]], so the two are not fully independent. Quiz answers with a right response differ from political attitudes. The fading advantage is a caution against projecting a one-off lab edge onto long campaigns.

## What it changes in the map
It adds the strongest human benchmark so far, paid persuaders, and still finds a model edge, with stated limits.

## Cards that depend on it
LLM versus human persuasion. Deceptive persuasion. Decay of persuasion with repeated exposure.
