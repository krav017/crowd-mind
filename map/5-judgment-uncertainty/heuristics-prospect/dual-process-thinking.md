---
id: dual-process-thinking
type: model-card
title: "Dual-process thinking"
branch: 5
grade: contested
sources: [evans-2013-dual-process-theories, kahneman-2011-thinking-fast-slow, melnikoff-2018-mythical-number-two, bouwmeester-2017-rrr-time-pressure-cooperation, kahneman-2017-priming-comment, carpenter-2014-elm-argument-quality-meta, finucane-2000-affect-heuristic]
related: [heuristics-and-biases, affect-heuristic, prospect-theory, elaboration-likelihood-model, epistemic-vigilance, misinformation-spread, attention-economy, emotional-contagion-appraisal, what-died-and-why]
status: verified
author_agent: theorist
reviewer_agent: skeptic
skeptic_twin_r5: {date: 2026-12-27, checked: "git diff HEAD: the added bullet against the finucane-2000 note and the OpenAlex abstracts of that paper and of its 2022 replication: time pressure strengthened the inverse relation, no sample or size given, and the replication covers the information study only. The ledger claim two-systems-fast-and-slow says the same. Units 5 to 6, contested. Sources verified and cited; carryback.py at score 5 read. wording_check --cross: 0 prose hits.", verdict: pass}
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 against the notes: kahneman-2017 (blog comment conceding underpowered priming studies), carpenter-2014 (134 cases, wider gap under effortful processing, induction strength did not track effect size), melnikoff-2018 (four comments listed, none opened), the De Neys 2023 critique as logged in evans-2013, and the Rand 2016 pool of 67 studies and 17.3% as logged in bouwmeester-2017. All match. Absence line on a replication or meta-analysis of the theory tried by library grep for dual-process, System 1 and 2, deliberation, time pressure and reflection: it holds. Ledger claim two-systems-fast-and-slow is contested today, as the label says. The priming notes that carryback.py lists belong to behavioural-priming. Sources all verified and cited; wording check clean.", verdict: pass}
skeptic_recheck_p8: {date: 2026-12-26, checked: "git diff ebc3b01: two body sentences changed. (1) Evidence, grade paragraph: the stale no-ledger-claim line now links two-systems-fast-and-slow; that claim read today: grade contested, supporting evans-2013 and kahneman-2011, opposing melnikoff-2018 and bouwmeester-2017, the same four sources as this card. (2) Best counter-evidence, Bouwmeester bullet: compared with the Key findings of the bouwmeester-2017 note (verified): 21 preregistered replications, -0.37 against 8.6 percentage points, the authors read the results as time pressure not causing a change in cooperation; numbers and hedge unchanged. Fixed in place, wording only: the clause saying the claim file is a draft awaiting its countersign was cut, because the librarian countersigned the claim today (status verified); the grade label beside the link is unchanged. wording_check --offline --cross: 0 prose hits.", verdict: minor}
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "grade contested confirmed: a theoretical defence, a theoretical attack and one failed multi-lab test of a derived prediction; no replication or meta-analysis supports the theory as a whole; no ledger claim is out-graded"
    - "re-fetched abstracts of evans-2013 and bouwmeester-2017 on Crossref and melnikoff-2018 on PubMed; 21 replications, -0.37, 8.6, 65.9%, 10.37 and 15.31 match"
    - "fix: the flat sentence that time pressure had no causal effect now carries the authors' own wording, and the Rand 2016 meta-analysis (opened by the skeptic) is stated as the counter-weight"
    - "request to the ledger: open a claim for dual-process theory"
