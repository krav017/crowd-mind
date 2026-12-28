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
shares_authors_with: [costello-2024-ai-conspiracy-dialogues, lin-2025-ai-voter-persuasion, liu-2025-llm-incentivized-humans]
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-26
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
recheck_r5e:
  date: 2026-12-19
  reviewer: skeptic
  verdict: minor
  scope: "Every statement added or changed by librarian_fix_2026_12_19, each at its location in the accepted manuscript; the older abstract-based lines re-read against the Crossref abstract."
  sources_opened:
    - "Accepted manuscript, https://researchonline.lse.ac.uk/id/eprint/130605/1/combined_file_002_.pdf (HTTP 200, 4,322,336 bytes, 139 PDF pages; cover page: Accepted Version, CC BY 4.0). Read: PDF pp. 4-6, 30-33, 47-51, 98, 109-112, 125, 127; all 139 pages searched as text with line breaks removed."
    - "arXiv v1: HTML https://arxiv.org/html/2507.13919v1 and PDF https://arxiv.org/pdf/2507.13919v1 (19 pages, no supplementary tables); API record https://export.arxiv.org/api/query?id_list=2507.13919 (v1 of 18 July 2025 is the only version)."
    - "Crossref https://api.crossref.org/works/10.1126/science.aea3884 (title, ten authors, Science 390(6777), eaea3884; no update-to, no updated-by). OpenAlex https://api.openalex.org/works/doi:10.1126/science.aea3884 (is_retracted false; 253 citing works, titles screened by filter for comment, reply, replication, critique, correction, erratum, reanalysis, durability and follow-up: no critique, failed replication or correction of this paper). Europe PMC record PMID 41343633 (abstract; one linked comment)."
    - "OSF registration for study 1, https://api.osf.io/v2/registrations/je82u/ (registered 4 December 2024), and its 12-page plan, https://osf.io/download/6750885b0401beb59bd0712c."
  checks:
    - "Method, design bullets: Prolific, UK adults, 4 December 2024 to 12 May 2025, 76,977 with an outcome (29,560; 27,605; 19,812), 42,357 unique people (p. 30); three items on a 0-100 scale, immediate re-rating, debrief in the same session (p. 33; SM 3.1.1, p. 110); 2 to 10 turns and the control definition (p. 4); HC2 regression adjusted for the rating before treatment (p. 33); all three studies preregistered, with analyses marked preregistered or exploratory (p. 30). All match."
    - "One-month follow-up: study 1 only, one month after the experiment, 36% (chat 1) and 42% (chat 2), read by the authors as durable change (pp. 5-6); sample kept to people assigned to GPT-4o with outcomes in both waves (p. 33). Match."
    - "Table S1 (p. 49), all six rows: 8.80 (8.03 to 9.57) and 3.17 (2.14 to 4.19); 6.05 (4.95 to 7.15) and 3.00 (1.51 to 4.50); 8.99 (8.42 to 9.55) and 3.75 (2.88 to 4.62); every p <.001; df 7,053 and 19,066. Shares recomputed: 0.360, 0.417, 0.496. Match."
    - "Table S3 (p. 50): dialogue against static 2.94 (1.45 to 4.43), p <.001; time -2.65 (-4.80 to -0.50), p = 0.016; dialogue by time -2.84 (-5.21 to -0.47), p = 0.019; df 13,679. Table S5: 3.60. Main text p. 5: +2.94 and +3.60, 41% and 52%, static effects 6.1 and 6.9. Match."
    - "The librarian's reading of Table S3 is right on the point estimate. The interaction term is the change in the conversation-minus-static gap from straight after treatment to one month, control group excluded: 2.94 - 2.84 = 0.10 points left. Table S1 gives the same picture on its own rows: gap 8.80 - 6.05 = 2.75 straight after and 3.17 - 3.00 = 0.17 at one month (skeptic's arithmetic). The interval (-5.21 to -0.47) excludes no change but allows a loss of only 0.47 points, so 'mostly gone' holds for the point estimate only. No table estimates the gap at one month by itself."
    - "Sample behind Table S3, skeptic's inference, not a statement in the paper: its df (13,679) and the df of the imputed Table S2 (13,960) differ by 281, the number of GPT-4o conversation and static-message participants with a missing immediate outcome by Table S117 (6,900 x 0.031 + 1,570 x 0.043). Table S153 gives 6,686 + 1,503 = 8,189 people with an immediate outcome in those two arms. So the model appears to stack all immediate rows with about 5,490 one-month rows, about two thirds of the arms. If so, the time-0 gap is estimated on everyone and the one-month gap on returners. The Table S1 rows, which Methods restricts to people with both waves, agree with it. Not added to the note."
    - "Absence statements re-run on the whole text: recontact counts and response rate not stated; no follow-up for studies 2 and 3; no one-month figure for post-trained models, prompts or personalization. Confirmed."
    - "Preregistration of the follow-up. The durability paragraph in Methods (p. 33) carries no preregistered or exploratory mark. The study 1 plan at OSF (12 pages) registers the conversation-against-static comparison as its second main analysis and has no mention of a follow-up (searched: that PDF for follow-up, month, recontact, durab, later and wave). The plans for studies 2 and 3 were not opened. evidence_type stays primary-study."
    - "Limits: one model; debrief before the follow-up; self-reported attitude; one study. Confirmed. independence_group hackenburg-oxford-aisi is on all four Hackenburg notes. The author list also overlaps a second group: Lin and Rand are authors of lin-2025-ai-voter-persuasion, and Rand of costello-2025-just-the-facts (frontmatter of those notes; group pennycook-rand-ai-dialogues). The field holds one value, so the overlap is now stated in the body."
    - "Copying: script check for 7-word runs against the accepted manuscript, arXiv v1 and the 2026 preprint text. Only the title and the author list are shared with this paper."
  fixes:
    - "Key findings, Table S3 sentence: 'Table S3 tests this directly' claimed a test of the two arms being level at one month. The table tests the change in the gap. Reworded, with what the interaction compares, the point-estimate label, both ends of the interval and the missing one-month test."
    - "Replication and critique, Published version: 'Table S1, with the same figures as arXiv v1' was wrong. arXiv v1 has the main-text shares only and no supplementary tables. Corrected."
    - "Method: static-message arm scoped to studies 1 and 3 (p. 5)."
    - "Method and Key findings: searched lists added to four absence statements and the recontact search widened to the whole PDF."
    - "Method: a 7-word stock run shared with the 2026 preprint's Table S10 caption reworded."
    - "Replication and critique, Independence, and What it changes in the map: the overlap with the Pennycook and Rand group (authors Lin and Rand) added; the match with costello-2025-just-the-facts marked as not independent."
  requests_to_librarian:
    - "Table S2 (p. 49), the same model with missing immediate outcomes imputed: dialogue against static 3.09 (1.62 to 4.57); time -2.23 (-4.37 to -0.10), p = 0.041; interaction -3.00 (-5.36 to -0.64), p = 0.013; df 13,960. Read and confirmed. Not in the note."
    - "Table S3 interval for the 2.94 lead: 1.45 to 4.43. Read and confirmed. Not in the note."
    - "Chat 1 and chat 2 (Methods, p. 30): study 1 held two conversations, chat 1 for the scaling-curve analysis and chat 2 to collect data for persuasion post-training. Chat 1 used 10 issue stances and chat 2 the wider issue set (p. 31); chat 2 used GPT-4o (8/24) (p. 37; Table S123). Whether chat 2 was the same people's second conversation is not stated in the pages read."
    - "The study 1 OSF plan has no follow-up (see checks). Consider adding it to Method."
    - "Europe PMC links one comment: Argyle, 'Political persuasion by artificial intelligence', Science 390(6777), 983-984, doi 10.1126/science.aec9293 (Crossref record opened; a Perspective in the same issue). Not in Replication and critique."
    - "The inferred recontact share of about two thirds (see checks) could be recorded if labelled as inference from df."
    - "lin-2025-ai-voter-persuasion, Replication and critique, calls this paper a study 'from another team'. Lin and Rand are authors of both. Correct that line."
