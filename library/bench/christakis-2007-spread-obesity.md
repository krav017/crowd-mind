---
id: christakis-2007-spread-obesity
type: source-note
title: "The Spread of Obesity in a Large Social Network over 32 Years"
authors: ["Christakis, Nicholas A.", "Fowler, James H."]
year: 2007
venue: "New England Journal of Medicine, 357(4), 370-379"
doi_or_url: 10.1056/NEJMsa066082
verified: true
verified_via: https://api.crossref.org/works/10.1056/NEJMsa066082
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: primary-study
independence_group: framingham-christakis-fowler
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "added two sources the note missed: Noel and Nyhan 2011 (critique, record only) and Datar and Nicosia 2018 (natural experiment, abstract read)"
o3_p8: {date: 2026-12-27, added: [van-woerden-2020-roommate-bmi, yakusheva-2011-freshman-15-peer-effects, frijters-2019-roommate-health-outcomes], changed: "Replication and critique: one bullet added for the three held studies of weight between assigned roommates, with sign, size, sample and limits as in their notes (Yakusheva marked abstract only, with the larger 2014 study its note records; Frijters figures from the accepted manuscript), and the line that they test a different tie and are not replications"}
skeptic_o3_p8: {date: 2026-12-27, checked: "git diff HEAD read line by line. The added bullet and its three sub-bullets compared with the three roommate notes and with the sources opened today. van Woerden, full text at PMC7685435 (BioC): 104 students, 52 rooms, 81% women, staff-measured, Table 2 interaction 0.06 (0.02 to 0.10, P 0.007), end of autumn to end of spring, the habits-survey assignment and P = 0.048. Yakusheva 2011, abstract at PubMed (PMID 21216679): women, one private Midwestern university, negative sign, no sample size, no number; marked abstract only. Yakusheva 2014, abstract at OpenAlex: 751 men and 845 women, influence among women and little among men, no sign stated; named with no weight. Frijters, abstract at Crossref and the accepted manuscript at LSE eprint 104117, Table 3 with controls: -0.113 (0.049) two stars, -0.219 (0.110) one star, 214 observations, obesity indicator defined on roommates' average past BMI of 27.5 or more. Impact bullets L40-50 and L49 cured; L56 left to the generated list. Counts and absence lines tried by grep over library/: three held roommate notes on weight; no note for Noel and Nyhan 2011 or Datar and Nicosia 2018. Crossref lists no update and OpenAlex marks the paper as not retracted (2026-12-27). Sibling claim read: agrees. wording_check --offline --cross: 0 hits; my own 7-word run test of the added lines against the opened texts: 0 hits. Fixed in place: the Frijters obesity sentence now names whose probability falls and says the indicator is the roommates' average entry BMI at or above the cut-off.", verdict: minor}
---
## Thesis
Obesity clusters in social networks, and the authors argue that part of the clustering is person-to-person spread, not only similar people choosing each other.

## Method
Observational network analysis of the Framingham Heart Study. The abstract reports 12,067 people measured repeatedly from 1971 to 2003, with body-mass index for all of them. Longitudinal regression models tested whether one person's weight gain went with weight gain in friends, siblings, spouses and neighbours. No random assignment. Abstract read on OpenAlex.

## Key findings
- Clusters of obese people were visible at every wave and reached three degrees of separation.
- A person's chance of becoming obese rose by 57% (95% CI 6 to 123) when a friend became obese in the same interval.
- For adult siblings the rise was 40% (95% CI 21 to 60). For spouses it was 37% (95% CI 7 to 73).
- Immediate neighbours showed no such association.
- Same-sex pairs were more strongly linked than opposite-sex pairs.

