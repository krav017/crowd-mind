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
last_checked: 2026-12-13
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "added two sources the note missed: Noel and Nyhan 2011 (critique, record only) and Datar and Nicosia 2018 (natural experiment, abstract read)"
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
The friend estimate has a wide interval whose lower bound is 6%.

## What it changes in the map
It is the origin of the popular claim that obesity is socially contagious. The clustering is a real descriptive finding. The causal step from clustering to contagion rests on one observational cohort and contested models, so the claim stays contested.

## Cards that depend on it
Network contagion of health behaviour. Homophily versus influence. Three degrees of influence.
