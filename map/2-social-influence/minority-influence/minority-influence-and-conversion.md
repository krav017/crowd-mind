---
id: minority-influence-and-conversion
type: model-card
title: Minority influence and conversion
branch: 2
grade: contested
sources: [moscovici-1980-conversion, moscovici-1969-consistent-minority, wood-1994-minority-influence-meta-analysis, martin-2003-source-status-processing, mlakar-2026-consistent-minorities-tipping, asch-1956-minority-of-one, franzen-2023-asch-replication, perrin-1981-asch-child-of-time, friend-1990-asch-misinterpretation]
related: [committed-minorities, normative-conformity, informational-conformity, preference-falsification, pluralistic-ignorance, elaboration-likelihood-model, source-credibility, social-identity-theory, threshold-models]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-27
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7, every changed sentence, against the franzen-2023, perrin-1981 and friend-1990 notes; martin-2003, wood-1994, moscovici-1969 and moscovici-1980 re-read for the lines that lean on them. Thin line holds: the moscovici-1980 note says the single-process papers have no note, and grep finds none. Candidates lalancette-1990, bond-1996 and mori-2010 concern majority pressure, a point the card already carries. Agrees with claim consistent-minorities-convert-private-judgment, contested.", verdict: pass}
skeptic_recheck_4_p8: {date: 2026-12-26, checked: "One stale clause, raised in work/fix-theorist-5-handoffs.md and work/recheck-r4-cards-A-fails.md. Ledger claim consistent-minorities-convert-private-judgment read as it stands: grade contested, status verified, reviewer_agent librarian. Its Why this grade still gives the reason the card states: only the meta-analysis reports the private-over-public contrast, and the contrast holds for indirect private measures, not direct ones. No other body line read or changed.", verdict: minor, fixes: ["Wording only, no substance: in the grade paragraph, '(contested; the claim file is a draft awaiting its countersign)' now reads '(contested)'. The claim was countersigned by the librarian on 2026-12-26, so the second half was stale. Grade, link and reason unchanged."]}
skeptic_recheck_p8: {date: 2026-12-26, checked: "git diff ebc3b01: two sentences added to the grade paragraph (ledger link with its grade and reason); no other body line changed. Compared with ledger claim consistent-minorities-convert-private-judgment as it stands (contested, status draft, countersign owed): only the meta-analysis reports the private-over-public contrast, and the contrast holds for indirect private measures, not direct ones. Compared with the Key findings of the wood-1994-minority-influence-meta-analysis note (verified): largest impact on private, indirect measures; weaker on direct private and on public measures. Label contested equals the claim grade today; card grade contested, not above the ledger. The words about the claim file being a draft are true today and should be cut when the claim is countersigned. wording_check --offline --cross --paths: 0 prose hits in this file.", verdict: pass}
theorist_fix_p8:
  date: '2026-12-26'
  agent: theorist
  triage:
  - 'work/fix-skeptic-ledger-2-handoffs.md, theorist section: the card had no ledger line; the claim now exists'
  opened:
  - 'ledger/claims/consistent-minorities-convert-private-judgment.md read as it stands (contested, status draft, countersign owed). Note wood-1994-minority-influence-meta-analysis read (Key findings). No page outside the repository opened; no number changed.'
  changes:
  - 'Evidence, grade paragraph: two sentences added. They link the new ledger claim with its grade and give its reason: the private-over-public pattern rests on one meta-analysis and holds for indirect private measures only.'
  status_change: 'verified to draft, reviewer_agent cleared; needs the skeptic recheck.'
glossary: {conversion: "a private or delayed shift in judgment that the person does not show in public", validation: "examining the issue itself to work out why a dissenting source holds its view", behavioural style: "how a minority acts over time, above all whether it repeats the same position without wavering", indirect measure: "a question on a topic related to the minority's message but not the message itself"}
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "grade contested confirmed: one meta-analysis (Wood 1994) plus one primary study from the tradition it pools; no independent replication or preregistered test; no ledger claim exists for this card to out-grade"
    - "abstracts of wood-1994 and moscovici-1969 re-opened via OpenAlex; card statements match"
    - "Claim: 'almost nobody sides with it in public' overstated the meta-analysis; changed to 'few side'"
    - "Best counter-evidence: the afterimage sentence said the outcome was unverified; replaced with the outcome read in the opened abstract of Martin 1995 (doi 10.1002/ejsp.2420250402), now recorded in the moscovici-1969 note"
    - "How it fails: 'reads as dogmatism and blocks public change' went beyond the source; softened and linked to mlakar-2026"
