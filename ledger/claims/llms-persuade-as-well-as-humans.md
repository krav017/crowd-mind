---
id: llms-persuade-as-well-as-humans
type: claim
claim: Large language models persuade at least as well as humans
grade: contested
supporting: [holbling-2025-llm-persuasion-meta-analysis, bai-2025-llm-messages-policy, salvi-2025-conversational-persuasiveness-gpt4, liu-2025-llm-incentivized-humans, huang-2023-ai-persuasion-meta-analysis, hackenburg-2026-ai-out-persuades-experts]
opposing: [holbling-2025-llm-persuasion-meta-analysis, liu-2025-llm-incentivized-humans, huang-2023-ai-persuasion-meta-analysis, hackenburg-2025-scaling-diminishing-returns]
status: draft
author_agent: skeptic
reviewer_agent:
last_checked: 2026-12-14
grade_history:
  - {date: 2026-12-13, grade: contested, reason: "seed grade from the build brief"}
skeptic_fix:
  - date: 2026-12-14
    trigger: "hackenburg-2026-ai-out-persuades-experts now has a verified note with full-text locations; the claim still said it had no note and called it four preregistered experiments. The Liu decay sentence lacked its one-session scope."
    changes:
      - "hackenburg-2026 added to supporting and to the direct comparisons, with preregistration stated per study: Studies 0 to 3 formally registered (SI 1.2, Table S1); Study 4 only a timestamped OSF plan dated the day its data collection began, no formal registration (SI 1.2 and 1.3)."
      - "New durability paragraph from the unregistered follow-up (SI 4.34): AI's lead over humans fell from 5.7 to 1.5 pp (0.5 to 2.4) at median 154 to 305 days (Tables S63, S64); by study +1.4, -0.6, +3.2 pp (Table S65); donation effects undetectable at median 139 days, AI +2.0 pp (-3.3 to 7.4), canvassers +0.6, difference +1.4 (-2.2 to 5.0) (Table S66)."
      - "Liu sentence scoped: within one session of 10 quiz questions, Claude's lead fell about 1.0 point per question from about 13 points; humans flat (liu note, Key findings, arXiv v4 p. 13, exploratory)."
      - "Reasons for contested updated: the expert benchmark now exists in one unreviewed preprint; delayed outcomes now exist in that preprint's unregistered follow-up."
      - "'One strong source has no note' paragraph and 'Needed in the library' line removed. Up-to-solid conditions rewritten: peer review or independent repeat of hackenburg-2026; delayed parity must involve effects that are still detectable."
      - "Absence statements given (searched: ...) lists."
    grade_effect: "none. Count rules could be met, but the strongest new support is an unreviewed preprint from one lab and one funder, and the only delayed evidence is unregistered and shows both sides' effects mostly gone. None of the stated up-conditions is met. contested stands."
    checked: "hackenburg-2026 and liu-2025 notes re-read. arXiv v2 HTML of 2606.16475 re-opened on 2026-12-14 (https://arxiv.org/html/2606.16475v2): Table S1 and its footnote on the Study 4 plan; SI 1.3 dates (Study 4: 30 April to 13 May 2026); SI 4.34 text and Tables S63, S64, S66 match every figure used here."
    status_change: "verified to draft; reviewer_agent cleared for librarian countersign"
