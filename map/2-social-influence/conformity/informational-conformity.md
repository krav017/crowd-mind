---
id: informational-conformity
type: model-card
title: Informational conformity (Sherif)
branch: 2
grade: contested
sources: [sherif-1936-social-norms, bailey-2022-weight-of-advice-meta, baron-1996-task-importance, abrams-1990-self-categorization-influence, deutsch-1955-normative-informational, bond-2005-group-size-conformity, lalancette-1990-asch-fails-again, lorenz-2011-social-influence-wisdom, franzen-2023-asch-replication, perrin-1981-asch-child-of-time, bond-1996-culture-conformity, becker-2019-wisdom-partisan-crowds]
related: [normative-conformity, social-proof, descriptive-and-injunctive-norms, informational-cascades, conformist-transmission, self-categorization-theory, wisdom-of-crowds, epistemic-vigilance, source-credibility, pluralistic-ignorance]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-27
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7, every changed sentence, against the franzen-2023, perrin-1981, bond-1996, becker-2019, baron-1996, abrams-1990, sherif-1936, lalancette-1990, bailey-2022 and lorenz-2011 notes; abstracts of Franzen, Perrin, Becker and Abrams opened. 33% to 25%, 1 of 396, 24 networks and 35% match. Thin lines: autokinetic occurs in two library notes only (sherif, abrams), no replication of the Baron crossover is held. Candidates friend-1990, mori-2010, capuano-2024 and asch-1956 concern the plain line task. Grade contested, level with claim conformity-under-ambiguity-and-unanimity.", fix: "Grade paragraph: the Abrams autokinetic experiment was said to have found convergence; its abstract reports how far confederates shaped the norm. Reworded to that.", verdict: minor}
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Grade contested stands. It matches the ledger claim conformity-under-ambiguity-and-unanimity. Sherif is framed as history and rests on a secondary description; the only meta-analysis measures private advice-taking."
    - "Abstracts of Bailey 2022 and Baron 1996 re-fetched on OpenAlex, also Abrams 1990, Bond 2005 and Lalancette 1990. All numbers and directions match."
    - "Fix: removed 'or a move away' from How it fails. No cited source shows movement away from an out-group source; Abrams 1990 shows less influence only."
    - "Fix: added one line to Best counter-evidence. In the Asch-task experiment of Abrams 1990, in-group influence fell when answers were private, which cuts against the claim that the shift holds without an audience."
    - "Search for failed replications or retractions of Bailey 2022 and Baron 1996 found none. The Baron crossover still has no direct replication; the card says so."
glossary:
  informational influence: Using other people's answers as evidence about what is true.
  autokinetic effect: A fixed point of light in a dark room appears to move.
  weight of advice: The share of the gap between one's own estimate and an adviser's that a person closes.
  private acceptance: A change in what a person believes, kept when nobody is watching.
carryback_p8: {date: 2026-12-26, added: [franzen-2023-asch-replication, perrin-1981-asch-child-of-time, bond-1996-culture-conformity, becker-2019-wisdom-partisan-crowds], thin_lines_changed: 2}
---
## Claim
When people are unsure what is true, they treat other people's judgments as evidence and move part of the way toward them, and the move can persist in private.

## Mechanism
1. A person must judge something and has weak evidence of their own.
2. The person sees or hears what others judge.
3. The person infers that others may know something.
4. The person shifts toward the others. The shift is partial. People keep extra weight on their own view.
5. The shift is larger when the source looks competent and when the source is seen as "one of us".
6. Because the person now believes the new answer, it holds without an audience. This separates it from [[normative-conformity]], where the public answer bends and the private belief may not.
7. When many people shift at once, estimates cluster into a shared reference point.

## Boundary conditions
- Holds when the stimulus is unclear or the task is hard.
- Weak when the answer is plain to the senses.
- Stakes cut both ways. In one lab, rewards for accuracy lowered yielding on easy items and raised it on hard ones.
- The source must count as a valid guide. Out-group sources shape the emerging norm less.

