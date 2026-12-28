---
id: frijters-2019-roommate-health-outcomes
type: source-note
title: "Roommate effects in health outcomes"
authors: ["Frijters, Paul", "Islam, Asad", "Lalji, Chitwan", "Pakrashi, Debayan"]
year: 2019
venue: "Health Economics, 28(8), 998-1034"
doi_or_url: "10.1002/hec.3901"
verified: true
verified_via: "https://api.crossref.org/works/10.1002/hec.3901"
verified_on: 2026-12-27
unverified_reason:
access: open
tier: bench
evidence_type: primary-study
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
skeptic_o3: {date: 2026-12-27, checked: "Record at Crossref and OpenAlex (authors, volume, pages, online 2019-07-16, not retracted); abstract at Crossref and PubMed. Accepted manuscript (revised September 2018) opened at LSE Research Online eprint 104117: every line of Thesis, Method and Key findings read against sections 3.1, 3.2, 4, 5.1 to 5.6 and 6, footnotes 1 to 3 and 5, and Tables 1 to 6; all samples, coefficients, standard errors, significance stars, cut-offs and subgroup sizes match. The two slips the note reports in the manuscript (Framingham named for the Cohen-Cole and Fletcher rerun; Yakusheva 2011 cited for contagion) are in the manuscript as stated, and the held Cohen-Cole note records Add Health. Later items repeated: Crossref relation and update fields empty, PubMed lists no comment or erratum, 5 citing works on OpenAlex read by title. Author lists of the held notes under Independence opened: no shared author. Deps line equals a fresh grep. wording_check (abstract and full text) and --offline --cross: 0 hits; my own 7-word run test: 0 hits. Fixed in place: section 3.1 says students mostly live in the hostels, so mostly was added.", verdict: minor}
---
## Thesis
If obesity spreads between people in close contact, a student given a heavy roommate should gain more weight. The authors test this at a residential college in Kolkata, India, where rooms are allotted at random. They find no such spread. The sign runs the other way: a heavier or obese roommate went with a lower weight and a lower chance of obesity later.

## Method
Read in full as the authors' accepted manuscript (dated as revised in September 2018) at LSE Research Online, eprint 104117, on 2026-12-27. The publisher's version was not opened, so table values may differ from the printed article. The abstract was also read at Crossref and PubMed (PMID 31310423).

- Setting (section 3.1): Ramakrishna Mission Residential College, Narendrapur, an all-male college whose students mostly live in three hostels on campus and eat in the hall canteens.
- Assignment: the housing office places each admitted student in a hostel at random, and the hostel then places him in a room at random. A footnote says the housing office gets limited information and does not see his marks, body measures or background. Students with disabilities (3.74% of the sample) get particular rooms. Fewer than 5% of students changed roommates.
- Baseline: the admission office measured weight and height at entry.
- Follow-up: the authors' own survey, February to May 2014, at which enumerators measured weight and height again and asked about food, exercise, smoking and sleep.
- Sample (section 3.2): 214 first-year and second-year undergraduates. 251 were surveyed; 37 had no admission record of weight and height and were dropped.
- Model: current weight, body-mass index, overweight or obesity on the student's own value at admission and the average value of his roommates at admission. Standard errors are clustered by room and year. Overweight and obesity use the Asian cut-offs of 23 and 27.5 kg/m2; the cut-offs of 25 and 30 serve as a variant.
- Checks: balance tests on admission traits (Table 2), a placebo run with invented roommates (Table 4), wild-bootstrap p-values and false-discovery corrections in the subgroup tables.

## Key findings
All figures are from the accepted manuscript.

