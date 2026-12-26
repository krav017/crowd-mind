---
id: antonakis-2021-charismatic-speech
type: source-note
title: "\"Just Words? Just Speeches?\" On the Economic Value of Charismatic Leadership"
authors: ["Antonakis, John", "d'Adda, Giovanna", "Weber, Roberto A.", "Zehnder, Christian"]
year: 2021
venue: "Management Science, 68(9), 6355-6381"
doi_or_url: 10.1287/mnsc.2021.4219
verified: true
verified_via: https://api.openalex.org/works/doi:10.1287/mnsc.2021.4219
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: antonakis-lausanne
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-26
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched on OpenAlex; metadata, numbers and wording compared with the opened record"
    - "corrected Replication and critique: the note said no independent replication exists; added Meslec 2020 (one failed and one successful attempt) and Ernst 2021 (preregistered, five countries), abstracts opened on Semantic Scholar"
librarian_wording_p8: {date: 2026-12-20, runs: 2, change: "reworded runs shared with the source text; no fact changed"}
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'wording-flags-1 (W44)'
  opened:
  - 'https://api.openalex.org/works/doi:10.1287/mnsc.2021.4219 (200): abstract read; effectiveness varies and appears to depend on social context.'
  changed:
  - 'Key findings: the hedge in the abstract on the link to social context is restored.'
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. Fix checked against the abstract of doi 10.1287/mnsc.2021.4219 re-fetched at OpenAlex today: up to 19% in the laboratory; the hedge on social context (the effect varies and only seems to hinge on it) is in the abstract.", verdict: pass}
---
## Thesis
Charisma can be defined as a style of speech and tested by experiment. A charismatic speech makes people work harder at a cost to themselves, with no change in pay.

## Method
One field experiment and a series of laboratory experiments. In the field, temporary workers heard either a charismatic or a standard motivational speech, and output was measured. A further arm used high-powered financial incentives. In the laboratory, subjects heard speeches and then played a repeated public goods game. OpenAlex gives 2021 as the publication year; Crossref dates the journal issue to September 2022. The abstract opened gives no sample sizes.

## Key findings
- Field: workers given the charismatic speech produced about 17% more than workers given the standard speech.
- The effect was statistically significant and similar in size to the effect of strong financial incentives.
- Laboratory: speeches with more charismatic elements raised contributions to a public good, by as much as 19%.
- The effect was not constant. The authors report that it varied and appeared to depend on the social context of the speech.

## Replication and critique
OpenAlex lists no retraction. Two later tests exist; neither has a library note yet. Meslec and colleagues (2020, The Leadership Quarterly, DOI 10.1016/j.leaqua.2020.101423) ran two replication attempts of the field experiment from its earlier working-paper version. With video speeches and 118 participants they found no charisma effect. With 274 participants and a task where workers shared the charity's culture they found a positive effect. Ernst and colleagues (2021, The Leadership Quarterly, DOI 10.1016/j.leaqua.2021.101541) ran preregistered experiments in five countries and pooled them with earlier ones: Cohen's d = 0.52 for performance in person (k = 4), d = 0.21 overall (k = 10), and d = 0.01 in virtual settings (k = 6). Both abstracts were read on the Semantic Scholar API (https://api.semanticscholar.org/graph/v1/paper/DOI:10.1016/j.leaqua.2020.101423 and the same path for the second DOI). So the effect has partial independent support in person and none online. The laboratory result is "up to" 19% and context-dependent, so the average effect is smaller and less certain than the headline. The outcome is short-run effort on one task, not lasting loyalty or votes. It answers the measurement critique in [[van-knippenberg-2013-charisma-critique]] and the design critique in [[antonakis-2010-causal-claims]] by manipulating speech. Observational evidence against large effects of a charismatic orator on mass voting is in [[selb-2018-hitler-speeches]].

## What it changes in the map
It is the best causal evidence that charismatic delivery changes costly behaviour. It supports a narrow claim: style of speech moves effort in small groups.

## Cards that depend on it
Charisma. Identity leadership. Demagoguery.
