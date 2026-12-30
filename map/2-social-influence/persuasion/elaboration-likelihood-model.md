---
id: elaboration-likelihood-model
type: model-card
title: Elaboration likelihood model
branch: 2
grade: contested
sources: [petty-1986-elaboration-likelihood-model, carpenter-2014-elm-argument-quality-meta, kitchen-2014-elm-review-critique, kumkale-2004-sleeper-effect-meta, wilson-1993-source-effects-meta, kalla-2020-exclusionary-attitudes, martin-2003-source-status-processing]
related: [source-credibility, cialdini-principles, inoculation-theory, dual-process-thinking, heuristics-and-biases, epistemic-vigilance, framing-effects, attention-economy, ai-persuasion, social-proof]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-30
redteam_fix_r2: {date: 2026-12-30, changed: "Best counter-evidence, argument-quality bullet: the 2014 critique credited only with what its abstract says; the circularity point marked as the library's own reading"}
skeptic_redteam_r2: {date: 2026-12-30, checked: "argument-quality bullet against the Kitchen and Carpenter notes: the critique asks for a clearer definition, the circularity point is the library's reading: match; line on an outcome-independent measure carries no citation and stands", verdict: pass}
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7, every changed sentence, against the martin-2003 note (Method, both experiments, Replication and critique); carpenter-2014, kitchen-2014 and petty-1986 notes re-read. Thin line tried by grep: elaboration likelihood or argument quality occurs in eight notes, none a preregistered test of the interaction, so the line is true of the library. Outside the library such tests exist: Many Labs 3 failed to replicate the 1983 result and a nine-site follow-up (Ebersole and colleagues 2017, doi 10.1016/j.jesp.2016.12.005, 1,219 people) found the interaction much smaller. Notes are owed; then the line and the counter-evidence need a rewrite. Candidates chen-2026, kalla-2018 and wood-1994 do not test the Claim. Grade contested; no ledger claim covers the model.", verdict: pass}
skeptic_recheck_p8: {date: 2026-12-26, checked: "git diff ebc3b01: one clause changed (Evidence, outside meta-analysis bullet, after the colon). Compared with the Method and Key findings of the carpenter-2014-elm-argument-quality-meta note (verified): 134 cases unchanged; on the whole the pooled results fit the predicted interaction; no pooled effect size in the abstract. The hedge (mostly, for on the whole), the caveat and the link are kept. Grade labels: no mislabelled link. wording_check --offline --cross --paths: 0 prose hits in this file.", verdict: pass}
glossary:
  elaboration: The amount of thought a person gives to the arguments in a message.
  central route: Persuasion by weighing the arguments.
  peripheral route: Persuasion by simple cues such as the source, the length or the number of others who agree.
  argument quality: How convincing a set of arguments is, usually fixed by pretesting on a similar audience.
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "All six cited notes are verified: true and status: verified after this batch."
    - "Abstracts re-fetched: Carpenter 2014 (OpenAlex) and Kitchen 2014 (Crossref). k = 134, 9%, 230 canvassers, 6,869 voters, 7 locations and d = 0.08 trace to verified notes."
    - "Grade contested holds: one independent meta-analysis with no pooled size, founding text unread, conceptual objections open. The card says the durability prediction and the unimodel rival are unverified."
    - "Ten sections, four rivals, five diagnostic questions. The doorstep example reads its own fit and misfit fairly."
theorist_fix_p8:
  date: '2026-12-26'
  agent: theorist
  triage:
  - 'work/cross-triage-rest.md (item R5, copied wording): elaboration-likelihood-model, 1 row (reword)'
  opened:
  - 'Note carpenter-2014-elm-argument-quality-meta read (Method; Key findings): on the whole the pooled results fit the prediction; no pooled effect size.'
  changes:
  - 'Evidence, outside meta-analysis bullet: the clause after the colon reworded in my own words. Meaning, numbers, names, hedges and links unchanged.'
  run_check: 'python3 tools/wording_check.py --offline --cross on this file after the edit: no prose hit on a changed line.'
  status_change: 'verified to draft, reviewer_agent cleared; needs the skeptic recheck.'
carryback_p8: {date: 2026-12-26, added: [martin-2003-source-status-processing], thin_lines_changed: 1}
---
## Claim
How much a person thinks about a message decides what persuades them: under high thought the quality of the arguments matters most, and under low thought simple cues matter most.

## Mechanism
1. A message arrives. The person has some level of motivation and ability to think about it. Relevance, time, knowledge and distraction set that level.
2. High motivation and ability: the person weighs the arguments. Strong arguments persuade. Weak ones fail or backfire. This is the central route.
3. Low motivation or ability: the person relies on cues such as an expert source, a confident tone or a large number of endorsers. This is the peripheral route.
4. The model says the two routes are ends of one continuum, not two boxes.
5. The model predicts that central-route change lasts longer. That prediction was not verified for this card.

