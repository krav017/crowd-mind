---
id: conformity-under-ambiguity-and-unanimity
type: claim
claim: People conform under ambiguity and under unanimous pressure
grade: contested
supporting: [asch-1956-minority-of-one, bond-1996-culture-conformity, franzen-2023-asch-replication, sherif-1936-social-norms, toyokawa-2019-wisdom-madness-crowds, morgan-2012-social-learning]
opposing: [perrin-1981-asch-child-of-time, lalancette-1990-asch-fails-again, friend-1990-asch-misinterpretation, mori-2010-asch-without-confederates]
status: verified
author_agent: skeptic
reviewer_agent: librarian
last_checked: 2026-12-28
r6t_p8: {date: 2026-12-28, changed: "Unanimity paragraph: the held result on agreement among demonstrators (morgan-2012) is named there, with its scope (payoff choices at a computer, no planted dissenter, no offset to Mori); ambiguity paragraph: the same study's three factors are given as the abstract has them, with the directions marked as the note's reading and the full text as not opened; New search: the dissenter absence line carries its search; abstract of doi 10.1098/rspb.2011.1172 opened at OpenAlex on 2026-12-28; grade and lists unchanged"}
librarian_r6t_p8: {date: 2026-12-28, checked: "git diff HEAD read; three changed passages. Against the abstract of doi 10.1098/rspb.2011.1172 opened at OpenAlex today: nine hypotheses, several computer-based tasks, eight factors listed (number of demonstrators, consensus among them, subject confidence, task difficulty and four more) that all influenced use of social information adaptively; no direction stated for any factor and no sizes: match. The directions are marked as the morgan-2012 note's reading, which is what the note (Thesis; Key findings) says. Full text: I could not open it either (royalsocietypublishing.org and the Europe PMC PDF render served a browser check, the Europe PMC XML endpoint returned 500, NCBI efetch returns front matter only because the publisher bars XML download, DiVA returned 403); not pursued. Lead cured: the unanimity paragraph now holds the result on agreement among demonstrators, scoped so that it does not offset Mori. Fixed in place, wording only: the unanimity paragraph said outright that no dissenter was planted, which rests on no opened page; it now says the abstract describes none. Absence line tried again: library grep for unanim, dissenter, one ally and partner condition gives 22 files; none is a test of a dissenter in a judgment task (the nearest besides Mori and Morgan are a tipping experiment with hidden bots, comment threads that were all unanimous, and committee voting order). Lists and the contested grade unchanged and right. wording_check offline cross: 0 prose hits; 7-token test against the abstract: 0 runs.", verdict: minor}
librarian_countersign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read; three changed passages. Abrams sentences against the abrams-1990-self-categorization-influence note (Method; Key findings; Replication and critique): autokinetic task, confederates shaped the emerging norm less as their out-group status grew more salient, abstract only with no sample or effect sizes, self-categorization group testing its own theory, no direct replication located: match. The file is right to call it a moderation test and not a replication of the convergence result. Absence line re-checked by library grep for autokinetic: sherif-1936 and the Abrams note only. The paper has two notes (abrams-1990-knowing-what-to-think is being merged into this one); the body links one of them and counts the paper once, in neither list. Lists: 8 slugs exist, all verified true. Units: supporting 4, opposing 4. Grade contested follows: the ambiguity half has no verified replication and the unanimity half has opposing replications. History rows for solid and contested on 2026-12-13 present. wording_check offline cross: 0 prose hits.", verdict: pass}
grade_history:
  - {date: 2026-12-13, grade: solid, reason: "seed grade from the build brief"}
  - {date: 2026-12-13, grade: contested, reason: "The bare Asch effect is replicated, but the two conditions the claim names are not: the ambiguity half rests on a Sherif note built from a secondary description, and unanimity made almost no difference in Mori 2010. Two failed replications exist. Independence is the modal response."}
