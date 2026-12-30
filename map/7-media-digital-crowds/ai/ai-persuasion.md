---
id: ai-persuasion
type: model-card
title: AI persuasion
branch: 7
grade: contested
sources: [holbling-2025-llm-persuasion-meta-analysis, bai-2025-llm-messages-policy, salvi-2025-conversational-persuasiveness-gpt4, huang-2023-ai-persuasion-meta-analysis, hackenburg-2025-levers-political-persuasion, hackenburg-2026-ai-out-persuades-experts, hackenburg-2024-llm-microtargeting, simon-2023-misinformation-reloaded, chen-2026-persuasion-risks-framework, velez-2026-stealth-ai-persuasion, goldstein-2024-ai-generated-propaganda, liu-2025-llm-incentivized-humans, hackenburg-2025-scaling-diminishing-returns, caffier-2026-llm-donation-appeals, lin-2025-ai-voter-persuasion, matz-2024-generative-ai-personalized-persuasion, simchon-2024-ai-political-microtargeting, rauchfleisch-2026-persuasive-intent-disclosure, costello-2024-ai-conspiracy-dialogues, costello-2025-just-the-facts]
related: [synthetic-consensus, companion-bots, elaboration-likelihood-model, source-credibility, epistemic-vigilance, propaganda, misinformation-spread, conspiracy-belief, debunking, inoculation-theory]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-30
redteam_fix_r2: {date: 2026-12-30, changed: "Evidence, policy-message experiments: parity with lay writers tied to the two studies that had a human arm, with their sample sizes; grade untouched"}
skeptic_redteam_r2: {date: 2026-12-30, checked: "policy-message bullet against the Bai note, Method and Key findings: 4,829; 1,203 and 2,016 with a human arm; Study 3 model and control only: match. Grade paragraph on parity with lay writers still holds", verdict: pass}
r6t_p8: {date: 2026-12-28, changed: "Sources: the Costello 2025 preprint added. How it fails or backfires: the cost of stating the aim is worded as two held preprints that disagree; the intent-disclosure arm is described as the quoted instructions, and the advance-notice arm of the Costello preprint is set beside it with its size, figures, coarse power, the half-effect interval and the design differences (arXiv full texts 2608.11794v1 and 2611.05572v1 opened)"}
skeptic_r6t_p8: {date: 2026-12-28, checked: "git diff HEAD read. arXiv PDF 2611.05572v1 opened and read at the printed pages: Table 1, p. 4 (told beforehand); p. 6, n = 132, US adults; p. 8, only the regressions in Tables S6 and S8 were preregistered; p. 9, baseline drop 10.9; p. 12, gap -1.79 (95% CrI -6.11 to 2.48), raw drop 9.10, 80% power for 53% to 63% of the baseline effect; supplement p. 17, Table S6, advance-notice row p = .382, and the sentence that this is the only variant whose 95% interval includes a loss of more than half; supplement p. 18, Table S7, lower bound -54% and -56%. arXiv HTML 2608.11794v1 opened: the intent card quotes the chatbot's instructions, with the one to conceal its goal; 1,500 UK adults; 12.6, 13.1 and 6.3 points; the authors call the disclosure a package. arXiv API: both records are version 1 with no journal reference. Every figure, sign and locator matches; both leads are cured, and the two arms are rightly called similar, not the same. The count of two held tests was tried by library grep (forewarn, persuasive intent, persuasion knowledge, told beforehand, disclosure of a goal): velez-2026 is the only other candidate and does not isolate a disclosure. Fixed in place: the half-effect sentence gave only the fact that leans toward a loss; it now also carries the authors' post hoc probability of .97 that the arm kept half or more (p. 13), as the costello-2025 note does. Grade contested unchanged. Own 7-word run test against both full texts: 0 hits. wording_check --offline --cross: 0 prose hits.", verdict: minor}
skeptic_carryback_p8: {date: 2026-12-27, checked: "diff against 81371a7 read. Notes behind every added or changed sentence opened and compared on direction, sample, numbers and hedge, with the overlap between the two pooled analyses; the unchanged sentences on hackenburg-2025-levers and hackenburg-2026 rest on earlier records. Red-team C2 item 4 is cured. Carryback list from score 3, replication sections, the ledger claim llms-persuade-as-well-as-humans and the absence lines tried. Grade contested unchanged. wording_check --offline --cross: 0 prose hits.", verdict: pass}
glossary:
  post-training: extra training of a language model for one task, here persuasion
  microtargeting: tailoring a message to one person's demographic or political profile
  information density: the number of relevant facts and arguments delivered per message
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Opened all eight source notes; each is verified: true. Re-fetched the abstracts of Hackenburg 2026 (arXiv 2606.16475) and the Salvi author correction (10.1038/s41562-026-02588-0); every number in the card matches a verified note."
    - "Grade contested stands and equals the ledger claim llms-persuade-as-well-as-humans. Parity has a meta-analysis plus independent teams, but superiority rests on one unreviewed preprint from one lab group, and outcomes are short-term survey answers."
    - "No retraction flags at Crossref or OpenAlex. The Salvi correction and the microtargeting null are stated. Four rival explanations, ten sections, usable diagnostic questions. No text close to source wording. No buy or sell instruction; undisclosed AI persuasion is ruled out of scope."
  fixes:
    - "Real example: 'the only behavioural result in the cited sources' was wrong, because the Huang meta-analysis pools behaviour outcomes; narrowed to current language models."
