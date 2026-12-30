---
id: obedience-to-authority
type: model-card
title: Obedience to authority (Milgram)
branch: 2
grade: contested
sources: [milgram-1963-behavioral-study, milgram-1974-obedience, haslam-2014-meta-milgram, burger-2009-replicating-milgram, dolinski-2017-electric-shock-2015, perry-2019-credibility-incredulity, packer-2008-systematic-disobedience, caspar-2016-coercion-agency, haslam-2014-nothing-by-mere-authority, hollander-2017-normalizing-trust]
related: [engaged-followership, identity-leadership-model, source-credibility, cialdini-principles, normative-conformity, informational-conformity, what-died-and-why]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-30
redteam_fix_r2: {date: 2026-12-30, changed: "Boundary conditions, first bullet: the direction of each of the eight predictors given from the note's full-text reading, with the unstable legitimacy result and the confounding limit; grade untouched"}
skeptic_redteam_r2: {date: 2026-12-30, checked: "all eight predictors and their directions, the legitimacy caution and the confounding limit against the haslam-2014-meta-milgram note: match. The Markets line is worded as the model's prediction and stands; its thin support on legitimacy is reported to the orchestrator", verdict: pass}
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7, every changed sentence, against the haslam-2014-nothing-by-mere-authority, hollander-2017 and caspar-2016 notes; abstracts of Hollander, Haslam 2014 (josi.12072), Perry, Packer and Goetz 2023 opened. Thin line on full voltage tried by grep: four notes, all on Milgram's own records. Suzuki 2019 and Goetz 2023 have no note, as the card says. Candidates haslam-2012 and reicher-2012 state the rival account, which the card carries through haslam-2014 and the link to engaged-followership. Grade contested, level with claim automatic-obedience.", fix: "Hollander bullet: mostly changed to often (the abstract says often), and the remark on the agentic state separated from the authors' own reading, which concerns identification with science only.", verdict: minor}
skeptic_recheck_p8: {date: 2026-12-26, checked: "git diff ebc3b01: Boundary conditions first bullet reworded (the eight predictors) and Evidence, Haslam bullet changed from meta-analysis to pooled reanalysis. Compared with the Method, Key findings and Replication and critique of the haslam-2014-meta-milgram note (verified; evidence_type primary-study; group milgram-yale-data): 21 conditions, N = 740, 43.6% unchanged; eight factors, three on the experimenter, one on peer pressure to disobey, three on the teacher and learner relation, one on distance from the experimenter; the abstract gives no direction or size; a pooled reanalysis of one laboratory's records and not independent of the original. The grade paragraph does not count it as a leg: one original and two independent partial replications, grade contested, level with ledger claim automatic-obedience. Grade labels: no mislabelled link. wording_check --offline --cross --paths: 0 prose hits in this file.", verdict: pass}
theorist_fix_p8:
  date: '2026-12-26'
  agent: theorist
  triage:
  - 'work/fix-skeptic-ledger-handoffs.md, For the theorist, other card lines: the Haslam 2014 synthesis was called a meta-analysis'
  - 'work/wording-cross-report.md: line 41, 7-token run shared with the Haslam abstract'
  opened:
  - 'Note haslam-2014-meta-milgram read (Method: a pooled reanalysis of one laboratory''s series, not a meta-analysis of independent studies; evidence_type primary-study; group milgram-yale-data). No page outside the repository opened; no number changed.'
  - 'python3 tools/twins.py --slug haslam-2014-meta-milgram: no other file in map, mind, exams or frontier calls it a meta-analysis.'
  changes:
  - 'Evidence, Haslam bullet: "meta-analysis" replaced by "pooled reanalysis", with the note''s reason. 21 conditions, N = 740 and 43.6% unchanged.'
  - 'Boundary conditions, first bullet: the list of predictors reworded (same eight factors, grouped as in the note).'
  status_change: 'verified to draft, reviewer_agent cleared; needs the skeptic recheck.'
glossary:
  agentic state: Milgram's proposed mental state in which a person sees himself as the tool of an authority and hands over responsibility.
  prod: One of four scripted lines the experimenter used when a participant hesitated.
  sense of agency: The felt experience of being the author of one's own action and its result.
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "softened two universal statements about full-voltage replication that no opened source supports"
    - "added the limit on the Caspar agency measure recorded in its source note"
    - "red-team 2026-12-13: abstracts of Burger, Dolinski, Haslam (Nick), Packer and Perry re-fetched on OpenAlex; all numbers match. One loose sentence fixed: only the Dolinski abstract says ethics prevent a full replication; Burger's says the cut-off protects participants"
carryback_p8: {date: 2026-12-26, added: [haslam-2014-nothing-by-mere-authority, hollander-2017-normalizing-trust], thin_lines_changed: 1}
---
## Claim
Many ordinary adults will carry out a harmful instruction from a legitimate-looking authority in a structured setting, but the rate depends heavily on the situation and the classic explanation, automatic obedience in an agentic state, is not established.

## Mechanism
Milgram's account, described as history. The behaviour is supported; steps 4 and 5 are not.

1. A person enters a setting run by an authority that looks legitimate: a scientist, a laboratory, a stated purpose.
2. The person accepts the authority's definition of the task and takes a role inside it.
3. Demands rise in small steps. In the Yale procedure the shocks rose in 15-volt steps to 450 volts.
4. The person shifts into the agentic state: he sees himself as an instrument and assigns responsibility to the authority.
5. Strain builds as the victim protests. The person keeps going, because stopping means openly defying the authority.
6. Some people exit, mostly at one identifiable moment.

See [[engaged-followership]] for the main rival.

