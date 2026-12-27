---
id: ego-depletion
type: claim
claim: Self-control is a limited resource that is depleted by use
grade: dead
supporting: [baumeister-1998-ego-depletion, hagger-2010-ego-depletion-meta-analysis, dang-2021-ego-depletion-multilab]
opposing: [hagger-2016-ego-depletion-rrr, vohs-2021-ego-depletion-multisite, carter-2015-depletion-meta-analysis]
status: verified
author_agent: skeptic
reviewer_agent: librarian
last_checked: 2026-12-27
librarian_countersign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read; one reworded sentence. The old wording is in git history at ebc3b01 and is not repeated here, since it carried the copied run. New: the confirmatory Bayesian test favoured no effect by a factor of 4 over an alternative centred on 0.30. Same factor, same direction and same alternative as the old sentence, and it matches the vohs-2021 note (Method: informed prior centred on 0.30; Key findings: the null made the data 4 times more likely than the informed alternative). No number changed. Lists: 6 slugs exist, all verified true (hagger-2010 reads draft pending the g-k signatures). Grade dead re-read against the rule: two multi-lab preregistered projects with different first authors found effects near zero, and the body states the Dang result (d = 0.10) fairly as the strongest counter-evidence. Unchanged since 2026-12-13; no history row owed. wording_check offline cross: 0 prose hits.", verdict: pass}
grade_history:
  - {date: 2026-12-13, grade: dead, reason: "seed grade from the build brief"}
skeptic_fix_p8:
  date: 2026-12-26
  agent: skeptic
  triage:
  - 'work/cross-triage-rest.md, item R5: line 21, class reword'
  opened:
  - 'library/frontier-2020s/vohs-2021-ego-depletion-multisite.md, Method and Key findings read as they stood on 2026-12-26 (verified: true): Bayesian analysis, informed prior centred on 0.30, factor of 4 for the null.'
  - 'Cached Europe PMC abstract of the Vohs paper, read 2026-12-26: the factor of 4 belongs to the confirmatory Bayesian analysis; the exploratory full-sample analysis is reported apart.'
  changes:
  - 'Why this grade, Vohs passage, Bayes sentence: an 11-token run shared with the source abstract reworded. The factor of 4 and the 0.30 are unchanged. The sentence now names the test as confirmatory and Bayesian and the 0.30 as the centre of the alternative, as the note and the abstract give them.'
  grade_effect: 'none; dead stands. No changelog row.'
  status_change: 'verified to draft; reviewer_agent cleared; needs the librarian countersign.'
carryback_p8: {date: 2026-12-27, added: [], thin_lines_changed: 1}
librarian_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7; six notes read, Dang 2025 abstract opened (10.1177/18344909251386084: 14 samples, 2,078 people, 0.31 to 0.35, not retracted). Ten shared authors between the 2016 and 2021 projects as the vohs note lists them, so one unit; carter-2015 a second; dang-2021 a third with four and two shared names stated in its note. Dead signable for the resource claim as worded: near zero in both projects, no resource measured. The upgrade trigger is stated and may be met once Dang 2025 has a note.", verdict: pass}
---
## Why this grade

The claim as popularly stated needs a clear drop in self-control after effort. Large preregistered tests find a drop near zero.

The origin is [[baumeister-1998-ego-depletion]]: four experiments, including the radish and chocolate study. [[hagger-2010-ego-depletion-meta-analysis]] pooled 83 published studies and found a medium effect, d = 0.62. That note records a 2014 reanalysis of the same data whose corrected effect was no different from zero. [[carter-2015-depletion-meta-analysis]] then applied bias-sensitive tests and found very little evidence that the effect is real. The carter note records a 2016 rebuttal, co-written by the originator of the model, that disputes its study choices and correction methods.

New data settled most of it. [[hagger-2016-ego-depletion-rrr]] ran one protocol in 23 labs with 2,141 participants: d = 0.04, with a 95% interval from -0.07 to 0.15. [[vohs-2021-ego-depletion-multisite]] ran 36 labs with 3,531 participants and two procedures meant to tax self-control. The confirmatory result was d = 0.06, not significant. The confirmatory Bayesian test favoured no effect by a factor of 4 over an alternative centred on an effect of 0.30. The two projects have different first authors and separate data, but they share ten authors ([[vohs-2021-ego-depletion-multisite]], Replication and critique), so they count as one source. The first was led by the author of the supporting meta-analysis.

The strongest counter-evidence with a source note is [[dang-2021-ego-depletion-multilab]], also preregistered: 12 labs, 1,775 participants, d = 0.10, significant. After an exclusion that was not preregistered, the error rate, its primary outcome, stayed at 0.10 (0.00 to 0.21); only reaction time rose, to 0.16. The Vohs project also found d = 0.08 in an exploratory full-sample analysis, and a larger effect among people who reported fatigue. So a small after-effect of hard mental work is not ruled out.

That does not rescue the claim. An effect of 0.04 to 0.16 is a fraction of 0.62. A small dip after a tiring task fits fatigue or boredom. It does not show a resource that runs down. The originators replied to the 2016 report; the content of that reply was not opened.

An outside find points higher. Dang and colleagues (2025, DOI 10.1177/18344909251386084) used a hard first task of 30 to 40 minutes. The dang-2021 note records d = 0.35 against an equally long easy task, in 14 samples with 2,078 people; five samples were preregistered. Against a short task it was d = 0.31, in ten samples, with no registered comparison. The paper gives no pooled figure for the registered samples, comes from the team of the 2021 study, and measured no resource. It has no source note here, so it carries no grade weight and the grade stays `dead`.

Boundary: the tests graded here cover short laboratory tasks done in sequence. No source in either list tests long real-world strain.

## What would change the grade

Up to contested:
- A preregistered multi-lab confirmatory test that finds d of 0.2 or more, with the interval excluding zero. The registered part of Dang 2025 may already meet this. It needs a librarian's source note, then a fresh grade.
- A direct test of the resource part: a pre-specified, measurable resource that falls with effort and whose fall predicts the later failure.
- Preregistered field evidence that long, real self-control demands cause later lapses, with fatigue and boredom measured as rivals.

A narrower claim could be graded on its own: sustained mental effort causes a very small drop in later task performance. The Dang 2021 result and the Vohs exploratory result would support it. "Very small" may hold only for short first tasks.
