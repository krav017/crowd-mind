---
id: ballot-2026-chatbots-conspiracy-ai-label
type: source-note
title: "Chatbots reduce health-related conspiracy beliefs not because of but despite being perceived as AI"
authors: ["Ballot, Paul", "van de Sande, Yana", "Schraffenberger, Hanna", "Schmid, Philipp"]
year: 2026
venue: "Scientific Reports, 16, article 25692"
doi_or_url: 10.1038/s41598-026-66242-5
verified: true
verified_via: https://api.crossref.org/works/10.1038/s41598-026-66242-5
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-20
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Record re-opened 2026-12-13 at Crossref (Scientific Reports 16, 25692, published 17 Aug 2026, four authors) and OpenAlex abstract: 554 participants, 7.88 points d = 0.63 (AI label), 13.76 points d = 0.87 (human label), mediated by perceived neutrality. All match. Not retracted."
librarian_fix_r6s:
  date: 2026-12-19
  agent: librarian
  answers: "sweep-r6-g1, clean check on Ballot 2026 (detail the note lacked: people who doubted the human label were excluded)"
  opened:
    - "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13482579 (HTTP 200): full text of PMC13482579. Read: Results (intervention effectiveness, source attribution), Discussion with its limits, Methods (design, participants and recruitment, procedure)."
    - "https://api.crossref.org/works/10.1038/s41598-026-66242-5 (HTTP 200): no update notice."
  changes:
    - "Method rewritten from the full text: preregistration, recruitment filters, sample flow, three debate rounds, the model, how the human label was staged."
    - "Key findings: the exclusion of 87 people who doubted the human label added, with the authors' own check and the limit they list; the direct label contrast and the conversion figures added."
    - "Replication and critique: design limits added; 'preregistration status not stated' removed, because the Methods give an OSF registration."
    - "Thesis and map section: one sentence each on the exclusion."
    - "status set to draft and reviewer_agent cleared."
  not_confirmed:
    - "Figure 3 (participant flow) is an image; the split of the 554 across the three arms and the arm of each excluded person were not read. Supplementary tables not opened."
    - "The OSF registration was not opened."
  wording_check: "Script check of the body and this block against the PMC full text and the OpenAlex abstract: no shared run of 7 or more tokens."
review_r6sign:
  date: 2026-12-20
  agent: skeptic
  verdict: pass
  opened:
    - "https://api.crossref.org/works/10.1038/s41598-026-66242-5 (HTTP 200): title, four authors, Scientific Reports 16, 25692, online 17 Aug 2026; no update notice."
    - "https://api.openalex.org/works/doi:10.1038/s41598-026-66242-5 (HTTP 200): W7160496334, not retracted."
    - "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13482579 (HTTP 200): Results, Discussion limits, Methods (design, participants and recruitment, procedure), data availability."
  checked:
    - "OSF preregistration (osf.io/yf6qs); Qualtrics; US and UK Prolific, filters for deception studies, chatbot experience and negative COVID-19 vaccine attitude; 876 recruited, 754 completed, 554 final, target 546; midpoint and summary screen-outs; three rounds with Claude Sonnet 4.0; human-like rewrite in both arms; three cover identities, backstories, delays, spelling mistakes, office hours; admit-if-asked instruction; doubters replaced."
    - "Source attribution: 13.76 (d = 0.87), 5.88 larger than AI label (95% CI 2.58-9.17 in size, d = 0.30); n = 87 doubters excluded; no difference in prior belief, age, education; gender differed; effect held with gender controlled. Conversion: 12% vs under 1%, NNT 9."
    - "Limits: third limitation on the screen-out; demographics and prior confidence only; process measures after the chat; less polite rewrite, judged unlikely to matter given Boissin."
    - "Own words: 0 shared 7-token runs against PMC text and OpenAlex abstract. evidence_type primary-study, access open (CC BY): right."
---
## Thesis
Debating a COVID-19 conspiracy theory with a language model lowers belief in it. The effect is larger when people think the partner is human, so the machine label is not what makes it work. The human-label result comes from people who did not voice doubt about the label; those who did were excluded.

