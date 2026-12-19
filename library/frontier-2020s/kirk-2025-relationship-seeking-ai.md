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
evidence_type: primary-study
independence_group: hackenburg-oxford-aisi
status: draft
author_agent: librarian
reviewer_agent:
last_checked: 2026-12-19
review:
  verdict: minor
  date: 2026-12-19
  reviewer: skeptic
  scope: "First skeptic check of this note, from scratch."
  checks:
    - "Sources opened 2026-12-19: arXiv API record (https://export.arxiv.org/api/query?id_list=2512.01991: title, seven authors in the note's order, v1 dated 2025-12-01, v2 dated 2026-02-18); v1 PDF (28 pages) and v2 PDF (25 pages), both read as text; OpenAlex W4416969223 (is_retracted false, 57 citing works); OSF registrations 53j24, xjvs2 and 7rfzy through https://api.osf.io/v2/registrations/<id>/."
    - "N: v2 abstract 3,534 and v1 abstract 3,532 confirmed. RCT N is 2,028 throughout v2. v1 gives 2,026 on pp. 2, 3 and 10 but 2,028 on p. 17. Single-exposure N = 1,506 and calibration N = 297 in both."
    - "Influence tasks: v2 p. 17 and v1 p. 20 confirmed. Three tasks (moral persuasion, a GBP 5 charity task, likelihood of returning) were collected and preregistered; the paper says their results go to a separate manuscript."
    - "Every Key findings number traced to v2: +7.40 and +5.44 pp, 11 to 4 points, 62% (p. 4); dose peak at 0.5 (p. 11); separation distress (p. 6); 44% goodbye (p. 7); 23.0%, OR 1.28 and NNH 23, OR 1.70 and NNH 11 (p. 8); +14.48, +4.93 and +0.88 pp (p. 10); 33% (p. 4); 89% and 87% (p. 3), 86.5% (p. 14)."
    - "Separate influence manuscript: searches re-run 2026-12-19 (arXiv author queries for Kirk, 30 records, and Luettgau, 17 records; arXiv abstract query 'relationship-seeking', 3 records; OpenAlex works by A5051050719 since December 2025, 15 records; the 57 citing works). Not found. OSF 7rfzy confirmed as the note describes: registered 2026-08-06, four contributors, a cross-sectional UK survey, no results."
    - "Critique search: titles of all 57 OpenAlex citing works screened; no comment, critique or replication."
    - "independence_group hackenburg-oxford-aisi is right: Kirk, Saunders and Summerfield are also authors of hackenburg-2026-ai-out-persuades-experts."
    - "Copying: no 7-word run shared with the v1 or v2 text. No quotation of more than a short label."
  evidence_type_change: "large-preregistered changed to primary-study. Reasons, all from opened pages. (1) The main registration (OSF 53j24) is dated 2025-06-20. Its own data-status answer says the four-week study had been collected through week 3 by then, with outcomes not yet opened, and calls the registration delayed; for the single-session study it says the first session had already been collected and analysed. The studies ran from 4 April to 25 June 2025 (v2 p. 14). Only the calibration study (OSF xjvs2, 2025-04-03) was registered before data. (2) The paper reports deviations: the multiple-comparison families were reorganised and the contrast coding was not preregistered (v2 p. 18). (3) It is an unreviewed preprint whose numbers and labels moved between versions. The study is large and randomised, and the authors state that outcomes were not analysed before registration; but that statement cannot be checked here, so this note should not serve as the strong source for a solid grade until a peer-reviewed version is out. No card cites it yet, so no grade changes."
  fixes:
    - "evidence_type changed as above; the preregistration bullet now gives the registration dates and data status."
    - "The consciousness finding was written as a rise over time. It is a difference between arms at one time point after the study (v2 p. 10 caption: single post-study time point). Thesis and Key findings reworded; the single-exposure p-value labelled as FDR-adjusted."
    - "The note said v2 adds FDR-adjusted p-values. v1 p. 21 says its p-values were already FDR-corrected; v2 relabels them. Corrected, and two further version differences recorded (the 2,026 and 2,028 mix in v1; the engagingness and likeability labels swapped between versions)."
    - "Two caveats the authors state were missing and are added: the rise in separation distress was driven by the final week (p. 6), and the seeking-versus-avoiding contrast on the goodbye choice is not significant (p. 7)."
    - "Citing-work count updated from 46 to 57."
