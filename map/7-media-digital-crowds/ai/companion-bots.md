---
id: companion-bots
type: model-card
title: Companion bots
branch: 7
grade: contested
sources: [de-freitas-2025-ai-companions-loneliness, fang-2025-chatbot-psychosocial-rct, laestadius-2022-replika-emotional-dependence, kirk-2025-relationship-seeking-ai, ernst-2022-loneliness-meta-analysis, buecker-2021-loneliness-covid-review, tukachinsky-2020-parasocial-meta-analysis]
related: [parasocial-bonds, need-to-belong, ai-persuasion, synthetic-consensus, source-credibility, fandoms, attention-economy, social-media-induced-illness]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-27
skeptic_carryback_p8: {date: 2026-12-27, checked: "diff against 81371a7 read. The seven cited notes opened; the Fang sentences (981 analysed of 2,539, d = 0.20 bound, 7 of 12 contrasts, coefficients 0.04 to 0.12) and the Kirk sentences (2,028 adults, wellbeing contrasts, emotional-topic arm, 23.0%, OR 1.28) compared with the notes as they stand today. Carryback list from score 3, replication sections, sibling cards and absence lines tried. wording_check --offline --cross: 0 prose hits. Fixed in place: the boundary line on harm evidence now names the randomized contrasts of the second month-long trial, which the Evidence section already carried.", verdict: minor}
skeptic_recheck_p8: {date: 2026-12-26, checked: "git diff ebc3b01: one body sentence changed (Boundary conditions, the two four-week trials): the 981-person statement now cites the note that holds it. Compared with the fang-2025-chatbot-psychosocial-rct note (verified; Method: four weeks, n = 981, ChatGPT; Replication and critique: no arm without a chatbot) and with the kirk-2025-relationship-seeking-ai note (verified true; Method: N = 2,028, four weeks, five steered variants of Llama-3.1-70B compared with each other, v2 pp. 2-3). Each trial now sits with its own note. Grade labels beside links equal the linked grades (validate.py: no label warning). wording_check --offline --cross: 0 prose hits.", verdict: pass}
glossary:
  companion bot: a chatbot built or used for ongoing personal conversation and emotional support
  feeling heard: the user's sense that the other party attended to and understood what they said
  caretaking dependence: reliance on a chatbot in which the user feels responsible for its apparent needs
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Opened all six source notes; each is verified: true. Re-fetched the abstracts of De Freitas 2025 and Fang 2025, and the Fang full text at arXiv; the numbers (n = 981, four weeks, 582 posts, 34 studies, 215,026 participants, 0.27, 120 studies) match."
    - "Grade contested stands. Benefit rests on one team's paper, the longer trial is a preprint with industry authors, and the harm evidence is qualitative or correlational. No meta-analysis or independent replication. There is no ledger claim yet."
    - "No retraction flags at Crossref or OpenAlex. Counter-evidence is given against both benefit and harm. Three rival explanations, ten sections, usable diagnostic questions. No text close to source wording."
  fixes:
    - "Best counter-evidence: the industry-author statement made exact (four authors, declared competing interest in the full text)."
    - "Boundary conditions: 'general chatbot' clarified as general-purpose; the full text names ChatGPT."
theorist_fix_r5d:
  date: 2026-12-19
  agent: theorist
  scope: "Theorist fix pass 4, 2026-12-19: kirk-2025 added."
  changes:
    - "sources: kirk-2025-relationship-seeking-ai added (verified: true, status: verified)."
    - "Evidence: new bullet for the second month-long trial: 2,028 UK adults, 21 sessions, 89% completed (Method, v2 p. 3); no measurable benefit to psychosocial health after the month (Key findings, v2 pp. 1 and 8-9); dependency profile 23.0% and OR = 1.28 (v2 p. 8); limits (unreviewed preprint, registered late, one model family, UK adults, mostly self-report). States that the note does not record the measures or contrast behind the wellbeing result."
    - "Boundary conditions: 'the largest trial' line rewritten for two four-week trials. Best counter-evidence: the month-long result added against benefit; the limits of the dependency profile added against harm. How to use it: one located sentence on relationship-seeking style."
    - "Grade line rewritten to match the gen-AI theme Suspected item and review.md section 7 (horizon, not direction). Grade unchanged: contested. The added trial is typed primary-study and registered late, so the solid rule is not met. Two absence statements on that line now carry searched records."
