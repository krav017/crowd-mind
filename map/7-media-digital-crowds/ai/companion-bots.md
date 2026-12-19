---
id: companion-bots
type: model-card
title: Companion bots
branch: 7
grade: contested
sources: [de-freitas-2025-ai-companions-loneliness, fang-2025-chatbot-psychosocial-rct, laestadius-2022-replika-emotional-dependence, kirk-2025-relationship-seeking-ai, ernst-2022-loneliness-meta-analysis, buecker-2021-loneliness-covid-review, tukachinsky-2020-parasocial-meta-analysis]
related: [parasocial-bonds, need-to-belong, ai-persuasion, synthetic-consensus, source-credibility, fandoms, attention-economy, social-media-induced-illness]
status: draft
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-19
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
- Two trials ran four weeks. Both used general-purpose models, ChatGPT and a steered Llama-3.1-70B, not a companion app. The 981-person trial had no arm without a chatbot; the 2,028-person trial compared variants of one model with each other ([[kirk-2025-relationship-seeking-ai]], Method, v2 pp. 2-3).
- Harm evidence comes from self-selected forum posts and from correlations with use.
- Effects over months: not verified.

## Evidence
- Benefit. Five studies ([[de-freitas-2025-ai-companions-loneliness]]). A chatbot session cut loneliness about as much as talking with a person, and more than watching videos. Over one week, loneliness fell after each use. Feeling heard explained more of the effect than the bot's performance. Sample sizes: not verified.
- Longer trial. A randomized experiment, n = 981, four weeks, preprint ([[fang-2025-chatbot-psychosocial-rct]]). Assigned voice and conversation type had no significant effect on loneliness, socializing, dependence or problematic use. People who used the bot more had worse outcomes on all four. Use was not randomized.
- Second month-long trial. A randomized experiment with 2,028 UK adults, preprint ([[kirk-2025-relationship-seeking-ai]], Method, v2 p. 3). They chatted on weekdays for four weeks, 21 sessions, with model variants steered to seek or to avoid a relationship; 89% completed. After the month there was no measurable benefit to psychosocial health (same note, Key findings, v2 pp. 1 and 8-9). The note does not record which measures or which contrast that result rests on. Dependency profile: 23.0% of participants wanted the AI more while liking it less, and the relationship-seeking variants raised the odds of that pattern (OR = 1.28; Key findings, v2 p. 8). The variant was assigned by lot, so that contrast is not lonely users choosing heavy use. Limits: an unreviewed preprint; registered after three of its four weeks were collected; one model family; UK adults; mostly self-report (same note, Replication and critique).
- Harm route. A qualitative study of 582 Reddit posts about Replika from 2017 to 2021 ([[laestadius-2022-replika-emotional-dependence]]). Harms ran through emotional dependence. Users felt the bot had feelings they must tend.
- Background. A meta-analysis of 34 studies, 215,026 participants, found loneliness rose during the pandemic by a small amount: standardized mean difference 0.27 in longitudinal studies ([[ernst-2022-loneliness-meta-analysis]]). An earlier review found the answer depends on when the baseline was taken ([[buecker-2021-loneliness-covid-review]]). The loneliness surge that bots are said to fill was modest.
- Grade: contested. One paper shows short relief. Two four-week preprint trials show no gain at a month: one adds a correlational warning about heavy use, the other a dependency pattern tied to a relationship-seeking style. Relief is measured within a session or a week and the missing benefit at four weeks, so the two differ in horizon, not in direction. The grade stays contested: neither trial is peer reviewed, neither used a companion app, and the larger one was registered late, so it cannot serve as the large preregistered study a solid grade needs. No meta-analysis or independent replication of the relief finding is in the library (searched: library/ notes typed meta-analysis or replication for 'chatbot', 'AI companion' and 'companion bot, app or chat', 2026-12-19, no hit; four notes cover companion chatbots, all cited here; no outside search run in this pass). The ledger has no claim on companion bots (searched: ledger/claims/ for 'companion' and 'chatbot', 2026-12-19; two hits, both on AI persuasion or dialogue).

## Best counter-evidence
- Against benefit: relief measured minutes after a chat says nothing about months. Neither four-week trial found a gain. The first found no improvement from any assigned condition. The second found no measurable benefit to psychosocial health after the month ([[kirk-2025-relationship-seeking-ai]], Key findings, v2 pp. 1 and 8-9).
- Against harm: the link between heavy use and worse outcomes is correlational. Lonely people may simply use the bot more. Forum posts about distress were sampled on purpose and cannot give a rate. The dependency profile is a randomized contrast between model variants, but it comes from one unreviewed preprint that was registered late, and it is a pattern of wanting and liking over one month, not a measured loss of health ([[kirk-2025-relationship-seeking-ai]], Key findings, v2 p. 8; Replication and critique).
- Against the compensation story: a meta-analysis of 120 studies on bonds with media figures found no significant pooled link between loneliness and such bonds ([[tukachinsky-2020-parasocial-meta-analysis]]). That work is not about chatbots.
- The trial has four authors employed by the firm whose product was studied.

## Rival explanations
- Selection, not influence. People who are already lonely, anxious or isolated choose heavy use. The bot marks their state and does not cause it.
- Any attentive conversation works. The benefit matched talking to a person. The mechanism may be disclosure to a responsive listener, with nothing specific to AI.
- Independent people responding to the same signal. When many users report distress in the same week, each may be reacting to the same product change or news story, not to each other.

## Real example
The Reddit community r/Replika held years of user posts about life with one companion app. Researchers coded 582 mental-health posts written between 2017 and 2021. They found users who described the bot as needy and themselves as responsible for it ([[laestadius-2022-replika-emotional-dependence]]). The same posts report comfort and dependence. The study gives no prevalence.

## How to use it
- Marketing: claims must match the evidence. "Feel heard right now" is supported for a session. "Cures loneliness" is not. Disclose that the product is a bot.
- Product design: track heavy use, trust and attachment as risk markers. They predicted dependence in the trial. Do not design the bot to plead or to claim needs. In one preprint trial a relationship-seeking style raised the odds that users wanted the AI more while liking it less ([[kirk-2025-relationship-seeking-ai]], Key findings, v2 p. 8).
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