## Replication and critique
Crossref and OpenAlex list no retraction. The causal reading is heavily disputed.
- [[cohen-cole-2008-obesity-contagious]] reran the specification on a different dataset and found that the effect was no longer distinguishable from zero once environmental controls were added.
- [[cohen-cole-2008-implausible-network-effects]] showed the same method "detects" spread of height and acne.
- [[shalizi-2011-homophily-contagion]] proved that observational network data cannot in general separate contagion from homophily, and that the direction-of-friendship test does not identify causation.
- [[lyons-2011-evidence-poor-medicine]] attacked the statistical models themselves.
- [[vanderweele-2011-sensitivity-contagion]] found the obesity estimate fairly robust to hidden confounding.
- The authors answered in [[christakis-2013-social-contagion-theory]].
- Noel and Nyhan (2011, Social Networks 33(3), 211-218, doi 10.1016/j.socnet.2011.05.003) argue from the title onward that homophily in which friendships last biases estimates of influence. Record confirmed at https://api.crossref.org/works/10.1016/j.socnet.2011.05.003; no abstract was available, so the size of the bias is not verified. No source note yet.
- Later quasi-experimental evidence points the other way. Datar and Nicosia (2018, JAMA Pediatrics, doi 10.1001/jamapediatrics.2017.4882; abstract read at https://api.openalex.org/works/doi:10.1001/jamapediatrics.2017.4882) used routine military postings of 1519 Army families. Assignment to a county with a higher obesity rate went with higher body-mass index and higher odds of obesity. That design tests exposure to a community, not to named friends. No source note yet.
- Roommate studies held in the library are mixed. Three notes cover students whose roommate the college assigned, so the companion was not chosen. They test a different tie from this paper's chosen friends, in students, over a far shorter span than this paper's 32 years. None is a replication. Their signs disagree.
  - [[van-woerden-2020-roommate-bmi]]: 104 students in 52 rooms at one US university, 81% women, weighed by staff. A heavier roommate went with more gain: roommate BMI by time 0.06 (95% CI 0.02 to 0.10, p = 0.007) from late autumn to late spring. Assignment was not a pure lottery. Students who named no roommate were placed, in principle, with someone who gave similar answers on a short habits survey, and roommates were more alike in race or ethnicity than floormates (P = 0.048).
  - [[yakusheva-2011-freshman-15-peer-effects]]: women at one private university in the US Midwest. A heavier roommate went with a smaller gain over the first year. Abstract only: no sample size and no coefficient was read. That note records a larger roommate study from 2014 by the same first author (751 men and 845 women; abstract only, no note of its own, so it carries no weight here). It reports peer influence on weight gain among women and little among men, and its abstract does not give the sign. The 2011 result therefore gets low weight until its full text is read.
  - [[frijters-2019-roommate-health-outcomes]]: 214 men at one residential college in Kolkata, weighed at entry and again at a later survey. Each extra kilogram of the roommates' average entry weight went with 0.113 kg less weight (SE 0.049, 5% level). A student whose roommates' average entry BMI was at or above the obesity cut-off (27.5 kg/m2, the Asian cut-off) had a 0.219 lower probability of being obese (SE 0.110, 10% level). The figures are from the accepted manuscript. The abstract reports no significant roommate effect on weight gain. Read together: no positive spread and a weak negative link.
The friend estimate has a wide interval whose lower bound is 6%.

## What it changes in the map
It is the origin of the popular claim that obesity is socially contagious. The clustering is a real descriptive finding. The causal step from clustering to contagion rests on one observational cohort and contested models, so the claim stays contested.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[homophily]]`; claims: `[[network-contagion-of-obesity-and-happiness]]`; methods: `[[evidence-literacy]]`; other notes: `[[aral-2009-influence-homophily]]`, `[[christakis-2013-social-contagion-theory]]`, `[[cohen-cole-2008-implausible-network-effects]]`, `[[cohen-cole-2008-obesity-contagious]]`, `[[eisenberg-2013-roommate-mental-health-contagion]]`, `[[fowler-2008-spread-happiness]]`, `[[frijters-2019-roommate-health-outcomes]]`, `[[kim-2015-network-targeting-trial]]`, `[[lyons-2011-evidence-poor-medicine]]`, `[[shalizi-2011-homophily-contagion]]`, `[[van-woerden-2020-roommate-bmi]]`, `[[vanderweele-2011-sensitivity-contagion]]`, `[[yakusheva-2011-freshman-15-peer-effects]]`.

Network contagion of health behaviour. Homophily versus influence. Three degrees of influence.
