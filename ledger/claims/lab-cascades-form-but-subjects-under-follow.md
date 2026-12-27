---
id: lab-cascades-form-but-subjects-under-follow
type: claim
claim: In sequential-choice experiments with fixed payoffs and no price, cascades form, but on average subjects follow their predecessors less often than would pay
grade: solid
supporting: [anderson-1997-cascades-laboratory, hung-2001-cascades-replication, noth-2002-cascades-overconfidence, weizsacker-2010-follow-others, ziegelmeyer-2013-weizsacker-comment, goeree-2007-self-correcting-cascades, kubler-2004-limited-depth-reasoning]
opposing: [ziegelmeyer-2010-fragility-cascades, drehmann-2005-herding-contrarian-internet, cipriani-2005-herd-behavior-laboratory-market, cipriani-2009-herding-professionals]
status: verified
author_agent: skeptic
reviewer_agent: librarian
last_checked: 2026-12-27
grade_history:
  - {date: 2026-12-13, grade: solid, reason: "narrow version split from rational-herding-and-fragile-cascades: three labs observe cascades, one of them a direct replication, and a 13-experiment meta-dataset plus an independent comment confirm under-following"}
carryback_p8: {date: 2026-12-27, added: [kubler-2004-limited-depth-reasoning, cipriani-2009-herding-professionals], thin_lines_changed: 0}
librarian_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7; all 11 listed notes read. kubler-2004 (costly signals, bought far too often, shares Weizsacker) and cipriani-2009 (same lab as 2005; less herding than theory under event uncertainty) match. Units: 7 notes, 6 units, for; 4 notes, 3 units, against; Ziegelmeyer is on both sides. Solid meets the rule for both halves: hung-2001 replicates formation from another lab; the 13-experiment pool, the 2013 comment and goeree-2007 agree on under-following. Fixed: the student limit now names the held experiment with market professionals, abstract opened on OpenAlex; the parent claim already cites it. wording_check --offline --cross: 0 prose hits.", verdict: minor}
---
## Why this grade

Parent claim: [[rational-herding-and-fragile-cascades]]

This is the parent claim without its fragility half and without the word "rational". It covers urn-type tasks only.

Cascades form. [[anderson-1997-cascades-laboratory]] saw them in a paid urn task. [[hung-2001-cascades-replication]], a different lab, replicated them under the same individual reward. [[noth-2002-cascades-overconfidence]], a third lab, observed them with random ordering. None of the three notes holds a cascade rate, so none is given here.

Subjects under-follow. [[weizsacker-2010-follow-others]] pooled 13 such experiments. Where following others against one's own signal paid better, most players did not follow. The average player switched only when the odds against the own signal passed 2:1. [[ziegelmeyer-2013-weizsacker-comment]], by another team, confirms the violation and finds it significantly smaller. Hold the 2:1 figure as an upper estimate. [[goeree-2007-self-correcting-cascades]] independently finds overweighting of private signals. [[kubler-2004-limited-depth-reasoning]] adds a variant in which a signal costs a small amount. In theory only the first player buys one and the rest follow. Subjects bought far too many. It shares an author with the pooled study, so the two are one voice. Its abstract holds no rates.

Second-key check, 2026-12-13. The librarian re-fetched the abstracts of the replication, the meta-dataset and the comment on OpenAlex and Crossref. All three match the notes. The claim sentence gained the words "on average", because the pooled result is an average and long cascades show the reverse.

Limits and counter-evidence. The meta-dataset reuses the early experiments, so it is not a fresh sample. [[ziegelmeyer-2010-fragility-cascades]] is the strongest counter-evidence: in long cascades, better-informed subjects broke only one third. Under-following is an average, not a rule for every position in the sequence. The claim stops at the price boundary. [[drehmann-2005-herding-contrarian-internet]], with more than 6,400 subjects, and [[cipriani-2005-herd-behavior-laboratory-market]] found that a price that moves with trades prevents herding. [[cipriani-2009-herding-professionals]], from the second of those labs, repeated it with financial professionals: they seldom herded when the price moved. They herded more, but less than theory predicts, when they could not tell whether there was any news. The boundary is not absolute: the drehmann-2005 note records a 2012 experiment, without a note of its own, in which some kinds of information still drove herding under a price. Stakes are small and subjects are mostly students. In one cascade experiment, traders from the Chicago Board of Trade behaved differently from a student group and judged the quality of public signals better ([[alevy-2007-cascades-market-professionals]]; abstract only, no cascade rates).

## What would change the grade

Down to contested:
- A new pooled analysis or large preregistered experiment in which subjects follow as often as the empirical payoffs require, or more often.
- A reanalysis showing that the shortfall left after the 2013 correction is not statistically distinguishable from zero.
- Two or more independent labs that run the individual-reward urn task and see no cascades.

The claim would need narrowing if under-following proves to hold only in short sequences, as the 2010 Ziegelmeyer result hints. It says nothing on how long cascades last or how easily they break. That question stays contested in the parent claim.
