---
id: hackenburg-2026-ai-out-persuades-experts
type: source-note
title: "AI out-persuades expert humans in text-based dialogue"
authors: ["Hackenburg, Kobi", "Wagner, Caroline", "Hewitt, Luke", "Tappin, Ben M.", "Saunders, Ed", "Kirk, Hannah Rose", "Margetts, Helen", "Summerfield, Christopher"]
year: 2026
venue: "arXiv preprint 2606.16475"
doi_or_url: https://arxiv.org/abs/2606.16475
verified: true
verified_via: https://export.arxiv.org/api/query?id_list=2606.16475
verified_on: 2026-12-14
unverified_reason:
access: open
tier: frontier
evidence_type: large-preregistered
independence_group: hackenburg-oxford-aisi
shares_authors_with: [liu-2025-llm-incentivized-humans]
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-26
review:
  verdict: minor
  date: 2026-12-13
  signoff:
    - verdict: minor
      date: 2026-12-13
      scope: "library sign-off, phase 5"
      checks:
        - "arXiv API re-fetched (HTTPS): v2 dated 6 November 2026, first posted 15 June 2026, eight authors; 18,978 conversations, 6,923 people, four preregistered experiments, 1,000-pound bonuses, the coaching follow-up, the speed-and-length tie and the more-than-3x donation result all match the v2 abstract."
        - "Added comparison checked: OpenAlex record for 10.48550/arxiv.2604.03202 (Caffier, Stavrova, Kleinberg, 2026) shows two preregistered experiments, N = 658 and N = 642, LLM appeals drawing significantly higher donations with small absolute differences."
      fixes:
        - "Map section called it 'the first large test against experts'; no opened page supports priority. Reworded."
        - "Added comparison called the human writers 'ordinary'; the abstract does not describe them. Reworded."
librarian_fix:
  date: 2026-12-14
  changes:
    - "Full text read: arXiv v2 HTML (https://arxiv.org/html/2606.16475v2, CC BY 4.0, dated 6 November 2026) and the arXiv API record re-opened. Locations below are v2 section and table numbers."
    - "Method: preregistration status of Study 0 and Studies 1 to 4 added (SI 1.2, Table S1; SI 1.4), the funding statement (Acknowledgments) and the sources of persuader pay and donation money (SI 2.5; SI 3.3.3)."
    - "Key findings: repeated participation (SI 4.2, Tables S7 and S9) and the unregistered follow-up (Methods, Follow-up survey; SI 4.34, Tables S63 to S66) added, each figure with its table."
    - "Replication and critique: decay limitation from the Discussion and the weak spots of the follow-up (Table S65 per study, Table S68 subsamples, Study 4 return rates in Table S67) added."
    - "Status set to draft and reviewer_agent cleared so a skeptic re-checks the new text."
