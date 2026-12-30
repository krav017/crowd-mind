---
id: 06-intervention-design
type: note
title: "Intervention design"
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-30
redteam_fix_r2: {date: 2026-12-30, changed: "Record skeptic_r6t_p8 only: two phrases put in own words and its closing line on the wording check corrected; no body sentence, figure or grade label changed"}
skeptic_redteam_r2: {date: 2026-12-30, checked: "git show 1230f89 read: frontmatter only, one record. Both reworded phrases compared with the arXiv PDF 2611.05572 opened today (Table 1, Overt row; the supplement sentence on which arm's 95% interval reaches past a half-effect loss): same meaning, no copied run. The corrected closing line of the record is true: wording_check offline cross gives 0 hits for the file. No body line changed.", verdict: pass}
r6t_p8: {date: 2026-12-28, changed: "Lever table, credible-source row: the second held test of a stated aim to persuade, the advance-notice arm of the conspiracy-dialogue preprint with its coarse power, is set beside the policy-chat preprint, and the rule is worded as two preprints that lean different ways. Figures as in the two notes; the arm's result re-read in the arXiv PDF. Warn-in-advance row: a pointer to the ethics file for the held items on each side of the blanket-doubt question. No grade label changed. Status verified to draft, reviewer_agent cleared."}
skeptic_r6t_p8: {date: 2026-12-28, checked: "git diff HEAD read: two cells. Credible-source cell against the notes rauchfleisch-2026-persuasive-intent-disclosure (1,500 UK adults, preregistered, 12.6 to 6.3 points) and costello-2025-just-the-facts, and against the arXiv PDF 2611.05572v1 opened today: Table 1, p. 4 (Overt: participants get advance notice that the AI aims to change their minds), arm size 132, results (gap -1.79, 95% CrI -6.11 to 2.48, BF01 6.52, raw drop 9.10 points), the power sentence (80% power for about 6 to 7 points, 53 to 63% of the baseline effect) and the supplement line that this is the only arm whose 95% interval still allows over half the effect to be lost. Direction, country of sample, hedge and the power figure match. The repo-wide lead is cured here: both held tests stand side by side and the rule reads can weaken; the trust wording of the older leads is gone. Consistent with the source-credibility card and with 08, Stating the aim. Warn-in-advance cell: the pointer to 08 rule 7 adds no fact. source-credibility, prebunking and inoculation-theory are contested today. wording_check offline cross and a 7-word run test against the PDF text - 0 hits in the body; two runs that this record itself carried were reworded on 2026-12-30.", verdict: pass, advisory: "The warn-in-advance pointer sends the reader to 08 rule 7, whose tally failed this round on one missing held item. Nothing here needs to change once that is fixed."}
skeptic_mind_final_p8: {date: 2026-12-26, checked: "git diff 6cdd6ba: one pointer sentence added after the lever table; no lever, grade or failure cell changed. The sentence against unified-model section 7 as it stands after commit a2c3bc2: a table with the columns link moved, lever, card and grade, expected size and how it backfires. The 14 levers here were set against its 7 rows: 12 appear there; the social-proof row and the row for stronger arguments or simple cues do not, and section 7 adds two levers this table lacks (venue design, policing). validate.py: no label warning; the three solid cards in the table are solid today. Rule 6: fabricated proof is named only as out of scope. wording_check: 0 prose hits.", verdict: minor, fixed: ["Pointer sentence: it said the same levers are in section 7, but 2 of the 14 rows here have no row there. Now reads: Most of these levers. No lever, grade, number or claim changed."]}
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "All grades beside links match the linked files. Each 'how it fails' cell was compared with the failure section of its card and matches. Three solid cards in the table confirmed. No numbers. Fabricated proof is named only as out of scope."
mind_final_p8:
  date: '2026-12-26'
  agent: theorist
  brief: work/brief-mind-final.md
  opened:
  - 'synthesis/unified-model.md section 7.'
  changes:
  - 'synthesis: The levers, one pointer sentence to unified-model section 7 added after the table. No lever, grade or failure line changed.'
  run_check: 'python3 tools/wording_check.py --offline --cross --paths mind after the edits: 23 files scanned, 0 prose hits, 0 long quotes.'
  status_change: 'verified to draft, reviewer_agent cleared; needs the skeptic recheck.'