last_checked: 2026-12-30
redteam_fix_r2: {date: 2026-12-30, changed: "Evidence, Kahneman bullet: the book is given as not opened at all; Best counter-evidence, first bullet: the critique now says only what its abstract says, and the 2018 comment and rejoinder are named with their arguments left open (PubMed 29571664, 29937320 and 29937319 opened); grade untouched"}
skeptic_redteam_r2: {date: 2026-12-30, checked: "both changed bullets against git show 73554f4, the kahneman-2011 note (Method: not opened) and PubMed 29571664, 29571662, 29571665, 29937319 and 29937320 re-fetched: the four-feature typology, lack of support, conflict, incoherence and untested assumption match; four linked comments, one of them the authors' rejoinder, so three plus one is right; no side given for the unopened texts; grade contested unchanged; wording_check --offline --cross: 0 prose hits", verdict: pass}
carryback_p8: {date: 2026-12-27, added: [kahneman-2017-priming-comment, carpenter-2014-elm-argument-quality-meta], thin_lines_changed: 2, late_twins: {date: 2026-12-27, added: [finucane-2000-affect-heuristic], thin_lines_changed: 0, changed: "a held time-pressure result in the predicted direction added, with its limits; grade untouched"}}
theorist_fix_p8:
  date: '2026-12-26'
  agent: theorist
  triage:
  - 'work/fix-skeptic-ledger-2-handoffs.md, theorist section: stale no-ledger-claim line'
  - 'work/wording-cross-report.md: line 54, 7-token run shared with the Bouwmeester abstract'
  opened:
  - 'ledger/claims/two-systems-fast-and-slow.md read as it stands (contested, status draft, countersign owed). Note bouwmeester-2017-rrr-time-pressure-cooperation read (Key findings). No page outside the repository opened; no number changed.'
  changes:
  - 'Evidence, grade paragraph: "No ledger claim exists for it" replaced by a link to the new claim, with its grade (contested) and draft status.'
  - 'Best counter-evidence, Bouwmeester bullet: the sentence on the authors'' reading reworded (same meaning).'
  status_change: 'verified to draft, reviewer_agent cleared; needs the skeptic recheck.'
glossary:
  Type 1 process: "A process that runs on its own and needs little working memory."
  Type 2 process: "A process that loads working memory and supports hypothetical thinking."
  default-interventionist model: "The view that a fast default answer comes first and slower reasoning sometimes replaces it."
  intent-to-treat analysis: "An analysis that keeps every participant in the group they were assigned to, whether or not they complied."
---
## Claim
Judgment can be described as a fast default answer that slower, working-memory-heavy reasoning sometimes overrides; this is a useful description, not an established mechanism, and a flagship behavioural prediction drawn from it failed a preregistered multi-lab test.

## Mechanism
1. A cue triggers a Type 1 process. It runs without effort and delivers a default answer.
2. The person may or may not engage Type 2 reasoning. Type 2 needs working memory and can simulate "what if" cases.
3. If Type 2 engages and finds a conflict, it can replace the default. Often it accepts the default without checking.
4. Load, hurry and distraction are assumed to reduce Type 2 intervention.
5. Applied to crowds, the claim is that scrolling, noise and haste leave more people on the default answer at the same time.

Only steps 1 to 3 belong to the defended academic form in [[evans-2013-dual-process-theories]]. Steps 4 and 5 are common extensions and are the weakest part.

## Boundary conditions
- The defensible form defines the two types by two features only: working memory load and hypothetical thinking.
- It does not say that fast means emotional, biased, unconscious or wrong, or that slow means rational.
- "System 1" and "System 2" in [[kahneman-2011-thinking-fast-slow]] are a narrative device. They are not places in the brain.
- The model does not specify what triggers the switch to Type 2. Without that, it predicts little in advance.

## Evidence
- [[evans-2013-dual-process-theories]]: a theoretical review that sorts criticisms into five lines and answers each. It claims support from cognitive science for the two-type distinction. No new data; no numbers in the record.
- [[kahneman-2011-thinking-fast-slow]]: the popular statement. The book itself was not opened; the note rests on a catalogue record and a secondary summary. Its priming chapter rests on studies the author later conceded were underpowered ([[kahneman-2017-priming-comment]]).
- [[bouwmeester-2017-rrr-time-pressure-cooperation]]: the only strong-design source here, and it is counter-evidence. See below.
- [[finucane-2000-affect-heuristic]]: a time-pressure result that goes the predicted way. In Study 1, hurry strengthened the inverse link between judged risk and judged benefit. The abstract gives no sample or effect size, the repeat recorded in the note covers Study 2 only, and the compliance problem described below may apply here too.

