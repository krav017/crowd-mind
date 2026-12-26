---
id: collective-effervescence-bonds-ritual-crowds
type: claim
claim: Synchronized ritual gatherings raise bonding and wellbeing among participants
grade: contested
supporting: [paez-2015-perceived-emotional-synchrony, pizarro-2022-collective-effervescence-meta, tewari-2012-mass-gatherings-wellbeing, khan-2016-collective-participation-identity, rennung-2016-synchrony-prosociality-meta]
opposing: [atwood-2022-expectancy-synchrony]
status: verified
author_agent: skeptic
reviewer_agent: librarian
last_checked: 2026-12-26
librarian_countersign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read; one changed paragraph, one removed request and one list entry. Atwood paragraph against the atwood-2022 note (Method; Key findings; Replication and critique): most synchrony studies lack adequate controls for experimenter bias, several outside replications with such controls did not recover the effects, the abstract neither names nor counts them, preregistered expectation study with people who never moved in synchrony, expectations matched the published pattern including the nulls, designs cannot rule out expectancy, no proof of no effect: all match. Lists: 6 slugs exist, all verified true (khan-2016 reads draft pending the g-k signatures). atwood-2022 as opposing is fair. Units: supporting 4, opposing 1. Grade contested follows: the causal leg is challenged. No grade change. wording_check offline cross: 0 prose hits.", verdict: pass}
grade_history:
  - {date: 2026-12-13, grade: contested, reason: "seed grade from the build brief"}
skeptic_fix_p8:
  date: 2026-12-20
  agent: skeptic
  triage:
  - 'absence-triage-T1: X0045 (S-A), both lines'
  opened:
  - 'library/frontier-2020s/atwood-2022-expectancy-synchrony.md, read in full (verified: true, evidence_type critique).'
  - 'https://api.openalex.org/works/doi:10.1162/opmi_a_00067 (200): abstract rebuilt; review of controls, failed replications with added controls, preregistered expectancy experiment match; is_retracted false.'
  changes:
  - 'Why this grade, counter-evidence paragraph: the stale not-in-the-library line now cites the note and states what the paper does and does not show.'
  - 'What would change the grade: the closing request for a note is deleted; the note exists.'
  lists: 'atwood-2022-expectancy-synchrony added to opposing (the list was empty): it is the main challenge to the experimental leg.'
  grade_effect: none; contested stands.
  twins: 'python3 tools/twins.py --slug atwood-2022-expectancy-synchrony: copies in map/3-emotion-identity/collective-emotion/collective-effervescence.md and map/8-movements-physical-crowds/ritual-crowds/festival-crowds.md agree; no other ledger copy.'
  status_change: verified to draft; reviewer_agent cleared; needs the librarian countersign.
---
## Why this grade

The association is consistent. Cause in real crowds is not shown, and the laboratory evidence has an open challenge.

Field evidence:

- [[tewari-2012-mass-gatherings-wellbeing]] followed 416 pilgrims and 127 controls at a month-long Hindu festival. Pilgrims reported a rise in well-being relative to controls. [[khan-2016-collective-participation-identity]] is the same project and found stronger identification one month later. Attendance was self-selected. All measures are self-report.
- [[paez-2015-perceived-emotional-synchrony]] links felt emotional unison at marches and demonstrations to identity and positive affect. Four studies: two correlational, one semi-longitudinal, one experimental. Synchrony is self-reported.
- [[pizarro-2022-collective-effervescence-meta]] pools 50 studies with 182,738 participants. Effervescence correlates with group identity, r = 0.52 in demonstrations. The team overlaps with the 2015 paper. The pooled figures are correlations between self-reports.

Experimental evidence:

- [[rennung-2016-synchrony-prosociality-meta]] pools 60 experiments and finds a medium effect of synchrony on prosociality. It is independent of the field teams. The effect is moderated by experimenter effects. The settings are pairs and small groups, not crowds.

Counter-evidence: [[atwood-2022-expectancy-synchrony]]. Its review found that most published synchrony studies lack adequate controls for experimenter bias, and that several outside attempts to replicate with such controls added did not recover the original effects; the abstract neither names nor counts them. In its preregistered experiment, people who never moved in synchrony expected the published pattern, nulls included (note, Key findings; Replication and critique; abstract only). It shows that the existing designs cannot rule out expectancy. It does not show that synchrony has no effect.

Not counted: [[mogan-2017-synchrony-meta]] and [[xygalatas-2013-extreme-rituals]], whose results were not read. [[durkheim-1912-elementary-forms]] is the origin of the idea and is history, not evidence.

Why not solid: on paper there are independent sources and a meta-analysis. But the meta-analysis of experiments does not cover gatherings, the meta-analysis of gatherings is correlational, and the expectancy critique is unanswered. Why not dead: no study shows gatherings fail to bond.

## What would change the grade

Up to solid: a preregistered field study at a real gathering with a comparison group, behavioural measures of bonding and blind coding, repeated by a second team. Or lab replications with blinded experimenters that still find the synchrony effect.

Down: blinded, preregistered replications that find no synchrony effect, plus field studies where the well-being gain vanishes after matching attendees to controls on prior religiosity and health.