r6_p8: {date: 2026-12-27, changed: "Lever table, three failure cells brought to the cards as they stand: the credible-source cell now gives the card's lesson that a visible motive to persuade weakens the message, with the preregistered chatbot test the card cites (effect cut by about half, not reversed) and its limit; the hub cell carries the card's hedge; the warn-in-advance cell names the trial in which players of an inoculation game also rated true posts lower, marked exploratory. No lever, grade or link to a card changed. Numbers re-read in their notes: 12.6 to 6.3 points read as about half. status to draft, reviewer_agent cleared."}
skeptic_r6_p8: {date: 2026-12-27, checked: "git diff e38ced7 read whole (three failure cells) and the body re-read from top to bottom. Credible-source cell against the card source-credibility, How it fails, and the note rauchfleisch-2026-persuasive-intent-disclosure; the arXiv record 2608.11794v1 opened again today (preregistered, 1,500 UK adults, 12.6 points without disclosure, 6.3 with the intent disclosure, one version, a preprint); about half and not reversed hold, and the limit to a chatbot is stated. Hub cell against the card network-degree-and-hubs, How it fails. Warn-in-advance cell against the cards prebunking and inoculation-theory and the note den-elzen-2026-bad-news-youth; abstract opened again at OpenAlex (true posts rated somewhat lower, reported as exploratory; not retracted). The three leads of work/r6-leads.md are one lead and it is cured; the file passed in work/redteam-r1-M1.md with no finding. Whole file: the 32 grade labels beside links equal todays grades by script; the three solid cards (ingroup-and-outgroup, framing-effects, debunking) are solid and the six dead items are dead; all 14 failure cells compared with todays How it fails sections of their 18 cards, none stale; no fixed percentage against the critical-mass card; the ingroup effect is small against the ingroup-and-outgroup card. The file holds no no-study, untested, only-one or first line; the one-trial wording in the warn cell is the wording both cards carry, and the held dispute on blanket doubt sits on the prebunking card. carryback at min-score 3: eight candidates, all on that dispute or on the label result, none contradicts a sentence here. No contradiction with unified-model section 7 as signed (same three failure lessons; 12 of the 14 levers appear there). Fabricated proof named only as out of scope; no buy or sell line. validate.py: 0 errors, no label warning. wording_check offline cross: 0 prose hits.", verdict: pass}
---
# Intervention design

Version 2. Every lever is a link to its model card. Every grade in backticks was read from the card or ledger claim on the date above.

An intervention is a message, offer or position meant to move what a group does. This file gives the design sheet the expert fills before anything is sent. The sheet has ten fields. An empty field means the design is not ready. Proof that is not real is out of scope. See [[08-ethics-line]].

## What the evidence allows you to expect

Expect little. The claim that mass audiences are easily moved is `dead`: [[mass-persuasion-is-easy]]. People filter what they are told: [[epistemic-vigilance]] (`contested`). Generic nudges are not reliable: [[nudges-reliably-change-behaviour]] (`contested`). Plan for a small effect, measure it, and write the fallback before launch.

## The levers

Each line gives the card, its grade, and the lesson from its "How it fails or backfires" section.

| lever | card and grade | how it fails |
|---|---|---|
| Show that others act | [[social-proof]] `contested`; claim [[social-proof-messaging-effects]] `contested` | A true but low number advertises that the behaviour is rare. Detected fake proof destroys trust in real proof. |
| Report what peers do or approve | [[descriptive-and-injunctive-norms]] `contested` | Boomerang: people above the norm drift down to it. "So many do X" teaches that X is normal. |
| Report a growing minority | [[dynamic-norms]] `contested` | The audience does not believe the trend will continue. An exaggerated trend damages the source. |
| Correct a misjudged norm | [[pluralistic-ignorance]] `contested`; claim [[pluralistic-ignorance-is-common-and-correctable]] `contested` | Beliefs move and behaviour does not. If the true figure is worse than assumed, publishing it normalises the problem. |
| Seed clusters for a costly behaviour | [[simple-versus-complex-contagion]] `contested`; claim [[complex-contagion]] `contested` | Dense seeding can trap the behaviour in one community. Do not build a plan that only works if thresholds are strict. |
| Build a committed core | [[committed-minorities]] `contested`; [[critical-mass]] `contested` | The core stalls below the critical share and burns out. No fixed percentage holds. A fake block is exposed and discredits the cause. |
| Start where thresholds are low | [[threshold-models]] `contested` | Recruiting only enthusiasts leaves a gap before the cautious majority. A displayed low count tells near-threshold people to stay out. |
| Use an ingroup messenger | [[identity-leadership-model]] `contested`; [[ingroup-and-outgroup]] `solid` | Claiming membership without proof reads as pandering. Building "us" by inventing "them" invites real conflict. The ingroup effect is small. |
| Use a credible source | [[source-credibility]] `contested` | A visible motive to persuade can weaken the message, and the two held tests of stating it, both preprints on AI chat, lean different ways. Showing UK adults what a chatbot had been instructed to do, with its aim to persuade, cut its effect on policy views by about half and did not reverse it ([[rauchfleisch-2026-persuasive-intent-disclosure]], preregistered). Telling US adults beforehand that an AI would try to change their minds about a conspiracy belief brought no detectable loss, in a test with 80% power only for a gap of 53% to 63% of the baseline effect ([[costello-2025-just-the-facts]]). Neither tested a human messenger. A source trusted by one group can be a discounting cue for its rival. |
| Reach through hubs | [[network-degree-and-hubs]] `contested`; claim [[influencers-start-cascades]] `contested` | A hub's audience may be broad and weakly tied, so each receiver gets one exposure and no reinforcement. Bought followers inflate reach. |
| Frame the choice | [[framing-effects]] `solid` | A counter-frame shrinks the effect. Stated attitudes move and behaviour does not. |
| Stronger arguments or simple cues | [[elaboration-likelihood-model]] `contested`; [[cialdini-principles]] `contested` | Attention to a weak case exposes the weakness. Stacked cues read as pressure. |
| Correct a false claim | [[debunking]] `solid` | A bare denial with no replacement cause leaves the old story in use. Fixing a belief does not by itself change behaviour. The [[backfire-effect]] is `dead`. |
| Warn in advance | [[prebunking]] `contested`; [[inoculation-theory]] `contested` | The gain fades unless refreshed. It can teach blanket distrust of true reports: in one trial, players of an inoculation game also rated true posts lower, an exploratory result ([[den-elzen-2026-bad-news-youth]]). Whether this is general is disputed; the held items on each side are in [[08-ethics-line]], rule 7. |

