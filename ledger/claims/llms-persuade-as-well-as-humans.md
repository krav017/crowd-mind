---
id: llms-persuade-as-well-as-humans
type: claim
claim: Large language models persuade at least as well as humans
grade: contested
supporting: [holbling-2025-llm-persuasion-meta-analysis, bai-2025-llm-messages-policy, salvi-2025-conversational-persuasiveness-gpt4, liu-2025-llm-incentivized-humans, huang-2023-ai-persuasion-meta-analysis, hackenburg-2026-ai-out-persuades-experts, chen-2026-persuasion-risks-framework, goldstein-2024-ai-generated-propaganda, caffier-2026-llm-donation-appeals]
opposing: [liu-2025-llm-incentivized-humans, huang-2023-ai-persuasion-meta-analysis, hackenburg-2025-scaling-diminishing-returns, chen-2026-persuasion-risks-framework, goldstein-2024-ai-generated-propaganda]
status: verified
author_agent: skeptic
reviewer_agent: librarian
last_checked: 2026-12-30
librarian_countersign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read as a word diff; the changes are confined to the independence paragraph. Count re-run today with the validator functions over this claim: supporting 7 notes in 5 units, opposing 5 notes in 4 units, as the paragraph now says, with the Salvi, Liu and expert-preprint notes in one joined unit. The named members of each unit agree with the author overlaps the paragraph already listed (Salvi on the Salvi and Liu papers; Hewitt and Tappin on the Liu preprint and the expert preprint; Tappin on the scaling paper). Every opposing unit also sits on the supporting side, so five units across both lists is right. No evidence sentence, number or list changed. Lists: 8 distinct slugs exist, all verified true (hackenburg-2026 reads draft pending the g-k signatures). Grade contested is the lower grade: the count for solid can be met on paper and the four reasons for holding it lower do not rest on the count. Unchanged since 2026-12-13; no history row owed. wording_check offline cross: 0 prose hits.", verdict: pass}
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
skeptic_fix_2:
  - date: 2026-12-19
    trigger: "Librarian countersign of 2026-12-19 not signed: in Why this grade, fourth reason for contested, the clause on the only delayed measure was an absence statement with no searched list and was wider than what was read. Advisory: the holbling-2025 reference list also holds the Schoenegger preprint."
    changes:
      - "Delayed-measure clause narrowed to the nine notes linked in this file and given a (searched: ...) list. It now says the two meta-analysis notes record no outcome timing and that their pooled studies were not read."
      - "Second absence sentence added for the rest of library/, with its own (searched: ...) list, dated 2026-12-19."
      - "'Most outcomes are survey answers minutes after exposure' replaced. No note records minutes, and the two meta-analysis notes record no timing. The sentence now names what three notes say: bai-2025 immediate (Replication and critique), salvi-2025 agreement after the debate (Method), liu-2025 answers inside one quiz session (Method; Key findings)."
      - "Overlap sentence: the Schoenegger preprint arXiv 2505.09662, the earlier version of liu-2025, named beside Bai and Salvi. 'Probably pools' weakened to 'may pool': a reference-list entry does not show a study was included. 'Not a fully separate confirmation' changed to 'does not count as a line of evidence separate from them'."
      - "'These teams are separate' corrected to 'Most of these teams are separate': Salvi is the second author of liu-2025, as the Direct comparisons list already said. [Superseded on 2026-12-19, see skeptic_fix_2026_12_19d: the sentence named one overlap of several and was rewritten.]"
    checked:
      - "The nine linked notes, full text, grep on 2026-12-19 for follow-up, delayed, weeks later, months later, days later, durab, persist, decay, immediate, shortly, longitudinal and wave. Delayed measure: hackenburg-2026 only (Methods, Follow-up survey; SI 4.34). bai-2025 immediate; hackenburg-2025-levers shortly after a chat, no human arm; salvi-2025 after the debate; liu-2025 one session. holbling-2025, huang-2023, hackenburg-2025-scaling and hackenburg-2024 record no timing. [Superseded on 2026-12-19, see skeptic_fix_2026_12_19c: the levers note was extended from the full text the same day and now records a one-month follow-up in its study 1, with no human persuader arm.]"
      - "library/, 2026-12-19: 70 notes mention language model, LLM, GPT, chatbot or AI; 61 are not linked here. Grep of those for the timing terms, then Thesis, Method and Key findings read for each hit on model persuasion. Later measures, no human persuader arm: costello-2024 (2 months), costello-2026-unfolding-conspiracies (1 to 2 months), white-2026 (one month), velez-2026 (eight weeks of use), kirk-2025 (survey a month later), carrillo-2026 dataset and persuasion notes (four weekly chats). Human-written arm, no delayed measure: caffier-2026 (one page), goldstein-2024 (right after reading), kreps-2023 (reply rate, no timing recorded), go-2026 (one sitting, undirected human baseline). Label only: boissin-2025, ballot-2026. lin-2025: no human arm, durability not verified. [Superseded on 2026-12-20, see skeptic_fix_r6: chen-2026-persuasion-risks-framework, a note added after this search, records a five-week model-versus-human measure; it is now linked here and the absence sentence was rewritten.]"
      - "Crossref record of 10.1038/s41598-025-30783-y re-opened on 2026-12-19 (https://api.crossref.org/works/10.1038/s41598-025-30783-y): 74 references; reference 1 is the Salvi paper (10.1038/s41562-025-02194-6), reference 2 the Bai paper (10.1038/s41467-025-61345-5), reference 22 is Schoenegger and others, arXiv 2505.09662, under the earlier title. The liu-2025 note gives the same arXiv number, with Schoenegger first on v1 to v3."
      - "Outside the library, as a check on the librarian's search and not part of the in-text claim: four OpenAlex searches of works from 2023 on (https://api.openalex.org/works?search=...), first 12 results each, three abstracts opened. No second delayed comparison of model and human persuaders found. The nearest, 10.1093/pnasnexus/pgag066, has a one-week follow-up and no human persuader arm in its abstract."
    not_checked: "The full texts of holbling-2025 and huang-2023, so which studies they pool, and when those studies measured outcomes, stay unread."
    grade_effect: "none. The fix narrows two statements and adds one overlap. The overlap weakens the count argument for solid a little further. contested stands."
    status_change: "none. Stays draft; reviewer_agent left empty for the librarian."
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
    - "The nine linked notes, 2026-12-19: delayed measures appear only in hackenburg-2026 (SI 4.34 follow-up). bai-2025 calls its effects immediate; hackenburg-2025-levers measures attitudes shortly after a chat; liu-2025 measures decay inside one session; salvi-2025 measures agreement after the debate; the other four notes record no timing. [Superseded on 2026-12-19, see skeptic_fix_2026_12_19c: the levers note was extended from the full text the same day and now records a one-month follow-up in its study 1, with no human persuader arm.]"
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
countersign_2:
  by: librarian
  date: 2026-12-19
  result: verified
  scope: "Countersign of skeptic_fix_2 of 2026-12-19. Re-checked the changed passages in Why this grade: the sentence on separate teams, the overlap passage, the outcome-timing sentence and the two absence sentences. The rest of the file passed in the countersign block above and has not changed since."
  opened:
    - "Crossref record https://api.crossref.org/works/10.1038/s41598-025-30783-y: 74 references; reference 1 is the Salvi paper (10.1038/s41562-025-02194-6), reference 2 the Bai paper (10.1038/s41467-025-61345-5), reference 22 is Schoenegger and others, arXiv 2505.09662, under the earlier title. Published 12 December 2025; no update relation."
    - "arXiv record https://export.arxiv.org/api/query?id_list=2505.09662: version 4, 40 authors, Liu first, Salvi second, Schoenegger third. Same arXiv number as the liu-2025 note."
    - "The nine linked notes, full text, searched for the terms in the first list. All of library/core-50, bench and frontier-2020s searched for the keywords in the second list."
  confirmed:
    - "Teams: the Liu preprint and the Salvi paper share an author, so 'most of these teams are separate' is right. [Superseded on 2026-12-19, see skeptic_fix_2026_12_19d and countersign_5: this entry checked one overlap and missed three. The Liu preprint also shares Hewitt and Tappin with hackenburg-2026 and with the levers paper, and Tappin with the scaling paper. The sentence it endorsed was rewritten. The same sentence said one source is a meta-analysis; two are, and this entry let that pass.]"
    - "Overlap passage matches the Crossref record on all three entries and on the count of 74. 'May pool' is the right strength: the list of included studies was not read, and the text says so."
    - "Outcome timing: bai-2025 calls its effects immediate (Replication and critique); salvi-2025 measures agreement after the debate (Method); liu-2025 scores the 10 quiz questions of one session (Key findings). Each matches its note."
    - "First absence sentence: in the nine linked notes a delayed model-versus-human measure appears only in hackenburg-2026 (Methods, Follow-up survey; SI 4.34). holbling-2025, huang-2023, hackenburg-2025-scaling and hackenburg-2024 hold none of the search terms; hackenburg-2025-levers has only 'shortly after a chat' and no human arm. The sentence is limited to those nine notes and says the pooled studies were not read. [Superseded on 2026-12-19, see skeptic_fix_2026_12_19c: the levers note was extended from the full text the same day and now records a one-month follow-up in its study 1, with no human persuader arm.]"
    - "Second absence sentence: 70 notes match the five keywords without regard to case, 61 of them not linked here, as stated. Among the 61, the notes with a later measure (costello-2024, costello-2026-unfolding-conspiracies, white-2026, velez-2026, kirk-2025, both carrillo-2026 notes) record no human persuader arm; the notes with a human-written arm (caffier-2026, goldstein-2024, kreps-2023, go-2026) record no delayed measure; boissin-2025 and ballot-2026 vary only the label on one model. An independent pass over all 61 for a human comparison together with a delay term found no note that the list misses. [Superseded on 2026-12-20, see skeptic_fix_r6: chen-2026-persuasion-risks-framework, a note added after this search, records a five-week model-versus-human measure; it is now linked here and the absence sentence was rewritten.]"
    - "Lists unchanged: 6 supporting and 4 opposing slugs, all verified true with status verified."
    - "Grade: contested still justified; the fix narrows two statements and adds one overlap, and none of the stated conditions for moving up or down is met."
    - "Frontmatter parsed with a loader that rejects duplicate keys: none."
  advisory:
    - "Not blocking. kirk-2025-relationship-seeking-ai is named in the second searched list and is status draft, under skeptic review. It is not in supporting or opposing and is not cited as support. If that review changes its design facts (one session, then a survey a month later; no human persuader arm), re-check this one list entry."
