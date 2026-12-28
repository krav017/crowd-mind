---
id: shalizi-2011-homophily-contagion
type: source-note
title: "Homophily and Contagion Are Generically Confounded in Observational Social Network Studies"
authors: ["Shalizi, Cosma Rohilla", "Thomas, Andrew C."]
year: 2011
venue: "Sociological Methods & Research, 40(2), 211-239"
doi_or_url: 10.1177/0049124111404820
verified: true
verified_via: https://api.crossref.org/works/10.1177/0049124111404820
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: critique
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
o3_p8: {date: 2026-12-27, added: [van-woerden-2020-roommate-bmi, yakusheva-2011-freshman-15-peer-effects, frijters-2019-roommate-health-outcomes, eisenberg-2013-roommate-mental-health-contagion], changed: "Replication and critique: after the sentence on experiments that randomize exposure, sentences added for the four held studies that assign the peer for weight and happiness, one clause each on sign and size, the selection finding inside an assigned tie, and the limit that roommates are not chosen friends"}
skeptic_o3_p8: {date: 2026-12-27, checked: "git diff HEAD read line by line. Each added clause compared with the four roommate notes and with the sources opened today: van Woerden full text at PMC7685435 (0.06, 95% CI 0.02 to 0.10, 104 students, habits-survey matching); Yakusheva 2011 abstract at PubMed (women, one university, negative sign, no number; marked abstract only); Frijters accepted manuscript at LSE eprint 104117, Table 3 (-0.113, SE 0.049, 214 men; marked as from the manuscript); Eisenberg author manuscript at PMC4381550 (-0.020, SE 0.028, upper bound 0.04, 1,641 students; similar baseline mental health, somewhat more likely to become close). Impact bullet L39 cured. The line that none of the three exposure experiments measures weight or felt happiness checked against the held notes: Centola 2010 adoption of a health behaviour, Kramer 2014 wording of posts, Aral 2012 product adoption. The count of four assignment studies tried by grep over library/ for roommate, obesity, BMI and happiness: four notes, no fifth. Crossref lists no update and OpenAlex marks the paper as not retracted (2026-12-27). Sibling claim and homophily card links read: no disagreement. wording_check --offline --cross: 0 hits; my own 7-word run test: 0 hits.", verdict: pass}
---
## Thesis
When you only observe a network, you cannot in general tell apart three things: friends influencing each other, similar people befriending each other, and each person's own traits driving their behaviour.

## Method
A formal argument with worked examples and simulations, not a new dataset. The authors set out the causal structure of a network process with hidden individual traits and ask what observational data can identify. Abstract read on OpenAlex.

## Key findings
- Homophily, contagion and individual causal effects are confounded with each other in the generic case.
- Separating them needs strong assumptions about the form of the social process, about the adequacy of the measured covariates, or both.
- Asymmetry in regression coefficients, such as a stronger association when A names B as a friend than the reverse, does not identify a causal effect. Such asymmetry tests had been offered in the contagion literature as evidence of influence.
- The reverse error also exists: simple imitation can create strong correlations between a stable trait and a choice with no real affinity between them.
- The authors sketch constructive responses, so the paper is not a counsel of despair.

## Replication and critique
No retraction listed. This is the standard methodological objection to [[christakis-2007-spread-obesity]] and [[fowler-2008-spread-happiness]]. [[christakis-2013-social-contagion-theory]] accepts that current methods have unavoidable limits. [[vanderweele-2011-sensitivity-contagion]], in the same journal issue, offers a partial answer: bound how strong hidden homophily would need to be. Experiments avoid the problem: [[centola-2010-online-network-experiment]], [[kramer-2014-facebook-emotional-contagion]] and [[aral-2012-influential-susceptible]] randomize exposure. None of the three measures weight or felt happiness. For those two outcomes the library holds four studies that assign the peer and not the exposure: roommates placed by a college. For weight the signs disagree. [[van-woerden-2020-roommate-bmi]] found more gain with a heavier roommate (roommate BMI by time 0.06, 95% CI 0.02 to 0.10; 104 students; roommates in principle matched on a habits survey). [[yakusheva-2011-freshman-15-peer-effects]] found less gain with a heavier roommate among women at one US university (abstract only, no number read). [[frijters-2019-roommate-health-outcomes]] found a weak negative link among 214 men in Kolkata (-0.113 kg per kg of roommates' entry weight, SE 0.049, from the accepted manuscript). For happiness, [[eisenberg-2013-roommate-mental-health-contagion]] found no spread among 1,641 students (-0.020, SE 0.028; upper end of the 95% interval 0.04). The same study found that assigned roommates who started with similar mental health were somewhat more likely to become close. That is selection at work inside a tie that began by assignment. All four test roommates, not chosen friends. [[aral-2009-influence-homophily]] shows empirically how large the bias can be. The paper does not show that contagion is absent, only that these data cannot prove it.

## What it changes in the map
It sets the evidence rule for every network contagion claim: observational clustering is not proof of spread. Claims that rest only on such data cannot be graded above contested.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[bass-diffusion-model]]`, `[[homophily]]`, `[[mimetic-desire]]`, `[[networked-protest]]`, `[[simple-versus-complex-contagion]]`, `[[tarde-imitation]]`, `[[threshold-models]]`; claims: `[[complex-contagion]]`, `[[network-contagion-of-obesity-and-happiness]]`, `[[social-media-lowers-protest-coordination-costs]]`; cases: `[[ira-troll-farm-2016]]`; methods: `[[computational-social-science]]`, `[[evidence-literacy]]`, `[[networks]]`; other notes: `[[aral-2009-influence-homophily]]`, `[[aral-2012-influential-susceptible]]`, `[[christakis-2007-spread-obesity]]`, `[[christakis-2013-social-contagion-theory]]`, `[[eisenberg-2013-roommate-mental-health-contagion]]`, `[[fowler-2008-spread-happiness]]`, `[[frijters-2019-roommate-health-outcomes]]`, `[[gonzalez-bailon-2011-protest-recruitment]]`, `[[katz-2006-rediscovering-tarde]]`, `[[kossinets-2009-origins-homophily]]`, `[[lyons-2011-evidence-poor-medicine]]`, `[[mcpherson-2001-birds-of-a-feather]]`, `[[st-onge-2023-nonlinear-bias]]`, `[[tarde-1890-laws-of-imitation]]`, `[[van-woerden-2020-roommate-bmi]]`, `[[vanderweele-2011-sensitivity-contagion]]`, `[[yakusheva-2011-freshman-15-peer-effects]]`.

Homophily versus influence. Network contagion of health behaviour. Evidence literacy for network data.
