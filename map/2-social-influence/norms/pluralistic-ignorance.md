---
id: pluralistic-ignorance
type: model-card
title: Pluralistic ignorance
branch: 2
grade: contested
sources: [prentice-1993-pluralistic-ignorance, ogorman-1986-discovery-pluralistic-ignorance, sparkman-2022-false-social-reality, andre-2024-climate-action-support, bursztyn-2022-misperceptions-about-others, bursztyn-2020-misperceived-norms, schroeder-1998-exposing-pluralistic-ignorance, foxcroft-2015-social-norms-alcohol]
related: [descriptive-and-injunctive-norms, preference-falsification, spiral-of-silence-model, bystander-intervention, normative-conformity, threshold-models, synthetic-consensus, dynamic-norms]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-27
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7, every changed sentence. The two climate correction tests compared with the andre-2024 and sparkman-2022 notes and with the abstracts opened (Andre and colleagues, doi 10.1162/rest_a_01468; Geiger and colleagues, doi 10.1177/09567976251335585: 11 countries, 3,653 adults). The two 2024 reproduction records compared with the bursztyn-2020 note. The red-team C1 finding on this card is cured. Candidate rhodes-2020 is not a test of correcting a misperception. Grade contested, level with claim pluralistic-ignorance-is-common-and-correctable.", verdict: pass}
skeptic_recheck_p8: {date: 2026-12-26, checked: "git diff ebc3b01: one body sentence changed (Evidence, correction bullet, the follow-up sentence). Compared with the Method and Key findings of the bursztyn-2020-misperceived-norms note (verified): months later, in the corrected group, the men's wives had more often applied for work and interviewed; no effect sizes read. Direction, comparison group, the no-effect-sizes caveat and the link are kept; no number in the sentence. Grade labels: no mislabelled link. wording_check --offline --cross --paths: 0 prose hits in this file.", verdict: pass}
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Grade contested stands and matches the ledger claim pluralistic-ignorance-is-common-and-correctable."
    - "Fixed: the early drinking trial came from the lab that revived the idea, not the lab that proposed it. The card itself dates the idea to Allport."
    - "Fixed: the percentage-drift point was stated as fact with no source. It is now marked as untested in the library."
    - "Abstracts of Sparkman 2022, Bursztyn and Yang, and Foxcroft 2015 re-fetched; numbers match."
    - "Red-team re-audit 2026-12-13, verdict minor. All eight abstracts re-fetched on OpenAlex, plus Geiger 2025; numbers match. Fixed: added the 11-country null result for consensus correction, which the Sparkman and Andre notes log and the card omitted; 'most countries' and 'private choice' were not on an opened page and were removed; the trading line and the normalising line were unsourced and are now hedged."
    - "Second red-team re-audit 2026-12-13, verdict minor. Abstracts of Prentice 1993, Sparkman 2022, Andre 2024, Bursztyn and Yang 2022, Bursztyn 2020, Schroeder 1998, Foxcroft 2015 and Geiger 2025 re-fetched on OpenAlex; 6,119, 66 to 80%, 37 to 43%, 125, 69%, 434, 70, 44,958, the SMD range, 11 and 3,653 match. Fixed: 'fades within weeks' gave a time span no opened page states, replaced with the review's own finding; the one-off-choice boundary rested on one study and now says so."
glossary:
  pluralistic ignorance: Many group members privately hold one view while each wrongly believes most others hold a different view.
  second-order belief: A belief about what other people believe.
  norm correction: Telling people the measured, true distribution of others' views or behaviour.
theorist_fix_p8:
  date: '2026-12-26'
  agent: theorist
  triage:
  - 'work/cross-triage-rest.md (item R5, copied wording): pluralistic-ignorance, 1 row (reword)'
  opened:
  - 'Note bursztyn-2020-misperceived-norms read (Method; Key findings).'
  changes:
  - 'Evidence, correction bullet: the follow-up sentence reworded in my own words, in step with the ledger twin named in the triage. Meaning, numbers, names, hedges and links unchanged.'
  run_check: 'python3 tools/wording_check.py --offline --cross on this file after the edit: no prose hit on a changed line.'
  status_change: 'verified to draft, reviewer_agent cleared; needs the skeptic recheck.'
redteam_fix_r1: {date: 2026-12-26, changed: "Boundary and counter-evidence now state both climate correction tests, the null and the positive one, from the opened abstracts and the Andre note."}
carryback_p8: {date: 2026-12-26, added: [], thin_lines_changed: 3}
---
## Claim
Members of a group often misjudge what the others privately think, so a norm can persist that most of them do not support; correcting the misjudgement changes beliefs reliably and behaviour only sometimes.

## Mechanism
1. Each person holds a private view that departs from what they take to be the group norm.
2. Each person hides the doubt and acts in line with the perceived norm, to avoid disapproval.
3. Each person sees only the others' public behaviour and reads it as sincere.
4. Everyone concludes that they are the odd one out. The norm survives without private support.
5. Over time some people shift their private view toward the misread norm. Others feel alienated.
6. Credible public information about private views can break the loop, if people then expect others to act differently too.

