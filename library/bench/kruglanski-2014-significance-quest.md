---
id: kruglanski-2014-significance-quest
type: source-note
title: "The Psychology of Radicalization and Deradicalization: How Significance Quest Impacts Violent Extremism"
authors: ["Kruglanski, Arie W.", "Gelfand, Michele J.", "Bélanger, Jocelyn J.", "Sheveland, Anna", "Hetiarachchi, Malkanthi", "Gunaratna, Rohan"]
year: 2014
venue: "Political Psychology, 35(S1), 69-93"
doi_or_url: 10.1111/pops.12163
verified: true
verified_via: https://api.openalex.org/works/doi:10.1111/pops.12163
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: bench
evidence_type: theory
independence_group: kruglanski-significance-quest
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-30
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Re-fetched https://api.openalex.org/works/doi:10.1111/pops.12163 on 2026-12-13: title, authors, year, venue, volume and pages match; not retracted. Author spelling Hetiarachchi follows the Crossref record. The three-part model and the graded definition are in the abstract."
    - "Evidence type theory is honest; the note says most support comes from the authors' group."
  fixes:
    - "Wolfowicz line: \"no single class of factors has a large effect\" is not what that abstract says (it ranks criminogenic and psychological factors largest); reworded."
    - "Jasko 2016 line: abstract opened on Crossref; finding and sample added."
librarian_wording_p8: {date: 2026-12-26, runs: 1, change: "cross-source check (R5): one body sentence shared a run with the text of another library source; reworded, no fact changed"}
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read in full: the only phase 8 change to the body is today's sentence on Jasko and colleagues 2016 under Replication and critique; no other line differs. Old: 1,496 people who committed ideologically motivated crimes in the United States. New: 1,496 people whose crimes in the United States had an ideological motive. Checked against the Jasko abstract re-fetched at https://api.openalex.org/works/doi:10.1111/pops.12376 (200, not retracted): n = 1496, ideologically motivated crimes in the United States, economic and social loss of significance each a positive predictor of violence, radicalized friends but not family. Number, country, predictors and the same-group caveat unchanged. Kruglanski record re-fetched at https://api.openalex.org/works/doi:10.1111/pops.12163: not retracted; three-part model in the abstract. wording_check --offline --notes: 0 prose hits, 0 quote-rule hits; --cross: 0 prose hits. Frontmatter parses with every required field.", verdict: pass}
redteam_fix_r2: {date: 2026-12-30, changed: "added the outside meta-analysis of the theory with its pooled links and limits, and the 2022 restatement by the same group; the weak-prediction point now rests on the pooled result as well as the librarian's argument"}
skeptic_redteam_r2: {date: 2026-12-30, checked: "diff read; OpenAlex abstract 10.1177/15248380231176056 re-fetched (17 reports, 42 studies, all links significant, strong for the quest, moderate for narrative and network, low for need); the four correlations, the intention-only outcome and the shared authorship compared with the held note; the 2022 restatement is same-group. The two offline wording hits are in an older review record, not in the body", verdict: pass}
---
## Thesis
People turn to violent extremism when they seek to matter. The need for personal significance is the motive; an ideology and a network turn that motive into violence.

## Method
A theory paper with a review of supporting studies by the authors and others. It defines radicalization as a matter of degree, from approving of norm-breaking violence to carrying it out. Only the abstract was read; no sample sizes or effect sizes appear there.

## Key findings
- The model has three parts: a motive (the quest for significance), an ideology that names violence as the route, and a social process of networks and group dynamics.
- Radicalization is graded. Attitude support is a lower degree than action.
- The label is a judgment made by those who hold the violated norm.
- The authors report evidence consistent with the model and draw implications for prevention and deradicalization.

## Replication and critique
- No retraction; OpenAlex marks the record as not retracted.
- Much of the supporting evidence comes from the authors' own group. A later test from the same group, Jasko and colleagues (2016, Political Psychology, DOI 10.1111/pops.12376), is in Crossref. Its abstract, read there, reports a sample of 1,496 people whose crimes in the United States had an ideological motive; economic and social loss of significance and radicalized friends each predicted use of violence. Same group, so not independent.
- A field-wide meta-analysis spreads risk over more than 100 factors and finds attitudinal and experiential factors too small for interventions on them to cut risk much: [[wolfowicz-2021-radicalization-risk-factors]].
- An outside team later pooled the tests: [[da-silva-2023-significance-quest-meta]], a meta-analysis of 17 reports holding 42 studies. Every pooled link to violent extremism was statistically significant, but the links were uneven: low for the need for significance itself, moderate for the narrative and the network, strong for the quest (abstract). That note records four pooled correlations from the authors' preprint: need r = .15, quest r = .34, narrative r = .24, network r = .26. It also records that all 42 studies measured extremism as an intention, not an act, and that many of the pooled studies come from the theory's own authors.
- The same group restated the theory as a general account of motivation in [[kruglanski-2022-significance-quest-theory]]. That is not an independent test.
- The significance motive is broad. It can explain joining a movement, a career or a sport, so on its own it should predict weakly. That argument is the librarian's; the low pooled link for the need itself in [[da-silva-2023-significance-quest-meta]] points the same way.

## What it changes in the map
It is the modern, testable descendant of [[hoffer-1951-true-believer]]. It keeps Hoffer's damaged-self motive but adds what Hoffer lacked: the network. That addition agrees with [[mcadam-1986-high-risk-activism]].

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[hoffer-true-believer]]`, `[[significance-quest]]`; other notes: `[[da-silva-2023-significance-quest-meta]]`, `[[kruglanski-2022-significance-quest-theory]]`.

Hoffer true believer; Arendt mass atomization.