skeptic_fix_p8:
  date: 2026-12-20
  agent: skeptic
  triage:
  - 'absence-triage-T1: X0132 (L-B downstream, Abrams and colleagues)'
  opened:
  - 'library/bench/abrams-1990-self-categorization-influence.md, read in full (verified: true, status verified).'
  - 'https://api.openalex.org/works/doi:10.1111/j.2044-8309.1990.tb00892.x (200): abstract rebuilt; three paradigms; in the autokinetic task confederates shape the norm less as their different category is made salient; is_retracted false.'
  changes:
  - 'Why this grade, ambiguity paragraph: the 1990 autokinetic experiment added as a later use of the task that qualifies the mechanism.'
  lists: 'abrams-1990-self-categorization-influence is in neither list: it shows influence in an ambiguous task and also that ambiguity alone does not set its size.'
  grade_effect: none; contested stands. The up test asks for a replication of Sherif read on a primary page plus a study that varies ambiguity; this is neither.
  twins: 'python3 tools/twins.py --slug abrams-1990-self-categorization-influence: copies in map/2-social-influence/conformity/ (informational-conformity, normative-conformity) agree; no other ledger file cites sherif-1936.'
  status_change: verified to draft; reviewer_agent cleared; needs the librarian countersign.
  pass_2:
    date: 2026-12-20
    triage:
    - 'absence-triage-T3: T3-15 (A1056)'
    opened:
    - 'Current body read first: the morning pass had already added the 1990 autokinetic experiment to the ambiguity paragraph.'
    - 'library/bench/abrams-1990-self-categorization-influence.md, read in full; https://api.openalex.org/works/doi:10.1111/j.2044-8309.1990.tb00892.x (200), abstract rebuilt again: three paradigms, no sample sizes or effect sizes; is_retracted false.'
    - 'Library grep for autokinetic and Sherif: sherif-1936-social-norms, abrams-1990-self-categorization-influence, abrams-1990-knowing-what-to-think (a second, draft note for the same DOI); the other hits name Sherif in passing.'
    changes:
    - 'New search paragraph: the line that no replication of the convergence result could be read is replaced by a scoped absence line with its search, pointing to the one later run of the task.'
    - 'What would change the grade, first bullet: now asks for an independent direct replication and says the 1990 test does not count.'
    lists: unchanged; abrams-1990 stays in neither list, for the reason in the morning record.
    grade_effect: none; contested stands.
    twins: 'no other ledger file cites sherif-1936-social-norms; the two conformity cards in map/2-social-influence/conformity/ describe the 1990 test the same way.'
carryback_p8: {date: 2026-12-27, added: [toyokawa-2019-wisdom-madness-crowds, morgan-2012-social-learning, deutsch-1955-normative-informational, acerbi-2016-conformity-signatures], thin_lines_changed: 1}
librarian_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7; 17 notes read, Baron 1996 abstract opened. By hand 5 supporting units (toyokawa and morgan share Laland) and 4 opposing; the body states no total. Contested right. Added to the test section that Baron 1996 varied difficulty and reports incentive effects only, so a reader does not take Toyokawa for the only study that varied it.", verdict: minor}
---
## Why this grade

The claim has a solid core and two weak conditions.

The core: some people give a wrong answer to match a wrong majority. [[asch-1956-minority-of-one]] found it; that note takes its findings from a secondary summary, so the exact rates there are unverified. [[bond-1996-culture-conformity]] pooled 133 Asch-type studies from 17 countries and still found it. [[franzen-2023-asch-replication]] found a 33% error rate with N = 210, and 25% when correct answers were paid. The Perrin note records one more modern rerun, without a note of its own: 35.4% yielding among 95 students in Bosnia and Herzegovina. These are different labs and decades, and one is a meta-analysis. That core alone would grade solid.

The claim as stated says more. It names ambiguity and unanimity as the conditions. Neither is confirmed here.

Ambiguity rests on [[sherif-1936-social-norms]]. That note was written from a catalogue record and a secondary description. It says itself that a verified modern replication is needed. One later use of the same task is in the library. [[abrams-1990-self-categorization-influence]] ran the autokinetic task with a group manipulation: the more the confederates were marked as members of another category, the less they shaped the emerging norm (note, Key findings; abstract only, with no sample size). That is not a replication of Sherif's convergence result. It qualifies the mechanism: in an ambiguous task, others' answers pulled less when the others were seen as an out-group, so ambiguity alone does not set the pull. The paper comes from the self-categorization group testing its own theory, and no direct replication of it was located (note, Replication and critique). [[lalancette-1990-asch-fails-again]] made the Asch stimuli more ambiguous and observed no conformity.

