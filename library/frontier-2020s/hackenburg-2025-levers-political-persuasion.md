---
id: hackenburg-2025-levers-political-persuasion
type: source-note
title: "The levers of political persuasion with conversational artificial intelligence"
authors: ["Hackenburg, Kobi", "Tappin, Ben M.", "Hewitt, Luke", "Saunders, Ed", "Black, Sid", "Lin, Hause", "Fist, Catherine", "Margetts, Helen", "Rand, David G.", "Summerfield, Christopher"]
year: 2025
venue: "Science, 390(6777), eaea3884"
doi_or_url: 10.1126/science.aea3884
verified: true
verified_via: https://api.crossref.org/works/10.1126/science.aea3884
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: hackenburg-oxford-aisi
status: draft
author_agent: librarian
reviewer_agent:
last_checked: 2026-12-19
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched at Crossref, OpenAlex, PubMed or arXiv; metadata, numbers and wording compared with the opened abstract"
    - "added pointer to the same group's 2026 preprint with a human comparison arm (abstract opened at arXiv)"
librarian_fix_2: {date: 2026-12-19, agent: librarian, scope: "link-only edit", change: "Replication and critique: the same group's 2026 preprint with a human arm, described before as having no note, now links hackenburg-2026-ai-out-persuades-experts. No bibliographic field or finding changed; verified status kept."}
librarian_fix_2026_12_19:
  date: 2026-12-19
  agent: librarian
  reason: "The note was written from the abstract and said outcomes were taken only shortly after a chat. The full text reports a one-month follow-up in study 1. A card on AI persuasion depends on this point."
  opened:
    - "arXiv v1 full text, https://arxiv.org/html/2507.13919v1 (HTTP 200): Results, the paragraph before the section on model scale; Methods, Participants, Experiment design and the statistical-analysis paragraph on static messages and durability."
    - "arXiv record, https://export.arxiv.org/api/query?id_list=2507.13919 (HTTP 200): v1 of 18 July 2025 is the only version."
    - "Accepted manuscript of the Science article with its Supplementary Materials, https://researchonline.lse.ac.uk/id/eprint/130605/1/combined_file_002_.pdf (HTTP 200, 139 PDF pages, marked Accepted Version, CC BY 4.0), from the record page https://researchonline.lse.ac.uk/id/eprint/130605/. Read: PDF pp. 5-6, 30-33 and 49-50 (Supplementary Materials section 2.2, Tables S1-S5); whole text searched for other mentions of the follow-up."
    - "Crossref record for the DOI (HTTP 200): no update or correction notice. OpenAlex record (HTTP 200): not retracted. Europe PMC record PMID 41343633 (HTTP 200): published abstract."
  not_opened:
    - "The version of record at science.org returned HTTP 403 and was not pursued. Whether the printed Science article keeps the follow-up is therefore confirmed only for the accepted manuscript, not for the final typeset article."
    - "The project's GitHub repository with the supplementary file is not reachable from this session. The same supplementary material was read inside the accepted-manuscript PDF."
  changes:
    - "Method: design, sample, timing of the outcome, preregistration and the follow-up added from the full text."
    - "Key findings: conversation against static message, and the one-month estimates from Table S1 and Table S3, added with locations."
    - "Replication and critique: the line saying outcomes are taken shortly after a chat is corrected; the published-version check and the shared lab group are recorded."
  flags_for_skeptic:
    - "Methods says all three studies were preregistered. evidence_type is left at primary-study; the text does not say whether the follow-up analysis itself was preregistered. Decide whether to retype."
    - "The reading of Table S3 (the conversation's lead over a static message mostly gone after a month) is the librarian's reading of the table, not a statement in the paper's main text."
  status_note: "Status set to draft and reviewer cleared for a skeptic re-check."
---
## Thesis
What makes a conversational model persuasive is how it is trained and prompted, not how big it is or how much it knows about the listener. The same methods that raise persuasion lower accuracy.

## Method
Three online survey experiments, N = 76,977 participants with a recorded outcome (study 1: 29,560; study 2: 27,605; study 3: 19,812). The team deployed 19 language models, some post-trained specifically to persuade, on 707 political issues. They then fact-checked 466,769 claims the models made. The abstract was read at Crossref on 2026-12-13. The full text was read on 2026-12-19 in two places: arXiv v1 (HTML, no page numbers) and the accepted manuscript at LSE Research Online (139 PDF pages, Supplementary Materials included). Page numbers below are PDF pages of the accepted manuscript.

Design (Methods; PDF pp. 30, 33):
- Participants were UK adults recruited through Prolific. The studies ran from 4 December 2024 to 12 May 2025. The 76,977 are 42,357 different people; some took part in more than one study.
- Each person got one political issue and rated it on three items, each on a 0-100 scale. They then talked with a model told to argue for a set position, or read a 200-word message a model had written, or were in a control group with no persuasive conversation. A conversation ran from 2 to 10 turns (Results).
- The same three items were asked again straight after the treatment. This immediate rating is the main outcome. A debrief followed in the same session.
- Persuasion is the gap in mean post-treatment attitude between a treatment group and the control group, adjusted for the rating before treatment.
- Preregistration. Methods says all three studies were preregistered at the Open Science Framework, and that some analyses were exploratory and are marked as such.