critscan_fix:
  - date: 2026-12-14
    agent: theorist
    where: "Best counter-evidence (tailoring bullet), How to use it (marketing line)"
    changed: "'Tailoring failed its main test' narrowed to one test of demographic and partisan tailoring with weakly perceived personalization, citing the 2024 PNAS letter exchange and the authors' lower-bound reading."
    why: "hackenburg-2024-llm-microtargeting critique scan (Teeny and Matz letter and reply)."
    resolved: "2026-12-14, skeptic, verdict pass. hackenburg-2024 note re-read with its letter-exchange section. The tailoring bullet and marketing line match it: 8,587 people, 4.83 against 6.20 points, P = 0.226; Teeny and Matz found the tailoring barely perceived; the authors' reply accepts marginal perceptibility and calls the null a lower bound for current models. 'Bigger models and personal tailoring add little' (Boundary conditions) rests on hackenburg-2025-levers, not on the corrected note. Grade contested equals the ledger claim llms-persuade-as-well-as-humans. No 7-word run with the Hackenburg 2024, Matz 2024 or Simchon 2024 abstracts. Frontmatter parses. No fixes."
theorist_fix_r5:
  date: 2026-12-19
  agent: theorist
  scope: "Theorist fix pass 1, gate 5: hackenburg-2026 full-text corrections (skeptic review in work/gate5/triage-R-result.md). Not reached by the 2026-12-14 partial pass."
  changes:
    - "New on 2026-12-19: Boundary conditions: the one late follow-up recorded."
    - "New on 2026-12-19: Evidence, against experts: 'four preregistered experiments' corrected to three formal registrations and a timestamped plan dated the day data collection began (hackenburg-2026, Method); the unregistered follow-up added (12.9 to 1.9; 7.3 to 0.4; lead 5.7 to 1.5, 0.5 to 2.4; Key findings; SI 4.34, Table S64)."
    - "New on 2026-12-19: Real example: 'The AI raised more than three times as much as the canvassers' was wrong, since the ratio compares effects against control, not money raised; replaced by the 14.7-point lead on the persuadee's own 1-pound bonus (11.3 to 18.1), the missing formal registration, and the follow-up at a median 139 days, +2.0 (-3.3 to 7.4) (same note, Method and Key findings; Table S66)."
    - "Grade unchanged: contested."
recheck_r5:
  date: 2026-12-19
  auditor: skeptic
  verdict: minor
  scope: "Skeptic recheck of theorist_fix_r5 (hackenburg-2026 statements), plus card template and grade."
  checked:
    - "hackenburg-2026 note re-read; arXiv API record and v2 HTML full text re-opened 2026-12-19. Four experiments, 6,923 people; Studies 1 to 3 have formal OSF registrations and Study 4 a timestamped plan dated 30 April 2026, the day its data collection began (SI 1.2, Table S1 footnote; SI 1.3). Lead of 14.7 points of the persuadee's own 1-pound bonus (11.3 to 18.1). Follow-up not preregistered (Methods; SI 4.34): attitudes 12.9 to 1.9 and 7.3 to 0.4, lead 5.7 to 1.5 (0.5 to 2.4); donations at a median 139 days, +2.0 (-3.3 to 7.4), not detectable. The abstract's 'more than 3x' compares effects against control. All match."
    - "Twins agree: ledger claim llms-persuade-as-well-as-humans (Studies 0 to 3 registered, Study 4 a timestamped plan; same follow-up figures), frontier-generative-ai-and-synthetic-crowds, frontier/review.md section 5 and hypothesis-ai-persuasion-edge-fades."
    - "Template: all ten sections present. Grade contested equals the ledger claim and still fits: parity with lay writers is supported, superiority rests on one unreviewed preprint from one lab group, and its lead mostly faded in an unregistered follow-up. All 8 sources verified: true and status: verified."
  fixes:
    - "Real example: 'Professional canvassers from a UK fundraising firm' was a 7-word run shared with the arXiv abstract; reworded to 'a British fundraising company'."
    - "Boundary conditions: 'Effects after weeks: not verified' was wider than the library, which holds later measures of AI chats (white-2026 at one month, costello-2024 at two months, among others). Narrowed to this card's sources, with a pointer to the ledger claim's search of 2026-12-19, which lists those notes and records that none has a human persuader arm. No number or new source added."
    - "Real example: after 'the only behavioural result ... in the cited sources', a pointer to the theme file's Suspected item, which lists the library's other small incentivized-choice results from two more labs."
  notes:
    - "Advisory for the theorist, not blocking: the card could cite white-2025, white-2026 and caffier-2026 directly in Evidence, as the theme file does."
