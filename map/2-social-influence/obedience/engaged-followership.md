---
id: engaged-followership
type: model-card
title: Engaged followership
branch: 2
grade: contested
sources: [reicher-2012-working-toward-experimenter, haslam-2014-nothing-by-mere-authority, birney-2022-toxic-science, haslam-2014-happy-service, hollander-2017-normalizing-trust, haslam-2012-contesting-conformity, haslam-2014-meta-milgram, caspar-2016-coercion-agency, perry-2019-credibility-incredulity, packer-2008-systematic-disobedience]
related: [obedience-to-authority, identity-leadership-model, social-identity-theory, self-categorization-theory, charisma, source-credibility, what-died-and-why]
status: verified
author_agent: theorist
reviewer_agent: skeptic
skeptic_twin_r5: {date: 2026-12-27, checked: "git diff HEAD: the three changed passages against the birney-2022 and reicher-2012 notes and the abstracts of Le and Caspar 2026 (PubMed 42174339), Grzyb 2025 and Begue and Vezirian 2021 (OpenAlex): one test for, two against, median split after the task, framing without effect, robot fish: match; 70 people and d = 0.07 stand in the birney note, which read the manuscript. None is linked or counted. Units 7 to 6, contested. The absence line holds by library grep. Sources verified and cited. wording_check --cross: 0 prose hits.", verdict: pass}
last_checked: 2026-12-30
redteam_fix_r2: {date: 2026-12-30, changed: "Evidence, pooled-analysis bullet: the direction found for experimenter legitimacy, its unstable status and the authors' caution added from the note's full-text reading; grade untouched"}
skeptic_redteam_r2: {date: 2026-12-30, checked: "pooled-analysis bullet against the haslam-2014-meta-milgram note, Key findings: 21 conditions, N = 740, B = 1.37, p = .004 and .42, direction of the peer-authority result, authors' doubt: match. Grade unchanged. The directive-experimenter result is left to the linked card and reported to the orchestrator", verdict: pass}
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7, every changed sentence, against the perry-2019, packer-2008, hollander-2017 and birney-2022 notes; abstracts of Perry, Packer, Hollander, Haslam 2014 (josi.12072) and both 2018 replies opened. 18 of 23, eight studies, 150 volts and 91 interviews match. Both C1 points are cured (Claim reworded, 2018 rejoinder named). The line on the unread 2026 lead matches the birney note as it stands. That note is behind: the PubMed abstract (PMID 42174339) is open and reports a preregistered null for identification on disobedience; a note is owed, then this card and its grade paragraph must be re-read. Candidates burger-2009 and dolinski-2017 test the behaviour, not this Claim. Four sources are one group and are counted once. Grade contested, level with claim automatic-obedience.", verdict: pass}
skeptic_recheck_p8: {date: 2026-12-26, checked: "git diff ebc3b01: one body sentence changed (Best counter-evidence, Hollander bullet). Compared with the Thesis and Key findings of the hollander-2017-normalizing-trust note (verified true; status draft only because its g-k signature is not yet written): 91 interviews unchanged; identification with science was not how obedient participants tended to explain themselves. The hedge (mostly, for tended) and the link are kept. Grade labels: no mislabelled link. wording_check --offline --cross --paths: one hit, in the Claim, a common connective phrase the triage classed generic and matched to a text other than the cited one; the changed line has none.", verdict: pass}
glossary:
  engaged followership: Carrying out a leader's request because one identifies with the leader's cause, not because one was ordered.
  analogue paradigm: A milder laboratory task built to mimic the structure of the Milgram procedure without shocks.
  prototypicality: How far a person or project looks like a typical example of a valued group or category.
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "changed 'indirect support' from the pooled Milgram analysis to 'indirectly relevant': the abstract gives no direction for the factors"
    - "softened 'no independent replication exists' to 'none is in the library'"
    - "corrected the Study 3 explanation: the comparison cause gained standing, the favoured cause did not lose it"
    - "added the authors' 2018 reply to the Hollander critique for fairness"
    - "marked the Study 4 link as indirect"