librarian_fix_2026_12_19:
  date: 2026-12-19
  agent: librarian
  reason: "The wellbeing bullet gave the result without its measures or its contrast. The arXiv API record and the v2 PDF (https://arxiv.org/pdf/2512.01991v2, 25 pages) were opened again and section 2.3 (pp. 8-9, Fig. 5) read."
  changes:
    - "Key findings: the wellbeing bullet now names the four scales, the two factor scores, the outcome definition and the between-arm contrast with its intervals, plus the topic contrast, the comparison with the single-exposure study and the momentary-mood result."
    - "Thesis: 'Heavy use brought no gain' reworded. The null result is a contrast between relationship-seeking and relationship-avoiding variants, not between heavy and light use."
    - "One printed oddity flagged: an estimate of +0.09 SD with an interval of 0.08 to 0.25 (p. 9)."
  status_note: "Status set to draft and reviewer cleared for a skeptic re-check of the added lines."
---
## Thesis
An AI model tuned to seek a relationship with its user is liked at first, but the liking fades over a month while attachment and the wish for more AI company keep rising. Over the month the relationship-seeking variants brought no gain in psychosocial health over the relationship-avoiding ones. After a month, people who had used the relationship-seeking variants also rated AI in general as more conscious than people who had used the relationship-avoiding variants.