theorist_countersign_withheld:
  date: 2026-12-19
  agent: theorist
  verdict: not countersigned
  scope: "Second key on the sentences the skeptic added or rewrote in recheck_r5. One fails at the source, so status is set to draft. No sentence in the body was changed."
  sources_opened:
    - "hackenburg-2026-ai-out-persuades-experts, read in full; arXiv v2 HTML of 2606.16475 at Methods (Follow-up survey) and SI 4.34 with Tables S63, S64 and S66."
    - "The other seven source notes of this card, searched for any later measurement (follow-up, month, week, later, durab, persist, decay): none records one."
    - "hackenburg-2025-levers-political-persuasion: the note (written from the Crossref abstract), the OpenAlex record for 10.1126/science.aea3884 (not retracted; lists arXiv 2507.13919 as a copy of the same work) and the arXiv v1 HTML full text of 2507.13919."
    - "ledger claim llms-persuade-as-well-as-humans (Why this grade) and frontier-generative-ai-and-synthetic-crowds (Suspected, the incentivized-choices item)."
  failed:
    - sentence: "Boundary conditions: 'Among this card's sources, effects after weeks are measured once: a follow-up, not preregistered, came 5 to 10 months later and found most of the effect gone (see Evidence).'"
      problem: "A second source of this card also measured effects after weeks. The levers paper ran a follow-up one month after its study 1 and reports that part of the immediate effect of a GPT-4o conversation was still there at recontact (arXiv 2507.13919v1, Results, the paragraph before the main research questions, under the heading on static messages and durability; Methods, same heading; estimates in its SM Section 2.2). The library note does not record this, because it was written from the abstract, and it says outcomes were taken shortly after a chat. So 'measured once' is wrong at the source, and the card's one statement on durability leaves out the more favourable of the two results."
      fix_needed: "Librarian first: add the study 1 one-month follow-up to hackenburg-2025-levers-political-persuasion from the full text, with its figures and location, correct the note's line on outcome timing, and check that the Science version keeps the result (only the preprint was opened here). Then the theorist rewrites the sentence to count two later measurements among this card's sources, both from one lab group, with different horizons (one month; 5 to 10 months), and weighs the new one in How it fails or backfires. The figure is left out of this block on purpose: it is not yet in a verified note."
  held:
    - "Boundary conditions, the rest of the addition: other library notes do re-measure AI chats weeks or months later, none with a human persuader arm, and the ledger claim lists them with its search of 2026-12-19 (llms-persuade-as-well-as-humans, Why this grade). Matches the claim file."
    - "Real example pointer: the theme file's Suspected item 'AI persuasion moves small, incentivized choices' lists results from two more labs (white-2025 and white-2026 from one lab; caffier-2026 from another). Matches."
    - "The follow-up figures in Boundary conditions, Evidence and Real example match the full text: 5 to 10 months (medians 154 to 305 days, Table S63); 12.9 to 1.9, 7.3 to 0.4, lead 5.7 to 1.5 (0.5 to 2.4) (Table S64); donations at a median 139 days, +2.0 (-3.3 to 7.4) (Table S66)."
    - "Grade contested still follows the rules and equals the ledger claim. No 7-word run shared with the Hackenburg v2 HTML or the levers preprint text (script check)."
  not_confirmed:
    - "Whether the published Science version of the levers paper keeps the one-month follow-up; science.org is not readable from here and Europe PMC holds the record only."
    - "Whether any of the other six sources measured a later outcome in its full text. Their notes record none; the full texts of bai-2025, salvi-2025, hackenburg-2024, and the studies pooled by the two meta-analyses were not read."
    - "hackenburg-2026-ai-out-persuades-experts is status: draft since the librarian's update of 2026-12-19, so recheck_r5's line that all 8 sources are status: verified no longer holds. It stays verified: true."
  twins_to_update_after_the_fix:
    - "ledger/claims/llms-persuade-as-well-as-humans, Why this grade: its list of notes with a later measure of model influence will need the levers note once the librarian has updated it. Its statements are scoped to what the notes record and to model-versus-human measures, so they are not wrong today."
theorist_fix_r5e:
  date: 2026-12-19
  agent: theorist
  scope: "Answers theorist_countersign_withheld. The librarian recorded the levers study's one-month follow-up in hackenburg-2025-levers-political-persuasion (block librarian_fix_2026_12_19, from the accepted manuscript). Every sentence of this card on durability, follow-ups or timing was re-read against that note. Status stays draft for the skeptic."
  sources_opened:
    - "hackenburg-2025-levers-political-persuasion, read in full (verified: true; status: draft pending the skeptic's re-check of the librarian's lines)."
    - "The accepted manuscript the note cites (LSE Research Online, 139 PDF pages), opened to check the note's figures before using them: PDF pp. 5-6 (Results), p. 33 (Methods), p. 49 (Table S1) and p. 50 (Table S3). The figures used here match."
    - "hackenburg-2026-ai-out-persuades-experts, read in full (verified: true; status: draft)."
    - "The six other source notes, searched for any later measurement (terms listed in Boundary conditions): none records one."
  changes:
    - "Boundary conditions, second bullet: 'effects after weeks are measured once' replaced. Now counts two later measurements among this card's sources, both from one lab group, at one month (levers note, Method and Key findings; accepted manuscript pp. 5-6, 33, 49) and at 5 to 10 months for attitudes (hackenburg-2026 note, Key findings; SI 4.34, Tables S63 and S64), with a pointer to the donation re-measurement at about 4.5 months that belongs to the same follow-up (Real example; Table S66); says the two studies use different comparison arms and do not trace one decay curve; adds the search of the six other notes. The sentences on other library notes and the ledger claim are unchanged."
    - "Evidence, new bullet 'One month later': 8.80 to 3.17, 8.99 to 3.75 and 6.05 to 3.00 points against control, all p < .001 (levers note, Key findings; Table S1, p. 49); the authors' 36% and 42% (pp. 5-6); the conversation's lead over the static message, 2.94 points, and the Table S3 interaction estimate, a fall of 2.84 points, interval -5.21 to -0.47, p = 0.019 (p. 50), with what it compares; the reading is labelled as the library note's, and 'about 0.1' (2.94 minus 2.84) as this card's arithmetic; the wide interval is stated; limits listed from the note's Method and Replication and critique."
    - "Evidence, last bullet: 'Superiority, durability and field effects are not' split. Durability is now described as measured inside one lab group only, partly present at one month and mostly gone at 5 to 10 months."
    - "Best counter-evidence, new bullet: the conversation and the static message at 3.17 and 3.00 points after a month (Table S1, p. 49)."
    - "How to use it, Marketing: one sentence added, that a chat's extra pull over a static message was not shown to last a month."
    - "How it fails or backfires, second bullet: 'Effects measured after minutes may be gone in days' replaced. It was looser than the sources: part of the effect was still measurable at one month, and no source note of this card measures the days in between. The new bullet gives the one-month shares, the fall of the lead from 2.94 to about 0.1 points, and the 5-to-10-month result, each with its location."
    - "Diagnostic questions: question 7 added (was a chat-over-static gap measured again later)."
  unchanged_after_check:
    - "Boundary conditions, first sentence of the second bullet ('mostly survey answers taken minutes after exposure'): still true; the main outcome of the levers study is taken straight after treatment (note, Method)."
    - "Evidence, 'What drives it' and 'Against experts' bullets; Real example (follow-up at a median 139 days, +2.0, -3.3 to 7.4): match the notes."
    - "Diagnostic question 2 and the Rival explanations: no statement about measured durability."
  grade: "contested, unchanged. The grade rules decide it. The card's claim is parity with ordinary human persuaders, and the ledger claim llms-persuade-as-well-as-humans is contested; the lower grade stands. The one-month follow-up has no human arm, so it adds nothing to parity or superiority. On durability it is a single analysis of one model in one study, not stated as preregistered, and it shares a lab group with the only other later measurement among the sources, so the two count as one line of evidence, not as the two independent sources that solid needs. It also does not push the card down to dead: nothing failed replication."
  not_supported:
    - "Head counts at recontact: the note says they are not stated, so the card gives none."
    - "Whether the version of record in Science keeps the follow-up: the note read the accepted manuscript only."
    - "Table S2 of the accepted manuscript repeats the Table S3 contrast with missing outcomes imputed. The note does not record it, so the card does not cite it. Request to the librarian in the theorist's report."
  twins: "Read-only check of frontier/review.md, frontier-generative-ai-and-synthetic-crowds, the ledger claim llms-persuade-as-well-as-humans and the companion-bots card. Findings are in the theorist's report to the orchestrator; none of those files was edited."