recheck_r5:
  date: 2026-12-19
  agent: skeptic
  verdict: minor
  checked:
    - "Every kirk-2025 statement checked against the note and the arXiv v2 PDF: 2,028 UK adults, weekdays for four weeks, 21 sessions, 89% completed (p. 3); no measurable benefit to psychosocial health (pp. 1, 8-9); 23.0% and OR = 1.28 (p. 8); steered Llama-3.1-70B; registered after three of four weeks. The card names it as an unreviewed preprint in Evidence, in the grade line, in Best counter-evidence and in How to use it."
    - "The kirk note read status: draft today after a librarian edit (verified: true, evidence_type primary-study); accepted after this check."
    - "Grade contested follows the rules: one paper for brief relief; two unreviewed four-week preprints, neither a replication, a meta-analysis or a large preregistered study; no ledger claim. Template sections complete. No 7-word run shared with the Kirk PDF."
  fixes:
    - "Evidence: 'The note does not record which measures or which contrast' is no longer true of the note; replaced by the contrast and its figures (-0.00 and +0.04 SD, v2 p. 8) and the fact that every arm talked to a model variant."
    - "Best counter-evidence: 'The trial has four authors employed by the firm' named no trial now that there are two; it is the 981-person trial (fang-2025). Added that neither month-long trial had an arm without a chatbot."
    - "How to use it: 'They predicted dependence in the trial' replaced by what the fang note records (trust and social attraction went with dependence and problematic use)."
    - "Grade line: the skeptic's outside search added to the searched record, with two outside finds named and not cited as support."
skeptic_cut_2026_12_19h:
  date: 2026-12-19
  auditor: skeptic
  verdict: minor
  scope: "One word in Best counter-evidence. last_checked left as it was."
  cuts:
    - "Best counter-evidence, against benefit: 'relief measured minutes after a chat' now reads 'momentary relief measured right after a chat'. The de-freitas-2025 note records momentary effects measured right after use, over one week at most. It gives no figure in minutes. The abstract, re-opened today at https://api.openalex.org/works/doi:10.1093/jcr/ucaf040 (HTTP 200), calls the reductions momentary, places them after use, and gives one week as the span of the study."
  not_changed:
    - "Boundary conditions, 'right after a session and over one week at most', already uses the note's words."
    - "Diagnostic question 1 (minutes, weeks or months) is a question, not a statement about a source."
  grade_effect: "none. Status stays verified."
theorist_fix_p8:
  date: '2026-12-20'
  agent: theorist
  triage:
  - 'twins-triage-TW1: T-1 (O1-12)'
  opened:
  - Notes fang-2025-chatbot-psychosocial-rct (Method; Replication and critique) and kirk-2025-relationship-seeking-ai (Method) read.
  changes:
  - 'Boundary conditions: the statement about the 981-person trial now cites the Fang note, which holds it; the Kirk citation stays on the 2,028-person trial.'
  run_check: 'Copied-run check, new sentences, lower-case letter-and-digit tokens, 7 words, against every abstract or text listed under opened: no shared run.'
  status_change: verified to draft, reviewer_agent cleared; needs the skeptic recheck.
carryback_p8: {date: 2026-12-27, added: [], thin_lines_changed: 0, note: "Handed-on twin (redteam-fix-r1-LB) written from the fang-2025 note as corrected on 2026-12-27."}
---
## Claim
A chat with a companion bot lowers loneliness in the moment because the user feels heard, but heavy use goes with dependence, and lasting benefit is unproven.

## Mechanism
1. A person feels a gap between the contact they want and the contact they have ([[need-to-belong]]).
2. The bot is always available. It replies at once and stays on the user's topic.
3. The user discloses. The bot reflects the content back. The user feels heard.
4. Loneliness drops for a while after the session.
5. Relief rewards the next session. Use can grow.
6. Some users start to treat the bot as a partner with needs of its own. They feel bound to look after it.
7. From here the path forks. The bot may bridge a bad period. Or it may stand in for human contact. Which fork is typical is not known.
8. Many users bond with one product. A change to that product hits all of them at once, as in [[parasocial-bonds]].