theorist_fix_r6:
  date: 2026-12-20
  agent: theorist
  changes:
    - "Boundary conditions, Mlakar line (g3 F6-1 twin; line 43). Old: consistency reads as confidence and as refusal to compromise. New: adds the design (groups of 12, 25% bot minority) and the net result, 37 of 56 vs 28 of 56, total effect interval touching zero; group tipping, not private opinion. Note mlakar-2026-consistent-minorities-tipping, Method and Key findings."
    - "How it fails, Mlakar line (line 77): net effect small, cost offset by confidence. Same note, Key findings."
recheck_r6:
  date: 2026-12-20
  agent: skeptic
  verdict: pass
  checked:
    - "Findings handled: sweep g3 F6-1 twins (old lines 43 and 77)."
    - "Boundary conditions, Mlakar line, against mlakar-2026-consistent-minorities-tipping: groups of 12, 25% bot minority (Method); confidence and uncompromising readings roughly cancel (Thesis, Key findings); 37/56 against 28/56; total effect interval touches zero (0.17, -0.01 to 0.36); group tipping in a coordination game, not private opinion. Match. How it fails line: net effect small, cost offset by confidence. Match."
    - "All six sources verified true and status verified. Grade contested unchanged."
    - "Own words: no 7-token run shared with the OpenAlex abstract of mlakar-2026 (script, whole body)."
  opened:
    - "https://api.openalex.org/works/doi:10.1038/s41598-026-39481-9 (200)"
    - "Library note mlakar-2026-consistent-minorities-tipping"
carryback_p8: {date: 2026-12-26, added: [franzen-2023-asch-replication, perrin-1981-asch-child-of-time, friend-1990-asch-misinterpretation], thin_lines_changed: 1}
---
## Claim
A minority that holds one position consistently can shift what majority members privately think on related questions, even when few side with it in public.

## Mechanism
This is Moscovici's account, described as history and graded against later evidence.

1. A minority states a position that breaks with the majority view.
2. It repeats that position every time. Consistency signals certainty.
3. Majority members face a conflict. They cannot dismiss the minority as random error.
4. Agreeing in public is costly, because it means siding with a deviant source. So public answers barely move.
5. To resolve the conflict, some people examine the issue itself. Moscovici called this validation. He contrasted it with comparison, where people look at who disagrees with them and go along with the larger number.
6. The closer look shifts private judgment. The shift appears on private, indirect or delayed measures. Moscovici named this conversion.

Step 5, two separate processes, is the disputed part ([[moscovici-1980-conversion]]).

## Boundary conditions
- Consistency is required. An inconsistent minority had minimal impact in [[moscovici-1969-consistent-minority]].
- The effect is strongest where the answer is private and only loosely tied to the minority's message. It is weak on direct and public measures ([[wood-1994-minority-influence-meta-analysis]]).
- Personal stakes can reverse the processing pattern. When a message argues for an outcome that would hurt the recipient, the majority's message gets the careful scrutiny ([[martin-2003-source-status-processing]]).
- Rigid consistency carries a cost when the goal is public change. It reads as confidence and also as refusal to compromise ([[mlakar-2026-consistent-minorities-tipping]], Key findings). In that study, groups of 12 with a 25% bot minority, the two readings roughly cancelled: 37 of 56 groups with a consistent minority tipped against 28 of 56 with an inconsistent one, a total effect whose interval touches zero (same note, Method and Key findings). It measured group tipping in a coordination game, not private opinion.