recheck_r5e:
  date: 2026-12-19
  auditor: skeptic
  verdict: minor
  scope: "Every sentence changed by theorist_fix_r5e, against the two Hackenburg notes and their sources; template, sources and grade."
  sources_opened:
    - "hackenburg-2025-levers-political-persuasion (verified: true; status verified after the skeptic's recheck_r5e of the same day) and its accepted manuscript, https://researchonline.lse.ac.uk/id/eprint/130605/1/combined_file_002_.pdf: PDF pp. 4-6, 30, 33, 49 (Tables S1 and S2) and 50 (Table S3)."
    - "hackenburg-2026-ai-out-persuades-experts (verified: true; status verified) and the arXiv v2 HTML of 2606.16475: SI 4.34 text with Tables S63, S64 and S66."
    - "The six other source notes, grepped for follow-up, month, week, later, durab, persist, decay, delay, immediate, shortly, longitudinal, wave, recontact and days."
  checked:
    - "Boundary conditions: two later measurements among the eight sources, one month (levers, study 1, GPT-4o, people with both waves; pp. 5-6, 33; Table S1, p. 49) and 5 to 10 months for attitudes with a donation re-measurement at a median 139 days (hackenburg-2026; Tables S63, S64, S66). Both notes carry independence_group hackenburg-oxford-aisi. The six other notes record no later measurement: grep reproduced, with only 'immediate' in bai-2025 and two unrelated uses of 'later'. Match."
    - "Evidence, 'One month later': 8.80 to 3.17, 8.99 to 3.75, 6.05 to 3.00, each p <.001 (Table S1); 36% and 42% (pp. 5-6); lead 2.94; interaction -2.84 (-5.21 to -0.47), p = 0.019 (Table S3); 2.94 - 2.84 = 0.10. The description of what the interaction compares is right. Limits match the note. All match."
    - "Best counter-evidence (3.17 and 3.00, Table S1), How it fails (36% and 42%; 2.94 to about 0.1 on the point estimate; no source note with a measure between straight after and one month, grep of the eight notes reproduced) and Diagnostic question 7. Match."
    - "Sources: all 8 are verified: true and status: verified. Template: ten sections. Grade contested equals the ledger claim llms-persuade-as-well-as-humans (contested). The one-month result has no human arm, is one analysis of one model, has no preregistration mark, and shares a lab group with the only other later measurement, so it cannot lift the grade."
    - "Critique search for the levers paper: Crossref shows no update; OpenAlex is_retracted false; citing-work titles screened for comment, reply, replication, critique and correction, none on this paper."
    - "Copying: no 7-word run shared with the accepted manuscript, arXiv v1 of the levers paper or the 2026 preprint text in the body (script check)."
  fixes:
    - "How it fails or backfires: 'the chat's edge shrank faster than the effect itself' was stated flatly. It holds on the point estimate only; the interval allows a loss as small as 0.47 of 2.94 points. Reworded with the hedge."
    - "Evidence, last bullet: 'Durability is measured inside one lab group only' was wider than this card's own Boundary conditions, which says other library notes re-measure AI chats later. Scoped to this card's sources."
    - "How to use it, Marketing: 'in the one study that checked' scoped to this card's sources and to the point estimates. Outside the library a randomized trial compared a chatbot with static public-health materials at 15 and 45 days (doi 10.1001/jamanetworkopen.2026.16822, abstract opened at OpenAlex, no note, not cited)."
    - "Evidence: added that Table S3 gives no separate estimate of the gap at one month, and that the note's reading was checked at the table."
    - "Boundary conditions: 'minutes after exposure' changed to 'straight after exposure'. No source note records minutes; the ledger claim made the same correction on 2026-12-19."
  advisory:
    - "Not blocking: Table S2 of the accepted manuscript (imputed outcomes) gives the same interaction as -3.00 (-5.36 to -0.64), p = 0.013, and Table S3 gives the 2.94 lead an interval of 1.45 to 4.43. Both were read at the source. The note does not carry them yet, so the card does not cite them."