## Boundary conditions
- The key test is an interaction: the gap between strong and weak arguments should widen as thought increases.
- The model needs a measure of argument quality that is independent of the outcome. It usually lacks one.
- It was built on single messages in the laboratory. Its fit to repeated, multi-channel media is questioned. [[kitchen-2014-elm-review-critique]]
- Who the source is can set the level of thought, not only act as a cue. In two laboratory experiments from one lab, argument quality mattered only when a minority was the source; when the message argued for an outcome that would hurt the recipient, only the majority source drew careful processing. Not preregistered, and its note found no independent replication. [[martin-2003-source-status-processing]]
- It says which input matters, not how large the effect is. See [[mass-persuasion-is-easy]], graded dead.

## Evidence
- Founding statement: a long theory chapter that organises the authors' own earlier experiments into two routes and reviews variables that raise or lower elaboration. The full text was not read. [[petty-1986-elaboration-likelihood-model]]
- Meta-analysis by an author outside the founding lab, 134 cases that crossed argument quality with a processing manipulation: the results mostly fit the predicted interaction. The abstract gives no pooled effect size. [[carpenter-2014-elm-argument-quality-meta]]
- Converging pattern from another literature: a discounted message gains force over time mainly when recipients had the ability or motivation to think about it. [[kumkale-2004-sleeper-effect-meta]]
- Cue side: source manipulations explained 9% of variance on average, in studies with significant results only. [[wilson-1993-source-effects-meta]] See [[source-credibility]].

Grade: contested. One independent meta-analysis supports the core interaction. The founding text was not read, the pooled size is unknown, and the conceptual objections below are unanswered. No ledger claim covers the model.

## Best counter-evidence
- In the same meta-analysis, effects were smaller in pre-post designs than in post-test-only designs. The standard design may overstate the interaction. [[carpenter-2014-elm-argument-quality-meta]]
- The strength of the processing manipulation, by the studies' own checks, did not track the size of the effect. A causal account predicts that a stronger push toward thought gives a bigger gap. [[carpenter-2014-elm-argument-quality-meta]]
- Argument quality needs a clearer definition, according to a 2014 critique read in abstract only. [[kitchen-2014-elm-review-critique]] One form of the problem is circularity: an argument counts as strong because a pretest showed that it persuades. That point is the library's own reading, set out in the note [[carpenter-2014-elm-argument-quality-meta]], and was not read in the critique.
- The model describes more than it predicts. What moves a person along the continuum is not specified, and people may use both routes at once. [[kitchen-2014-elm-review-critique]]
- No large preregistered test of the interaction is in the library (searched 2026-12-26: library for elaboration likelihood and argument quality; eight notes, none a preregistered test of the interaction).

## Rival explanations
- One process, not two. Sources and arguments are both evidence. People weigh whatever evidence is easy to use at the level of effort they give. No verified note for this rival is in the library.
- Independent people responding to the same signal. Strong arguments contain better information. Thoughtful people respond to it. No special route is needed.
- Selection, not influence. People who choose to attend closely to a message are those who already care and often already lean its way.
- Prior beliefs. People accept what fits what they hold and reject what does not, at any level of thought. See [[epistemic-vigilance]].

## Real example
In three preregistered field experiments, 230 canvassers talked with 6,869 voters in 7 United States locations about immigration and transgender rights. A doorstep conversation is a high-thought setting. Conversations that gave arguments only had no effect on exclusionary immigration attitudes. Conversations that added a non-judgemental exchange of personal stories reduced them for at least four months, at d = 0.08. Durable change came from active engagement, which fits the model. Arguments alone did nothing under high thought, which strains it. [[kalla-2020-exclusionary-attitudes]]

## How to use it
- Marketing and sales: first estimate how much thought the audience will give. For a costly, relevant purchase, lead with checkable arguments and expect weak ones to hurt. In a low-attention setting, a true cue such as a real credential does more than a long argument.
- Trading: retail attention to most assets is low, so cues such as a famous name or a round number carry weight they would not carry with an analyst. See [[narrative-economics]] and [[finfluencers]].

## How it fails or backfires
- Raising attention to a weak case exposes the weakness.
- A cue that draws scrutiny, such as an obviously paid endorser, becomes an argument against the message.
- Used after the fact, the model explains any result.

## Diagnostic questions
1. How relevant is the issue to this audience, and how much time and knowledge do they have?
2. Was argument quality set before the outcome was known, or inferred from it?
3. If the cue were removed, would the message still move this audience?
4. If the arguments were weakened, would the outcome change?
5. Did the effect last and reach behaviour, or was it measured once, at exposure?