skeptic_fix_2026_12_19c:
  date: 2026-12-19
  agent: skeptic
  trigger: "The librarian extended hackenburg-2025-levers-political-persuasion from the full text on 2026-12-19. The note now records a one-month follow-up in study 1. Three search records in this frontmatter and one list in the body still said the note has outcomes shortly after a chat only. One body sentence shared a 7-token run with SI 4.34 of the expert preprint."
  changes:
    - "Frontmatter, three search records (skeptic_fix_2 checked, first entry; countersign search_run_for_the_fix, first entry; countersign_2 confirmed, fourth entry): the original wording is kept and a bracketed 'Superseded on 2026-12-19' sentence is appended to each. No other word of the librarian's two blocks was changed."
    - "Why this grade, second searched list: the list of notes with a later measure of model influence and no human persuader arm now names hackenburg-2025-levers-political-persuasion, one of the nine linked notes, with its one-month follow-up."
    - "Why this grade, Durability: the clause on AI's own effect and the humans' effect (Table S64) reworded to 'effect dropped from 12.9 pp to 1.9 pp and the humans' from 7.3 pp to 0.4 pp'. The old clause shared a 7-token run with SI 4.34. Numbers and table unchanged."
    - "Why this grade, Background line: five sentences added on the one-month follow-up: 3.17 and 3.75 points from 8.80 and 8.99; static message 3.00 from 6.05 (Table S1, PDF p. 49); lead of 2.94 points down by 2.84 on the point estimate, interval -5.21 to -0.47 (Table S3, PDF p. 50); no human persuader; same lab group as the expert preprint."
  checked:
    - "The nine linked notes re-grepped on 2026-12-19 for the terms of the first searched list. A delayed model-versus-human measure is still recorded only in hackenburg-2026. hackenburg-2025-levers now records a one-month measure with no human arm. The other seven are unchanged."
    - "library/ recounted: 70 notes match language model, LLM, GPT, chatbot or AI without regard to case; 61 are not linked here. Unchanged."
    - "Figures in the added sentences read at the source: accepted manuscript of the levers paper, https://researchonline.lse.ac.uk/id/eprint/130605/1/combined_file_002_.pdf, PDF p. 49 (Table S1) and p. 50 (Table S3). The levers note passed the skeptic's recheck_r5e the same day."
    - "SI 4.34 of arXiv 2606.16475v2 re-opened: the reworded sentence shares no 7-token run with it (script check against the whole v2 text, the levers accepted manuscript and arXiv v1)."
    - "Outside the library, not part of any in-text claim: OpenAlex, four searches of works from June 2025 on, first 10 results each. No second delayed comparison of model and human persuaders found. One find has no note and is not cited: a randomized trial in JAMA Network Open (doi 10.1001/jamanetworkopen.2026.16822, abstract opened at OpenAlex) set a GPT-4o chat beside static government health materials with follow-ups at 15 and 45 days. Its human-made arm is printed material, not a human persuader."
  grade_effect: "none. The one-month follow-up has no human arm, so it adds nothing for or against parity or superiority. No grade_history entry. contested stands."
  status_change: "verified to draft; reviewer_agent cleared for a librarian countersign."
