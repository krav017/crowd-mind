---
id: network-contagion-of-obesity-and-happiness
type: claim
claim: Obesity and happiness spread through friendship networks
grade: contested
supporting: [christakis-2007-spread-obesity, fowler-2008-spread-happiness, vanderweele-2011-sensitivity-contagion]
opposing: [shalizi-2011-homophily-contagion, cohen-cole-2008-obesity-contagious, cohen-cole-2008-implausible-network-effects, lyons-2011-evidence-poor-medicine, aral-2009-influence-homophily]
status: draft
author_agent: skeptic
reviewer_agent:
last_checked: 2026-12-27
grade_history:
  - {date: 2026-12-13, grade: contested, reason: "seed grade from the build brief"}
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "stated the Datar and Nicosia result in full (odds of obesity; self-selection and built environment not supported as explanations), re-read on OpenAlex"
carryback_p8: {date: 2026-12-27, added: [aral-2017-exercise-contagion, coviello-2014-detecting-emotional-contagion, kramer-2014-facebook-emotional-contagion, parkinson-2009-affecting-others, kross-2019-counting-emotion-words], thin_lines_changed: 2, lists: "supporting and opposing unchanged; the five added studies concern neighbouring outcomes and stand in the body only"}
---
## Why this grade

The clustering is real. The causal step is not established.

Support. [[christakis-2007-spread-obesity]] followed 12,067 people in one cohort for 32 years. A friend becoming obese went with a 57% higher chance of becoming obese (95% CI 6 to 123). [[fowler-2008-spread-happiness]] used 4739 people from the same cohort. A happy friend living within a mile went with a 25% rise (95% CI 1% to 57%). Both papers come from one team and one dataset, so they count as one line of evidence. Both are observational. Every interval has a lower bound near zero. The only independent support for these two estimates is [[vanderweele-2011-sensitivity-contagion]]. It finds the obesity estimate fairly robust to hidden confounding and the happiness estimate less so. It adds no new data.

Better designs exist for neighbouring outcomes, not for these two. They are named here and not listed as support. [[aral-2017-exercise-contagion]] used local weather as an outside push on about 1.1 million runners and found that running spreads between friends; the authors say this may not carry over to other health behaviours. For mood, a Facebook experiment that changed feeds ([[kramer-2014-facebook-emotional-contagion]]) and a rain-based natural experiment ([[coviello-2014-detecting-emotional-contagion]], with Christakis and Fowler among its authors) found that the emotional wording of posts shifts with friends' posts. [[kross-2019-counting-emotion-words]] found that such words do not track how people say they feel. See [[emotional-contagion-through-feeds]] (contested). The one held study of felt emotion between people in contact is a 41-person diary, self-reported and correlational ([[parkinson-2009-affecting-others]]).

Opposition. [[shalizi-2011-homophily-contagion]] shows that observational network data cannot in general separate influence from similar people choosing each other. [[cohen-cole-2008-obesity-contagious]] reran the obesity model on a second dataset. The effect could not be told apart from zero once shared context was controlled. It studied adolescents, not the Framingham adults, and its note records a reply by the original authors that was not read. [[cohen-cole-2008-implausible-network-effects]] used the same method to find "spread" of height and acne. [[lyons-2011-evidence-poor-medicine]] argues that the conclusions do not follow from the models. [[aral-2009-influence-homophily]] found that naive methods overstated peer influence by 300% to 700% in one large network. The original authors concede the limits of their methods in [[christakis-2013-social-contagion-theory]].

Not solid: one cohort, one team, no replication in favour, no meta-analysis (searched: library/ on 2026-12-27 for obesity, body-mass, happiness, mood and peer effect). Not dead: the critiques show the method cannot prove spread. They do not show that spread is absent.

One study without a note yet leans toward support. Datar and Nicosia (2018, doi 10.1001/jamapediatrics.2017.4882, abstract opened at https://api.openalex.org/works/doi:10.1001/jamapediatrics.2017.4882) used routine military postings of 1519 Army families. Postings to counties with more obesity went with higher body-mass index and higher odds of obesity. The authors found no sign that self-selection or the shared built environment explained it. That design tests community exposure, not friendship ties.

## What would change the grade

Up to solid:
- A randomized or natural experiment that assigns friends or roommates and then measures weight or felt happiness, replicated by a second team.
- A meta-analysis of such designs with a positive pooled effect.

Down to dead:
- Reanalysis of the Framingham data with modern methods for hidden homophily that removes both effects.
- Two or more independent assignment studies that find no peer effect on weight or mood, with intervals narrow enough to rule out the original estimates.

Split the claim if the two halves diverge. Obesity is the better supported half.