skeptic_fulltext_review:
  verdict: pass
  date: 2026-12-14
  scope: "full skeptic check of the librarian's 2026-12-14 full-text update"
  sources_opened:
    - "https://arxiv.org/html/2606.16475v2 (v2 HTML, CC BY 4.0, dated 06 Nov 2026): abstract, main text, Discussion, Methods, Acknowledgments, SI 1.2 to 1.4, 2.2, 2.5, 2.6.1, 3.3.3, 4.2, 4.34"
    - "https://export.arxiv.org/api/query?id_list=2606.16475: v2 is the latest version, first posted 2026-06-15, updated 2026-11-06, eight authors, no journal ref or DOI"
    - "https://api.openalex.org/works/doi:10.48550/arxiv.2606.16475 (not retracted, 16 citing works) and https://api.openalex.org/works?filter=cites:W7164886599"
  checks:
    - "Every number in Method, Key findings and Replication and critique traced to its section or table: SI 1.3 dates; Table S1; SI 1.4; SI 2.5 pay and prizes; SI 3.3.3 bonus wording; SI 4.2 text and Tables S7, S9, S10; SI 4.34 text and Tables S63 to S68; main-text 14.7 (11.3 to 18.1); Discussion. All match after the fixes below."
    - "Preregistration: Studies 0 to 3 have registration DOIs (Table S1); Study 4 is a timestamped OSF PDF, not a formal registration; the follow-up is stated as not preregistered (Methods; SI 4.34). Labels in the note now match."
    - "Money: one funder (AI Security Institute, Acknowledgments); persuader pay and prizes from SI 2.5; Study 4 and follow-up donations came from a 1-pound study bonus paid on top of Prolific pay (SI 3.3.3; Methods). The paper names no other source for the bonus money."
    - "Critiques: none of the 16 OpenAlex citing works is a reply, correction or replication; two opened abstracts (arXiv 2610.10232, 2610.14124) do not test this paper. arXiv shows no v3 and no withdrawal. arXiv DOIs are not in Crossref, so no Crossref updated-by applies."
    - "Copying: no 7-word run shared with the v2 text outside the title; no quotes in the body."
    - "Caffier 2026 comparison re-opened at OpenAlex (arXiv 2604.03202): two preregistered studies, N = 658 and 642, matches."
  fixes:
    - "Replication and critique: '16% of conversations revisited an issue' was wrong. 2,609 conversations (16%) were on an issue discussed more than once, counting first discussions; the repeats themselves were 1,306 (8%) (SI 4.2; Table S10). Corrected."
    - "Study 4 preregistration: SI 1.3 shows Study 4 data collection began on 30 April 2026, the same day as the plan's timestamp. The note now says 'before any data' is the authors' word."
    - "Money: the prize pool did not cover random laypeople, who had a 10-pound top-10% bonus instead (SI 2.5). Corrected."
    - "Repeated-participation results relabelled as robustness checks the paper does not mark as preregistered."
    - "Follow-up attitudes: 'no human class kept a detectable effect' scoped to the pooled model (Table S64); added that in Study 2 alone AI, the speed-capped AI and coached debaters each kept 3 to 4 pp (Table S65)."
    - "Study 4 follow-up: the +21.5 immediate effect is now marked as measured in the same 2,120 returners (Table S66)."
  open_requests:
    - "Librarian: SI 2.6.1 says the Claude Opus 4.1 used in Studies 1 and 2 was a non-public version supplied through the AI Security Institute, because the public release would not follow persuasion prompts. Consider adding this to Method or Replication and critique."
librarian_fix_2026_12_19:
  date: 2026-12-19
  agent: librarian
  reason: "Four points a skeptic read in the full text today were not in the note. The arXiv API record (v2 still the latest, updated 6 November 2026) and the v2 HTML (https://arxiv.org/html/2606.16475v2) were opened again and read at Methods (Study designs and procedure), SI 2.1, SI 2.3, SI 4.2 with Tables S9 and S10, and SI 4.25."
  changes:
    - "Method: condition assignment is redrawn at the start of every session (SI 2.1; SI 2.3, Table S2)."
    - "Method: persuadees were not told, and not asked, whether the partner was human or AI (Methods; SI 4.25), with the humanness ratings from SI 4.25."
    - "Key findings: the Table S9 per-session change for each class, with intervals, beside the joint test."
    - "Key findings: the Table S10 contrast between first and repeat conversations on an issue."
  status_note: "Status set to draft and reviewer cleared for a skeptic re-check of the added lines."
