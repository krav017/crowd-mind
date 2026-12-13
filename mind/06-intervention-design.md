---
id: 06-intervention-design
type: note
title: "Intervention design"
status: draft
author_agent: theorist
reviewer_agent:
last_checked: 2026-12-13
---
# Intervention design

Version 1. Rewritten at later gates when cards and cases exist.

An intervention is a message, offer or position meant to move what a group does. This file gives the design sheet the expert fills before anything is sent. The sheet has ten fields. An empty field means the design is not ready.

The sheet stops two errors: picking a lever because it is famous, and using proof that is not real. The second is out of scope. See [[08-ethics-line]].

## What the evidence allows you to expect

- Social-proof messages do shift behaviour in the field, but effects are usually small and some famous results did not hold everywhere (`contested`). Plan for a small effect and measure it.
- Costly or risky behaviours spread when a person sees several contacts adopt, so clustered seeding beats scattered seeding (`solid`).
- A committed minority can flip a convention in controlled experiments. Whether this carries over to the field is open (`contested` outside the lab).
- People act on the norms of a group they identify with. A message from an outgroup source can be ignored or reversed (`solid` for the identity basis of crowd behaviour).
- Generic nudges are not reliable. A large meta-analysis found effects and a re-analysis found none after correcting for publication bias (`contested`).
- Behavioural priming and subliminal persuasion are `dead`. Do not design around them.

## The ten-field design sheet

1. **Goal.** One behaviour, by one group, by one date, stated so it can be counted. "More engagement" is not a goal.
2. **Audience identity.** Who do these people think "we" are in this setting? Which group's opinion do they care about? Who counts as one of them, and who is an outsider?
3. **Existing norm.** What do most of them do now (the descriptive norm)? What do they think they should do (the injunctive norm)? What do they believe others privately think? If private views and public behaviour differ, the problem may be pluralistic ignorance, and the lever changes. See [[break-pluralistic-ignorance]].
4. **Lever.** The one mechanism you rely on, chosen with [[03-mechanism-selector]]. Write its evidence grade beside it. If the grade is `contested`, say what you will do if it does not work. If it is `dead`, pick another.
5. **Proof available.** The true, checkable facts you hold: counts, records, named people who consented, independent audits. Write where each fact comes from and how a doubter could check it. If you have no proof, stop here. Go and get real proof, or change the goal.
6. **Channel.** Where the audience already looks and whom they already trust. The messenger should be an ingroup member where possible.
7. **Seeding pattern.** Who hears first. For a cheap, low-risk behaviour, broad reach can work. For a costly behaviour, seed clusters, so that each person sees several adopters. See [[seed-adoption-of-a-costly-behaviour]].
8. **Measurement.** The outcome count, the comparison group, the date of the reading, and the result that would make you stop. Decide this before launch. Prefer a staggered or randomised rollout, so an outside trend is not read as your effect.
9. **Failure modes.** How this could do nothing, and how it could backfire. Write at least three. Common ones are listed below.
10. **Ethics check.** Run the tests in [[08-ethics-line]] and record the answers. A failed test ends the design.

## Common ways interventions backfire

- **Advertising the bad norm.** "Many people still do X" tells the audience that X is normal. Lead with what the majority does right, if that is true.
- **Boomerang on the already good.** People who do better than the stated average can drift toward it. Add approval for those above the norm.
- **Wrong messenger.** An outgroup source turns the request into "what they want from us".
- **Scattered seeds.** Lone adopters of a costly behaviour get no reinforcement and quit.

## Filled example

The case is illustrative and the organisation is invented, so no figures are given. The design uses only proof the organisation would truly hold.

1. **Goal.** Raise the share of households in one housing co-operative that sort food waste into the new kitchen caddies, counted by the weekly collection log, by the end of a twelve-week period.
2. **Audience identity.** Residents of the co-operative. They elect their own board and see themselves as neighbours who run their own building. The city council is seen as an outsider.
3. **Existing norm.** The collection log shows which stairwells already sort. A short anonymous survey asks two things: "do you support sorting?" and "how many of your neighbours do you think support it?" If private support is higher than residents guess, the gap is the opening.
4. **Lever.** Descriptive norm from the ingroup, backed by clustered adoption. Grades: social-proof messages `contested`, small effects expected; reinforcement from several contacts for costly behaviours `solid`. Fallback if no effect by week six: remove friction first (caddy liners at the door, closer bins) and rerun.
5. **Proof available.** The collection log, kept by the caretaker and open to any resident. The survey result, with the response count shown. Named residents who agreed in writing to say why they sort. Nothing is rounded up. If the true share is a minority, the message says so and reports the direction of change only if the log shows one.
6. **Channel.** Stairwell notice boards and the residents' own message group. Messenger: the elected stairwell representative, not the council and not the waste contractor.
7. **Seeding pattern.** Begin with two stairwells where several households already sort. Ask those households to speak to their landing neighbours. Move to adjacent stairwells next. Do not spread single volunteers across the whole building.
8. **Measurement.** Weekly count of sorting households per stairwell from the log. The stairwells not yet reached serve as the comparison. Reading at week six and week twelve. Stop rule: no difference from comparison stairwells at week six triggers the fallback.
9. **Failure modes.** The notice reveals that most households do not sort and lowers effort. The representative is disliked in one stairwell. Early sorters feel watched and object to the log being public. Smell or pests create a real cost that no message fixes.
10. **Ethics check.** All claims are true and checkable by residents. The sender is named. No household is singled out; the log is reported per stairwell, not per flat. The behaviour serves the residents' own stated aims. Passed.

## After the run

Record the result against field 8, including a null. A null from an honest design is evidence and may change a grade. Check the write-up against [[07-failure-modes]] before telling the story of why it worked.