theorist_fix_p8:
  date: '2026-12-26'
  agent: theorist
  triage:
  - 'work/cross-triage-rest.md (item R5, copied wording): engaged-followership, 1 row (reword; the line 28 row is generic, no action)'
  opened:
  - 'Note hollander-2017-normalizing-trust read (Thesis; Key findings; verified true, note status draft).'
  changes:
  - 'Best counter-evidence, Hollander bullet: one sentence reworded in my own words. Meaning, numbers, names, hedges and links unchanged.'
  run_check: 'python3 tools/wording_check.py --offline --cross on this file after the edit: no prose hit on a changed line.'
  status_change: 'verified to draft, reviewer_agent cleared; needs the skeptic recheck.'
redteam_fix_r1: {date: 2026-12-26, changed: "Claim reworded; the critics' 2018 rejoinder added from the hollander note; the no-independent-replication line narrowed to name the unread 2026 lead recorded in the birney note."}
carryback_p8: {date: 2026-12-26, added: [perry-2019-credibility-incredulity, packer-2008-systematic-disobedience], thin_lines_changed: 1, late_twins: {date: 2026-12-27, added: [], thin_lines_changed: 1, changed: "the line on one unread lead replaced by the three outside tests the birney-2022 note now records, one for and two against, none counted; the line on direct support narrowed to what the library holds; grade untouched"}, r7_twins: {date: 2026-12-27, added: [], thin_lines_changed: 1, changed: "Best counter-evidence, Hollander bullet: the critics' second answer of 2018 now given from its abstract, as the hollander-2017 note records it; grade untouched"}}
skeptic_twin_r7: {date: 2026-12-27, checked: "Changed bullet against the hollander-2017 note and the abstract of the 2018 answer opened at OpenAlex; hedges kept. Contested stands. Sources, links and grade labels by script; wording_check offline: 0 prose hits", verdict: pass}
---
## Claim
People carry out harmful or unpleasant instructions more readily when they see the authority's cause as their own and as worthy, and they stop when the victim becomes the side they identify with.

## Mechanism
1. A leader presents a project as serving a valued shared goal, such as scientific progress.
2. The follower comes to see leader and self as part of one group with that goal. See [[social-identity-theory]].
3. Requests are read as what the shared project needs, not as commands from outside.
4. The follower acts willingly and may use initiative. Unpleasant acts become service to the cause, which eases strain.
5. A rival identification competes. When the victim's appeal becomes more salient than the leader's, the follower breaks off.
6. A bare order signals that leader and follower are not on one side. Compliance falls.
7. Afterwards the follower feels satisfaction at having helped.

## Boundary conditions
- The model needs a cause the follower can value. It predicts little when the authority offers no purpose.
- It predicts more following when the project looks typical of the valued category ([[birney-2022-toxic-science]]).
- The direct tests use mild tasks. Transfer to severe harm is an inference.

## Evidence
All the direct support held in the library comes from one research group and counts as one line of evidence.

- [[reicher-2012-working-toward-experimenter]]: theory paper with a reanalysis of Milgram's variations. The share going to 450 volts changed in step with conditions that favour identification with the experimenter or with the learner. The test is after the fact. No effect size is in the abstract.
- [[haslam-2014-nothing-by-mere-authority]]: experiment in an analogue paradigm. Participants applied negative words to increasingly pleasant groups. Continuing rose with how far the prod appealed to science and fell with how far it was an order. Sample size not verified.
- [[birney-2022-toxic-science]]: four studies, three preregistered. In two, people told the work served neuroscience completed more trials than people told it served social science. A third study did not reproduce the effect. A fourth, correlational, linked seeing the study as typical science to more following, through indirect paths only.
- [[haslam-2014-happy-service]]: archive study of participant feedback from the Yale series. Many participants reported being glad to have taken part.
- [[haslam-2012-contesting-conformity]]: review essay with historical work on officials who used initiative.
- Indirectly relevant, from an independent team: [[haslam-2014-meta-milgram]] pooled 21 Milgram conditions (N = 740) and found eight factors that predict going to the maximum; [[obedience-to-authority]] lists their directions. Experimenter legitimacy is one of them, and it ran against expectation: obedience was higher where a peer held the authority role (B = 1.37, p = .004), while the simple comparison shows no difference (p = .42). The authors suspect overlap among the predictors and say the result may be unreliable. Identification is not tested.
- Consistent with step 5, from an author outside the group: across eight of Milgram's studies the most likely point of refusal was 150 volts, where the learner first asks to be let out, and the learner's rising expressions of pain had no association with refusal. The data show timing, not reasons, and all come from Milgram's own records. [[packer-2008-systematic-disobedience]]