skeptic_fix_2026_12_19d:
  date: 2026-12-19
  agent: skeptic
  trigger: "Librarian countersign withheld: the two independence statements in Why this grade named only the author shared by the Liu preprint and the Salvi paper. The librarian reported from the arXiv author list that the Liu preprint also shares Hewitt and Tappin with hackenburg-2026 and the levers paper, and Tappin with the scaling paper."
  opened:
    - "Crossref API, https://api.crossref.org/works/<DOI>, all HTTP 200 on 2026-12-19: 10.1038/s41598-025-30783-y (3 authors), 10.1038/s41467-025-61345-5 (5), 10.1038/s41562-025-02194-6 (4), 10.1093/joc/jqad024 (2), 10.1073/pnas.2413443122 (6), 10.1073/pnas.2403116121 (2), 10.1126/science.aea3884 (10)."
    - "arXiv API, https://export.arxiv.org/api/query?id_list=2505.09662,2606.16475 (HTTP 200): the Liu preprint, version 4, 40 authors (Liu, Salvi, Schoenegger first three); the expert preprint, version 2, 8 authors."
    - "OpenAlex, https://api.openalex.org/works/doi:10.48550/arxiv.2505.09662, works/doi:10.1126/science.aea3884, works/doi:10.1073/pnas.2413443122, works/doi:10.1038/s41562-025-02194-6 and a title search for the expert preprint: one author ID for Tappin on the Liu, levers, scaling and expert records; one for Hewitt on the Liu, levers and expert records; one for Salvi on the Liu and Salvi records."
  confirmed_overlaps:
    - "Pairs compared: all 36 pairs of the nine linked notes, on surname and first initial; a second pass on surname alone found no further match."
    - "liu-2025 and salvi-2025: Salvi."
    - "liu-2025 and hackenburg-2026: Hewitt, Tappin."
    - "liu-2025 and hackenburg-2025-levers: Hewitt, Tappin."
    - "liu-2025 and hackenburg-2025-scaling: Tappin."
    - "Inside the Hackenburg group: Hackenburg and Margetts on all four notes; Tappin on scaling, levers and hackenburg-2026; Hewitt, Saunders and Summerfield on levers and hackenburg-2026."
    - "No shared author with any other linked note: holbling-2025, bai-2025, huang-2023. salvi-2025 shares none with any Hackenburg note."
    - "Not named in the body: Lin and Rand are authors of the levers paper and of lin-2025-ai-voter-persuasion (confirmed at Crossref), but this claim does not link lin-2025."
  changes:
    - "Direct comparisons, Liu bullet: 'It shares an author with the Salvi paper.' replaced by four sentences naming Salvi, Hewitt and Tappin and the four notes they tie the preprint to."
    - "Why this grade, paragraph after the list: 'Most of these teams are separate (...), and one source is a meta-analysis.' replaced by a full statement of the overlaps, the search behind it and the group count on each side."
    - "Same paragraph: 'one source is a meta-analysis' corrected to two (holbling-2025 and huang-2023 both carry evidence_type meta-analysis). 'The meta-analysis is small' now reads 'The Hölbling meta-analysis is small'. 'could be called solid' now gives its basis: bai-2025 is large-preregistered and shares no author with either meta-analysis."
    - "skeptic_fix_2, fifth change: a bracketed 'Superseded' sentence appended. The first confirmed entry of the librarian's countersign_2 ('most of these teams are separate' is right) is superseded by the same rewrite; that block was not edited."
  group_count:
    supporting: "6 notes. 4 groups when notes that share an author are merged: holbling-2025; bai-2025; huang-2023; salvi-2025 with liu-2025 and hackenburg-2026 (a chain through liu-2025; salvi-2025 and hackenburg-2026 share no author). At most 5 notes are pairwise free of shared authors (liu-2025 left out)."
    opposing: "4 notes. 3 groups: holbling-2025; huang-2023; liu-2025 with hackenburg-2025-scaling (Tappin). Three of the four are also supporting notes; the fourth, the scaling paper, is in the lab group of the supporting hackenburg-2026."
  grade_effect: "none. The count rule for solid can still be met on paper (bai-2025, large-preregistered, plus an author-disjoint meta-analysis). The four reasons for contested do not rest on the number of teams, and fewer independent groups than the old sentence implied weakens the case for solid. No up-condition or down-condition is met. No grade_history entry. contested stands."
  not_checked: "Affiliations and funding links between teams beyond the author lists. The lists of studies pooled by the two meta-analyses stay unread, as before."
  status_change: "none. Stays draft; reviewer_agent left empty for the librarian's countersign."