- Main model with controls (Table 3, N = 214): each extra kilogram of roommates' average admission weight went with 0.113 kg less current weight (SE 0.049, marked significant at 5%). For body-mass index the coefficient is -0.124 (SE 0.060, 5%).
- Obesity, Asian cut-off: a roommate average above the cut-off went with a 0.219 lower probability of being obese (SE 0.110, 10% level). Overweight: -0.081 (SE 0.057, not significant).
- The abstract words this as no significant roommate peer effect on weight gain, with signs that an obese roommate lowers the others' chance of obesity. The conclusion calls the obesity effect small and borderline at the 10% level. The manuscript's own Table 3 stars the weight and body-mass coefficients at 5%. Read together: no positive spread, and a weak negative link.
- The placebo with invented roommates gave no significant coefficient (Table 4).
- Few students had an obese set of roommates. The roommate obesity indicator has a mean of 0.02 (Table 1). Obesity in the sample moved from 10% at admission to 11% at the survey.
- Subgroups, which the authors call indicative only: the negative link is in first-year students (weight -0.220, SE 0.082, n = 73) and not in later years (-0.039, SE 0.062, n = 141) (Table 5). It is in students classed as extroverts; for introverts the body-mass coefficient is positive (0.128, SE 0.061, n = 84) (Table 6).
- Proposed route: sleep. Having a roommate who sleeps 9 hours or more at weekends went with nearly 3.4 kg less weight (section 5.6). The authors note that these habits are not randomly assigned.
- The authors warn against generalising: a small sample, men only, one campus with shared canteens.

## Replication and critique
Checked 2026-12-27. Crossref lists no correction, retraction or related item. OpenAlex marks the paper as not retracted and lists 5 citing works; none is a comment, reply or replication.

- Same sign as [[yakusheva-2011-freshman-15-peer-effects]] (women, one US university). Opposite sign to [[van-woerden-2020-roommate-bmi]] (104 students, mostly women, one US university). The three assignment studies of roommate weight held in the library do not agree.
- It tests the obesity result in [[christakis-2007-spread-obesity]] on a different tie, in a different country and age group. It is not a replication.
- A slip in the manuscript's literature review: it says the rerun by Cohen-Cole and Fletcher used the Framingham data. The held note [[cohen-cole-2008-obesity-contagious]] records Add Health.
- Its conclusion cites Yakusheva and colleagues (2011) for contagion of obesity among US female students. The abstract of that paper reports a negative link.
- Limits: 214 men at one college; very few obese roommates; the mechanism tests are correlational. The librarian's reading of section 3.2: the manuscript describes one survey round, covering students then in their first or second year, so exposure to roommates differed by cohort.
- Independence: the author list was checked against every held note on network contagion of weight ([[christakis-2007-spread-obesity]], [[christakis-2013-social-contagion-theory]], [[cohen-cole-2008-obesity-contagious]], [[cohen-cole-2008-implausible-network-effects]], [[lyons-2011-evidence-poor-medicine]], [[shalizi-2011-homophily-contagion]], [[vanderweele-2011-sensitivity-contagion]], [[aral-2017-exercise-contagion]]) and against the three other roommate notes written today. No author is shared and the data are the authors' own. A footnote says the same college survey fed a separate paper by three of the authors on exam results; that paper has no note.

## What it changes in the map
A lead for the owners, not a grade ruling.

- [[network-contagion-of-obesity-and-happiness]], obesity half: an assignment study with measured weight that finds no positive spread and a weak negative link. It counts against the claim as popularly stated, for assigned roommates among young men in India.
- It is not a clean null. A line that reports it only as a non-significant result leaves out the negative sign.
- With the Yakusheva and van Woerden notes, it shows that the sign of roommate effects on weight varies by setting. That supports splitting the obesity half from the happiness half only if the owners judge the obesity evidence mixed and the happiness evidence one-sided.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[homophily]]`; claims: `[[network-contagion-of-obesity-and-happiness]]`; mind: `[[04-rival-explanations]]`; methods: `[[evidence-literacy]]`, `[[networks]]`; exams: `[[exam-evidence-and-dead-claims]]`; other notes: `[[christakis-2007-spread-obesity]]`, `[[christakis-2013-social-contagion-theory]]`, `[[shalizi-2011-homophily-contagion]]`, `[[van-woerden-2020-roommate-bmi]]`, `[[yakusheva-2011-freshman-15-peer-effects]]`.