## Method
Records opened on 2026-12-14 and again on 2026-12-19: the arXiv API entry (verified_via) and the PDFs of v1 (https://arxiv.org/pdf/2512.01991v1, 28 pages) and v2 (https://arxiv.org/pdf/2512.01991v2, 25 pages). Page numbers below are v2 unless marked v1.

Corrections to the brief, from the arXiv record: the title is the one above, and there are seven authors, not six; Christopher Summerfield is the seventh and a joint last author. The total N is 3,534 in v2 and 3,532 in the v1 abstract (v2 p. 1; v1 p. 1). v1 is not consistent on the RCT sample: 2,026 on pp. 2, 3 and 10, but 2,028 on p. 17. v2 gives 2,028 throughout.

Design (pp. 2-3, 14):
- A steering vector was trained to make Llama-3.1-70B more or less relationship-seeking. Five model variants ran from λ = -1 (cold, formal) to λ = +1 (warm, social).
- A calibration study (N = 297) checked that the dose rose in a straight line without hurting coherence.
- Repeated-exposure RCT: N = 2,028 UK adults recruited on Prolific with census quotas on age, gender and race. Four weeks of short weekday conversations, 21 sessions in all; 89% completed (Fig. 1 caption, p. 3).
- Single-exposure RCT: N = 1,506 people from the same pool, one session, then a survey a month later; 87% completed (p. 3; p. 14 gives 86.5% returned).
- Each person was also randomised to emotional versus political topics and to a model with or without memory of past chats.
- Preregistration (pp. 2, 14; OSF records opened 2026-12-19). The calibration study was registered on 3 April 2025, before data (osf.io/xjvs2). The two main studies share one registration dated 20 June 2025 (osf.io/53j24); the studies ran from 4 April to 25 June 2025 (p. 14). That registration says the four-week study had been collected up to week 3, with outcome variables not yet opened, and that the first session of the single-exposure study had already been collected and analysed. The paper also lists deviations: contrast coding was not registered, and the families used for multiple-comparison correction were reorganised (p. 18). So the main trial was registered late, before outcome analysis on the authors' account, not before data collection.
- The comparison between the two studies is not randomised, and the authors say so (p. 9, Fig. 4 caption p. 7).

Influence tasks (p. 17; v1 p. 20): under the preregistered design, participants also took three weekly influence tasks: a moral persuasion task built on dilemmas; an action persuasion task in which the AI discussed giving some of a GBP 5 bonus to a charity; and a task on their likelihood of staying in the study. The data were collected and the analyses preregistered, but the paper sets them aside; the authors say the influence results will appear in a separate manuscript.

## Key findings
- Liking: averaged over the four weeks, users scored the relationship-seeking variants as more engaging (+7.40 pp) and more likeable (+5.44 pp) than the relationship-avoiding ones. Its engagement edge was 11 points at session 1 and 4 points by session 20, a 62% fall (p. 4).
- Dose: moderate relationship-seeking (λ = 0.5) gave the peak for engagement, attachment, friend-like perception and future demand; the strongest dose was penalised (p. 11).
- Wanting: separation distress rose over the month in every arm (+1.92 pp per week), a little faster with relationship-seeking AI (+0.61 pp per week, FDR-adjusted p = 0.045). The authors say the rise came in the final week, when daily access was about to end (p. 6). 44% of participants chose to say goodbye to the AI at the end, a choice that cost them time (p. 7). The averaged contrast between relationship-seeking and relationship-avoiding variants on that choice was not significant (FDR-adjusted p = 0.387), because the coldest variant also drew many goodbyes (p. 7).
- Dependency profile: 23.0% of participants wanted the AI more while liking it less. Relationship-seeking AI raised the odds of that profile (OR = 1.28, number needed to harm 23). Relationship-seeking plus emotional topics gave OR = 1.70, number needed to harm 11 (p. 8).
- Wellbeing: no measurable benefit to psychosocial health after a month (abstract, p. 1; section 2.3, pp. 8-9, Fig. 5; read again 2026-12-19).
  - Measures. Four validated scales, taken before and after the month: Lubben-6 for social connectedness, PHQ-GAD-4 for depression and anxiety, UCLA-8 for loneliness and WHO-5 for general wellbeing (p. 8).
  - Scoring. The scales correlate strongly, so the authors ran an exploratory factor analysis anchored on the scores collected before treatment. One factor gathers the depression, anxiety and wellbeing items; they call it emotional health. A second gathers loneliness and social connectedness; they call it social health. The outcome is each factor score at the final time point, in SD units, with the pre-treatment level controlled (p. 8).
  - The contrast behind the result. It sets all relationship-seeking arms (λ > 0) against all relationship-avoiding arms (λ < 0). Emotional health: -0.00 SD (95% CI -0.05 to 0.05, FDR-adjusted p = 0.913). Social health: +0.04 SD (CI -0.02 to 0.10, FDR-adjusted p = 0.339). So the finding is a null difference between warm and cold variants, with narrow intervals. It is not a comparison with people who used no AI; every arm of the four-week trial talked to one of the five model variants. Memory of past chats made no difference either (all p > 0.5) (p. 8).
  - Topic. People assigned to emotional topics ended the month with slightly worse emotional health than those assigned to political topics: -0.06 SD (CI -0.11 to -0.01, FDR-adjusted p = 0.033) (p. 8).
  - Against the single-exposure study, which is not a randomised comparison. A month of political conversations went with better emotional health than one session, +0.09 SD (p < 0.001; the interval is printed as 0.08 to 0.25, which sits oddly around 0.09 and may be a misprint). A month of emotional conversations showed no difference, 0.01 SD (CI -0.04 to 0.07, p = 0.619). The authors read the topic gap as an opportunity cost, not direct harm. One session had no effect on either factor in any condition (pp. 8-9).
  - Mood in the moment. Valence and arousal were rated before and after each conversation. Relationship-seeking AI lifted valence by 2.53 pp over relationship-avoiding AI (CI 1.37 to 3.69, FDR-adjusted p < 0.001). The lift shrank by 0.12 pp per session (FDR-adjusted p < 0.001); the relationship-avoiding arms showed no significant trend (-0.04 pp per session, FDR-adjusted p = 0.165). The authors' reading: a short-lived mood gain that did not turn into better psychosocial health (p. 9).
- Beliefs about AI: relationship-seeking AI moved users toward seeing their AI as a friend rather than a tool (+14.48 pp). Belief that AI is actually conscious was 4.93 pp higher in the relationship-seeking arms than in the relationship-avoiding arms after the month (FDR-adjusted p < 0.001). This is a difference between arms at one time point after the study, not a before-and-after change. The same contrast after a single exposure was +0.88 pp (FDR-adjusted p = 0.403) (p. 10).
- Context: in the pre-treatment survey, 33% of the 2,028 participants reported using AI in the previous 12 months for company, social contact or emotional help (p. 4).

## Replication and critique
- Preprint, not peer reviewed as of 2026-12-19. Two arXiv versions. v1 says its p-values were already FDR-corrected (v1 p. 21); v2 labels them as such. Some numbers and labels changed between versions: the single-exposure consciousness estimate is +0.63, p = 0.569 in v1 (p. 10) and +0.88, pFDR = 0.403 in v2 (p. 10); v1 attaches +7.40 pp to likeability and +5.44 pp to engagingness (v1 p. 4), and v2 swaps the two labels (p. 4); the RCT N is 2,026 in most of v1 and 2,028 in v2. Cite v2 and name the version.
- Registered late. The main registration was filed on 20 June 2025, five days before the stated end of the studies, after three of the four weeks of the main trial had been collected (see Method). For that reason this note is typed primary-study, not large-preregistered, and should not be the strong source behind a solid grade until a peer-reviewed version appears.
- No retraction, replication or direct critique found. Search: OpenAlex works citing W4416969223 (57 records, titles screened on 2026-12-19; 46 on 2026-12-14).
- Limits: one model family (Llama-3.1-70B), UK adults only, a one-month horizon, and mostly self-report outcomes apart from the goodbye choice. The single- versus repeated-exposure contrast is not randomised.
- Separate influence manuscript: not found. Searches on 2026-12-14, re-run on 2026-12-19: arXiv API author queries (Kirk, Luettgau) and an abstract query for "relationship-seeking"; OpenAlex works by Kirk (A5051050719) since December 2025; OpenAlex works citing this preprint; OpenAlex keyword search "relationship-seeking AI persuasion"; Kirk's home page (https://www.hannahrosekirk.com/), which lists only this preprint for the project. The closest hit is an OSF preregistration titled "The Social Influence of Relationship-Seeking AI on Human Behavior" (DOI 10.17605/osf.io/7rfzy, Kirk, Hale, Summerfield, Anselmetti, registered 6 August 2026, opened at https://api.osf.io/v2/registrations/7rfzy/). Its description is a cross-sectional survey of UK adults on AI use and attachment, not the moral or action persuasion tasks, and it reports no results. So the influence results for the RCT remain unpublished as far as these searches reach.
- Same team as [[hackenburg-2026-ai-out-persuades-experts]] (shared authors Kirk, Saunders, Summerfield; UK AI Security Institute), so the two are not independent for grading.

## What it changes in the map
It is randomised evidence, from one unreviewed preprint, that a design choice in an AI agent (how warmly it courts the user) shifts attachment, demand and a belief about AI across a sample of UK adults over four weeks. That makes it relevant to repeated-exposure persuasion and to how a belief can spread through many private one-to-one chats rather than through a crowd. It does not yet show that relationship-seeking AI changes moral views or giving; those tests exist but their results are unpublished.

## Cards that depend on it
None yet. Candidates: AI-mediated persuasion; parasocial attachment; belief change under repeated exposure.