## Boundary conditions
- It needs private views that are hard to observe and public behaviour that is easy to observe.
- Misperceptions are much larger for beliefs about out-groups.
- The first half (misperception is common) is far better supported than the second half (correction changes behaviour).
- In the sources here, correction clearly worked twice. One was a one-off choice: the Saudi job-search sign-up. The other was stated willingness: a United States experiment by the Andre team in which correcting norm misperceptions made people more willing to act on climate. That second study has no note of its own, is logged in [[andre-2024-climate-action-support]] and is not independent of it. A test of the same step in 11 countries was largely ineffective. Correction has worked poorly for a repeated habit such as drinking.

## Evidence
- History: the concept dates from Floyd Allport and his students Katz and Schanck. A historical review argues the error belongs to the social setting, not to defective individuals. [[ogorman-1986-discovery-pluralistic-ignorance]]
- Campus surveys: in four studies at one university, students rated themselves as less comfortable with campus drinking than the average student, and than their own friends. Over a semester men moved toward the misread norm. [[prentice-1993-pluralistic-ignorance]]
- United States, representative sample, N = 6,119: true support for climate policies was 66 to 80%. The average estimate was 37 to 43%. [[sparkman-2022-false-social-reality]]
- 125 countries, nearly 130,000 respondents: 69% said they would give 1% of income to fight climate change. Across countries, people guessed too low on their fellow citizens. [[andre-2024-climate-action-support]]
- Review with pooled data, 434 elicited perceptions: misperceptions are widespread and lean to one side. Information treatments shift the targeted belief. [[bursztyn-2022-misperceptions-about-others]]
- Correction, best case: Saudi men told the true level of peer support were more willing to sign their wives up for a job-search service. A follow-up some months on found their wives had more often applied for jobs and gone to interviews. No effect sizes verified. [[bursztyn-2020-misperceived-norms]]
- Correction, early trial: students in a session that explained pluralistic ignorance reported less drinking four to six months later than students in a comparison session. [[schroeder-1998-exposing-pluralistic-ignorance]]

Grade: contested, matching the ledger claim [[pluralistic-ignorance-is-common-and-correctable]]. The misperception half alone would grade higher.

## Best counter-evidence
- Cochrane review, 70 randomised trials, 44,958 students: correcting drinking norms moved outcomes by standardised mean differences of -0.06 to -0.21 at four months or more. The authors judge the benefit too small to matter. [[foxcroft-2015-social-norms-alcohol]]
- The pooled review reports that behaviour change after correction often appears only right after treatment. [[bursztyn-2022-misperceptions-about-others]]
- Two direct tests in the climate domain point in different directions. In 11 countries with 3,653 adults, people underestimated pro-climate views, and telling them the true consensus was largely ineffective for climate action, apart from a slight rise in willingness to voice a pro-climate opinion (abstract opened at OpenAlex, 2026-12-26). In a large sample of United States adults, the Andre team found that correcting misperceived norms made people more willing to act on climate and more supportive of climate policies, most of all among people sceptical about global warming (abstract opened at OpenAlex, 2026-12-26; it gives no follow-up period). Neither study has a note of its own; both are logged in [[andre-2024-climate-action-support]], and the first also in [[sparkman-2022-false-social-reality]]. The positive one comes from the team behind the 125-country survey, so it is not an independent check.
- The Saudi result is one study with no independent replication in a new sample. Its note lists two 2024 reproduction records on a reproduction platform; only the records were opened, so their results are not known. The early drinking trial came from the lab that revived the idea and had no untreated control.
- Measurement: guesses about percentages may drift toward the middle. No library source tests this here. Part of any gap from a true value near 75% may be a response artefact.

## Rival explanations
- Response artefact. People are bad at estimating percentages. The gap may reflect noise and a pull toward 50%, not a shared illusion.
- Desirability bias in the "true" figure. If people overstate their own virtue in surveys, actual support is inflated and the gap with it.
- Independent people responding to the same signal. Everyone consumes the same media, which over-represent loud minorities. Each person misjudges alone from the same skewed sample. No mutual concealment is needed.
- Selection, not influence. Visible actors are not a random draw. Heavy drinkers are seen drinking. Observers generalise from a selected sample.

## Real example
In the Saudi field experiment, most young married men privately approved of women working outside the home. They believed that similar men approved much less. A random subset was told the true level of support. Those men more often enrolled their wives in a job-search service, and their wives were more likely to have applied for outside work months later.

## How to use it
- Marketing and campaigns: measure private views first. If a silent majority exists, publish the real figure from a credible source. Never invent one. Fabricated consensus is [[synthetic-consensus]] and is out of scope.
- Trading: a visible consensus can hide private doubt among participants who fear standing out. This may raise the chance of a sharp repricing once doubt becomes public. No source here tests that, and it gives no timing. See [[reputational-herding]].

## How it fails or backfires
- Beliefs move and behaviour does not, or the behaviour change shows only right after treatment.
- The true figure is worse than the audience assumed. Publishing it can normalise the unwanted behaviour. See [[descriptive-and-injunctive-norms]].
- People do not believe the figure, or do not believe others will act on it.

## Diagnostic questions
1. Has anyone measured private views separately from public behaviour?
2. What does visible deviation cost in this group?
3. Do people believe they are the only one with doubts?
4. Is the visible sample of behaviour skewed toward a loud or extreme subset?
5. Is the target behaviour a one-off choice or a repeated habit?
