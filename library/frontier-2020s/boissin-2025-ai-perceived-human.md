---
id: boissin-2025-ai-perceived-human
type: source-note
title: "Dialogues with large language models reduce conspiracy beliefs even when the AI is perceived as human"
authors: ["Boissin, Esther", "Costello, Thomas H.", "Spinoza-Martín, Daniel", "Rand, David G.", "Pennycook, Gordon"]
year: 2025
venue: "PNAS Nexus, 4(11), pgaf325"
doi_or_url: 10.1093/pnasnexus/pgaf325
verified: true
verified_via: https://api.crossref.org/works/10.1093/pnasnexus/pgaf325
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: pennycook-rand-ai-dialogues
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-20
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched at Crossref, OpenAlex, PubMed or arXiv; metadata, numbers and wording compared with the opened abstract"
    - "added to Replication and critique: Ballot and colleagues 2026, an independent experiment that found a label effect (abstract opened at OpenAlex)"
librarian_fix_r6s:
  date: 2026-12-19
  agent: librarian
  answers: "sweep-r6-g1, clean check on Boissin 2025 (detail the note lacked: how many in the expert arm took the partner for a human)"
  opened:
    - "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12578366 (HTTP 200): full text of PMC12578366, a brief report. Read all of it: introduction, Results, Discussion, Materials and methods, data statement."
    - "https://api.crossref.org/works/10.1093/pnasnexus/pgaf325 (HTTP 200): no update notice."
  changes:
    - "Thesis and Method: the second label was the word 'expert', which the authors call implicitly human; it did not say the partner was a person. The note had 'human expert', as the abstract does."
    - "Method rewritten from the full text: model, two chat rounds, recruitment and exclusions, the two belief conditions, attrition by label, immediate outcome, data link."
    - "Key findings: effect sizes by belief type, the test of label and tone, the Bayes factor (post hoc), and the shares in the expert arm who wrote as if to a human (45%), suspected an AI (21%) or wrote too little to tell (34%), with the authors' caveat."
    - "Replication and critique: the Ballot study now has a note and is linked; the durability sentence corrected (no follow-up is reported); the reach of the title claim stated."
    - "status set to draft and reviewer_agent cleared."
  not_confirmed:
    - "Supplementary Information not opened: the coding rule behind the 45%, 21% and 34% and the interface details are there."
    - "The OSF data deposit and the preregistration were not opened."
  wording_check: "Script check of the body and this block against the PMC full text and the OpenAlex abstract: no shared run of 7 or more tokens."
review_r6sign:
  date: 2026-12-20
  agent: skeptic
  verdict: pass
  opened:
    - "https://api.crossref.org/works/10.1093/pnasnexus/pgaf325 (HTTP 200): title, five authors, PNAS Nexus 4(11), pgaf325; no update notice."
    - "https://api.openalex.org/works/doi:10.1093/pnasnexus/pgaf325 (HTTP 200): W4415222261, not retracted."
    - "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12578366 (HTTP 200): whole brief report incl. Materials and methods and data statement."
  checked:
    - "Preregistered, N = 955; GPT-4o; two-round chat; 0-100 confidence before and after; 'expert' called implicitly human; interface built to keep a human partner plausible; Lucid 8,274 recruited, 1,997 completed; exclusions; 506 and 449; attrition 47.50% vs 42.69%; null holds under no-effect imputation; OSF doi 10.17605/OSF.IO/WYVXF."
    - "Results: all ps > 0.25; 10 points (11.81%) vs 5 points (5.96%), b = 5.11 (2.75-7.48); post hoc Bayes factor; 45%, 21%, 34% in the expert arm; null holds controlling for or dropping AI suspecters; post-treatment caveat stated by authors; lexical diversity lower in AI arm, no difference in syntax, epistemic markers or argument connectives. No follow-up reported."
    - "Three of five authors (Costello, Rand, Pennycook) are the costello-2024 authors. Own words: 0 shared 7-token runs. evidence_type, access, group pennycook-rand-ai-dialogues: right."
---
## Thesis
The belief drop after a debunking chat did not depend on telling people the speaker was an AI. The authors conclude that the content of the message does the work, not the label on the messenger. The test is weaker than the title suggests: the other label was "expert", and under it fewer than half of participants wrote as if their partner was a person.

## Method
One preregistered online experiment, final N = 955. Full text read on 2026-12-19 as PMC12578366 through NCBI efetch; abstract read earlier at Crossref and OpenAlex.