## Method
Preregistered online experiment (the Methods link an OSF registration), run on Qualtrics. Full text read on 2026-12-19 as PMC13482579 through NCBI efetch; abstract read earlier at Crossref and OpenAlex (https://api.openalex.org/works/doi:10.1038/s41598-026-66242-5).

- **Design.** Three arms between participants: a control chat on an unrelated topic, a debate with a model labelled as an AI, and a debate with the same model labelled as a human. Outcome: confidence in the participant's own conspiracy belief on a 101-point scale, before and after (Methods).
- **Recruitment.** US and UK participants on Prolific. Filters: willing to take part in studies that use deception, some experience with chatbots, and a negative attitude to the COVID-19 vaccine (Methods, Participants and recruitment).
- **Sample flow.** 876 recruited, 754 completed, 554 in the final sample; the target from a power analysis was 546 (same section). People who rated their belief below the midpoint, or who judged the model's summary of it wrong, were screened out automatically.
- **The chat.** Three rounds of debate with Claude Sonnet 4.0, prompted to lower the stated belief. In both debate arms a second model call rewrote each answer in a human-like tone, so the text style did not differ by label (Methods, Procedure).
- **Staging the human label.** Participants were given one of three cover identities for their partner: a student of communication, a journalist, or a trainee social worker. The team added back stories, delays, the odd spelling mistake and limited opening hours. The model was told to admit being a model if asked (same section).
- **Deception screen.** The team reviewed whether people saw through the human label and replaced those who did with new recruits (Methods, Participants and recruitment).

## Key findings
From the abstract:

- AI-labelled debate: confidence fell 7.88 percentage points more than in control (d = 0.63).
- Human-labelled debate: confidence fell 13.76 percentage points more than in control (d = 0.87). This was the opposite of the authors' prediction.
- The gap between labels appears to run through how neutral the source seemed.

Added 2026-12-19 from the full text:

- **Label against label** (Results, Source attribution). The fall under the human label was 5.88 points larger than under the AI label (95% interval 2.58 to 9.17 in size, d = 0.30).
- **Exclusion of doubters** (same section). 87 participants who voiced doubts that they were talking to a human were excluded. The authors compared excluded and retained people: no difference in prior belief, age or education, and a difference in gender; the label effect held with gender controlled.
- **The authors list this as a limit** (Discussion). Dropping those who saw through the staging may have kept only the people most open to influence from a synthetic partner. Their check could use only demographics and prior confidence.
- **Conversion** (Results, Intervention effectiveness). 12% of the AI-label arm moved from belief to doubt, against under 1% of controls; the authors give a number needed to treat of 9.
- **Other limits they name** (Discussion). Process measures were taken after the chat, so direction is unclear. The human-like rewrite made answers less polite in both arms, which may have broken expectations of an AI more than of a person; the authors think this unlikely.

## Replication and critique
Published 17 August 2026; no correction or retraction in Crossref (re-opened 2026-12-19) or OpenAlex (checked 2026-12-13). Single study, online sample, outcome measured right after the chat. The sample was filtered three ways before assignment: vaccine sceptics, with chatbot experience, who accept deceptive studies. The exclusion covers people who doubted a human partner, which can only arise under the human label. So that arm lost its doubters and the two debate arms are no longer matched by randomization alone. That weakens the label contrast, in a direction the authors themselves flag. It is independent of the Costello, Pennycook and Rand team. It disagrees with [[boissin-2025-ai-perceived-human]], which found the drop held whether or not the AI was seen as human; that study kept the people who suspected an AI and controlled for it. Both extend [[costello-2024-ai-conspiracy-dialogues]] to new settings.

## What it changes in the map
Messenger labels matter in some settings. Perceived neutrality of the source, not machine identity, may be the active part. Hold the size of the human-label advantage loosely: it comes from an arm that had lost the people who doubted the label.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[conspiracy-belief]]`, `[[source-credibility]]`; claims: `[[ai-dialogue-reduces-conspiracy-belief]]`; frontier: `[[frontier-generative-ai-and-synthetic-crowds]]`, `[[frontier-misinformation-and-correction]]`, `[[hypothesis-ai-persuasion-attention-cap]]`, `[[review]]`; mind: `[[08-ethics-line]]`; other notes: `[[boissin-2025-ai-perceived-human]]`, `[[costello-2024-ai-conspiracy-dialogues]]`, `[[go-2026-coordinated-llm-comments]]`, `[[meyer-2024-street-epistemologist-chatbot]]`, `[[rauchfleisch-2026-persuasive-intent-disclosure]]`.

AI debunking dialogues. Source credibility. Conspiracy belief correction.