review_2026_12_19b:
  verdict: minor
  date: 2026-12-19
  reviewer: skeptic
  scope: "The four additions of librarian_fix_2026_12_19: per-session assignment, hidden partner type with the humanness ratings, the Table S9 slopes and the Table S10 first-against-repeat contrast. Older text was covered by skeptic_fulltext_review and was re-read only for agreement with the additions."
  checks:
    - "Sources opened 2026-12-19: arXiv API record (verified_via; HTTP 200; eight authors, posted 15 June 2026, updated 6 November 2026, v2 the only entry); v2 HTML at https://arxiv.org/html/2606.16475v2 (HTTP 200, 1,554,201 bytes), converted to text; OpenAlex W7164886599 (is_retracted false; 23 citing works, titles screened for comment, reply, correction, replication and critique: none)."
    - "Assignment (SI 2.1; SI 2.2; SI 2.3; Table S2): the application picks a condition and a target each time a persuadee opens a session, the condition by a pseudo-random draw against the registered probabilities and the target by a separate draw with equal chances across the 10 stances, never a stance already seen in the same study; SI 2.2 states that randomisation is by conversation. Table S2 probabilities read for all four studies. Confirmed."
    - "Same-issue pairs (SI 4.2): 2,609 of 16,089 conversations (16%), 1,062 of 4,056 persuadees, 1,303 persuadee-issue pairs, 376 pairs with the same partner type each time. Confirmed."
    - "Partner type (Methods, first paragraph of Study designs and procedure; SI 4.25): single-blind is the paper's word; persuadees not told and not asked, with the reason given; means 47.1 and 76.5 on the 0 to 100 item; 24% of the AI conversations rated 75 or higher. Confirmed."
    - "Table S9, last column, all six rows: -1.18 (-2.19 to -0.17), -1.12 (-2.16 to -0.08), -0.43 (-1.39 to +0.53), -1.24 (-2.26 to -0.21), -0.53 (-1.63 to +0.56), -0.67 (-1.35 to +0.01); chi-squared(6) = 9.49, p = 0.15 in the table note and 9.5 in the text; first-session AI effect +13.64 (11.56 to 15.71); headline +12.86. Confirmed."
    - "Table S10, lower panel: +6.18 (4.66 to 7.69) on 14,783 conversations; +4.66 (1.82 to 7.50) on 1,306; the difference of the two, -1.51 (-4.09 to +1.06); the text's rounded figures. 1,306 of 16,089 is 8.1%. Confirmed."
    - "Agreement inside the note: Thesis, Key findings and Replication and critique do not contradict the additions. evidence_type large-preregistered kept: nothing in the pages read today changes the registration record of Studies 0 to 3."
    - "Copying: script check for 7-word runs against the v2 text; the only shared runs are the title and strings of numbers."
  fixes:
    - "Table S9 bullet: 'the slopes do not differ reliably between classes' claimed a test the paper does not report. The joint test sets all six class slopes against the control slope at once. Reworded, and the bullet now says that SI 4.2 reports no AI-against-human slope test and states no adjustment for six comparisons."
    - "Humanness figures: scope added (Studies 1 to 3; unconstrained AI, 7,706 conversations, against all human classes pooled, 5,173; control and speed-capped AI left out)."
    - "Assignment bullet: SI 2.2 added as a locator, since it states conversation-level randomisation in terms."
librarian_independence_p8:
  date: '2026-12-20'
  agent: librarian
  scope: frontmatter only; body unchanged
  set: 'shares_authors_with: [liu-2025-llm-incentivized-humans]'
  why: 'Luke Hewitt and Ben M. Tappin are on this author list and on that of the linked note. HANDOFF.md W25 and W36: these pairs must not count as independent sources.'
  opened:
  - 'https://export.arxiv.org/api/query?id_list=2606.16475 (200): author list read'
  - 'https://export.arxiv.org/api/query?id_list=2505.09662 (200): author list read'
  status_change: 'verified to draft, reviewer_agent cleared (was skeptic); the skeptic re-signs.'
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'absence-triage-T1 X0070 (L-A)'
  opened:
  - 'https://export.arxiv.org/api/query?id_list=2604.03202 (200): Caffier and colleagues, abstract read; N = 658 and 642.'
  changed:
  - 'Replication and critique: the Caffier 2026 preprint is now linked to its note; the stale no-note clause is cut; the human writer groups are stated from the Method section of that note.'
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read by the skeptic; Hewitt and Tappin on arXiv 2606.16475 and 2505.09662. Caffier bullet against the arXiv abstract of 2604.03202 (N = 658, 642) and the Method of the Caffier note (16 graduate students; lay Prolific users).", verdict: pass, signature: "signature written 2026-12-27 by the orchestrator on the owner's approval, from the skeptic's verdict recorded in commit 4dd8e51; note unchanged since"}
---
## Thesis
In text conversation, frontier AI systems persuade better than skilled, well-paid human persuaders. The edge comes from delivering more information faster. A follow-up months later shows the effects mostly fade, with a small AI lead left on attitudes and none on donations.

## Method
Sources opened on 2026-12-14: the arXiv API record (v2, 6 November 2026) and the v2 full text in HTML (licence CC BY 4.0).

