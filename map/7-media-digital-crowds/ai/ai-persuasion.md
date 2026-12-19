---
id: ai-persuasion
type: model-card
title: AI persuasion
branch: 7
grade: contested
sources: [holbling-2025-llm-persuasion-meta-analysis, bai-2025-llm-messages-policy, salvi-2025-conversational-persuasiveness-gpt4, huang-2023-ai-persuasion-meta-analysis, hackenburg-2025-levers-political-persuasion, hackenburg-2026-ai-out-persuades-experts, hackenburg-2024-llm-microtargeting, simon-2023-misinformation-reloaded]
related: [synthetic-consensus, companion-bots, elaboration-likelihood-model, source-credibility, epistemic-vigilance, propaganda, misinformation-spread, conspiracy-belief, debunking, inoculation-theory]
status: draft
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-19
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
- Outcomes are mostly survey answers taken minutes after exposure. Among this card's sources, effects after weeks are measured once: a follow-up, not preregistered, came 5 to 10 months later and found most of the effect gone (see Evidence). Other library notes re-measure AI chats weeks or months later, none with a human persuader arm; the ledger claim [[llms-persuade-as-well-as-humans]] lists them (searched: that claim, Why this grade, whose search of 2026-12-19 covered the library notes that mention language models).
- The human benchmark is mostly untrained people.
- Participants are paid to read. In the field, people must first choose to pay attention.
- Bigger models and personal tailoring add little. Training and prompting add more.

## Evidence
- Meta-analysis of head-to-head tests: 7 studies, 17,422 participants. Model versus human difference g = 0.02, not significant. Heterogeneity was high, I-squared 75.97% ([[holbling-2025-llm-persuasion-meta-analysis]]).
- Three preregistered experiments, total N = 4,829. Model-written policy messages beat a neutral control and matched messages by lay writers ([[bai-2025-llm-messages-policy]]).
- An older meta-analysis of 121 experiments, N = 53,977, found AI sources as persuasive as human sources overall. Most of its studies predate current models ([[huang-2023-ai-persuasion-meta-analysis]]).
- Live debates, preregistered, N = 900. GPT-4 with personal data was the more persuasive side 64.4% of the time when the two sides differed ([[salvi-2025-conversational-persuasiveness-gpt4]]).
- What drives it: three experiments, N = 76,977, 19 models. Post-training raised persuasiveness by up to 51% and prompting by up to 27%, both relative gains. Scale and personalization mattered less. Accuracy fell as persuasiveness rose ([[hackenburg-2025-levers-political-persuasion]]).
- Against experts: a preprint with four experiments, 6,923 people. AI beat canvassers and champion debaters in text chat. Three experiments have formal registrations; the fourth, the donation study, has only a timestamped plan dated the day its data collection began ([[hackenburg-2026-ai-out-persuades-experts]], Method). In a follow-up that was not preregistered, 5 to 10 months later, AI's effect on attitudes fell from 12.9 to 1.9 points and the human persuaders' from 7.3 to 0.4, so AI's lead shrank from 5.7 to 1.5 points (95% interval 0.5 to 2.4) (same note, Key findings; SI 4.34, Table S64). It is not peer reviewed. All Hackenburg notes come from one lab group and count as one source.
- The ledger grades [[llms-persuade-as-well-as-humans]] as contested. This card takes the same grade. Parity with lay people is well supported. Superiority, durability and field effects are not.

## Best counter-evidence
- Field persuasion is weak in general. The ledger grades [[mass-persuasion-is-easy]] as dead. A cheap persuader that matches humans inherits small human-sized effects.
- A critique argues that cheaper supply changes little, because attention and demand limit exposure ([[simon-2023-misinformation-reloaded]]). It is a commentary with no new data.
- Tailoring on demographic and partisan traits gave no gain in one large test. In a preregistered study of 8,587 people, targeted GPT-4 messages moved attitudes 4.83 points and generic ones 6.20 points; the difference was not significant (P = 0.226) ([[hackenburg-2024-llm-microtargeting]]). In a 2024 PNAS letter exchange, both sides agreed readers barely perceived the tailoring, and the authors call the null a lower bound for current models. It is evidence against this kind of tailoring with one model and one prompt, not proof that tailoring never helps.
- The Salvi paper was corrected in 2026. The claimed gain from personal data is no longer significant.
- When the AI was held to human typing speed and message length, coached experts tied it. The edge is volume and speed, not a new skill.

## Rival explanations
- Selection, not influence. Study volunteers agree to read and reply. People who would ignore or leave the chat are not in the data.
- Demand effects. Participants may report a shift because the study seems to want one.
- Weak benchmark. Models may tie or win because untrained humans write poor arguments, not because models are strong.
- Independent people responding to the same signal. In the field, an opinion shift after an AI campaign may follow a news event that reached everyone at once.

## Real example
The 2026 preprint ran a donation study. Professional canvassers from a British fundraising company and an AI system each asked people by text to give part of their own 1-pound study bonus to Save the Children. AI beat the canvassers by 14.7 points of the bonus (95% interval 11.3 to 18.1). The abstract puts AI's effect against control at more than three times the canvassers' effect; that ratio compares effects, not money raised ([[hackenburg-2026-ai-out-persuades-experts]], Method and Key findings). The study had no formal registration. About 4.5 months later (median 139 days), with a fresh bonus, AI's effect on giving was +2.0 points (-3.3 to 7.4), no longer detectable (same note, Key findings; SI 4.34, Table S66). This is the only behavioural result for a current language model in the cited sources. The library holds other small incentivized-choice results, from two more labs; they are listed in [[frontier-generative-ai-and-synthetic-crowds]] (Suspected). It awaits peer review and replication.

## How to use it
- Marketing: a disclosed AI assistant that answers real objections with true, checkable facts can match an average human writer. Generic, well-argued copy did as well as demographically tailored copy in one large test, where readers barely noticed the tailoring.
- Sales: text chat favours the side that can supply specifics fastest. Use real product evidence only. Check every claim, because tuning for persuasion lowered accuracy in the source study.
- Trading: assume persuasive text about any asset is now cheap to produce. The volume of confident commentary carries less information about real conviction than before.
- Defence: see [[inoculation-theory]] and [[epistemic-vigilance]]. Undisclosed AI persuaders and false claims are out of scope.

## How it fails or backfires
- Optimizing for persuasion degrades truthfulness. False claims found later destroy trust.
- Effects measured after minutes may be gone in days.
- Outside a study, people can leave the chat.
- The same tool argues the other side equally well. An opponent can use it too.

## Diagnostic questions
1. Was the outcome a survey answer, or behaviour?
2. How long after exposure was it measured?
3. Who were the human persuaders: lay people or trained ones?
4. Did the audience choose to engage, or were they paid to read?
5. Was the gain from more facts, or from tailoring?
6. Were the model's claims checked for accuracy?
