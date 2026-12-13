---
id: companion-bots
type: model-card
title: Companion bots
branch: 7
grade: contested
sources: [de-freitas-2025-ai-companions-loneliness, fang-2025-chatbot-psychosocial-rct, laestadius-2022-replika-emotional-dependence, ernst-2022-loneliness-meta-analysis, buecker-2021-loneliness-covid-review, tukachinsky-2020-parasocial-meta-analysis]
related: [parasocial-bonds, need-to-belong, ai-persuasion, synthetic-consensus, source-credibility, fandoms, attention-economy, social-media-induced-illness]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-13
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
- The largest trial ran four weeks, used a general-purpose chatbot and had no arm without a chatbot.
- Harm evidence comes from self-selected forum posts and from correlations with use.
- Effects over months: not verified.

## Evidence
- Benefit. Five studies ([[de-freitas-2025-ai-companions-loneliness]]). A chatbot session cut loneliness about as much as talking with a person, and more than watching videos. Over one week, loneliness fell after each use. Feeling heard explained more of the effect than the bot's performance. Sample sizes: not verified.
- Longer trial. A randomized experiment, n = 981, four weeks, preprint ([[fang-2025-chatbot-psychosocial-rct]]). Assigned voice and conversation type had no significant effect on loneliness, socializing, dependence or problematic use. People who used the bot more had worse outcomes on all four. Use was not randomized.
- Harm route. A qualitative study of 582 Reddit posts about Replika from 2017 to 2021 ([[laestadius-2022-replika-emotional-dependence]]). Harms ran through emotional dependence. Users felt the bot had feelings they must tend.
- Background. A meta-analysis of 34 studies, 215,026 participants, found loneliness rose during the pandemic by a small amount: standardized mean difference 0.27 in longitudinal studies ([[ernst-2022-loneliness-meta-analysis]]). An earlier review found the answer depends on when the baseline was taken ([[buecker-2021-loneliness-covid-review]]). The loneliness surge that bots are said to fill was modest.
- Grade: contested. One paper shows short relief. One preprint trial shows no gain from design features and a correlational warning. No meta-analysis or independent replication exists. The ledger has no claim on companion bots yet.

## Best counter-evidence
- Against benefit: relief measured minutes after a chat says nothing about months. The four-week trial found no improvement from any assigned condition.
- Against harm: the link between heavy use and worse outcomes is correlational. Lonely people may simply use the bot more. Forum posts about distress were sampled on purpose and cannot give a rate.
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
- Product design: track heavy use, trust and attachment as risk markers. They predicted dependence in the trial. Do not design the bot to plead or to claim needs.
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