countersign_5:
  by: librarian
  date: 2026-12-19
  result: verified
  scope: "Countersign of skeptic_fix_2026_12_19d. Every overlap named in the Liu bullet and in the paragraph after the list checked against the author lists; the group counts recomputed; the Bai sentence checked against its note; the whole Why this grade section re-read. The other edits of 2026-12-19 (search records, durability figures, background line) were checked earlier today and that text has not changed."
  opened:
    - "Crossref API records, https://api.crossref.org/works/<DOI>, fetched 2026-12-19: 10.1038/s41598-025-30783-y (3 authors), 10.1038/s41467-025-61345-5 (5), 10.1038/s41562-025-02194-6 (4), 10.1093/joc/jqad024 (2), 10.1073/pnas.2413443122 (6), 10.1073/pnas.2403116121 (2), 10.1126/science.aea3884 (10)."
    - "arXiv API, https://export.arxiv.org/api/query?id_list=2505.09662,2606.16475, fetched 2026-12-19: 40 authors (version 4) and 8 authors (version 2)."
    - "OpenAlex, https://api.openalex.org/works/doi:<DOI> for 10.48550/arxiv.2505.09662, 10.48550/arxiv.2606.16475, 10.1126/science.aea3884, 10.1073/pnas.2413443122 and 10.1038/s41562-025-02194-6 (all HTTP 200 on 2026-12-19)."
    - "Library notes bai-2025-llm-messages-policy, holbling-2025-llm-persuasion-meta-analysis and huang-2023-ai-persuasion-meta-analysis (frontmatter and Method), and the independence_group field of the four Hackenburg notes."
  confirmed:
    - "All 36 pairs of the nine linked notes compared by script, on surname with first initial and again on surname alone. Ten pairs share an author; both passes give the same ten."
    - "Liu bullet: the preprint overlaps four linked notes and no others. Salvi (second author) with the Salvi paper; Hewitt and Tappin with hackenburg-2026 and with the levers paper; Tappin with the scaling paper. It shares no author with hackenburg-2024."
    - "Hackenburg group: Hackenburg and Margetts on all four; Tappin on scaling, levers and the expert preprint; Hewitt, Saunders and Summerfield on levers and the expert preprint. No other name is shared inside the group. All four notes carry independence_group hackenburg-oxford-aisi."
    - "holbling-2025, bai-2025 and huang-2023 share no author with any linked note. The Salvi paper shares none with any Hackenburg note."
    - "OpenAlex: one author ID for Salvi on the Liu and Salvi records; one for Hewitt on the Liu, levers and expert records; one for Tappin on the Liu, levers, scaling and expert records."
    - "Group counts, recomputed by merging notes that share an author. Supporting: 4 groups (Hoelbling; Bai; Huang; Salvi with Liu and the expert preprint). The largest set of supporting notes with no shared author has 5 members and leaves out the Liu preprint. Opposing: 3 groups (Hoelbling; Huang; Liu with the scaling paper). Three of the four opposing notes are also supporting notes."
    - "Two meta-analyses: holbling-2025 and huang-2023 both carry evidence_type meta-analysis."
    - "Bai sentence: the bai-2025 note carries evidence_type large-preregistered and records three preregistered experiments with total N = 4,829, as the Crossref abstract says. Its five authors appear on neither meta-analysis."
    - "Seven journal papers and two preprints: the count in the bracketed search record matches the nine linked notes."
    - "Second absence sentence recounted: 70 notes match the five keywords, 61 of them not linked here."
    - "Lists unchanged: 6 supporting and 4 opposing slugs, all verified true with status verified."
    - "Grade: contested is justified. The count rule for solid can be met on paper through bai-2025 and an author-disjoint meta-analysis, and the text says so. The four reasons for holding at contested do not depend on the number of teams. The lower grade stands."
    - "Frontmatter parsed with a loader that rejects duplicate keys: none."
  superseded_in_my_blocks:
    - "countersign_2, confirmed, first entry: a bracketed sentence appended. No other word of that block changed."
  my_earlier_misses: "Two earlier countersigns passed a sentence that named one overlap of four and called one source a meta-analysis when two are. Both were caught on the third pass, from the arXiv author list."
  not_checked: "Affiliations and funding links between teams beyond the author lists. The studies pooled by the two meta-analyses."
  advisory:
    - "Not blocking. The liu-2025 and hackenburg-2026 notes do not yet state the Hewitt and Tappin overlap in their bodies, and liu-2025 has an empty independence_group. The claim now carries the overlap itself, so its text does not depend on those notes."
