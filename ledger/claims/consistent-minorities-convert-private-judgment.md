---
id: consistent-minorities-convert-private-judgment
type: claim
claim: A consistent minority changes what people privately think more than what they say in public
grade: contested
supporting: [wood-1994-minority-influence-meta-analysis, moscovici-1969-consistent-minority]
opposing: [martin-2003-source-status-processing]
status: verified
author_agent: skeptic
reviewer_agent: librarian
last_checked: 2026-12-27
librarian_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 read. Every body sentence against the five cited notes (wood-1994, moscovici-1969, moscovici-1980, martin-2003, mlakar-2026). Line on missing reruns matches the moscovici-1980 note. Library grep: 7 notes, as the claim says. Units counted from author lists: 2 for, 1 against; contested stands in both directions. Carryback at score 3 read: Asch notes only, not on this claim. wording_check --offline --cross: 0 prose hits.", verdict: pass}
librarian_countersign_p8: {date: 2026-12-26, checked: "New claim, full check from scratch; every sentence read against its note. wood-1994 note: 97 experiments, largest impact on private and indirect measures, weaker on direct private and on public measures, consistency raises influence, authors explain weak direct effects by avoidance of a deviant source, no pooled sizes in the abstract, no bias test reported: match. moscovici-1969 note: groups of six, two confederates, blue slides called green, more green answers than control when consistent, minimal impact when inconsistent, discrimination test read as a perceptual shift, no sample size, 1995 Martin report on the afterimage studies with shifts after both sources: match. moscovici-1980 note: theory chapter read second-hand, predictions only: match. martin-2003 note: experiment 1 and experiment 2 as described, one lab, no preregistration, typed critique: match. mlakar-2026 note: 37 of 56 against 28 of 56, total effect whose interval touches zero, public choices: match. Lists: 3 slugs exist, all verified true; the 1969 study is listed as support for the consistency lever and the body says it reports no private-against-public contrast. Units: supporting 2 with one meta-analysis, so the count for solid is met on paper; contested is the lower grade and is justified because only one source tests the contrast. One history row, 2026-12-20, with its reason. The tests under What would change the grade are real and checkable (bias-corrected pooling, preregistered multi-lab replication, full-text reading of the 1994 paper). wording_check offline cross: 0 prose hits.", verdict: pass}
grade_history:
  - {date: 2026-12-20, grade: contested, reason: "first grading, phase 8 ledger gap W3: one meta-analysis reports the private-over-public pattern, and only for indirect measures; the second source is the founding study of the tradition that the meta-analysis pools and reports no private-against-public contrast; the two-process mechanism is disputed; no later pooling, replication or preregistered test is in the library"}
skeptic_fix_p8:
  date: 2026-12-20
  agent: skeptic
  task: 'new claim for HANDOFF W3; the review of map/2-social-influence/minority-influence/minority-influence-and-conversion.md asked for it'
  opened:
  - 'Notes read in full: wood-1994-minority-influence-meta-analysis, moscovici-1969-consistent-minority, moscovici-1980-conversion, martin-2003-source-status-processing, mlakar-2026-consistent-minorities-tipping. All verified true.'
  - 'https://api.openalex.org/works/doi:10.1037/0033-2909.115.3.323 (200): abstract rebuilt; 97 experiments; impact largest on private, indirect measures; weaker on direct private and on public measures; perceived consistency raises influence; is_retracted false.'
  - 'https://api.openalex.org/works/doi:10.2307/2786541 (200): abstract rebuilt; two of six call blue slides green; more green answers than control when consistent; minimal impact when inconsistent; a discrimination test read as a perceptual shift; no private-against-public contrast; is_retracted false.'
  - 'https://api.openalex.org/works/doi:10.1002/ejsp.146 (200): abstract rebuilt; two experiments, source status by argument quality; is_retracted false.'
  - 'https://api.openalex.org/works/doi:10.1002/ejsp.2420250402 (200): abstract of the 1995 afterimage replication that the moscovici-1969 note records; an outside find with no note, not counted in the lists.'
  searched: 'library grep for minority influence, conversion, Moscovici and afterimage: 7 notes; python3 tools/twins.py --slug for wood-1994 and moscovici-1969: no failed replication, critique or retraction recorded beyond those named in the body.'
  lists: 'mlakar-2026 and moscovici-1980 are cited in the body and sit in neither list: the first measures public choices in groups, the second is theory read second-hand.'
  grade_decision: 'contested. The count for solid is met on paper (two first authors, one meta-analysis) but the second source is not an independent test of the contrast in the claim.'