- Four experiments: 18,978 conversations from 6,923 people (abstract). AI systems faced laypeople, winners of a separate four-round persuasion tournament (Study 0), professional canvassers and world championship debaters. Experts chose their issues, prepared in advance, practised for hours and could win prizes of up to 1,000 pounds. Study 2 gave debaters a coaching tool and added an AI capped at human speed and message length. Study 4 measured real donations to Save the Children.
- Dates: Study 0 ran 16 October to 7 November 2025; Studies 1 to 4 ran from 17 November 2025 to 13 May 2026 (SI 1.3).
- Outcome: in Studies 1 to 3, attitude toward one of 10 UK policy stances, the mean of three 0 to 100 items. In Study 4, the share of a 1-pound study bonus given to the charity (Methods, Outcomes and measures).
- Repeat sessions: in Studies 1 to 3 a persuadee could take several sessions. Within one study each session used an issue that person had not yet seen; across studies an issue could come back (SI 2.2.1; SI 4.2). Study 4 allowed one session.
- Assignment is per session, not per person (read 2026-12-19). The web application drew the condition afresh when a persuadee began each session, by a pseudo-random draw against fixed registered probabilities, and drew the issue separately (SI 2.1; SI 2.3, Table S2). SI 2.2 says in terms that the unit of randomisation is the conversation, not the persuadee. A person who came back could therefore face a different kind of partner each time, so across sessions one persuadee's exposure is a mix of conditions. Of the 1,303 person-issue pairs discussed more than once, 376 had the same partner type every time (SI 4.2).
- Partner type was hidden (read 2026-12-19). Persuadees were not told whether they were talking to a person or an AI, and the study did not ask them to guess, since most took several sessions and the question might have coloured later ones. The paper calls the design single-blind (Methods, Study designs and procedure; SI 4.25). Persuadees did rate how human-like the partner seemed after each conversation: on that 0 to 100 item AI partners averaged 47.1 and human partners 76.5, and 24% of AI conversations scored 75 or more (SI 4.25). These figures cover Studies 1 to 3 and compare the unconstrained AI (7,706 conversations) with all human classes pooled (5,173); control and speed-capped AI conversations are left out. So AI was partly, not fully, detected.
- Preregistration (SI 1.2, Table S1; Methods, first paragraph):
  - Study 0 and Studies 1, 2 and 3 have formal OSF registrations with DOIs.
  - Study 4 was not a formal registration. Its plan sits in an open OSF project as a PDF with a 30 April 2026 timestamp. Study 4 data collection also began on 30 April 2026 (SI 1.3), so the claim that the plan predates all Study 4 data rests on the authors' word, not on the dates alone. The authors blame an OSF file-copying fault for the missing registration.
  - Deviations (SI 1.4): Study 0 changed its winner-selection method after Round 1, logged in a dated note; a registered post-treatment AI-trust item in Study 1 was never asked. The authors know of no other material deviations.
  - The September 2026 follow-up was not preregistered (Methods, Follow-up survey; SI 4.34).
- Money (Acknowledgments; SI 2.5; SI 3.3.3):
  - The paper names one funder for the whole project, the UK AI Security Institute. It gives no separate funder for any single study. The author block lists the AI Security Institute as an affiliation for Hackenburg and Wagner and, in grouped entries the HTML does not split by person, for Saunders, Kirk, Margetts and Summerfield. The authors declare no competing interests.
  - Persuaders were paid by the hour: 12 pounds (random laypeople), 24 (selected laypeople), 30 (debaters, plus paid preparation) and 140 (professional canvassers, Studies 3 and 4). Selected laypeople, debaters (coached or not) and canvassers competed for a prize pool of 1,000, 750, 500 and 250 pounds for the top four, and each conversation also earned a bonus scaled by how well the persuader did compared with AI. Random laypeople were outside the pool; they could earn a 10-pound bonus for a top-10% result. Persuadees were paid about 12 pounds per hour through Prolific.
  - In Study 4 the donated money was the persuadee's own 1-pound study bonus, paid on top of Prolific pay; amounts chosen were sent to Save the Children. The follow-up donation used a fresh 1-pound bonus. The canvassers came from AppcoUK, a firm that ran fundraising for this charity between 2016 and 2023.