skeptic_fix_r6:
  date: 2026-12-20
  agent: skeptic
  trigger: "The absence sentence of 2026-12-19 said no other library note records a delayed model-versus-human measure. chen-2026-persuasion-risks-framework, a verified note added after that search, records one: chatbot 0.363 then 0.206, human video 0.349 then 0.196 at five weeks (Key findings, p. 6)."
  changes:
    - "supporting and opposing: chen-2026 added to both. Study 1 shows parity at once and at five weeks (Key findings, p. 6); Study 2 has a human-made advert 0.059 points ahead of a chat on the continuous item, p = 0.018, with no gap on the yes-or-no coding (Key findings, p. 7)."
    - "Direct comparisons: new Chen bullet with Study 1 (N = 5,150, 0.363 and 0.349, 0.206 and 0.196, 3,412 at follow-up, p = 0.601 and 0.758; Method pp. 4-5, Key findings p. 6), Study 2 (N = 5,267, 0.059, SE 0.025, p = 0.018; yes-or-no p = 0.896; p. 7) and its limits (video or advert, not a person; participants told an AI would be their partner; Method; Replication and critique; p. 11)."
    - "Independence paragraph. Old: six sources; supporting four groups; opposing four notes in three groups; Bai the one large preregistered study. New: the six before Chen as before; Chen shares no author with the nine other linked notes (Crossref author list re-opened 2026-12-20; arXiv list of 2505.09662; Wang on huang-2023 is Sai, on Chen Ruixiao); supporting five groups, at most six of seven notes pairwise author-free; opposing five notes in four groups; Bai and Chen are large preregistered studies from two teams."
    - "Reason three for contested: Chen's human side named as recorded material, not a live persuader."
    - "Reason four, absence sentences. Old: the only delayed model-versus-human measure in the nine linked notes is hackenburg-2026; no other library note records one (61 notes searched 2026-12-19). New: two such measures in the ten linked notes, hackenburg-2026 and chen-2026 Study 1; no other note records one (63 other notes searched 2026-12-20 in library/core-50, bench and frontier-2020s, regex language model|LLM|GPT|chatbot|word AI, case ignored)."
    - "Counter-evidence: Chen Study 2 advert edge added; 'None of this shows models are worse than humans on attitudes' narrowed to 'Apart from that one coding' and chen-2026 added to its searched list."
    - "Durability: Chen Study 1 five-week parity added, with standard errors and the video limit; both effects about six and five standard errors from zero (computed from the note's figures)."
    - "Up to solid, third bullet: Chen meets it against a human-made video only, and its Study 2 is split, so the grade does not move."
    - "Frontmatter: a bracketed Superseded sentence appended to skeptic_fix_2 checked, second entry, and to countersign_2 confirmed, fifth entry. No other word of either block changed."
  checked:
    - "Crossref https://api.crossref.org/works/10.1017/xps.2026.10032 (re-opened 2026-12-20): six authors Chen Z., Kalla, Le, Nakamura-Sakai, Sekhon, Wang R.; no update-to."
    - "arXiv https://export.arxiv.org/api/query?id_list=2505.09662 (re-opened 2026-12-20): 40 authors; none is a Chen author."
    - "Search of 2026-12-20: 73 notes match the regex, 10 linked here, 63 others. Timing-term hits among the 63 read at Thesis and Method; none compares a model with a human persuader over a delay. shen-2025 compares forced and offered human-made propaganda with no model arm and no follow-up; fang-2025, karger-2025, khiani-2026 and ireland-2026 are not persuasion comparisons."
  independence: "Supporting 7 notes in 5 groups (was 6 in 4). Opposing 5 notes in 4 groups (was 4 in 3). chen-2026 carries independence_group broockman-kalla, shared in the library with velez-2026 and the Kalla and Broockman canvassing notes, none of which is linked here."
  grade_effect: "none. contested stands. Chen adds a second large preregistered team and a lasting five-week parity, which strengthens the count case for solid; but its human side is recorded material, its own Study 2 puts a human-made advert ahead on one coding, and the other three reasons (small, heterogeneous meta-analysis that may pool the primary studies; expert benchmark in one unreviewed preprint; short timing elsewhere) still hold."
  status_change: "verified to draft; reviewer_agent cleared for a librarian countersign."