No replication or meta-analysis in the library supports the theory as a whole. The nearest pooled test is of a relative, the two-route model of persuasion. A meta-analysis of 134 cases found the gap between strong and weak arguments wider under effortful processing, as that model predicts, but how strongly processing was induced did not track the size of the effect ([[carpenter-2014-elm-argument-quality-meta]]; card [[elaboration-likelihood-model]]). It does not test a fast default being overridden. The ledger claim is [[two-systems-fast-and-slow]] (contested, like this card). The grade is contested: a serious theoretical defence, a serious theoretical attack, and one failed prediction under strict test.

## Best counter-evidence
- [[melnikoff-2018-mythical-number-two]] attacks the scheme that makes one kind of process intentional, controllable, conscious and inefficient, and the other kind the reverse on all four. The authors say it lacks support, conflicts with established findings and is incoherent, and that the split into two types is an untested assumption. It is an opinion article with no new data, read in abstract only; the abstract gives no example. PubMed lists three comments on it from 2018 and a rejoinder by the authors. One comment is by Pennycook, De Neys, Evans, Stanovich and Thompson. Neither that comment nor the rejoinder has an abstract there, and neither was opened, so their arguments are not on record here. The authors call the typology a "convenient and seductive myth". This hits the popular trait-bundle form hard and the slim Evans and Stanovich form less.
- A 2023 critique by De Neys, logged in the [[evans-2013-dual-process-theories]] note and without a note of its own, does reach the slim form. It argues that fast processes can also deliver the answers credited to slow reasoning, and that the switch between the two is poorly specified.
- [[bouwmeester-2017-rrr-time-pressure-cooperation]]: 21 preregistered replications of a study that had reported more cooperation under time pressure. The planned intent-to-treat difference was -0.37 percentage points, against 8.6 points for the same calculation on the original data. The authors read the results as consistent with time pressure having no causal effect on how much people cooperate. A 2016 meta-analysis by the original author, described in that note, had pooled 67 studies and reported 17.3% more pure cooperation when intuition was promoted; it predates the report and is not independent of the original study.
- The same report shows a design problem: 65.9% of participants under time pressure missed the limit. Results among compliers alone reflect who complies.

## Rival explanations
- One process, graded. Speed, effort and awareness vary along continua; two types are a labelling choice.
- Motivation and stakes. People think harder when the outcome matters to them; see [[elaboration-likelihood-model]].
- Selection, not influence. In time-pressure studies, those who answer fast differ from those who cannot. The replication report reads the original effect this way.
- Independent people responding to the same signal. A crowd reacting at once to a headline may each be making a quick but reasonable inference from the same cue.

## Real example
A 2012 study reported that people forced to decide fast gave more to a shared pot than people forced to wait. In 2017 a Registered Replication Report pooled 21 labs that reran the key conditions with random assignment. The effect was absent in the planned analysis. It reappeared only when non-compliers were dropped, as in the original analysis, at 10.37 points against 15.31 originally. The authors read that pattern as selection bias.

## How to use it
- Use it as a checklist, not a law. Ask which feature you mean each time: speed, effort, awareness or control.
- Marketing and sales: a message met under load is judged on fewer features. Put the true core fact where a hurried reader will see it. Do not use haste to hide terms.
- Media analysis: fast feeds favour default reactions. That is a design description. It does not show that slowing people down changes what they believe in a known direction.
- Markets: fast reaction to news is not evidence of error. Automated and expert responses are fast and informed.

## How it fails or backfires
- Interventions that add friction or a pause assume deliberation moves answers a known way. The replication evidence does not support that assumption for cooperation.
- Trusting the slow answer by default ignores motivated reasoning, which is slow and effortful.

## Diagnostic questions
1. Which feature is doing the work in this explanation: speed, effort, awareness or control?
2. Was working memory actually loaded, and how was that measured?
3. Would more time change the answers, or do people lack the relevant knowledge?
4. Did everyone comply with the time manipulation, and was the analysis intent-to-treat?
5. Can the account predict the direction of the effect before the data arrive?