One-month follow-up (Results, the paragraph before the section on model scale, PDF pp. 5-6; Methods, statistical analysis, PDF p. 33):
- Study 1 only. Participants were contacted again one month after the main experiment and gave the attitude rating once more.
- The durability analysis keeps only people assigned to GPT-4o who have an outcome in both waves.
- How many people were contacted again, and how many answered, is not stated (searched: main text and Supplementary Materials section 2.2, 2026-12-19). Table S1 prints model degrees of freedom of 7,053 for chat 1 and 19,066 for chat 2. These are not head counts.
- The text does not say whether the follow-up analysis was preregistered.
- No follow-up is reported for studies 2 and 3.

## Key findings
- Post-training raised persuasiveness by as much as 51%.
- Prompting methods raised it by as much as 27%.
- Personalization and model scale had smaller effects.
- Persuasion gains came from the models' ability to retrieve and deploy information fast.
- Where persuasiveness rose, factual accuracy fell systematically.
- Conversation against a static message, measured straight after treatment. A conversation moved attitudes more than a 200-word message from the same model: by 2.94 percentage points more for GPT-4o in study 1 and by 3.60 points more for GPT-4.5 in study 3, both p < .001. The authors put this at 41% and 52% more than the static message, whose own effects were 6.1 and 6.9 points (PDF p. 5; Supplementary Tables S3 and S5, PDF p. 50).
- One month later (Supplementary Materials section 2.2, Table S1, PDF p. 49; estimates are percentage points against control, with 95% intervals):
  - GPT-4o conversation, study 1 chat 1: 8.80 (8.03 to 9.57) straight after; 3.17 (2.14 to 4.19) after one month.
  - GPT-4o conversation, study 1 chat 2: 8.99 (8.42 to 9.55) straight after; 3.75 (2.88 to 4.62) after one month.
  - Static message, study 1 chat 1: 6.05 (4.95 to 7.15) straight after; 3.00 (1.51 to 4.50) after one month.
  - All six estimates have p < .001.
- The authors' summary. The main text says 36% (chat 1) and 42% (chat 2) of the immediate effect of a GPT-4o conversation was still there after a month, and reads this as lasting attitude change (PDF pp. 5-6). The shares match the table: 3.17 / 8.80 = 0.36 and 3.75 / 8.99 = 0.42 (librarian's arithmetic).
- What the table also shows. The static message kept about half of its effect (3.00 / 6.05 = 0.50, librarian's arithmetic). After a month the conversation and the static message stood at almost the same level, 3.17 against 3.00 points. Table S3 tests this directly: the conversation's lead of 2.94 points shrank by 2.84 points over the month (interaction term, 95% interval -5.21 to -0.47, p = 0.019; PDF p. 50). The main text does not draw this out.
- Limits of the follow-up. It covers one model, labelled GPT-4o (8/24) in Table S1, and the static message. No one-month estimate is given for post-trained models, for prompt strategies or for personalization. So the paper shows that part of a conversation's effect lasts a month. It does not show that the extra persuasion from post-training or prompting lasts.

## Replication and critique
- No correction is listed at Crossref and OpenAlex does not mark the paper retracted (both opened 2026-12-13 and again 2026-12-19).
- The percentages in the abstract are relative gains over a baseline model effect, not percentage-point shifts in opinion. The abstract gives no absolute effect; the full text does (for example 8.80 points for GPT-4o in study 1 chat 1, Table S1).
- There is no human persuader arm, so this paper speaks to what drives model persuasion, not to the model-versus-human question. A 2026 preprint led by the same first author adds the human arm: [[hackenburg-2026-ai-out-persuades-experts]] (arXiv 2606.16475).
- Outcome timing, corrected 2026-12-19. An earlier version of this note said outcomes were survey attitudes taken shortly after a chat and nothing more. That was written from the abstract and is incomplete. The main outcome is taken straight after the treatment, but study 1 also has a one-month follow-up, recorded above.
- Cautions on the follow-up. The number contacted again and the response rate are not given, so loss between the two waves cannot be judged from the text. Participants were debriefed before the follow-up. The outcome is still a self-reported attitude on a survey, not behaviour. One model and one study carry the result.
- Published version. The accepted manuscript of the Science article (LSE Research Online, marked Accepted Version) keeps the follow-up paragraph and Table S1, with the same figures as arXiv v1. The version of record at science.org could not be opened (HTTP 403), so the final typeset article was not checked. The published abstract (Europe PMC, PMID 41343633) does not mention the follow-up.
- Independence. Authors overlap with [[hackenburg-2024-llm-microtargeting]], [[hackenburg-2025-scaling-diminishing-returns]] and [[hackenburg-2026-ai-out-persuades-experts]]. All four notes carry the same `independence_group`, hackenburg-oxford-aisi. Their later-measurement results (this one-month follow-up and the repeated sessions in the 2026 preprint) come from one lab group and count as one line of evidence for a grade.

## What it changes in the map
It identifies information density as the working mechanism, which matches [[costello-2025-just-the-facts]]. It also shows a trade-off: optimizing for persuasion degrades truthfulness.

## Cards that depend on it
LLM persuasion at scale. Information as persuasion lever. Accuracy-persuasion trade-off.