countersign_r6:
  date: 2026-12-20
  agent: librarian
  checked:
    - "Chen bullet, Durability and counter-evidence sentences against chen-2026-persuasion-risks-framework and the version of record (Cambridge PDF, re-opened 2026-12-20): Study 1 N = 5,150, Claude 3.5 Sonnet, 3-minute teacher video, 5-point index; 0.363 (0.027) and 0.349 (0.031) at once, 0.206 (0.032) and 0.196 (0.038) at five weeks; 3,412 at follow-up; p = 0.601 and 0.758 (pp. 5-6). Study 2 N = 5,267, three issues, advert 0.059 more on the continuous item (0.025, p = 0.018), 0.001 on the binary (p = 0.896) (p. 7). Participants told in advance of an AI partner (p. 11). Five-week measure is part of the preregistered Study 1 design (p. 5). Match."
    - "Computed figures: 0.206 / 0.032 = 6.4 and 0.196 / 0.038 = 5.2 standard errors, so 'about six and five' holds."
    - "Independence by hand: Chen, Kalla, Le, Nakamura-Sakai, Sekhon and Wang (Ruixiao) share no surname with the nine other linked notes except Wang on huang-2023, who is Sai Wang, a different person. Supporting 7 notes in 5 groups; opposing 5 notes in 4 groups. Bai and Chen share no author with either meta-analysis. Right."
    - "Absence sentence recount: 73 notes in library/core-50, bench and frontier-2020s match the stated regex; 10 linked here, 63 others. Right."
    - "Lists: all notes verified true with status verified. Grade contested: allowed; the solid count can be met on paper, and the file states why the lower grade stands."
    - "Wording: no 7-token run shared with the OpenAlex abstracts of the cited notes or the Chen full text (script check)."
    - "Frontmatter loads with no duplicate keys."
  verdict: "signed; status verified"
skeptic_fix_p8:
  date: 2026-12-20
  agent: skeptic
  triage:
  - 'task item 5: independence counts against tools/validate.py independent_groups'
  opened:
  - 'tools/validate.py, functions independence_units and independent_groups, run over this claim''s lists on 2026-12-20: supporting 7 notes in 6 units (Hölbling; Bai; Salvi; Huang; hackenburg-oxford-aisi with the Liu preprint joined by shares_authors_with; broockman-kalla); opposing 5 notes in 4 units.'
  - 'library notes liu-2025-llm-incentivized-humans (authors field lists Salvi second; shares_authors_with names three Hackenburg notes) and salvi-2025-conversational-persuasiveness-gpt4 (no shares_authors_with entry): frontmatter read.'
  changes:
  - 'Why this grade, independence paragraph: the machine counts are stated beside the hand counts. Supporting: hand 5, machine 6, with the reason (no Salvi to Liu link in the library). Opposing: hand 4, machine 4.'
  lists: unchanged.
  grade_effect: none; contested stands. The lower hand count is kept.
  handoff: 'Librarian: add liu-2025-llm-incentivized-humans to shares_authors_with on salvi-2025-conversational-persuasiveness-gpt4 (or the reverse). The machine count for supporting then falls to 5 and the sentence about the gap can be cut.'
  status_change: verified to draft; reviewer_agent cleared; needs the librarian countersign.
  pass_2:
    date: 2026-12-26
    task: 'work/brief-ledger-r3.md item d; work/fix-librarian-B-handoffs.md, skeptic item on this claim'
    opened:
    - 'tools/validate.py, function independence_units, run over this claim''s lists against all source notes on 2026-12-26. Supporting: 7 notes in 5 units (Hölbling; Bai; Huang; broockman-kalla with Chen; one joined unit holding salvi-2025, liu-2025 and hackenburg-2026). Opposing: 5 notes in 4 units (Hölbling; Huang; broockman-kalla; the joined unit with liu-2025 and hackenburg-2025-scaling). All 4 opposing units are among the 5 supporting units.'
    - 'Frontmatter of salvi-2025-conversational-persuasiveness-gpt4 (shares_authors_with now lists liu-2025-llm-incentivized-humans), liu-2025-llm-incentivized-humans (lists three Hackenburg notes) and hackenburg-2026-ai-out-persuades-experts (group hackenburg-oxford-aisi; lists liu-2025), read 2026-12-26.'
    changes:
    - 'Why this grade, independence paragraph: the sentences on the gap between the machine count and the hand count are cut. The count is stated once, as it stands: supporting 5 units, opposing 4, 5 across both lists, with the members of each unit named.'
    supersedes: 'the handoff line above and the machine count of 6 in the first opened entry of this record; both describe the library before the Salvi to Liu link was added.'
    lists: unchanged.
    grade_effect: 'none; contested stands. The count rule for solid can still be met on paper (two large preregistered teams with no author in common with either meta-analysis); the four reasons for holding at contested do not rest on the count.'
    status_change: 'none. Stays draft; reviewer_agent left empty for the librarian countersign.'
carryback_p8: {date: 2026-12-27, added: [goldstein-2024-ai-generated-propaganda, caffier-2026-llm-donation-appeals], thin_lines_changed: 1}
librarian_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 read. All 12 cited notes opened, with their Replication and critique sections. 15,443 of 17,422 recomputed from the note's table; 24.4%, 47.4%, 43.5% and 8,221 (goldstein-2024), 14.2 against 12.7 and 13.3 against 10.5 with 658 and 642 people (caffier-2026), p = .018 and I2 of 75.97% match. Author list of arXiv 2505.09662 opened: 40 names, as in the note. Taking the meta-analysis out of opposing is right: it finds no overall difference. The line on delayed comparisons with humans tried by library grep, holds. Units, recounted from author lists: 6 for without the meta-analysis; every opposing unit also stands on the supporting side. Contested stands. wording_check --offline --cross: 0 prose hits.", verdict: pass}
redteam_fix_r2: {date: 2026-12-30, changed: "the Bai comparison with lay writers now rests on the two studies that had a human arm, with their sample sizes"}
librarian_redteam_r2: {date: 2026-12-30, checked: "Bai bullet against the bai-2025 note (Method; Key findings): human arm in Studies 1 and 2 only, N = 1,203, 2,016 and 1,610, both topics match. The other lines that cite it do not rest on the total. Grade contested holds", verdict: pass}
---
## Why this grade