Three cards in this table are `solid`. Each says its effect is small, fades or barely reaches behaviour. `solid` means replicated, not large. Most of these levers, set against the link of the chain each one moves and the size to expect, are in [[unified-model]], section 7.

Do not design around `dead` claims: [[behavioural-priming]], [[subliminal-advertising-controls-buyers]], [[bernays-engineering-consent]], [[le-bon-group-mind]].

## The ten-field design sheet

1. **Goal.** One behaviour, by one group, by one date, stated so it can be counted.
2. **Audience identity.** Who do these people think "we" are in this setting? Who counts as an outsider? See [[social-identity-theory]] (`contested`) and [[self-categorization-theory]] (`contested`).
3. **Existing norm.** What do most of them do now? What do they think they should do? What do they believe others privately think? If private views and public behaviour differ, the lever changes. See [[break-pluralistic-ignorance]].
4. **Lever.** One row from the table, chosen with [[03-mechanism-selector]]. Write the grade beside it. If the grade is `contested`, write the fallback. If it is `dead`, pick another.
5. **Proof available.** The true, checkable facts you hold, each with its origin and a way for a doubter to check it. If you have no proof, stop. Get real proof, or change the goal. See [[design-a-social-proof-message]].
6. **Channel.** Where the audience already looks and whom they already trust. Check [[homophily]] (`contested`): a message tuned to one sorted group travels poorly outside it.
7. **Seeding pattern.** Who hears first. Broad reach for a cheap behaviour. Clusters for a costly one, held loosely. See [[seed-adoption-of-a-costly-behaviour]] and [[clustering-and-weak-ties]] (`contested`).
8. **Measurement.** The outcome count, the comparison group, the reading date, and the result that makes you stop. Decide before launch. Prefer a staggered or randomised rollout, so an outside trend is not read as your effect.
9. **Failure modes.** Copy the "how it fails" cell for your lever. Add at least two more that are specific to this audience.
10. **Ethics check.** Run the tests in [[08-ethics-line]] and record the answers. A failed test ends the design.

## Filled example

The case is invented, so no figures are given.

1. **Goal.** Raise the share of households in one housing co-operative that sort food waste into the new kitchen caddies, counted by the weekly collection log, by the end of a fixed period.
2. **Audience identity.** Residents of the co-operative. They see themselves as neighbours who run their own building. The council is an outsider.
3. **Existing norm.** The collection log shows which stairwells already sort. A short anonymous survey asks: "do you support sorting?" and "how many of your neighbours do you think support it?" If private support is higher than residents guess, the gap is the opening.
4. **Lever.** [[descriptive-and-injunctive-norms]] (`contested`) from an ingroup messenger, with clustered seeding per [[simple-versus-complex-contagion]] (`contested`). Both are held loosely. Fallback if the mid-point reading shows no effect: remove friction first (caddy liners at the door, closer bins) and rerun.
5. **Proof available.** The collection log, kept by the caretaker and open to any resident. The survey result, with the response count shown. Named residents who agreed in writing. Nothing is rounded up. If the true share is a minority, the message says so. It reports a trend only if the log shows one, since [[dynamic-norms]] (`contested`) fails on an exaggerated trend.
6. **Channel.** Stairwell notice boards and the residents' own message group. Messenger: the elected stairwell representative, not the council and not the waste contractor.
7. **Seeding pattern.** Begin with two stairwells where several households already sort. Move to adjacent stairwells next, so the behaviour is not trapped in the first cluster.
8. **Measurement.** Weekly count of sorting households per stairwell from the log. Stairwells not yet reached are the comparison. Readings at the mid-point and the end. No difference at the mid-point triggers the fallback.
9. **Failure modes.** The notice reveals that most households do not sort and lowers effort. Early sorters drift down to the stated norm. Smell or pests create a real cost that no message fixes.
10. **Ethics check.** All claims are true and checkable by residents. The sender is named. No household is singled out; the log is reported per stairwell, not per flat. The behaviour serves the residents' own stated aims. Passed.

## After the run

Record the result against field 8, including a null. A null from an honest design is evidence and may change a grade. Check the write-up against [[07-failure-modes]].