- **Task.** Each participant described a conspiracy theory they believed. Those who had none described another belief that most experts would reject. They rated their confidence from 0 to 100. Then came a chat of two rounds with GPT-4o, prompted to lower that confidence with facts. They rated it again right after (introduction, last paragraphs).
- **Label.** Participants were told they were talking with an AI, or with an "expert". The authors call this label implicitly human: the word did not say the partner was a person. The interface was built so that a human partner stayed plausible in all arms (same place).
- **Tone.** Crossed with the label, the model wrote in a neutral style or in a human-like conversational style.
- **Sample.** 8,274 people were recruited from the Lucid pool and 1,997 completed. After the registered exclusions (no qualifying belief, initial confidence under 50%, or a summary the participant judged inaccurate), 506 remained in the conspiracy condition and 449 in the other-belief condition (Materials and methods).
- **Attrition.** More people dropped out under the expert label than under the AI label, 47.50% against 42.69%. The authors report that the null results hold when dropouts are counted as unchanged (same section).
- **Follow-up.** None is reported. The only outcome is the rating taken right after the chat.
- **Data.** The article gives an OSF deposit, doi 10.17605/OSF.IO/WYVXF (not opened for this note).

## Key findings
- Confidence in the target belief fell after the conversation, in every cell of the design (Results).
- The fall was larger for conspiracy beliefs, 10 points or 11.81%, than for other unwarranted beliefs, 5 points or 5.96% (b = 5.11, 95% interval 2.75 to 7.48).
- Label, tone and their interactions had no significant effect; every p was above 0.25. A post hoc Bayes factor strongly favoured the model without label and tone.
- The authors conclude that the effect comes from the quality of the arguments.

Added 2026-12-19 from the full text (Results, paragraph after Fig. 1):

- **What the expert arm believed.** In an open question at the end, 45% of people in the expert arm wrote in a way that showed they took the partner for a human. 21% suspected an AI. The other 34% wrote too little to tell.
- The null result held when the analysis controlled for suspecting an AI, and when those who suspected it were dropped. Belief change did not differ between people who took the partner for an AI and for a human. The authors add that these checks condition on something measured after treatment, so they are not clean causal tests.
- Exploratory text analysis: people in the AI arm used a narrower vocabulary than people in the expert arm; sentence structure and argument markers did not differ.

## Replication and critique
No correction or retraction is listed at Crossref (re-opened 2026-12-19) or OpenAlex (checked 2026-12-13). This is a conceptual replication of [[costello-2024-ai-conspiracy-dialogues]] by an overlapping author team, so it does not count as independent confirmation. Three of the five authors wrote the original. A null difference between labels in a sample of 955 does not rule out a small label effect.

How far the title reaches. "Perceived as human" rests on 45% of one arm, coded from free text. A fifth of that arm suspected an AI and a third could not be classed. So the study compares "told AI" with "told expert, and often unsure". It does not compare a known AI with a partner firmly believed to be a person. Dropout also differed by label.

An independent team disagrees on the label question: [[ballot-2026-chatbots-conspiracy-ai-label]], an online experiment with 554 participants on COVID-19 conspiracy theories. Confidence fell after the chat in both arms, but the fall was larger when the model was labelled as a human (d = 0.87 against control) than when it was labelled as an AI (d = 0.63). That team staged the human label in detail and excluded 87 people who doubted it; this team used a bare word and kept the doubters. The two designs fail in opposite directions, so neither settles the question. [[rauchfleisch-2026-persuasive-intent-disclosure]] found no effect of an AI label in a persuasion chat where 98% of the unlabelled arm already took the partner for an AI.

Durability: no follow-up is reported in the full text.

## What it changes in the map
It narrows the mechanism. If the messenger label does not matter, the active ingredient is tailored evidence. Hold the label result loosely: it is a null from one team, with a weak human cue, and an independent team found the opposite.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[conspiracy-belief]]`, `[[source-credibility]]`; claims: `[[ai-dialogue-reduces-conspiracy-belief]]`; frontier: `[[frontier-generative-ai-and-synthetic-crowds]]`, `[[frontier-misinformation-and-correction]]`, `[[hypothesis-ai-persuasion-attention-cap]]`, `[[review]]`; mind: `[[08-ethics-line]]`; other notes: `[[ballot-2026-chatbots-conspiracy-ai-label]]`, `[[costello-2024-ai-conspiracy-dialogues]]`, `[[rauchfleisch-2026-persuasive-intent-disclosure]]`.

AI dialogue and belief correction. Source credibility versus message quality. Single-lab evidence flags.