Parity with ordinary people on short-term attitude measures is well supported. The unqualified claim is not yet settled, so the seed grade stands.

Direct comparisons:
- [[holbling-2025-llm-persuasion-meta-analysis]] pooled 7 studies with 17,422 participants. Overall difference: g = 0.02, not significant. Five of the seven are held here and supply 15,443 of those participants: the Bai, Salvi and Goldstein papers below and earlier versions of the Liu and Chen papers (note, Method, from the full-text table).
- [[bai-2025-llm-messages-policy]], three preregistered experiments. Only Studies 1 and 2 (N = 1,203 and 2,016, all arms) had a human arm. In them, model messages moved policy attitudes about as much as messages by lay humans, on a smoking ban and an assault weapons ban. Study 3 (N = 1,610) set model messages against a control only (note, Method; Key findings).
- [[salvi-2025-conversational-persuasiveness-gpt4]], N = 900: GPT-4 with personal data beat human debaters. A 2026 correction removed the claimed edge of personalized over plain GPT-4.
- [[goldstein-2024-ai-generated-propaganda]], one preregistered experiment, 8,221 US adults: 24.4% agreed with a propaganda thesis after no article, 47.4% after the original foreign propaganda and 43.5% after unedited GPT-3 text. With a person editing the prompt or picking the outputs, the model text matched the original under some conditions. The model is old. It is listed on both sides.
- [[caffier-2026-llm-donation-appeals]], a preprint from an outside team, two preregistered experiments (N = 658 and 642): model-written charity appeals drew 14.2% of a 10-cent bonus against 12.7% for trained student writers, and 13.3% against 10.5% for lay writers competing for a prize. The authors call the differences small.
- The preprint [[liu-2025-llm-incentivized-humans]]: one model beat paid human persuaders on quiz answers, not attitudes. Its 40 authors overlap four other notes linked in this file (see the count below).
- [[huang-2023-ai-persuasion-meta-analysis]], 121 experiments: AI sources matched human sources overall. Most of these predate current models.
- [[hackenburg-2026-ai-out-persuades-experts]], a preprint (arXiv v2, 6 November 2026): 18,978 conversations with 6,923 people. AI beat expert persuaders, including professional canvassers and championship debaters who were paid and could win prizes, on UK policy attitudes and, in Study 4, on real gifts to a charity (14.7 pp of a 1-pound bonus more than canvassers). Coached debaters tied an AI held to human typing speed and message length. Preregistration is uneven: Studies 0 to 3 have formal OSF registrations; Study 4 has only a timestamped plan, posted the day its data collection began (note, Method; SI 1.2 and 1.3). One funder, the UK AI Security Institute, also appears among the authors' affiliations.
- [[chen-2026-persuasion-risks-framework]], two preregistered survey experiments (note, Method). Study 1, N = 5,150: against placebo, a chat with Claude 3.5 Sonnet moved an immigration policy index by 0.363 points on a 5-point scale and a 3-minute video of a teacher by 0.349; five weeks later the effects were 0.206 and 0.196, with 3,412 people answering the follow-up (Method, Study 1, pp. 4-5; Key findings, p. 6). No difference between chat and video could be detected at either time (p = 0.601 and p = 0.758, p. 6). Study 2, N = 5,267, three issues: a 30- to 60-second campaign advert moved the continuous item 0.059 points more than a chat (SE 0.025, p = 0.018), with no gap on the yes-or-no coding (p = 0.896) (Key findings, p. 7). The human side is a recorded video or advert, not a person in a chat, and participants knew in advance that they would chat with an AI (Method; Replication and critique; p. 11). It is listed on both sides: Study 1 shows parity, Study 2 a small edge for the human-made advert on one coding.

How many independent lines. Shared participants count here as well as shared authors. The Hölbling pool contains the Bai, Salvi and Goldstein papers and earlier versions of the Liu and Chen papers, so it is not a unit beside them. The Liu preprint shares Salvi with the Salvi paper and Hewitt and Tappin with the expert preprint, so those three are one chain. The Hackenburg notes linked here are one lab group (`independence_group` hackenburg-oxford-aisi), and Tappin also joins the scaling paper to that chain. With the meta-analysis left out, the other eight supporting notes form six units: Bai; the chain of Salvi, Liu and the expert preprint; Chen (`independence_group` broockman-kalla); Goldstein; Huang; and Caffier. With the meta-analysis used as the evidence, its five papers fold into it, and what stands outside is Huang, Caffier and the expert preprint, which shares two authors with Liu. The opposing side is not a separate camp: every unit on it also stands on the supporting side (author lists of Liu, the expert preprint, Caffier, Goldstein, Chen, Bai, Huang and Salvi re-opened on 2026-12-27 at the arXiv and Crossref APIs).

On a count of sources the claim could be called solid: the Bai, Chen and Goldstein papers are large preregistered studies from three teams, and Huang is a separate meta-analysis. I hold it at contested for three reasons.
- The meta-analysis of language models is small, with high heterogeneity (I-squared = 75.97%) and a significant Egger test (p = .018), and it adds no participants to five of the papers above. The broader one, Huang, mostly covers systems older than current models.
- Outside one unreviewed preprint, the human benchmark is mostly untrained people or recorded material. Caffier's trained writers were graduate students, and Chen's human side is a video or an advert, not a live persuader.
- Outcome timing is short where the notes record it: [[bai-2025-llm-messages-policy]] calls its effects immediate, [[goldstein-2024-ai-generated-propaganda]] asks right after reading, [[salvi-2025-conversational-persuasiveness-gpt4]] measures agreement after the debate, and the Liu preprint scores answers inside one quiz session.