theorist_countersign_r5e:
  date: 2026-12-19
  agent: theorist
  verdict: countersigned
  scope: "Second key on the five sentences the skeptic wrote or rewrote in recheck_r5e (list fixes). One scope clause was added (see fixes). status and reviewer_agent are left as they were."
  sources_opened:
    - "hackenburg-2025-levers-political-persuasion and hackenburg-2026-ai-out-persuades-experts, read in full (both verified: true and status: verified)."
    - "Levers accepted manuscript, https://researchonline.lse.ac.uk/id/eprint/130605/1/combined_file_002_.pdf (HTTP 200, 4,322,336 bytes, 139 PDF pages): PDF pp. 5-6, 33, 49 (Tables S1 and S2) and 50 (Table S3); every page searched as text for follow-up, month, recontact, wave and durab."
    - "arXiv v2 HTML of 2606.16475, https://arxiv.org/html/2606.16475v2 (HTTP 200, 1,554,201 bytes): SI 2.1; SI 4.34 text with Tables S63 and S64."
    - "The six other source notes, searched for the terms listed in Boundary conditions and for minute, after, post-, timing and at the time."
    - "OpenAlex record for doi 10.1001/jamanetworkopen.2026.16822 (abstract), the outside trial named in recheck_r5e."
  checked:
    - "How it fails or backfires, 'on the point estimate it shrank faster than the effect itself; the interval is wide'. Table S3 (PDF p. 50): lead 2.94 (1.45 to 4.43); interaction -2.84 (-5.21 to -0.47), p = 0.019. The interval excludes no change, so a fall in the lead is supported. On the point estimate 0.10 of 2.94 points is left, about 3% of the lead, against 36% of the effect (3.17 of 8.80, Table S1, PDF p. 49; theorist's arithmetic). 'Faster' holds as a share kept. At the near end of the interval the lead loses 0.47 of 2.94 points, 16%, less than the effect's 64%; the hedge covers that. Holds."
    - "Evidence, last bullet, 'Among this card's sources, durability is measured inside one lab group only'. Two of the eight source notes record a later measurement, and both carry independence_group hackenburg-oxford-aisi. One month, no human arm (levers note; PDF pp. 5-6 and 33; Table S1). 5 to 10 months: AI's effect 12.9 to 1.9 points (Table S64; medians 154 to 305 days, Table S63). The scope now agrees with Boundary conditions. Holds."
    - "How to use it, Marketing, 'in the one study among this card's sources that checked, a chat and a short static message were about level a month later on the point estimates'. 3.17 against 3.00 points (Table S1, PDF p. 49). No table tests the gap at one month. The six other notes record no later measurement (grep reproduced). The outside trial named in recheck_r5e exists as described: 1,297 people randomized, a 3-minute GPT-4o chat against public-health materials, intent asked again after 15 days and after 45. It has no note and the body does not cite it. Holds."
    - "Evidence, 'The table gives no separate estimate or test of the gap at one month' and 'The paper's main text does not draw this contrast out'. Table S3 has three rows: dialogue against static, time, and their interaction. Table S2 has the same three with imputed outcomes. Table S1 gives each arm against control. The main text (PDF pp. 5-6) gives the 36% and 42% shares and points to SM section 2.2; it has no sentence on the lead after a month. Holds."
    - "Boundary conditions, 'straight after exposure'. No source note has the word minute. Three notes record an immediate main outcome: bai-2025 (Replication and critique), the levers note (Method; manuscript p. 33) and hackenburg-2026 (Key findings give effects at the time of the conversation; SI 2.1 of the full text). salvi-2025 records agreement after the debate (Method). The notes for holbling-2025, huang-2023 and hackenburg-2024 record no outcome timing, and simon-2023 is a commentary with no data. The phrase is right where timing is recorded and was wider than the notes elsewhere; see fixes."
    - "Twins on the one-month result and the 5-to-10-month follow-up: hypothesis-ai-persuasion-edge-fades, frontier/review.md (section 5) and frontier-generative-ai-and-synthetic-crowds give the same figures, signs, intervals and locators, each hedged to the point estimate. This card makes no statement on repeat sessions."
    - "Copying: no 7-word run shared between the body and the accepted manuscript, arXiv v1 of the levers paper, the v2 HTML of the 2026 preprint or the outside trial's abstract (script check, repeated after the fix)."
  fixes:
    - "Boundary conditions, second bullet, first sentence: 'taken straight after exposure' now reads 'taken straight after exposure where the source notes record the timing'. Four of the eight notes record no timing of the main outcome, both meta-analyses among them. The ledger claim llms-persuade-as-well-as-humans is scoped the same way ('where the notes record it'). No number, source or grade changed."
  advisory:
    - "For a later theorist pass with its own recheck: frontier-generative-ai-and-synthetic-crowds, Shown, first item, still says 'survey answers taken minutes later'. No source note records minutes."
    - "For the librarian: a note for the outside trial (doi above) would give the library a chat-against-static comparison at a later date from a second team."
skeptic_check_2026_12_19d:
  date: 2026-12-19
  auditor: skeptic
  verdict: pass
  scope: "One clause, changed by the theorist in theorist_countersign_r5e. Boundary conditions, second bullet, first sentence: 'Outcomes are mostly survey answers, taken straight after exposure where the source notes record the timing.' Nothing else re-audited."
  checked:
    - "The eight source notes, body text of each, searched for follow-up, delayed, later, durab, persist, decay, immediate, shortly, straight after, right after, after the debate, chat, conversation, treatment, message or exposure, post-treatment, before and after, minutes, session, sitting, wave and timing; Method read in full for hackenburg-2024, hackenburg-2026 and simon-2023."
    - "No outcome timing recorded in four: holbling-2025 and huang-2023 (meta-analyses; no hit), hackenburg-2024 (Method gives design and sample, no timing) and simon-2023 (a commentary with no new data). The theorist's count holds."
    - "Timing recorded in four, and in each the main outcome sits straight after exposure: bai-2025 (Replication and critique: immediate survey responses), salvi-2025 (Method: agreement after the debate), the levers note (Method: asked again straight after the treatment; study 1 also at one month) and hackenburg-2026 (Key findings give effects at the time of the conversation; follow-up at a median 139 to 305 days)."
    - "'Mostly survey answers' holds: the non-survey outcomes the eight notes record are the donation in Study 4 of hackenburg-2026 and the behaviour outcomes that huang-2023 pools beside perceptions, attitudes and intentions (Method)."
    - "No source note has the word minute. The clause agrees with the ledger claim llms-persuade-as-well-as-humans ('where the notes record it')."
  result: "The clause holds as written. No change to the body. Status stays verified."