librarian_countersign:
  date: 2026-12-19
  agent: librarian
  result: "signed, with one clause to tighten"
  scope: "Second key on the fixes the skeptic made in place under recheck_r5e. Status, reviewer_agent and the body are left as the skeptic set them."
  opened:
    - "Accepted manuscript, https://researchonline.lse.ac.uk/id/eprint/130605/1/combined_file_002_.pdf (139 PDF pages, downloaded 2026-12-19): pp. 4, 5, 6, 33-35, 49 and 50 re-read; all pages searched as text, page by page and as one string."
    - "arXiv v1: HTML https://arxiv.org/html/2507.13919v1 and PDF https://arxiv.org/pdf/2507.13919v1 (HTTP 200, 19 pages)."
    - "Crossref author lists (HTTP 200): 10.1126/science.aea3884, 10.1038/s41586-025-09771-9, 10.31234/osf.io/h7n8u_v4, 10.1126/science.adq1814, 10.31234/osf.io/6cyn4, 10.31234/osf.io/6qf9p_v4, 10.1073/pnas.2413443122, 10.1073/pnas.2403116121. arXiv API for 2505.09662 and 2606.16475."
  confirmed:
    - "Table S3 sentence. PDF p. 50: dialogue against static 2.94; time -2.65; dialogue by time -2.84, interval -5.21 to -0.47, p = 0.019. The table has these three terms and no estimate of the gap at one month. Methods, p. 33: the comparison leaves the control group out. The reworded sentence says what the term tests, labels the point estimate and gives both ends of the interval. It is more exact than my wording was."
    - "arXiv v1 has no supplementary tables. The v1 PDF has 19 pages and its text holds no Table S1 to S5; the HTML refers to SM sections and prints none. Both v1 and the accepted manuscript give 36% and 42% in the main text. My earlier line, which said Table S1 had the same figures as arXiv v1, was wrong, and the correction is right."
    - "Static-message arm in studies 1 and 3 only. PDF p. 5: two static-message conditions, written by GPT-4o in study 1 and GPT-4.5 in study 3."
    - "2 to 10 turns: PDF p. 4."
    - "Absence statements. Recontact counts and response rate: not stated anywhere in the 139 pages. No follow-up for studies 2 and 3. No one-month estimate for post-trained models, prompt strategies or personalization (Tables S1 to S5, pp. 49-50). Preregistration of the follow-up: the durability paragraph on p. 33 carries no mark, while pp. 34-35 mark other analyses. All four hold."
    - "Independence bullet. Crossref lists Hause Lin and David G. Rand among the 10 authors of this paper and among the 8 authors of 10.1038/s41586-025-09771-9 (lin-2025-ai-voter-persuasion). Rand is one of the 3 authors of 10.31234/osf.io/h7n8u_v4 (costello-2025-just-the-facts). Both of those notes carry the group pennycook-rand-ai-dialogues. The addition is right, and so is the remark in What it changes in the map."
  clause_to_tighten: "Method, follow-up, third bullet: the searched list says the five terms hit only on PDF pp. 5-6, 33, 41 and 49. Those are the hits that concern the study's follow-up. The same terms also hit on p. 23 and p. 24 (two reference titles with the word durably), p. 39 (the contents line for Supplementary section 2.2) and pp. 117 and 118 (prompt text telling the model to ask follow-up questions). None of these bears on recontact counts, so the absence statement holds. The clause should read 'hits on the study's follow-up only on' and name the other five pages. I did not edit the body, so that the skeptic's verified text stands as signed."
  also_found:
    - "This paper shares two authors, Hewitt and Tappin, with the Liu preprint (liu-2025-llm-incentivized-humans; arXiv 2505.09662 v4, 40 authors). The Independence bullet does not name that overlap. The expert preprint (hackenburg-2026) shares the same two authors with the Liu preprint, and the scaling paper shares Tappin."
    - "Rand is also an author of costello-2024-ai-conspiracy-dialogues, white-2025-ai-effective-giving and white-2026-ai-moral-persuasion (Crossref). The bullet names two notes of that group, which is enough to make the point."