## Key findings
Ranges are 95% intervals. pp means percentage points on the 0 to 100 attitude scale, or of the 1-pound bonus in Study 4.

Preregistered main results (abstract; main text):
- AI was reliably more persuasive than the expert humans.
- The advantage survived coaching of the experts against the AI that beat them.
- When the AI was limited to human typing speed and human message length, coached experts tied it.
- In Study 4, AI beat the canvassers by 14.7 pp of the bonus (11.3 to 18.1) (main text, Real-money giving). The abstract puts this as more than three times the canvassers' effect.

Repeated participation, robustness checks the paper does not mark as preregistered; the model they refit is the preregistered one (SI 4.2):
- Of 4,056 persuadees in pooled Studies 1 to 3, 3,065 (75.6%) took more than one session, and the most anyone took was nine (SI 4.2 text, Extent of repeated participation; distribution by study in Table S7). The intended cap was five per study, but some people did six or seven.
- 2,609 of 16,089 conversations (16%) were on an issue the same person discussed more than once, all but three pairs across different studies (SI 4.2, never-same-issue paragraph).
- On first sessions only, AI's effect against control was 13.6 pp (11.6 to 15.7), slightly above the headline 12.9 (Table S9).
- A group-by-session interaction was not significant: chi-squared(6) = 9.49, p = 0.15 (Table S9 note; the text rounds it to 9.5). For AI, the per-session change relative to control was -0.67 pp (-1.35 to +0.01) (Table S9).
- Per-session change by class, relative to control, in pp per extra session (Table S9, last column; read 2026-12-19): random laypeople -1.18 (-2.19 to -0.17); selected laypeople -1.12 (-2.16 to -0.08); professional canvassers -0.43 (-1.39 to +0.53); elite debaters -1.24 (-2.26 to -0.21); coached elite debaters -0.53 (-1.63 to +0.56); AI -0.67 (-1.35 to +0.01). All six point estimates are negative. Three human classes have intervals wholly below zero; the AI interval just reaches zero. The joint test above is the paper's ground for calling the AI lead stable across sessions; read class by class, effects tend to shrink a little with each further session. The joint test is the only test of the slopes that SI 4.2 reports: it sets all six class slopes against the control slope at once, and it finds no reliable difference. SI 4.2 reports no test of the AI slope against a human slope, and Table S9 gives plain 95% intervals with no adjustment stated for six comparisons.
- First against repeat conversations on the same issue (Table S10, lower panel; SI 4.2 text; read 2026-12-19). AI's lead over all human classes pooled was +6.18 pp (4.66 to 7.69) in a person's first conversation on an issue (14,783 conversations) and +4.66 pp (1.82 to 7.50) in repeat conversations (1,306). Repeat minus first: -1.51 pp (-4.09 to +1.06), not significant. The text rounds these to +6.2, +4.7 and -1.5 (-4.1 to +1.1). The repeat estimate rests on 8% of the conversations, so its interval is wide.

Follow-up survey, not preregistered (Methods, Follow-up survey; SI 4.34):
- In September 2026 all persuadees were invited back. Only issues a person had discussed in a single conversation counted: 13,480 eligible conversations (SI 4.34, Sample and timing).
- Studies 1 to 3: attitudes came back for 9,617 conversations (71%), from 2,782 of 4,043 eligible persuadees (69%). Median gaps after the conversation were 305 days (Study 1), 291 days (Study 2) and 154 days (Study 3) (Table S63).
- Measured on the same returning conversations, AI's effect dropped from 12.9 pp at the time to 1.9 pp (0.4 to 3.3). The pooled human effect dropped from 7.3 pp to 0.4 pp (-1.1 to 1.9). AI's lead over humans shrank from 5.7 pp to 1.5 pp (0.5 to 2.4) (SI 4.34 text; Table S64).
- In the pooled model, no single human class kept a detectable effect, and neither did the speed-capped AI, 0.5 pp (-1.5 to 2.4) (SI 4.34, Attitudes; Table S64). Fitted to Study 2 alone, AI, the speed-capped AI and the coached debaters each kept about 3 to 4 pp (Table S65).
- Share of the effect kept: AI 14% (4 to 25), humans 5% (-14 to 24); the difference of 9 pp (-5 to 23) was not significant (Table S64; SI 4.34, Share of each effect retained).
- Study 4: 2,120 of 2,888 persuadees (73%) made a new choice with a fresh 1-pound bonus, a median of 139 days later (Table S63). AI's effect against control was +2.0 pp (-3.3 to 7.4), against +21.5 at the time in the same 2,120 people. The canvassers' effect was +0.6 (-5.0 to 6.3). AI minus canvassers was +1.4 (-2.2 to 5.0) (SI 4.34, Donations; Table S66).