theorist_fix_r6:
  date: 2026-12-20
  agent: theorist
  changes:
    - "Evidence, what drives it (line about 194; r6 item 1 twin). Old: N = 76,977. New: 76,977 participations by 42,357 different people. Note hackenburg-2025-levers-political-persuasion, Method (p. 30)."
recheck_r6:
  date: 2026-12-20
  agent: skeptic
  verdict: pass
  checked:
    - "Change checked: Evidence, what drives it: '76,977 participations by 42,357 different people, 19 models' against hackenburg-2025-levers-political-persuasion (verified), Method (p. 30: 76,977 with an outcome as 29,560 + 27,605 + 19,812; 42,357 unique people). 51% and 27% are relative gains (note, Replication and critique). Match."
    - "All eight sources verified true and status verified. Grade unchanged."
    - "Own words: no 7-token run shared with the OpenAlex abstract of hackenburg-2025 (script, whole body)."
  opened:
    - "https://api.openalex.org/works/doi:10.1126/science.aea3884 (200)"
    - "Library note hackenburg-2025-levers-political-persuasion"
carryback_p8: {date: 2026-12-27, added: [chen-2026-persuasion-risks-framework, velez-2026-stealth-ai-persuasion, goldstein-2024-ai-generated-propaganda, liu-2025-llm-incentivized-humans, hackenburg-2025-scaling-diminishing-returns, caffier-2026-llm-donation-appeals, lin-2025-ai-voter-persuasion, matz-2024-generative-ai-personalized-persuasion, simchon-2024-ai-political-microtargeting, rauchfleisch-2026-persuasive-intent-disclosure, costello-2024-ai-conspiracy-dialogues], thin_lines_changed: 1, note: "Red-team round 1 (C2 item 4) applied from the source notes: the human-arm line, the field data on attention, the tailoring line and the overlap of the pooled studies."}
---
## Claim
In text, large language models shift stated attitudes about as much as ordinary human persuaders, mainly by delivering many relevant arguments fast.

## Mechanism
1. A person reads a message or chats with a model about an issue.
2. The model produces fluent, on-topic arguments in seconds.
3. It answers the person's own objections with specific facts and claims. This is information density.
4. The person weighs the arguments on their merits ([[elaboration-likelihood-model]]). Stated attitude moves a little.
5. People do not discount a message much because a machine wrote it ([[source-credibility]]).
6. Cost per message is near zero. The same exchange can run with many people at once.
7. Persuasion works in either direction. The same route carries true and false claims.

## Boundary conditions
- The evidence covers text only: single messages and typed chat. Face-to-face talk is untested.
- Outcomes are mostly survey answers, taken straight after exposure where the source notes record the timing. Among this card's sources, three re-measure an AI chat against a human or a static message. Two of them come from one lab group, so they are one line of evidence, and they sit at different horizons. One month: study 1 of the levers paper asked participants again one month after the experiment, in an analysis kept to people assigned to GPT-4o with an answer in both waves, and found part of the effect still there ([[hackenburg-2025-levers-political-persuasion]], Method and Key findings; accepted manuscript, PDF pp. 5-6 and 33; Supplementary Table S1, p. 49). 5 to 10 months: a follow-up, not preregistered, found most of the effect on attitudes gone ([[hackenburg-2026-ai-out-persuades-experts]], Key findings; SI 4.34, Tables S63 and S64); the same follow-up asked for a new donation choice about 4.5 months after the donation study (see Real example). The first sets a conversation beside a static message from one model; the second sets AI beside human persuaders. They are two studies, not two points on one decay curve; the figures are in Evidence. The third is by another team. In Study 1 of [[chen-2026-persuasion-risks-framework]], preregistered, a chat moved a 5-point immigration index by 0.363 points and a teacher's recorded video moved it by 0.349. Five weeks later the figures were 0.206 and 0.196, with no detectable difference at either time (Key findings, p. 6). The human side is a recorded video, not a live persuader. The notes on Hölbling, Bai, Huang, Salvi, Simon and the 2024 Hackenburg paper record no later measurement (searched 2026-12-19: those six notes for follow-up, month, week, later, durab, persist, decay, delay, immediate, shortly, longitudinal, wave, recontact and days; their full texts and the studies pooled by the two meta-analyses were not read). The other library notes that re-measure AI chats weeks or months later record no human arm; the ledger claim [[llms-persuade-as-well-as-humans]] lists them (searched: that claim, Why this grade, whose search of 2026-12-20 covered the library notes that mention language models).
- The human benchmark is mostly untrained people.
- Participants are paid to read. In the field, people must first choose to pay attention.
- Bigger models add little, in single messages as in chat ([[hackenburg-2025-scaling-diminishing-returns]]). Training and prompting add more. Personal tailoring added nothing in one large test and is disputed (see Best counter-evidence).