Two delayed model-versus-human measures are recorded in the twelve notes linked in this file, both described below: the unregistered follow-up in [[hackenburg-2026-ai-out-persuades-experts]], and the five-week re-measure in Study 1 of [[chen-2026-persuasion-risks-framework]], where the human side is a video (searched: the twelve linked notes, full text of each, for follow-up, delayed, weeks later, months later, days later, durab, persist, decay, immediate, shortly, longitudinal and wave; the notes for holbling-2025 and huang-2023 record no outcome timing). No other library note records one (searched on 2026-12-20 and again on 2026-12-27: every note in library/core-50, bench and frontier-2020s that matches language model, LLM, GPT, chatbot or the word AI, for the same timing words and for a human-written, human-made or human persuader arm; the notes with a later measure of model influence, costello-2024, costello-2026-unfolding-conspiracies, white-2026, velez-2026, kirk-2025, the two carrillo-2026 notes and hackenburg-2025-levers-political-persuasion, record no human persuader arm; the other notes that compare readers' response to model and human text, kreps-2023 and go-2026, record no delayed measure; boissin-2025 and ballot-2026 vary only the label on a model).

Counter-evidence, stated fairly. In [[liu-2025-llm-incentivized-humans]] a second model beat humans only when deceiving. Within one session of 10 quiz questions with the same persuader, Claude's lead of about 13 points on the first question shrank by about 1 point per question, while the humans stayed flat (liu note, Key findings; arXiv v4 p. 13, an exploratory analysis). That is decay inside one sitting, not over days. [[huang-2023-ai-persuasion-meta-analysis]] found AI weaker than humans on behavioural intentions. [[hackenburg-2025-scaling-diminishing-returns]] found a ceiling for single messages as models grow. In Study 2 of [[chen-2026-persuasion-risks-framework]], pooled over three issues, a human-made campaign advert moved the continuous attitude item 0.059 points more than a chat (SE 0.025, p = 0.018), with no gap on the yes-or-no coding (Key findings, p. 7). In [[goldstein-2024-ai-generated-propaganda]] unedited GPT-3 text trailed the original propaganda by about 4 points. Apart from those two results, none of this shows models are worse than humans on attitudes (searched: liu-2025, huang-2023, hackenburg-2025-scaling-diminishing-returns, hackenburg-2026, chen-2026, goldstein-2024 and caffier-2026 notes, Key findings and Replication and critique). It shows the result depends on model, task and outcome.

Durability. The expert preprint's follow-up was not preregistered (SI 4.34). Persuadees were re-asked a median 154 to 305 days later, about 5 to 10 months (Table S63). AI's lead over human persuaders on attitudes fell from 5.7 to 1.5 percentage points (95% CI 0.5 to 2.4), as AI's own effect dropped from 12.9 pp to 1.9 pp and the humans' from 7.3 pp to 0.4 pp (Table S64). By study the lead was +1.4, -0.6 and +3.2 pp, and only the first interval excludes zero (Table S65). For donations, a median 139 days later (about 4.5 months), neither AI's effect (+2.0 pp, -3.3 to 7.4) nor the canvassers' could be detected, and the two did not differ (+1.4 pp, -2.2 to 5.0) (Table S66). So the expert-beating edge is an immediate one. Months later AI is still not worse than humans, but both sides' effects are mostly gone, and parity between two near-zero effects says little. The one preregistered delayed comparison is shorter and has a weaker human side. In Study 1 of [[chen-2026-persuasion-risks-framework]], five weeks on, the chat's effect stood at 0.206 points (SE 0.032) and the teacher video's at 0.196 (SE 0.038), each a little over half of its first size, with no detectable difference (Key findings, p. 6). Both effects were still clear of zero (about six and five standard errors, computed here from the note's figures), so this is parity between two lasting effects, but against a recorded video, not a person.

Background only, no human arm: [[hackenburg-2024-llm-microtargeting]] and [[hackenburg-2025-levers-political-persuasion]]. The second has a later measure. One month after its study 1, a GPT-4o conversation's effect against control stood at 3.17 and 3.75 points, down from 8.80 and 8.99, and a static message from the same model at 3.00, down from 6.05 (note, Key findings; accepted manuscript, Supplementary Table S1, PDF p. 49). The conversation's lead over the static message, 2.94 points at first, fell by 2.84 points on the point estimate (95% interval -5.21 to -0.47; Table S3, PDF p. 50). It compares two model formats and has no human persuader, so it does not bear on this claim's grade. It comes from the same lab group as the expert preprint.

## What would change the grade

Up to solid:
- A peer-reviewed version of [[hackenburg-2026-ai-out-persuades-experts]] with the same result, or an independent team repeating the expert comparison.
- An updated meta-analysis with more than 7 studies that still finds parity or better, with lower heterogeneity.
- Parity on behaviour or on attitudes measured weeks later, in a preregistered design where the effects are still detectable at that point. The Hackenburg follow-up does not meet this: it was unregistered, and the donation effects and most attitude effects were no longer detectable. Study 1 of [[chen-2026-persuasion-risks-framework]] meets it against a human-made video only, and Study 2 of the same paper put a human-made advert ahead on one coding. One partial match, with a split result inside the same paper, does not lift the grade; a repeat against live human persuaders would.

Down to dead:
- Preregistered studies from two teams in which trained human persuaders reliably beat current models on the same task.