## Evidence
- History: Sherif had people estimate the movement of a light in a dark room, alone and in small groups. By the secondary description behind the source note, group members' estimates converged, groups settled on different values, and people kept the group value when tested alone later. No numbers are verified. [[sherif-1936-social-norms]]
- The vocabulary comes from Deutsch and Gerard, who split influence into normative and informational kinds and built Asch variants to separate them. Only the design is verified here, not the results. [[deutsch-1955-normative-informational]]
- Meta-analysis of the judge-adviser task: 346 effect sizes, 129 datasets, 17,296 participants. People closed 32%, 37% and 48% of the gap to an adviser described as low, neutral or high in quality. With a neutral adviser, they took more advice on uncertain and subjective estimates. [[bailey-2022-weight-of-advice-meta]]
- Two experiments with wrong confederates: accuracy incentives reduced yielding on an easy task and increased it on a hard task. No rates verified. One lab, and no direct replication of the crossover was found. The easy-task half has modern support: a 2023 replication paid for correct line judgments and the error rate fell from 33% to 25% ([[franzen-2023-asch-replication]]). [[baron-1996-task-importance]]
- Meta-analysis of 125 Asch-type studies: the group-size curve differs between public and private answers. The author reads private, indirect settings as the informational case. [[bond-2005-group-size-conformity]]

Grade: contested. The broad claim sits under the ledger claim [[conformity-under-ambiguity-and-unanimity]], graded contested, and a card may not out-grade it. No direct replication of Sherif's convergence is held. The nearest is the autokinetic experiment in [[abrams-1990-self-categorization-influence]], where confederates shaped the emerging norm, and shaped it less when they were marked as an out-group; the Sherif note also records a 1961 extension across laboratory generations whose abstract was not read. The one meta-analysis measures private advice-taking, not group norm formation. A narrower claim, "people weight others' judgments as evidence, more so under uncertainty", is closer to solid. Related claims [[rational-herding-and-fragile-cascades]] and [[conformist-and-prestige-biased-learning]] are contested too.

## Best counter-evidence
- People under-use others. Average shifts stay below half even for a high-quality adviser, so "people copy when unsure" overstates it. [[bailey-2022-weight-of-advice-meta]]
- Its uncertainty effect held only for neutral advisers.
- More ambiguity did not produce conformity in a modified Asch procedure. Sample size is not verified. It follows an earlier null among British students, compliance on 1 of 396 critical trials ([[perrin-1981-asch-child-of-time]]). Pooled evidence still finds the Asch effect, varying with culture and decade ([[bond-1996-culture-conformity]]), so the fair reading is variation, not absence. [[lalancette-1990-asch-fails-again]]
- Three experiments suggest ambiguity is not the driver on its own. In the autokinetic task, confederates marked as out-group shaped the norm less. The authors argue that group membership decides whose answer counts as information. [[abrams-1990-self-categorization-influence]]
- In the same paper's line-task experiment, in-group influence fell when answers were private. Influence from one's own group did not fully hold without an audience.

## Rival explanations
- Independent people responding to the same signal. Estimates may cluster because everyone sees the same stimulus, anchor or news, not because they read each other.
- Selection, not influence. People who already think alike join the same group, so agreement precedes contact.
- Normative pressure in disguise. Sherif's participants spoke aloud. Some convergence may be public compliance. See [[normative-conformity]].
- Referent informational influence. People adopt the position that defines their group, whatever the ambiguity. See [[self-categorization-theory]].

## Real example
In a 2011 laboratory experiment, 144 participants answered factual estimation questions over five rounds. Some saw others' answers between rounds. The spread of their estimates shrank and their confidence rose. Collective error did not improve. Later network experiments dispute that convergence must hurt accuracy; the convergence itself is not disputed. In the preregistered [[becker-2019-wisdom-partisan-crowds]], the error of the group mean fell from round 1 to round 3 in all 24 networks, by 35% on average, while the spread of answers shrank. That design used the anonymous average of four peers, with no talk and no central voice. [[lorenz-2011-social-influence-wisdom]]

## How to use it
- Marketing and sales: when buyers cannot judge quality themselves, true evidence of what informed peers chose reduces their uncertainty. State who the peers are and why they are competent. Use real data only. See [[social-proof]] and [[source-credibility]].
- Expect partial shifts, not adoption.
- Trading: in hard-to-value assets, participants read prices and others' positions as information. This raises the probability of clustered estimates and of [[informational-cascades]]. It describes a mechanism, not a signal.
- Forecasting: collect estimates independently first. See [[wisdom-of-crowds]].

## How it fails or backfires
- A confident wrong source drags a group to a shared wrong answer, and convergence makes everyone more sure.
- An out-group or distrusted source produces less shift.
- Fabricated consensus exploits this mechanism. Detect it; never build it. See [[synthetic-consensus]].

## Diagnostic questions
1. Could each person verify the answer alone, cheaply? If yes, this mechanism is weak.
2. Does the shift persist when answers are private or anonymous?
3. Did people see each other's judgments, or only the same outside signal?
4. Whose judgment moved them: a competent source, an in-group source, or any source?
5. How far did they move: all the way, or part of the way?