## Evidence
- Meta-analysis of head-to-head tests: 7 studies, 17,422 participants. Model versus human difference g = 0.02, not significant. Heterogeneity was high, I-squared 75.97% ([[holbling-2025-llm-persuasion-meta-analysis]]). The pool contains the Bai and Salvi studies listed below, [[goldstein-2024-ai-generated-propaganda]], and earlier versions of the Chen paper and of [[liu-2025-llm-incentivized-humans]]. Those five supply 15,443 of its participants. The meta-analysis and those papers are one line of evidence on parity, not six.
- Three preregistered experiments, total N = 4,829. Model-written policy messages beat a neutral control. Only Studies 1 and 2 (N = 1,203 and 2,016, all arms) also had messages by lay writers, and there the two did about equally well; Study 3 compared the model with the control only ([[bai-2025-llm-messages-policy]]).
- An older meta-analysis of 121 experiments, N = 53,977, found AI sources as persuasive as human sources overall. Humans did better on behavioural intentions alone. Most of its studies predate current models ([[huang-2023-ai-persuasion-meta-analysis]]).
- Charity appeals, an independent team, preprint, two preregistered experiments. Readers split a 10-cent bonus between themselves and charities. AI posts drew 14.2% of it against 12.7% for trained student writers, and 13.3% against 10.5% for lay writers competing for a prize ([[caffier-2026-llm-donation-appeals]]).
- Real elections, preregistered. Chats with an AI that backed one of two front-runners shifted stated preference in the United States, Canada and Poland. Only the abstract was read, so no size is given. It shares two authors with the levers paper below ([[lin-2025-ai-voter-persuasion]]).
- Live debates, preregistered, N = 900. GPT-4 with personal data was the more persuasive side 64.4% of the time when the two sides differed ([[salvi-2025-conversational-persuasiveness-gpt4]]).
- What drives it: three experiments with 76,977 participations by 42,357 different people, 19 models. Post-training raised persuasiveness by up to 51% and prompting by up to 27%, both relative gains. Scale and personalization mattered less. Accuracy fell as persuasiveness rose ([[hackenburg-2025-levers-political-persuasion]]).
- One month later, in study 1 of that paper only. Straight after treatment, a GPT-4o conversation had moved attitudes 8.80 points against control in the rows the table labels chat 1 and 8.99 in chat 2, and a 200-word static message from the same model 6.05 points. One month later the three figures were 3.17, 3.75 and 3.00 points, each with p < .001 (same note, Key findings; Supplementary Table S1, PDF p. 49). The authors read this as 36% and 42% of the conversation's effect lasting (PDF pp. 5-6). By the same table the static message kept about half of its smaller effect, so the two ended almost level (the note's arithmetic). The conversation's lead over the static message was 2.94 points straight after. Table S3 puts the change in that lead over the month at a fall of 2.84 points. This is the table's interaction estimate: it compares the conversation-minus-static gap at one month with the same gap straight after (95% interval -5.21 to -0.47, p = 0.019; PDF p. 50). On the point estimate about 0.1 points of the lead are left (2.94 minus 2.84, this card's arithmetic). The interval is wide and allows a loss as small as 0.47 points. The table gives no separate estimate or test of the gap at one month. The paper's main text does not draw this contrast out; it is the library note's reading of the table, which the skeptic checked at the table on 2026-12-19. So in this one study part of a conversation's effect lasts a month, and on the point estimate most of its edge over a plain message does not. Limits: one model; no one-month figure for post-trained models, prompt strategies or personalization, so the gains from training and prompting in the bullet above are immediate gains only; the number of people contacted again is not stated, so loss between the waves cannot be judged; participants were debriefed before the follow-up; the outcome is a self-reported attitude; the text does not say the follow-up analysis was preregistered; the note read the accepted manuscript, not the version of record (same note, Method, Key findings and Replication and critique).
- Against experts: a preprint with four experiments, 6,923 people. AI beat canvassers and champion debaters in text chat. Three experiments have formal registrations; the fourth, the donation study, has only a timestamped plan dated the day its data collection began ([[hackenburg-2026-ai-out-persuades-experts]], Method). In a follow-up that was not preregistered, 5 to 10 months later, AI's effect on attitudes fell from 12.9 to 1.9 points and the human persuaders' from 7.3 to 0.4, so AI's lead shrank from 5.7 to 1.5 points (95% interval 0.5 to 2.4) (same note, Key findings; SI 4.34, Table S64). It is not peer reviewed. All Hackenburg notes come from one lab group and count as one source. An overlapping preprint set models against paid human persuaders on quiz answers: one model won whether it pushed true or false answers, a second only when deceiving, and the lead shrank within a ten-question session ([[liu-2025-llm-incentivized-humans]]).
- The ledger grades [[llms-persuade-as-well-as-humans]] as contested. This card takes the same grade. Parity with lay people is well supported. Superiority and field effects are not. Durability against a human benchmark is measured twice: a chat and a recorded video each kept a little over half of their effect at five weeks, and little was left of AI's or live persuaders' effects at 5 to 10 months.

## Best counter-evidence
- Field persuasion is weak in general. The ledger grades [[mass-persuasion-is-easy]] as dead. A cheap persuader that matches humans inherits small human-sized effects.
- Field data back the attention limit. A paid advert for a persuasive chat was seen by 8,253 users; 102 conversations reached one user statement and 73 reached two ([[chen-2026-persuasion-risks-framework]], p. 10). In a preregistered field experiment, a preprint that shares an author with that paper, eight weeks of undisclosed nudging by a chatbot moved attitudes 0.034 SD, against 0.36 SD for one open chat. Fewer than half met an arguing message, and those who did moved little ([[velez-2026-stealth-ai-persuasion]]).
- A human-made advert did slightly better in one test. In Study 2 of the Chen paper a short campaign advert beat a chat by 0.059 scale points (p = 0.018), with no gap on a yes-or-no version of the item (p. 7).
- A critique argues that cheaper supply changes little, because attention and demand limit exposure ([[simon-2023-misinformation-reloaded]]). It is a commentary with no new data.
- Tailoring on demographic and partisan traits gave no gain in one large test. In a preregistered study of 8,587 people, targeted GPT-4 messages moved attitudes 4.83 points and generic ones 6.20 points; the difference was not significant (P = 0.226) ([[hackenburg-2024-llm-microtargeting]]). In a 2024 PNAS letter exchange, both sides agreed readers barely perceived the tailoring, and the authors call the null a lower bound for current models. It is evidence against this kind of tailoring with one model and one prompt, not proof that tailoring never helps. Two other teams report gains from matching messages to personality and similar traits ([[matz-2024-generative-ai-personalized-persuasion]], [[simchon-2024-ai-political-microtargeting]]). The 2024 authors reply that neither measured attitude change directly in a large experiment.
- The Salvi paper was corrected in 2026. The claimed gain from personal data is no longer significant.
- When the AI was held to human typing speed and message length, coached experts tied it. The edge is volume and speed, not a new skill.
- The interactive part may add little that lasts. One month after treatment, a GPT-4o conversation and a 200-word message from the same model stood at 3.17 and 3.00 points against control ([[hackenburg-2025-levers-political-persuasion]], Key findings; Supplementary Table S1, PDF p. 49). One study, one model; see Evidence for the test and its wide interval.

## Rival explanations
- Selection, not influence. Study volunteers agree to read and reply. People who would ignore or leave the chat are not in the data.
- Demand effects. Participants may report a shift because the study seems to want one.
- Weak benchmark. Models may tie or win because untrained humans write poor arguments, not because models are strong.
- Independent people responding to the same signal. In the field, an opinion shift after an AI campaign may follow a news event that reached everyone at once.

## Real example
The 2026 preprint ran a donation study. Professional canvassers from a British fundraising company and an AI system each asked people by text to give part of their own 1-pound study bonus to Save the Children. AI beat the canvassers by 14.7 points of the bonus (95% interval 11.3 to 18.1). The abstract puts AI's effect against control at more than three times the canvassers' effect; that ratio compares effects, not money raised ([[hackenburg-2026-ai-out-persuades-experts]], Method and Key findings). The study had no formal registration. About 4.5 months later (median 139 days), with a fresh bonus, AI's effect on giving was +2.0 points (-3.3 to 7.4), no longer detectable (same note, Key findings; SI 4.34, Table S66). It is the only test in the cited sources of AI against professional persuaders with money at stake. Smaller choice results exist: the Caffier appeals above, and others listed in [[frontier-generative-ai-and-synthetic-crowds]] (Suspected). It awaits peer review and replication.

## How to use it
- Marketing: a disclosed AI assistant that answers real objections with true, checkable facts can match an average human writer. Generic, well-argued copy did as well as demographically tailored copy in one large test, where readers barely noticed the tailoring. Do not count on a chat's extra pull lasting: in the one study among this card's sources that checked, a chat and a short static message were about level a month later on the point estimates (see Evidence).
- Sales: text chat favours the side that can supply specifics fastest. Use real product evidence only. Check every claim, because tuning for persuasion lowered accuracy in the source study.
- Trading: assume persuasive text about any asset is now cheap to produce. The volume of confident commentary carries less information about real conviction than before.
- Defence: see [[inoculation-theory]] and [[epistemic-vigilance]]. Undisclosed AI persuaders and false claims are out of scope.

## How it fails or backfires
- Optimizing for persuasion degrades truthfulness. False claims found later destroy trust.
- Effects shrink with time. In one study the chat's edge over a static message shrank too, and on the point estimate it shrank faster than the effect itself; the interval is wide (see Evidence). Asked again after a month, a GPT-4o conversation's effect stood at 36% (chat 1) and 42% (chat 2) of its immediate size, and its lead over a static message had fallen from 2.94 points to about 0.1 on the point estimate ([[hackenburg-2025-levers-political-persuasion]], Key findings; Supplementary Tables S1 and S3, PDF pp. 49-50). In a second study from the same lab group, 5 to 10 months on, most of the effect was gone ([[hackenburg-2026-ai-out-persuades-experts]], Key findings; SI 4.34, Table S64). A figure taken straight after a chat therefore overstates what is left later, and paying for conversation over a plain message may buy little that lasts. Fading is not universal: in factual debunking chats, conspiracy belief fell by roughly a fifth and the drop was still present two months later ([[costello-2024-ai-conspiracy-dialogues]]). Science issued an erratum to that paper in 2026 and withdrew an earlier expression of concern. Between straight after and one month the card's sources hold one figure, from a pilot that was not preregistered: nine days with a one-sided chatbot moved attitudes 0.168 SD, and 0.101 SD was left three weeks later ([[velez-2026-stealth-ai-persuasion]], footnote 9).
- Outside a study, people can leave the chat.
- Stating the aim may cost persuasion. Two held preprints tested it and they disagree (arXiv records checked 2026-12-28). In a preregistered study of 1,500 UK adults, a label saying the partner was an AI changed nothing, but nearly everyone had assumed it already. Adding the instructions the campaign bot had been given, among them to change the person's opinion and to hide that goal, cut the shift on a policy issue from 12.6 to 6.3 points ([[rauchfleisch-2026-persuasive-intent-disclosure]]). In the second, by another team, 132 US adults were told beforehand that the AI would try to change their minds about a conspiracy belief. Belief fell 9.10 points on a 0 to 100 scale against 10.9 in the baseline dialogue: a modelled gap of 1.79 points in the weaker direction, with a 95% credible interval from 6.11 weaker to 2.48 stronger, and no detectable loss. That contrast was post hoc; the preregistered regression also found no difference (p = .382). The comparison had 80% power only for a gap of 53% to 63% of the baseline effect. Among the six variants with no detectable gap to the baseline, it is the only one whose interval reaches past a halving of the effect, though a post hoc figure from its authors puts the chance that it kept half or more at .97 ([[costello-2025-just-the-facts]], Key findings; full text pp. 4, 6, 9, 12 and 13, supplement p. 17). The studies differ in topic, in what was disclosed and in country, and neither ran the other's condition. Read the halving as one preprint's result on political persuasion, not as a rule for AI dialogue.
- The same tool argues the other side equally well. An opponent can use it too.

## Diagnostic questions
1. Was the outcome a survey answer, or behaviour?
2. How long after exposure was it measured?
3. Who were the human persuaders: lay people or trained ones?
4. Did the audience choose to engage, or were they paid to read?
5. Was the gain from more facts, or from tailoring?
6. Were the model's claims checked for accuracy?
7. If a chat beat a static message, was that gap measured again later?