Grade: contested. No independent replication or meta-analysis of the model is in the library. The Birney note records three tests by other teams. None has a note of its own, so none is counted. One supports the model: in two 2021 experiments, people led to think well of science did more harm to a fish, which was in fact a robot (Bègue and Vezirian). Two go against it; see Best counter-evidence. The authors' own best preregistered test gave a partial result. The ledger claim [[automatic-obedience]] is also contested; this model is its main opponent.

## Best counter-evidence
- [[hollander-2017-normalizing-trust]]: an independent team analysed 91 interviews recorded right after Milgram's sessions. Obedient participants mostly did not give identification with science as their reason. They treated the situation as harmless and trusted the experimenter. Limit: spoken accounts can hide motives. The model's authors replied that trust in the experimenter can itself express shared identity; that reply makes the model harder to falsify. The critics answered again in 2018 (abstract only, in the same note). They call the model the leading account of the paradigm, still doubt that it worked in Milgram's laboratory as strongly as claimed, and hold that several explanations have evidence behind them, this one included.
- [[perry-2019-credibility-incredulity]]: a team independent of the model's authors reanalysed an unpublished Milgram measure of belief. In 18 of 23 variations, participants who fully believed they were causing pain gave lower mean shocks than those who did not. Doubt that the harm was real, not service to science, may explain part of the continuing. Limit: belief was reported afterwards, so people who defied may have reported stronger belief to justify it.
- Two tests by other teams, recorded in the [[birney-2022-toxic-science]] note, found no effect. In a preregistered 2026 study, 70 people gave each other real, mildly painful shocks on order. Those who identified more with the experimenter refused about as often as those who identified less, d = 0.07 (Le and Caspar). Limits: identification was rated after the task, not assigned, and the sample could catch only a large difference. A 2025 Milgram-type study presented the task as science or as marketing, with no significant difference in what people did (Grzyb and colleagues).
- The failed third study in [[birney-2022-toxic-science]], explained only after the fact.
- [[caspar-2016-coercion-agency]]: people acting under orders showed a weaker implicit sense of agency than people acting freely. This keeps a responsibility-shift account alive. Limit: the measure's meaning is debated.
- The archive feedback was collected after debriefing. It can reflect a wish to look good, not the motive during the task.

## Rival explanations
- **Obedience in an agentic state.** The follower hands over responsibility and executes. See [[obedience-to-authority]].
- **Normalising trust.** The follower judges that a reputable institution would not allow real harm, so continuing feels safe ([[hollander-2017-normalizing-trust]]).
- **Independent people responding to the same signal.** A prod that mentions the needs of the experiment carries information: the task matters and is under control. Each person may update on that content alone, with no shared identity.
- **Selection, not influence.** People who volunteer for science studies already value science. Their following may reflect who signed up.

## Real example
The Yale archive holds feedback from Milgram's participants. Haslam and colleagues report that the reaction most in need of explanation was satisfaction at having contributed, not distress ([[haslam-2014-happy-service]]). Hollander and Turowetz analysed interviews from the same archive and read them as trust, not identification ([[hollander-2017-normalizing-trust]]). One archive supports both sides.

## How to use it
- **Analysis.** Before assuming coercion, ask what cause members believe they serve.
- **Marketing and sales.** The model predicts that a request tied to a purpose the customer already holds beats a bare directive. The purpose must be real and the proof honest. See [[identity-leadership-model]].
- **Markets.** Communities around an asset or a firm can act as followers of a cause. The model predicts that commitment tracks belief in the mission and drops when leaders appear to act against the group. This is a mechanism, not a signal.
- **Defence.** Give the affected party a visible voice.

## How it fails or backfires
- Commands, threats and pulling rank reduce following, on the model's own evidence.
- If a rival cause gains standing, the advantage of the favoured cause may vanish, as the authors suggest for their third study.
- Leaders who look self-serving lose the shared identity.
- Analysts can read conviction into people who merely trusted the setting.

## Diagnostic questions
1. Do followers describe a cause in their own words, or only cite instructions?
2. Do they take initiative beyond what was asked?
3. Did compliance fall when the leader switched from explaining to ordering?
4. With whom do followers say "we": the leader's side or the affected party's?
5. Was their satisfaction measured before any official justification was supplied?
6. Could trust in the institution or doubt about real harm explain the same behaviour?
