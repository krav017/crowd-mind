---
id: nudges-reliably-change-behaviour
type: claim
claim: "Nudges reliably change behaviour"
grade: contested
supporting: [mertens-2021-effectiveness-of-nudging, jachimowicz-2019-default-effects-meta-analysis, dellavigna-2022-rcts-to-scale]
opposing: [maier-2022-nudging-publication-bias, szaszi-2022-no-large-consistent-nudge-effects, dellavigna-2022-rcts-to-scale]
status: verified
author_agent: skeptic
reviewer_agent: librarian
last_checked: 2026-12-13
grade_history:
  - {date: 2026-12-13, grade: contested, reason: "seed grade from the build brief"}
---
## Why this grade
The claim is true in a weak form and false in the form usually sold.

For: [[mertens-2021-effectiveness-of-nudging]] pooled more than 200 studies and reported an average of d = 0.45. [[jachimowicz-2019-default-effects-meta-analysis]] pooled 58 default studies and found d = 0.68. Both are uncorrected averages from published studies. The Mertens paper also needed a publisher correction, in part for data from a retracted paper.

Against: two reanalyses of the Mertens data show the average collapses after correction for publication bias. [[maier-2022-nudging-publication-bias]] gets d = 0.04. [[szaszi-2022-no-large-consistent-nudge-effects]] gets values from -0.01 to 0.08 and stresses very large spread between studies. The two letters use the same dataset, so they are one line of evidence, and bias-correction models rest on assumptions.

The decisive source cuts both ways, so it is listed on both sides. [[dellavigna-2022-rcts-to-scale]] covers all 126 trials run by two US nudge units, 23 million people, with no selective publication. The average effect was 1.4 percentage points, against 8.7 in academic journals. It is clearly above zero and about one sixth of the published figure.

Boundary: defaults hold up better. Maier found the evidence undecided for structure nudges, and Szaszi names defaults as the likely exception. The size of 0.68 is still probably too high.

Why not `solid`: "reliably" fails. Effects vary widely, many may be near zero, and the supporting meta-analyses are not independent of the bias they suffer from. Why not `dead`: complete field data show a real, small average effect. A split claim would grade differently: "light-touch nudges produce small average effects at scale" is close to `solid`; "nudges produce medium effects across domains" is close to `dead`.

## What would change the grade
- Up to `solid` for the weak form: a second complete, unselected set of trials from different units or countries that shows a small positive average, similar to [[dellavigna-2022-rcts-to-scale]]. Megastudies that test many nudges under one preregistered protocol would also count.
- Up for defaults: a bias-corrected or registered-report meta-analysis of default effects that still finds a clear positive effect. Defaults should then get their own claim file.
- Down to `dead` for the claim as stated: further unselected field sets show averages that cannot be told from zero, or large preregistered replications of the best-known nudges fail.
- A method to predict in advance which nudge works in which setting, validated out of sample, would justify the word "reliably". None is in the library.