Two experiments on copying fit the ambiguity half better. [[toyokawa-2019-wisdom-madness-crowds]] varied task uncertainty in an online game with 699 people, and harder tasks drew more conformity. [[morgan-2012-social-learning]] found that task difficulty, the subject's own confidence and agreement among the demonstrators each shifted how much people used others' choices, in the direction its models call adaptive. Its note reads that as more copying when the task was hard, when people were unsure and when the demonstrators agreed. The abstract does not spell the directions out, and the full text was not opened (PMC served a browser check and Europe PMC a server error on 2026-12-28). The two papers share an author and count as one line. Both concern choices with a payoff, not public answers before a group, and Morgan's abstract reports use of social information in general, not yielding to a wrong majority. [[acerbi-2016-conformity-signatures]] adds, by simulation, that a rising curve of majority copying can appear with no bias to conform.

Unanimity: Asch's own result, that one ally cuts yielding, is known here only from a secondary summary. [[mori-2010-asch-without-confederates]] used sincere majorities and found almost the same conformity whether the majority was unanimous or not. Women conformed. Men did not. One held result leans the other way, in a different kind of task. In [[morgan-2012-social-learning]], agreement among the demonstrators is one of the factors that shifted the use of social information, and its note reads the shift as more copying when they agreed (see the ambiguity paragraphs for what the abstract does and does not say). That is copying for a payoff at a computer, not an answer given against a wrong majority in public, and the abstract describes no planted dissenter. It bears on the unanimity half without testing it, and it does not offset Mori.

The effect is also not a constant. [[perrin-1981-asch-child-of-time]] saw compliance on 1 of 396 critical trials among British students. Yielding returned where dissent was costly. Bond and Smith report a decline in US studies since the 1950s.

Last, the word "conform" overstates. About two thirds of critical answers stay independent. [[friend-1990-asch-misinterpretation]] shows that textbooks inflated the yielding story over time.

New search, 2026-12-13. The librarian looked for the missing evidence. The grade stays contested. Ambiguity: the advice-taking meta-analysis [[bailey-2022-weight-of-advice-meta]] and the experiments in [[baron-1996-task-importance]] suggest people lean more on others when unsure. The advice result held only for advisers of neutral quality, in private and with no group present. The Baron result rests on one lab. [[lalancette-1990-asch-fails-again]] made Asch stimuli more ambiguous and saw no conformity. No direct replication of Sherif's convergence result is in the library (searched: library grep 2026-12-27 for autokinetic; two notes, [[sherif-1936-social-norms]] and [[abrams-1990-self-categorization-influence]]). The Sherif note records a 1961 extension by Jacobs and Campbell whose abstract was not read. The 1990 run of his task described above is a moderation test by the self-categorization group, read from the abstract, with no effect sizes. Unanimity: no abstract is retrievable for the Allen and Levine dissenter studies, and [[bond-2005-group-size-conformity]] does not report on dissenters, so no independent confirming test of a dissenter is in the library (searched: library grep 2026-12-28 for unanim, dissenter, one ally and partner condition; the nearest held result is the one on agreement among demonstrators in [[morgan-2012-social-learning]], which is not a dissenter test). [[deutsch-1955-normative-informational]] ran private, public and anonymous variants of the Asch task, but its results were not readable. [[capuano-2024-conformity-systematic-review]] confirms the bare effect in 48 articles since 2004 and pools no effect sizes.

Narrow version graded solid: [[asch-minority-yields-to-wrong-majority]]

## What would change the grade

Up to solid:
- A verified source note for an independent direct replication of Sherif's convergence result, read on a primary page. The 1990 moderation test is not one. The second need, a study that varies uncertainty and finds more conformity, is met once, by Toyokawa 2019, for payoff choices; a second team should repeat it for judgments given in a group. [[baron-1996-task-importance]] varied difficulty in an Asch setting, but its abstract reports only what incentives did at each level.
- A verified test of the unanimity effect by a lab other than Asch's that finds a dissenter cuts yielding.
- Or split the claim. "A minority of answers yield to a wrong majority" would grade solid today on Asch, Bond and Franzen.

Down to dead: not plausible for the core. It would need a large preregistered multi-site replication showing error rates near the alone-condition baseline.