## Replication and critique
- Preprint, posted 15 June 2026 and revised 6 November 2026 (v2). Not peer reviewed; no independent replication found.
- One funder, the UK AI Security Institute, which also appears among the authors' affiliations. No competing interests are declared, but the work is not independent of its sponsor.
- All contests were text chat, where speed and volume favour a machine. Face-to-face persuasion was not tested.
- Repeat sessions: three in four persuadees took several sessions, and 16% of conversations were on an issue the person discussed more than once, almost always in different studies; 1,306 of the 16,089 (8%) were the repeat conversations themselves (SI 4.2; Table S10). The authors model this and show first-session results hold (Tables S9 and S10). Still, the sample is mostly practised Prolific respondents.
- Decay, from the unregistered follow-up (SI 4.34):
  - The authors' own Discussion says the effects shrank sharply within months for AI and humans alike, and that the donation effect could not be detected at follow-up. They list as open work whether repeated chats sustain or build on these effects (Discussion, second direction for future research).
  - The Discussion also says AI stayed more persuasive months later. That rests on the pooled estimate. By study, AI's lead at follow-up was: Study 1, +1.4 pp (0.2 to 2.6); Study 2, -0.6 pp (-2.9 to 1.7); Study 3, +3.2 pp (-0.3 to 6.7) (Table S65).
  - The lead was smaller in first sessions, +1.0 pp (-0.6 to 2.5, n = 3,474), and in people with only one conversation, +0.5 (-3.1 to 4.1, n = 618) (SI 4.34, Selection into the follow-up; Table S68).
  - Return rates in Studies 1 to 3 did not differ by condition. In Study 4 they did: control 66%, AI 73%, canvassers 76% (Table S67). Weighting and Lee bounds left the Study 4 difference near zero.
  - The follow-up was added after the fact. Treat it as exploratory.
- The team overlaps with [[hackenburg-2025-levers-political-persuasion]] and [[hackenburg-2025-scaling-diminishing-returns]], so these are one lab group. The pooled estimate in [[holbling-2025-llm-persuasion-meta-analysis]] found parity, not superiority, mostly against lay humans. [[simon-2023-misinformation-reloaded]] gives the case that persuasion in a study overstates effects in the field.
- Added earlier by the skeptic: a separate team reports two preregistered experiments (N = 658 and N = 642) in which model-written donation appeals drew larger gifts than human-written ones, with small absolute differences ([[caffier-2026-llm-donation-appeals]], a preprint). Per that note's Method, its human writers were 16 graduate students trained in behavioural science in the first study and lay online workers in the second. Neither group matches the expert persuaders tested here, so it does not replicate this paper.

## What it changes in the map
- It is a large preregistered test against experts, the gap named in the ledger claim on model versus human persuasion. It supports superiority in text dialogue at the moment of the conversation.
- Durability is a separate claim. On the unregistered follow-up, most of the effect is gone after five to ten months, a small pooled AI lead on attitudes remains, and the donation lead disappears. Cards should not carry the immediate effect sizes forward as lasting change.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[ai-persuasion]]`; claims: `[[llms-persuade-as-well-as-humans]]`, `[[mass-persuasion-is-easy]]`; frontier: `[[frontier-generative-ai-and-synthetic-crowds]]`, `[[hypothesis-ai-persuasion-edge-fades]]`, `[[review]]`; other notes: `[[hackenburg-2025-levers-political-persuasion]]`, `[[holbling-2025-llm-persuasion-meta-analysis]]`, `[[kirk-2025-relationship-seeking-ai]]`, `[[lin-2025-ai-voter-persuasion]]`, `[[velez-2026-stealth-ai-persuasion]]`.

AI persuasion. LLM versus human persuasion. Persuasion decay.