redteam_r6:
  date: 2026-12-19
  auditor: skeptic
  part: gate 5 red-team round 6, part B
  verdict: minor
  opened:
  - 'Crossref https://api.crossref.org/works/10.1126/science.aea3884 and OpenAlex W4417076749: title, ten authors, Science 390(6777) eaea3884, is_retracted false, no update-to, no updated-by; Crossref updates filter empty.'
  - 'Accepted manuscript https://researchonline.lse.ac.uk/id/eprint/130605/1/combined_file_002_.pdf (139 pages). Characters counted per page; the four near-empty pages (38, 47, 89, 108) read by eye: a section title, the study dates and two figure captions. The rest searched with line breaks removed.'
  - 'Every number in Method and Key findings checked at its page: p. 4 (2 to 10 turns); p. 5 (static message, 2.94 and 3.60 points, 41% and 52%, 36% and 42%); p. 30 (Prolific, dates, 76,977 as 29,560 + 27,605 + 19,812, 42,357 people); p. 33 (items, immediate rating, debrief, durability sample); Table S1 p. 49 (8.80, 3.17, 6.05, 3.00, 8.99, 3.75; df 7,053 and 19,066); Tables S3 and S5 p. 50 (2.94, -2.65, -2.84 with interval -5.21 to -0.47, p 0.019; 3.60). All match.'
  - 'Absence statements re-run on all 139 pages: no recontact counts or response rate; no follow-up for studies 2 and 3; no one-month figure for post-trained models, prompts or personalization. They hold.'
  - No 7-word run shared with the accepted manuscript, arXiv v1 or the abstract.
  - '251 citing works screened by title: no critique, correction or failed replication.'
  - Citing sentences read in frontier-generative-ai-and-synthetic-crowds, hypothesis-ai-persuasion-edge-fades, hypothesis-ai-persuasion-attention-cap, frontier/review.md, the ledger claim llms-persuade-as-well-as-humans, the ai-persuasion card and sibling notes. Two say 76,977 'people'; reported outside this unit.
  fixes:
  - 'Method, follow-up, third bullet: the searched list said the five terms hit ''only on PDF pp. 5-6, 33, 41 and 49''. They also hit pp. 23-24, 39 and 117-118 on matter that does not concern the follow-up. Clause reworded as the librarian countersign had asked. The absence statement itself is true.'
  advisory:
  - A Perspective on this paper in the same issue (doi 10.1126/science.aec9293) is not recorded. It is commentary, not a critique that changes what the note supports.
  - '''some joined two or all three studies'': the text supports ''more than one study'' (76,977 participations, 42,357 people).'
librarian_fix_r6y:
  date: 2026-12-20
  agent: librarian
  answers: "redteam_r6 advisory 2 (participants who joined more than one study)"
  opened:
    - "https://researchonline.lse.ac.uk/id/eprint/130605/1/combined_file_002_.pdf (HTTP 200, 4,322,336 bytes this fetch): PDF p. 30 read. It gives 76,977 participants with an outcome and 42,357 unique individuals who took part in at least one study, by Prolific account ID. It gives no count of people in two or in all three studies."
  changes:
    - old_gist: "The 76,977 are 42,357 people; some joined two or all three studies."
      new_gist: "The 76,977 are 42,357 people by Prolific ID, so some took part in more than one study; how many joined two or three is not stated."
      location: "Method, Design, first bullet (body line 130 before this fix)"
  wording_check: "New sentence written in own words; no 7-word run shared with p. 30."
review_r6sign3:
  date: 2026-12-20
  reviewer: skeptic
  verdict: minor
  scope: "Sign of librarian_fix_r6y (Method, Design, first bullet: 42,357 people by Prolific ID; repeat participation marked as inference; no count of people in two or three studies)."
  opened:
    - "https://researchonline.lse.ac.uk/id/eprint/130605/1/combined_file_002_.pdf (HTTP 200, 4,322,336 bytes, 139 PDF pages). Characters counted per page; the four near-empty pages (38, 47, 89, 108) read by eye: a section title, the study dates, two figure captions. PDF p. 30 read: 76,977 participants with non-missing outcomes (29,560; 27,605; 19,812) and 42,357 unique individuals who took part in at least one of the three studies, by Prolific account IDs."
    - "https://api.openalex.org/works/doi:10.1126/science.aea3884 (HTTP 200): abstract rebuilt; is_retracted false; N = 76,977 in the abstract."
  checked:
    - "Inference holds: 42,357 unique people against at least 76,977 participations means some joined more than one study. The text gives no count of people in two or in all three studies: whole PDF searched with line breaks removed, then with spaces and hyphens removed (terms in the body's searched list). Hits for two studies (p. 30, the previous two studies) and both studies (p. 33, studies 1 and 3) are about design."
    - "7-word check of the body and the r6y block against the OpenAlex abstract and the full PDF text: no shared run."
  fixes:
    - "Narrowed: 'The 76,977 are 42,357 different people' equated the two counts; p. 30 gives 42,357 as unique individuals in at least one study, not as the head count behind the 76,977 with an outcome. Reworded to the paper's scope. Absence statement now ends in a searched list."
librarian_independence_p8:
  date: '2026-12-20'
  agent: librarian
  scope: frontmatter only; body unchanged
  set: 'shares_authors_with: [costello-2024-ai-conspiracy-dialogues, lin-2025-ai-voter-persuasion, liu-2025-llm-incentivized-humans]'
  why: 'David G. Rand is shared with costello-2024; Hause Lin and Rand with lin-2025; Luke Hewitt and Ben M. Tappin with liu-2025. Rand is also on the other pennycook-rand-ai-dialogues notes, which join through that group. HANDOFF.md W25 and W36: these pairs must not count as independent sources.'
  opened:
  - 'https://api.crossref.org/works/10.1126/science.aea3884 (200): author list read'
  - 'https://api.crossref.org/works/10.1126/science.adq1814 (200): author list read'
  - 'https://api.crossref.org/works/10.1038/s41586-025-09771-9 (200): author list read'
  - 'https://export.arxiv.org/api/query?id_list=2505.09662 (200): author list read'
  status_change: 'verified to draft, reviewer_agent cleared (was skeptic); the skeptic re-signs.'
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read by the skeptic; shares_authors_with: OpenAlex author list of doi 10.1126/science.aea3884 has Tappin, Hewitt, Lin, Rand. Rand is on doi 10.1126/science.adq1814; Lin and Rand on doi 10.1038/s41586-025-09771-9 (Crossref); Hewitt and Tappin on arXiv 2505.09662.", verdict: pass, signature: "signature written 2026-12-27 by the orchestrator on the owner's approval, from the skeptic's verdict recorded in commit 4dd8e51; note unchanged since"}
---
## Thesis
What makes a conversational model persuasive is how it is trained and prompted, not how big it is or how much it knows about the listener. The same methods that raise persuasion lower accuracy.

## Method
Three online survey experiments, N = 76,977 participants with a recorded outcome (study 1: 29,560; study 2: 27,605; study 3: 19,812). The team deployed 19 language models, some post-trained specifically to persuade, on 707 political issues. They then fact-checked 466,769 claims the models made. The abstract was read at Crossref on 2026-12-13. The full text was read on 2026-12-19 in two places: arXiv v1 (HTML, no page numbers) and the accepted manuscript at LSE Research Online (139 PDF pages, Supplementary Materials included). Page numbers below are PDF pages of the accepted manuscript.

Design (Methods; PDF pp. 30, 33):
- Participants were UK adults recruited through Prolific. The studies ran from 4 December 2024 to 12 May 2025. Against the 76,977 participants with an outcome, the paper counts 42,357 unique individuals who took part in at least one of the three studies, by Prolific account ID (PDF p. 30). So some people took part in more than one study (this note's inference from the two counts); the text does not say how many took part in two or in all three (searched 2026-12-20: all 139 PDF pages as text with line breaks, then spaces and hyphens, removed, for unique individual, unique participant, more than one study, multiple studies, two studies, both studies, all three studies, took part in, overlap, repeat participation, returning, previously participated; the only overlap figure is the p. 30 count; 'two studies' (p. 30) and 'both studies' (p. 33) concern study design, not repeat participants).
- Each person got one political issue and rated it on three items, each on a 0-100 scale. They then talked with a model told to argue for a set position, or read a 200-word message a model had written (studies 1 and 3 only; PDF p. 5), or were in a control group with no persuasive conversation. A conversation ran from 2 to 10 turns (Results, PDF p. 4).
- The same three items were asked again straight after the treatment. This immediate rating is the main outcome. A debrief followed in the same session.
- Persuasion is the gap in mean post-treatment attitude between a treatment group and the control group, adjusted for the rating before treatment.
- Preregistration. Methods says all three studies were preregistered at the Open Science Framework, and that some analyses were exploratory and are marked as such.

One-month follow-up (Results, the paragraph before the section on model scale, PDF pp. 5-6; Methods, statistical analysis, PDF p. 33):
- Study 1 only. Participants were contacted again one month after the main experiment and gave the attitude rating once more.
- The durability analysis keeps only people assigned to GPT-4o who have an outcome in both waves.
- Table S1 prints model degrees of freedom of 7,053 for chat 1 and 19,066 for chat 2. These are not head counts. How many people were contacted again, and how many answered, is not stated (searched 2026-12-19: main text and Supplementary Materials section 2.2 by the librarian; all 139 PDF pages by the skeptic for follow-up, month, recontact, wave and durab, line breaks ignored; hits on the study's own follow-up only on PDF pp. 5-6, 33, 41 and 49; the other hits, on pp. 23-24 (two reference titles), p. 39 (a contents line) and pp. 117-118 (prompt text about follow-up questions), do not concern it; re-run by the red-team skeptic the same day with the same result).
- The text does not say whether the follow-up analysis was preregistered (searched: Methods, PDF pp. 30 and 33-35, where other analyses are marked as preregistered or not; the durability paragraph on p. 33 carries no such mark).
- No follow-up is reported for studies 2 and 3 (searched: the same 139-page search).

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
- What the table also shows. The static message kept about half of its effect (3.00 / 6.05 = 0.50, librarian's arithmetic). After a month the conversation and the static message stood at almost the same level, 3.17 against 3.00 points. Table S3 tests whether the gap between them changed: on the point estimate the conversation's lead of 2.94 points shrank by 2.84 points over the month (interaction term, 95% interval -5.21 to -0.47, p = 0.019; PDF p. 50). The term compares the conversation-minus-static gap at one month with the same gap straight after, with the control group left out (Methods, PDF p. 33). About 0.1 points of the lead are left on the point estimate (2.94 minus 2.84, skeptic's arithmetic). The interval is wide: the fall could be as small as 0.47 points or as large as 5.21. The table gives no estimate or test of the gap at one month on its own. The main text does not draw this out.
- Limits of the follow-up. It covers one model, labelled GPT-4o (8/24) in Table S1, and the static message. No one-month estimate is given for post-trained models, for prompt strategies or for personalization (searched: Supplementary Materials section 2.2, Tables S1 to S5, and the 139-page search recorded in Method). So the paper shows that part of a conversation's effect lasts a month. It does not show that the extra persuasion from post-training or prompting lasts.

## Replication and critique
- No correction is listed at Crossref and OpenAlex does not mark the paper retracted (both opened 2026-12-13 and again 2026-12-19).
- The percentages in the abstract are relative gains over a baseline model effect, not percentage-point shifts in opinion. The abstract gives no absolute effect; the full text does (for example 8.80 points for GPT-4o in study 1 chat 1, Table S1).
- There is no human persuader arm, so this paper speaks to what drives model persuasion, not to the model-versus-human question. A 2026 preprint led by the same first author adds the human arm: [[hackenburg-2026-ai-out-persuades-experts]] (arXiv 2606.16475).
- Outcome timing, corrected 2026-12-19. An earlier version of this note said outcomes were survey attitudes taken shortly after a chat and nothing more. That was written from the abstract and is incomplete. The main outcome is taken straight after the treatment, but study 1 also has a one-month follow-up, recorded above.
- Cautions on the follow-up. The number contacted again and the response rate are not given (searched: as recorded in Method), so loss between the two waves cannot be judged from the text. Participants were debriefed before the follow-up. The outcome is still a self-reported attitude on a survey, not behaviour. One model and one study carry the result.
- Published version. The accepted manuscript of the Science article (LSE Research Online, marked Accepted Version) keeps the follow-up paragraph, with the same shares as arXiv v1 (36% and 42%). arXiv v1 (19 PDF pages) has no supplementary tables, so the Table S1 to S5 figures here come from the accepted manuscript alone. The version of record at science.org could not be opened (HTTP 403), so the final typeset article was not checked. The published abstract (Europe PMC, PMID 41343633) does not mention the follow-up.
- Independence. Authors overlap with [[hackenburg-2024-llm-microtargeting]], [[hackenburg-2025-scaling-diminishing-returns]] and [[hackenburg-2026-ai-out-persuades-experts]]. All four notes carry the same `independence_group`, hackenburg-oxford-aisi. Their later-measurement results (this one-month follow-up and the repeated sessions in the 2026 preprint) come from one lab group and count as one line of evidence for a grade. Two authors of this paper, Lin and Rand, are also authors of [[lin-2025-ai-voter-persuasion]], and Rand of [[costello-2025-just-the-facts]]; those notes carry the group pennycook-rand-ai-dialogues. Agreement between this paper and that group's notes is therefore not fully independent.

## What it changes in the map
It identifies information density as the working mechanism, which matches [[costello-2025-just-the-facts]] (one shared author, Rand, so not an independent match). It also shows a trade-off: optimizing for persuasion degrades truthfulness.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[ai-persuasion]]`; claims: `[[llms-persuade-as-well-as-humans]]`, `[[mass-persuasion-is-easy]]`; frontier: `[[frontier-generative-ai-and-synthetic-crowds]]`, `[[hypothesis-ai-persuasion-attention-cap]]`, `[[hypothesis-ai-persuasion-edge-fades]]`, `[[review]]`; other notes: `[[chen-2026-persuasion-risks-framework]]`, `[[costello-2024-ai-conspiracy-dialogues]]`, `[[hackenburg-2025-scaling-diminishing-returns]]`, `[[hackenburg-2026-ai-out-persuades-experts]]`, `[[lin-2025-ai-voter-persuasion]]`, `[[matz-2024-generative-ai-personalized-persuasion]]`, `[[rauchfleisch-2026-persuasive-intent-disclosure]]`, `[[simon-2023-misinformation-reloaded]]`, `[[velez-2026-stealth-ai-persuasion]]`.

LLM persuasion at scale. Information as persuasion lever. Accuracy-persuasion trade-off.