countersign:
  by: librarian
  date: 2026-12-19
  result: not signed
  status_effect: "Stays draft. reviewer_agent left empty. One sentence needs a skeptic edit; everything else passed."
  reasons:
    - "Why this grade, fourth reason for contested: the clause 'the only delayed measure, in the same preprint' is an absence statement (no other delayed model-versus-human measure) and carries no searched list. It is also wider than what was read. The notes for the two meta-analyses, holbling-2025 (7 studies) and huang-2023 (121 experiments), record nothing on when outcomes were measured, and the claim itself says the list of studies pooled by holbling-2025 was not read."
  fix_requested:
    - "Narrow the clause to what was read and attach the list, for example: the only delayed model-versus-human measure recorded in the notes cited here is in the same preprint; it is unregistered and is described below (searched: the nine notes linked in this file, Method and Key findings, for follow-up, delayed, weeks later and months later; the studies pooled by the two meta-analyses were not read)."
  search_run_for_the_fix:
    - "The nine linked notes, 2026-12-19: delayed measures appear only in hackenburg-2026 (SI 4.34 follow-up). bai-2025 calls its effects immediate; hackenburg-2025-levers measures attitudes shortly after a chat; liu-2025 measures decay inside one session; salvi-2025 measures agreement after the debate; the other four notes record no timing."
    - "library/ note bodies for model persuasion with a later measure: white-2026 re-measures after a month and the two carrillo-2026 notes cover four weekly chats, and none of the three records a human persuader arm; boissin-2025 labels the model as a human expert but uses no human persuader; lin-2025 records no durability result."
    - "OpenAlex, four title-and-abstract searches for delayed or follow-up comparisons of model and human persuaders, works from 2023 on: no second study found. So the narrowed sentence is true on this search."
  passed:
    - "Lists: all 6 supporting and 4 opposing slugs exist in library/ and are verified true with status verified; so are the two background notes."
    - "hackenburg-2026 sentences match the note and the arXiv v2 full text re-opened at https://arxiv.org/html/2606.16475v2: 18,978 conversations and 6,923 people; AI ahead of canvassers by 14.7 pp of the bonus (11.3 to 18.1); coached experts tie the speed-and-length-capped AI; Study 4 plan a timestamped PDF dated 30 April 2026, not a formal registration (Table S1 footnote); follow-up not preregistered; median gaps 305, 291, 154 and 139 days (Table S63); AI 12.9 to 1.9 pp, humans 7.3 to 0.4 pp, lead 5.7 to 1.5 pp (0.5 to 2.4) (Table S64); by study +1.4 (0.2 to 2.6), -0.6 (-2.9 to 1.7), +3.2 (-0.3 to 6.7) (Table S65 text); donations +2.0 (-3.3 to 7.4), canvassers +0.6, difference +1.4 (-2.2 to 5.0) (Table S66). arXiv API: v2 dated 6 November 2026."
    - "liu-2025 sentence matches the note (Key findings; arXiv v4 p. 13): 10 quiz questions in one session, about 13 points on the first question, about 1.0 point lost per question, humans flat, exploratory."
    - "Other figures match their notes: 7 studies, 17,422, g = 0.02, I-squared 75.97%, Egger significant (holbling-2025); three experiments, N = 4,829 (bai-2025); N = 900 and the 2026 correction (salvi-2025); 121 experiments, humans ahead on behavioural intentions (huang-2023); ceiling for single messages (hackenburg-2025-scaling)."
    - "Crossref reference list of 10.1038/s41598-025-30783-y re-opened (74 references): it holds the Bai paper (10.1038/s41467-025-61345-5) and the Salvi paper (10.1038/s41562-025-02194-6), as the claim says."
    - "The searched list on 'None of this shows models are worse than humans on attitudes' is borne out by the four notes it names."
    - "Grade: contested is justified. The supporting list could meet the count rule for solid, but the strongest support is one unreviewed preprint from one lab and funder, the meta-analysis is small and overlaps the primary studies, and the lower grade stands under the cross-checking protocol."
    - "Frontmatter parsed with a loader that rejects duplicate keys: none."
  advisory:
    - "The holbling-2025 reference list also holds the Schoenegger preprint, the earlier version of liu-2025. The overlap sentence could name it beside Bai and Salvi."
---
## Why this grade

Parity with ordinary people on short-term attitude measures is well supported. The unqualified claim is not yet settled, so the seed grade stands.