carryback_p8: {date: 2026-12-27, added: [], thin_lines_changed: 1}
---
## Why this grade

The claim has a pattern and a mechanism. The pattern has one pooled test. The mechanism is disputed. The card is [[minority-influence-and-conversion]] (contested).

The pattern. [[wood-1994-minority-influence-meta-analysis]] pooled 97 minority-influence experiments. A minority moved people most on measures that were private and only loosely tied to its message. It moved them less on direct private measures and on public ones. Minorities that looked more consistent moved people more (note, Key findings; abstract only, no pooled effect sizes). [[moscovici-1969-consistent-minority]] is the founding experiment. In groups of six, two confederates called blue slides green. When the pair said green every time, the other four gave more green answers than a control group. An inconsistent pair had minimal impact. The authors read a later colour discrimination test as a shift in perception (note, Key findings; abstract only, no sample size and no response rates).

Why not solid. The count is met on paper: two verified sources with different first authors, one of them a meta-analysis. It does not hold up.

- The two are not independent tests. The meta-analysis pools the experimental tradition that the 1969 study founded. Whether it includes that study was not read.
- Only the meta-analysis reports the contrast in the claim. The 1969 abstract compares answers given in the group with a control group. It reports no private measure set against a public one.
- The contrast holds for one kind of private measure. On direct private questions the minority's impact was weak, as it was in public. "More in private than in public" is true of indirect questions only.
- The pooled experiments predate preregistration, and the abstract reports no test for publication bias (note, Replication and critique).
- The sharpest form did not hold. The afterimage studies claimed a private shift in perception after a minority source. The moscovici-1969 note records a 1995 replication report (Martin, doi 10.1002/ejsp.2420250402, abstract opened; no note of its own). It says later attempts did not reproduce the conversion finding, and that afterimages shifted after majority and minority sources alike. It has no note, so it is in neither list.
- No later meta-analysis, replication or preregistered test of the private-over-public contrast is in the library (searched: library grep 2026-12-20 for minority influence, conversion, Moscovici and afterimage; 7 notes, of which the five cited here bear on the claim).

The mechanism. Moscovici's account says a minority makes people examine the issue itself, while a majority makes them compare and comply ([[moscovici-1980-conversion]]; a theory chapter read second-hand, so it shows what the theory predicts and no result). The meta-analysts explain the weak direct effects without a second process: people avoid being seen to side with a deviant source. [[martin-2003-source-status-processing]] cuts both ways. In experiment 1, strong arguments beat weak ones only when the source was a minority, which is the careful processing the theory predicts. In experiment 2, when the message argued for an outcome that would hurt the recipient, only the majority source got that scrutiny. These are two experiments from one lab, with no preregistration and no sample sizes in the abstract. The note is typed as a critique, so it sits in the opposing list.

Scope. Every source is a laboratory study of individual answers. The 1969 task used strangers and trivial stakes (moscovici-1969 note, Replication and critique). No field study with private attitudes measured before and after a minority campaign is in the library (same search). [[mlakar-2026-consistent-minorities-tipping]] tested consistency at group level in a coordination game: 37 of 56 groups with a consistent 25% minority tipped, against 28 of 56 with an inconsistent one, a total effect whose interval touches zero (note, Key findings). It measured public choices, not private judgment, so it is in neither list. The neighbouring claim on tipping is [[committed-minorities-flip-conventions]] (contested).

Not dead: nothing in the library overturns the pooled pattern for indirect private measures.

## What would change the grade

Up to solid, for a narrow version ("in laboratory experiments, minority sources move private, indirect measures more than public ones"):
- A second pooling with bias correction, or a preregistered multi-lab replication, by a team outside the original tradition, that finds the same contrast.
- A full-text reading of the 1994 meta-analysis that gives the pooled sizes for the three kinds of measure and says whether the direct private effect differs from the public one.

Up for the mechanism:
- A preregistered test that separates closer examination of the issue from avoidance of a deviant label, for example by varying whether anyone can see the recipient's answer while holding the message constant.

Down to dead:
- A bias-corrected pooling in which the advantage on indirect private measures disappears.
- A large preregistered replication of the blue-green design in which a consistent minority moves neither public nor private answers.

Needed in the library: source notes for the 1995 and 1998 afterimage replication reports, and for the single-process models that the moscovici-1980 note names as having no source note here (Latané and Wolf; Tanford and Penrod).