## Evidence
- [[moscovici-1969-consistent-minority]]: a laboratory experiment. Groups of six judged slides that were objectively blue. Two confederates called them green. When the two said green every time, naive participants gave significantly more green answers than a control group. The often-quoted percentages are not verified here.
- [[wood-1994-minority-influence-meta-analysis]]: a meta-analysis of 97 experiments. Minority impact was largest on private, indirect measures and smaller on direct private and public ones. Minorities seen as especially consistent had more influence.
- [[martin-2003-source-status-processing]], experiment 1: strong arguments beat weak ones when the source was a minority, and not when it was a majority. That is the sign of careful processing the theory predicts.
- [[moscovici-1980-conversion]] supplies the theory. Its note rests on a secondary description, so it shows what the theory predicts, not a result.

Grade: contested. One primary study and one meta-analysis support the private-shift pattern. The meta-analysis pools the same experimental tradition, and no later meta-analysis or preregistered replication is in the library. The ledger claim is [[consistent-minorities-convert-private-judgment]] (contested). Its reason: only the meta-analysis reports a private-over-public contrast, and that contrast holds for indirect private measures, not for direct ones.

## Best counter-evidence
- The meta-analysts themselves explain the weak direct effects by normative pressure: people avoid being seen with a deviant source. That reading needs no second process.
- [[martin-2003-source-status-processing]], experiment 2, reverses the theory under personal stakes. Only the majority source produced careful processing when the message threatened the recipient.
- The strongest form of the claim, that a minority changes what people perceive, is the weakest point. The related afterimage studies did not hold up well: a 1995 replication report says later attempts failed to reproduce the conversion finding, and it found shifts after majority and minority sources alike, which fits closer attention to the slide ([[moscovici-1969-consistent-minority]]).
- Majority pressure is itself partial. Most answers stayed independent in [[asch-1956-minority-of-one]], so the majority route is not plain compliance. A 2023 replication with 210 participants found a 33% error rate, which leaves about two thirds of critical answers independent ([[franzen-2023-asch-replication]]); one earlier rerun among British students found compliance on 1 of 396 critical trials ([[perrin-1981-asch-child-of-time]]); and an audit of textbooks found the yielding story had been inflated over time ([[friend-1990-asch-misinterpretation]]). See [[conformity-under-ambiguity-and-unanimity]], graded contested.

## Rival explanations
- **One process, not two.** Influence may simply scale with the number of sources, so minorities work like majorities, only less. The single-process papers are not yet in the library (searched 2026-12-26: library for single process and social impact theory; no note).
- **Independent people responding to the same signal.** Private opinion may drift because the evidence changed for everyone. The minority only saw it first.
- **Selection, not influence.** People already leaning toward the minority view are the ones who listen, stay and later agree.
- **Novelty.** An unexpected position draws scrutiny whoever holds it. See [[elaboration-likelihood-model]].
- **Identity.** Ingroup minorities may persuade where outgroup ones do not ([[social-identity-theory]]).

## Real example
The documented event is the 1969 colour experiment itself. Two people who said "green" on every blue slide pulled some answers from four others, and an inconsistent pair did not. No field case with private attitudes measured before and after a minority campaign is in the library. Movement histories told as conversion stories cannot separate conversion from the rivals above.

## How to use it
- Marketing and sales: a challenger with real evidence should keep one message constant across time and channels. Expect private reconsideration long before public endorsement. Measure with anonymous and indirect questions, not public statements.
- Markets: this card describes how a persistent dissenting analysis might gain private credence before positions or public calls change. It gives no timing and no direction.
- Analysis: public headcounts can understate private movement. See [[preference-falsification]] and [[pluralistic-ignorance]].
- Real proof only. A staged minority is out of scope.

## How it fails or backfires
- Wavering undoes the signal of certainty.
- Rigid repetition can read as refusal to compromise, which impeded group tipping in [[mlakar-2026-consistent-minorities-tipping]]. There the cost was offset by a look of confidence, so the net effect of consistency was small (Key findings).
- An outgroup minority is dismissed unexamined.
- Private shifts may never surface if public costs stay high.

## Diagnostic questions
1. Has the minority held one position without wavering, and for how long?
2. Do anonymous or indirect measures show movement that public statements do not?
3. Does the audience see the minority as part of its own group?
4. Did the evidence itself change during the period, so that people could have moved alone?
5. Were the people who moved already leaning that way?