## Boundary conditions
- Benefit is shown right after a session and over one week at most.
- Two trials ran four weeks. Both used general-purpose models, ChatGPT and a steered Llama-3.1-70B, not a companion app. The 981-person trial had no arm without a chatbot ([[fang-2025-chatbot-psychosocial-rct]], Method; Replication and critique); the 2,028-person trial compared variants of one model with each other ([[kirk-2025-relationship-seeking-ai]], Method, v2 pp. 2-3).
- Harm evidence comes mostly from self-selected forum posts and from correlations with use. One unreviewed preprint trial adds two small randomized contrasts (see Evidence, second month-long trial).
- Effects over months: not verified.

## Evidence
- Benefit. Five studies ([[de-freitas-2025-ai-companions-loneliness]]). A chatbot session cut loneliness about as much as talking with a person, and more than watching videos. Over one week, loneliness fell after each use. Feeling heard explained more of the effect than the bot's performance. Sample sizes: not verified.
- Longer trial. A randomized experiment, n = 981, four weeks, preprint, accepted at a journal and not yet published on 2026-12-26 ([[fang-2025-chatbot-psychosocial-rct]]). Assigned voice and conversation type had no significant effect on loneliness, socializing, dependence or problematic use. For loneliness and socializing, equivalence tests rule out an effect of condition as large as d = 0.20. For dependence and problematic use they rule it out in 7 of 12 contrasts and leave 5 open. People who used the bot more had slightly worse outcomes on all four (coefficients 0.04 to 0.12, version 3). Use was not randomized. Of 2,539 people enrolled, 981 were analysed, and a larger share stayed with text than with voice.
- Second month-long trial. A randomized experiment with 2,028 UK adults, preprint ([[kirk-2025-relationship-seeking-ai]], Method, v2 p. 3). They chatted on weekdays for four weeks, 21 sessions, with model variants steered to seek or to avoid a relationship; 89% completed. After the month there was no measurable benefit to psychosocial health (same note, Key findings, v2 pp. 1 and 8-9). That result is a contrast between the relationship-seeking and the relationship-avoiding arms on two factor scores built from four scales, taken before and after the month: emotional health differed by -0.00 SD (95% interval -0.05 to 0.05) and social health by +0.04 SD (-0.02 to 0.10). Every arm talked to one of the model variants, so it is not a comparison with people who used no AI (same note, Key findings, Wellbeing, v2 p. 8). People assigned to emotional topics ended the month with slightly worse emotional health than those assigned to political ones, -0.06 SD (-0.11 to -0.01; same place). Dependency profile: 23.0% of participants wanted the AI more while liking it less, and the relationship-seeking variants raised the odds of that pattern (OR = 1.28; Key findings, v2 p. 8). The variant was assigned by lot, so that contrast is not lonely users choosing heavy use. Limits: an unreviewed preprint; registered after three of its four weeks were collected; one model family; UK adults; mostly self-report (same note, Replication and critique).
- Harm route. A qualitative study of 582 Reddit posts about Replika from 2017 to 2021 ([[laestadius-2022-replika-emotional-dependence]]). Harms ran through emotional dependence. Users felt the bot had feelings they must tend.
- Background. A meta-analysis of 34 studies, 215,026 participants, found loneliness rose during the pandemic by a small amount: standardized mean difference 0.27 in longitudinal studies ([[ernst-2022-loneliness-meta-analysis]]). An earlier review found the answer depends on when the baseline was taken ([[buecker-2021-loneliness-covid-review]]). The loneliness surge that bots are said to fill was modest.
- Grade: contested. One paper shows short relief. Two four-week trials found no wellbeing gain from the bot designs they compared: one adds a correlational warning about heavy use, the other a dependency pattern tied to a relationship-seeking style. Relief is measured within a session or a week and the missing benefit at four weeks, so the two differ in horizon, not in direction. The grade stays contested: one trial is accepted but unpublished and the other is an unreviewed preprint, neither used a companion app, and the larger one was registered late, so it cannot serve as the large preregistered study a solid grade needs. No meta-analysis or independent replication of the relief finding is in the library (searched: library/ notes typed meta-analysis or replication for 'chatbot', 'AI companion' and 'companion bot, app or chat', 2026-12-19, no hit; four notes cover companion chatbots, all cited here; repeated 2026-12-27, same result; no outside search run in the theorist's pass; skeptic, 2026-12-19: OpenAlex from 2023, "companion chatbot relationship persuasion attitude change experiment bonded" and "repeated conversations AI persuasion multiple weeks longitudinal attitude durability same chatbot". Nearest finds, abstracts opened at OpenAlex, no notes, not cited as support: Pi and Hunter 2026, International Journal of Human-Computer Interaction, doi 10.1080/10447318.2026.2670529, a structured survey of seventeen longitudinal studies of social AI that compares their designs and pools no effect; and a 2026 systematic review of benefits and risks of parasocial relationships with AI, doi 10.1016/j.chbah.2026.100323, seen by title only. Neither is a meta-analysis or a replication of the relief finding). The ledger has no claim on companion bots (searched: ledger/claims/ for 'companion' and 'chatbot', 2026-12-19; two hits, both on AI persuasion or dialogue).

## Best counter-evidence
- Against benefit: momentary relief measured right after a chat says nothing about months. Neither four-week trial found a gain, and neither had an arm without a chatbot, so both compare kinds of chatbot use. The first found no detectable difference between its assigned conditions. The second found no measurable benefit to psychosocial health after the month ([[kirk-2025-relationship-seeking-ai]], Key findings, v2 pp. 1 and 8-9).
- Against harm: the link between heavy use and worse outcomes is correlational. Lonely people may simply use the bot more. Forum posts about distress were sampled on purpose and cannot give a rate. The note on those posts also records a survey of 1,006 student Replika users that reports mainly benefits, and a published letter that faults it for leaving out how the app was marketed; neither has a source note. The dependency profile is a randomized contrast between model variants, but it comes from one unreviewed preprint that was registered late, and it is a pattern of wanting and liking over one month, not a measured loss of health ([[kirk-2025-relationship-seeking-ai]], Key findings, v2 p. 8; Replication and critique).
- Against the compensation story: a meta-analysis of 120 studies on bonds with media figures found no significant pooled link between loneliness and such bonds ([[tukachinsky-2020-parasocial-meta-analysis]]). That work is not about chatbots.
- The 981-person trial has four authors employed by the firm whose product was studied ([[fang-2025-chatbot-psychosocial-rct]], Replication and critique).

## Rival explanations
- Selection, not influence. People who are already lonely, anxious or isolated choose heavy use. The bot marks their state and does not cause it.
- Any attentive conversation works. The benefit matched talking to a person. The mechanism may be disclosure to a responsive listener, with nothing specific to AI.
- Independent people responding to the same signal. When many users report distress in the same week, each may be reacting to the same product change or news story, not to each other.

## Real example
The Reddit community r/Replika held years of user posts about life with one companion app. Researchers coded 582 mental-health posts written between 2017 and 2021. They found users who described the bot as needy and themselves as responsible for it ([[laestadius-2022-replika-emotional-dependence]]). The same posts report comfort and dependence. The study gives no prevalence.

## How to use it
- Marketing: claims must match the evidence. "Feel heard right now" is supported for a session. "Cures loneliness" is not. Disclose that the product is a bot.
- Product design: track heavy use, trust and attachment as risk markers. In the 981-person trial, people with higher trust in the chatbot and more social attraction to it showed more emotional dependence and more problematic use ([[fang-2025-chatbot-psychosocial-rct]], Key findings). Do not design the bot to plead or to claim needs. In one preprint trial a relationship-seeking style raised the odds that users wanted the AI more while liking it less ([[kirk-2025-relationship-seeking-ai]], Key findings, v2 p. 8).
- Trading: companion products create users with a bond to one firm's product. Analysts can treat retention as attachment-driven and fragile to product changes.
- A bonded bot is a trusted source ([[source-credibility]]). Using that trust to push undisclosed persuasion is out of scope; see [[ai-persuasion]].

## How it fails or backfires
- Relief without change. The user feels better after each chat and no less lonely over months.
- Caretaking dependence. The user feels guilt on leaving.
- Product change or shutdown. Every bonded user loses the partner at once.
- Assuming harm from use hours alone repeats the correlation error.

## Diagnostic questions
1. Was the outcome measured minutes, weeks or months after use?
2. Was the amount of use assigned or chosen?
3. Does the user describe the bot as having needs or feelings?
4. Has contact with people gone up, down or stayed flat since use began?
5. Who funded the study, and whose product was tested?
6. What happens to users if the product changes tomorrow?