## Boundary conditions
- The pooled analysis in [[haslam-2014-meta-milgram]] found eight features of the set-up that predict going to the maximum. Obedience was lower with a non-directive experimenter, with inconsistent experimenters, under group pressure to disobey, when the experimenter left during the session, when teacher and learner were friends or relatives, and when they were physically closer. It was higher when the teacher only read the words and someone else gave the shock. Legitimacy ran against expectation: obedience was higher where a peer held the authority role, but the simple comparison shows no difference, and the authors say the result may be unreliable. The conditions were small and not randomly assigned across the series, so the factors are confounded with one another.
- Rates across conditions ran from none to nearly all ([[milgram-1974-obedience]]).
- The modern replications cited here stop at 150 volts. Behaviour above that point is inferred from the 1960s data.
- The task is short, novel and staged. Transfer to state violence is an inference that several authors reject.

## Evidence
- [[milgram-1963-behavioral-study]]: one condition, deception, no control group. 26 of 40 participants pressed the highest switch.
- [[milgram-1974-obedience]]: the book reporting the full series, known here through secondary summaries.
- [[haslam-2014-meta-milgram]]: pooled reanalysis of 21 Milgram conditions, N = 740. Across them 43.6% reached the maximum. It reuses one laboratory's records, so it is not a meta-analysis of independent studies and adds no independent leg.
- [[burger-2009-replicating-milgram]]: partial replication in 2006 with 70 adults, stopped at 150 volts. Rates of continuing were only slightly below Milgram's.
- [[dolinski-2017-electric-shock-2015]]: a second, independent partial replication with the same cut-off. Compliance was about as high as in the originals. The abstract gives no counts.
- [[caspar-2016-coercion-agency]]: two experiments without deception. People ordered to harm a partner judged the gap between act and result as longer than under free choice, a marker of weaker felt agency. Partial support for a responsibility shift. Sample size not verified. The note records a critique of the timing measure and one study by an independent team where compliant people reported more responsibility, not less; neither has a note of its own.

Grade: contested. The behaviour has one original and two independent partial replications. The mechanism has no direct confirmation. The ledger claim [[automatic-obedience]] is contested, and a card may not out-grade the ledger.

## Best counter-evidence
- [[perry-2019-credibility-incredulity]]: archival reanalysis. In 18 of 23 variations, participants who fully believed the shocks were real gave lower shocks than doubters. Some counted obedience was people playing along. Limit: belief was reported afterwards, so the direction of cause is open.
- [[packer-2008-systematic-disobedience]]: in all eight studies examined, refusal was most likely at 150 volts, where the learner first asks to be released. Refusal did not track the learner's rising pain. That looks like a judgment, not a reflex.
- [[haslam-2014-nothing-by-mere-authority]]: an experiment in a milder analogue task by the rival model's own team. Continuing rose the more a prod appealed to science and fell the more it was an order. If orders as such reduce compliance, obedience is the wrong name for the behaviour. One research group, one analogue task.
- [[hollander-2017-normalizing-trust]]: an independent team analysed 91 interviews recorded right after Milgram's sessions. Obedient participants often described the situation as harmless and said they trusted the experimenter. The authors read this as evidence against identification with science; it gives no direct support to an agentic state either. Limit: spoken accounts can hide motives.
- The pooled rate is below one half. The famous 65% describes one condition.
- No full-voltage replication under current ethics rules is in the library (searched 2026-12-26: library for full voltage and 450 volts; four notes, all on Milgram's own records). The Dolinski abstract says ethical considerations prevent one. Burger stopped at 150 volts to protect participants.

## Rival explanations
- **Engaged followership.** People continue because they identify with the scientific cause, not because they are ordered. See [[engaged-followership]].
- **Disbelief and trust.** Participants doubt the harm is real or trust that the experimenter will not allow injury ([[perry-2019-credibility-incredulity]], [[hollander-2017-normalizing-trust]]).
- **Independent people responding to the same signal.** Each participant, alone, reads the same cues: a university, a calm scientist, a consenting volunteer. Similar behaviour then needs no obedience state. Compare [[informational-conformity]].
- **Selection, not influence.** Participants volunteered for a university study. Such people may be more cooperative with researchers than the general public.

## Real example
Burger's 2006 study is the cleanest documented case. Seventy adults took the teacher role. The procedure stopped at 150 volts. Rates of continuing to that point were a little below those of the early 1960s ([[burger-2009-replicating-milgram]]). It confirms the behaviour 45 years later, not its cause.

## How to use it
- **Analysis.** A high compliance rate is a property of the set-up, not the people. Score the situation on the pooled-analysis features.
- **Marketing and sales.** Real expertise and real credentials raise acceptance of a recommendation; see [[source-credibility]] and [[cialdini-principles]]. Use only true credentials.
- **Markets.** The model predicts that following of an official or expert voice weakens when that voice looks inconsistent or its legitimacy is questioned. This is a tendency, not a signal to act on.
- **Defence.** Build a named right to refuse into any chain of instructions.

## How it fails or backfires
- Bare orders may lower compliance; the evidence is on [[engaged-followership]].
- A victim's clear withdrawal of consent triggers exits.
- Peer pressure to disobey predicted outcomes in the pooled data, yet in Burger's study seeing one person refuse did not reduce compliance.
- Citing Milgram as proof of blind obedience overstates the record.

## Diagnostic questions
1. Does the authority look legitimate and consistent to the people complying, and who says so?
2. Were demands raised in small steps from a harmless start?
3. Is there a clear moment where the affected party objected, and did exits cluster there?
4. Do those complying believe real harm is occurring?
5. Do they give a purpose for their acts, or only point to the instruction?
6. Were they selected or self-selected for cooperativeness?