Direct comparisons:
- [[holbling-2025-llm-persuasion-meta-analysis]] pooled 7 studies with 17,422 participants. Overall difference: g = 0.02, not significant.
- [[bai-2025-llm-messages-policy]], three preregistered experiments, total N = 4,829: model messages moved policy attitudes about as much as messages by lay humans.
- [[salvi-2025-conversational-persuasiveness-gpt4]], N = 900: GPT-4 with personal data beat human debaters. A 2026 correction removed the claimed edge of personalized over plain GPT-4.
- The preprint [[liu-2025-llm-incentivized-humans]]: one model beat paid human persuaders on quiz answers, not attitudes. It shares an author with the Salvi paper.
- [[huang-2023-ai-persuasion-meta-analysis]], 121 experiments: AI sources matched human sources overall. Most of these predate current models.
- [[hackenburg-2026-ai-out-persuades-experts]], a preprint (arXiv v2, 6 November 2026): 18,978 conversations with 6,923 people. AI beat expert persuaders, including professional canvassers and championship debaters who were paid and could win prizes, on UK policy attitudes and, in Study 4, on real gifts to a charity (14.7 pp of a 1-pound bonus more than canvassers). Coached debaters tied an AI held to human typing speed and message length. Preregistration is uneven: Studies 0 to 3 have formal OSF registrations; Study 4 has only a timestamped plan, posted the day its data collection began (note, Method; SI 1.2 and 1.3). One funder, the UK AI Security Institute, also appears among the authors' affiliations.

These teams are separate, and one source is a meta-analysis. On a count of sources the claim could be called solid. I hold it at contested for four reasons. The meta-analysis is small, shows high heterogeneity (I-squared = 75.97%) and a significant Egger test. Its Crossref reference list includes the Bai and Salvi papers, so it probably pools primary studies cited here and is not a fully separate confirmation; the list of included studies was not read. Outside one unreviewed preprint, the human benchmark is mostly untrained people. Most outcomes are survey answers minutes after exposure; the only delayed measure, in the same preprint, is unregistered and is described below.

Counter-evidence, stated fairly. In [[liu-2025-llm-incentivized-humans]] a second model beat humans only when deceiving. Within one session of 10 quiz questions with the same persuader, Claude's lead of about 13 points on the first question shrank by about 1 point per question, while the humans stayed flat (liu note, Key findings; arXiv v4 p. 13, an exploratory analysis). That is decay inside one sitting, not over days. [[huang-2023-ai-persuasion-meta-analysis]] found AI weaker than humans on behavioural intentions. [[hackenburg-2025-scaling-diminishing-returns]] found a ceiling for single messages as models grow. None of this shows models are worse than humans on attitudes (searched: liu-2025, huang-2023, hackenburg-2025-scaling-diminishing-returns and hackenburg-2026 notes, Key findings and Replication and critique). It shows the result depends on model, task and outcome.

Durability. The expert preprint's follow-up was not preregistered (SI 4.34). Persuadees were re-asked a median 154 to 305 days later, about 5 to 10 months (Table S63). AI's lead over human persuaders on attitudes fell from 5.7 to 1.5 percentage points (95% CI 0.5 to 2.4), as AI's own effect fell from 12.9 to 1.9 pp and the humans' from 7.3 to 0.4 pp (Table S64). By study the lead was +1.4, -0.6 and +3.2 pp, and only the first interval excludes zero (Table S65). For donations, a median 139 days later (about 4.5 months), neither AI's effect (+2.0 pp, -3.3 to 7.4) nor the canvassers' could be detected, and the two did not differ (+1.4 pp, -2.2 to 5.0) (Table S66). So the expert-beating edge is an immediate one. Months later AI is still not worse than humans, but both sides' effects are mostly gone, and parity between two near-zero effects says little.

Background only, no human arm: [[hackenburg-2024-llm-microtargeting]] and [[hackenburg-2025-levers-political-persuasion]].

## What would change the grade

Up to solid:
- A peer-reviewed version of [[hackenburg-2026-ai-out-persuades-experts]] with the same result, or an independent team repeating the expert comparison.
- An updated meta-analysis with more than 7 studies that still finds parity or better, with lower heterogeneity.
- Parity on behaviour or on attitudes measured weeks later, in a preregistered design where the effects are still detectable at that point. The Hackenburg follow-up does not meet this: it was unregistered, and the donation effects and most attitude effects were no longer detectable.

Down to dead:
- Preregistered studies from two teams in which trained human persuaders reliably beat current models on the same task.
