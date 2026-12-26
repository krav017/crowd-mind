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
last_checked: 2026-12-26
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
---
## Why this grade

The claim as popularly stated needs a clear drop in self-control after effort. Large preregistered tests find a drop near zero.

The origin is [[baumeister-1998-ego-depletion]]: four experiments, including the radish and chocolate study. [[hagger-2010-ego-depletion-meta-analysis]] pooled 83 published studies and found a medium effect, d = 0.62. [[carter-2015-depletion-meta-analysis]] then applied bias-sensitive tests and found very little evidence that the effect is real.

New data settled most of it. [[hagger-2016-ego-depletion-rrr]] ran one protocol in 23 labs with 2,141 participants: d = 0.04, with a 95% interval from -0.07 to 0.15. [[vohs-2021-ego-depletion-multisite]] ran 36 labs with 3,531 participants and two procedures meant to tax self-control. The confirmatory result was d = 0.06, not significant. The confirmatory Bayesian test favoured no effect by a factor of 4 over an alternative centred on an effect of 0.30. These two projects have different first authors. The first was led by the author of the supporting meta-analysis.

The strongest counter-evidence is [[dang-2021-ego-depletion-multilab]], also preregistered: 12 labs, 1,775 participants, d = 0.10, significant, and 0.16 after exclusions. The Vohs project also found d = 0.08 in an exploratory full-sample analysis, and a larger effect among people who reported fatigue. So a small after-effect of hard mental work is not ruled out.

That does not rescue the claim. An effect of 0.04 to 0.16 is a fraction of 0.62. A small dip after a tiring task fits fatigue or boredom. It does not show a resource that runs down. The originators replied to the 2016 report; the content of that reply was not opened.

Boundary: the tests cover short laboratory tasks done in sequence. Long real-world strain was not tested.

## What would change the grade

Up to contested:
- A preregistered multi-lab confirmatory test that finds d of 0.2 or more, with the interval excluding zero.
- A direct test of the resource part: a pre-specified, measurable resource that falls with effort and whose fall predicts the later failure.
- Preregistered field evidence that long, real self-control demands cause later lapses, with fatigue and boredom measured as rivals.

A narrower claim could be graded on its own: sustained mental effort causes a very small drop in later task performance. The Dang result and the Vohs exploratory result would support it.
