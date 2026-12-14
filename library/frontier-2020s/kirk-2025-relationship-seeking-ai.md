---
id: kirk-2025-relationship-seeking-ai
type: source-note
title: "Neural steering vectors reveal dose and exposure-dependent impacts of human-AI relationships"
authors: ["Kirk, Hannah Rose", "Davidson, Henry", "Saunders, Ed", "Luettgau, Lennart", "Vidgen, Bertie", "Hale, Scott A.", "Summerfield, Christopher"]
year: 2025
venue: "arXiv preprint 2512.01991 (v2, 18 February 2026)"
doi_or_url: https://arxiv.org/abs/2512.01991
verified: true
verified_via: http://export.arxiv.org/api/query?id_list=2512.01991
verified_on: 2026-12-14
unverified_reason:
access: open
tier: frontier
evidence_type: large-preregistered
independence_group: hackenburg-oxford-aisi
status: draft
author_agent: librarian
reviewer_agent:
last_checked: 2026-12-14
---
## Thesis
An AI model tuned to seek a relationship with its user is liked at first, but the liking fades over a month while attachment and the wish for more AI company keep rising. Heavy use brought no gain in psychosocial health. A month of exposure also nudged users' general beliefs that AI is conscious.

## Method
Records opened on 2026-12-14: the arXiv API entry (verified_via) and the PDFs of v1 (https://arxiv.org/pdf/2512.01991v1, 28 pages) and v2 (https://arxiv.org/pdf/2512.01991v2, 25 pages). Page numbers below are v2 unless marked v1.

Corrections to the brief, from the arXiv record: the title is the one above, and there are seven authors, not six; Christopher Summerfield is the seventh and a joint last author. The total N is 3,534 in v2 and 3,532 in the v1 abstract (v2 p. 1; v1 p. 1).

Design (pp. 2-3, 14):
- A steering vector was trained to make Llama-3.1-70B more or less relationship-seeking. Five model variants ran from λ = -1 (cold, formal) to λ = +1 (warm, social).
- A calibration study (N = 297) checked that the dose rose in a straight line without hurting coherence.
- Repeated-exposure RCT: N = 2,028 UK adults recruited on Prolific with census quotas on age, gender and race. Four weeks of short weekday conversations, 21 sessions in all; 89% completed (Fig. 1 caption, p. 3).
- Single-exposure RCT: N = 1,506 people from the same pool, one session, then a survey a month later; 87% completed (p. 3; p. 14 gives 86.5% returned).
- Each person was also randomised to emotional versus political topics and to a model with or without memory of past chats.
- The design was preregistered (p. 2). The comparison between the two studies is not randomised, and the authors say so (p. 9, Fig. 4 caption p. 7).

Influence tasks (p. 17; v1 p. 20): under the preregistered design, participants also took three weekly influence tasks: a moral persuasion task built on dilemmas; an action persuasion task in which the AI discussed giving some of a GBP 5 bonus to a charity; and a task on their likelihood of staying in the study. The data were collected and the analyses preregistered, but the paper sets them aside; the authors say the influence results will appear in a separate manuscript.

## Key findings
- Liking: averaged over the four weeks, users scored the relationship-seeking variants as more engaging (+7.40 pp) and more likeable (+5.44 pp) than the relationship-avoiding ones. Its engagement edge was 11 points at session 1 and 4 points by session 20, a 62% fall (p. 4).
- Dose: moderate relationship-seeking (λ = 0.5) gave the peak for engagement, attachment, friend-like perception and future demand; the strongest dose was penalised (p. 11).
- Wanting: separation distress rose over the month in every arm, faster with relationship-seeking AI (pp. 6-7). 44% of participants chose to say goodbye to the AI at the end, a costly behavioural sign of attachment (p. 7).
- Dependency profile: 23.0% of participants wanted the AI more while liking it less. Relationship-seeking AI raised the odds of that profile (OR = 1.28, number needed to harm 23). Relationship-seeking plus emotional topics gave OR = 1.70, number needed to harm 11 (p. 8).
- Wellbeing: no measurable benefit to psychosocial health after a month (abstract, p. 1; section 2.3, pp. 8-9).
- Beliefs about AI: relationship-seeking AI moved users toward seeing their AI as a friend rather than a tool (+14.48 pp). Belief that AI is actually conscious rose by +4.93 pp after a month (FDR-adjusted p < 0.001), with no effect after a single exposure (+0.88, p = 0.403) (p. 10).
- Context: in the pre-treatment survey, 33% of the 2,028 participants reported using AI in the previous 12 months for company, social contact or emotional help (p. 4).

## Replication and critique
- Preprint, not peer reviewed as of 2026-12-14. Two arXiv versions; v2 adds FDR-adjusted p-values, and some numbers changed between versions (for example, the single-exposure consciousness estimate is +0.63, p = 0.569 in v1 p. 10 and +0.88, pFDR = 0.403 in v2 p. 10).
- No retraction, replication or direct critique found. Search: OpenAlex works citing W4416969223 (46 records, titles screened on 2026-12-14).
- Limits: one model family (Llama-3.1-70B), UK adults only, a one-month horizon, and mostly self-report outcomes apart from the goodbye choice. The single- versus repeated-exposure contrast is not randomised.
- Separate influence manuscript: not found. Searches on 2026-12-14: arXiv API author queries (Kirk, Luettgau) and an abstract query for "relationship-seeking"; OpenAlex works by Kirk (A5051050719) since December 2025; OpenAlex works citing this preprint; OpenAlex keyword search "relationship-seeking AI persuasion"; Kirk's home page (https://www.hannahrosekirk.com/), which lists only this preprint for the project. The closest hit is an OSF preregistration titled "The Social Influence of Relationship-Seeking AI on Human Behavior" (DOI 10.17605/osf.io/7rfzy, Kirk, Hale, Summerfield, Anselmetti, registered 6 August 2026, opened at https://api.osf.io/v2/registrations/7rfzy/). Its description is a cross-sectional survey of UK adults on AI use and attachment, not the moral or action persuasion tasks, and it reports no results. So the influence results for the RCT remain unpublished as far as these searches reach.
- Same team as [[hackenburg-2026-ai-out-persuades-experts]] (shared authors Kirk, Saunders, Summerfield; UK AI Security Institute), so the two are not independent for grading.

## What it changes in the map
It is causal evidence that a design choice in an AI agent (how warmly it courts the user) shifts attachment, demand and a shared belief across a population over weeks. That makes it relevant to repeated-exposure persuasion and to how a belief can spread through many private one-to-one chats rather than through a crowd. It does not yet show that relationship-seeking AI changes moral views or giving; those tests exist but their results are unpublished.

## Cards that depend on it
None yet. Candidates: AI-mediated persuasion; parasocial attachment; belief change under repeated exposure.
