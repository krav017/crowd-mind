---
id: da-costa-2023-collective-behavior-review
type: source-note
title: "Social movements and collective behavior: an integration of meta-analysis and systematic review of social psychology studies"
authors: ["da Costa, Silvia", "Páez, Dario", "Martí-González, Mariacarla", "Díaz, Virginia", "Bouchat, Pierre"]
year: 2023
venue: "Frontiers in Psychology, 14, 1096877"
doi_or_url: 10.3389/fpsyg.2023.1096877
verified: true
verified_via: https://api.openalex.org/works/doi:10.3389/fpsyg.2023.1096877
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: review
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Record and abstract re-fetched on OpenAlex: title, authors, year, volume and pages match; no retraction flag. 494 records, 16 reviews and all eight correlations are in the abstract."
    - "OpenAlex citing-works search for comment, reply, replication, critique, correction and retraction run on 2026-12-13. One later meta-analysis of collective gatherings cites it; no critique found."
    - "evidence_type review is right: it reports numbers pooled by others."
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. Wording-only change.", verdict: pass}
librarian_twin_r4: {date: 2026-12-27, changed: "full text opened: the abstract and the body give different figures for identity and for morality, both now stated; label and basis of the 0.44 figure corrected; the authors' own pooling step recorded; deps line lists the citing files"}
skeptic_twin_r4: {date: 2026-12-27, checked: "Whole diff against HEAD. PMC10162496 opened in full through NCBI, abstract on OpenAlex. Confirmed: identity 0.34 in the abstract, 0.41 (0.37 to 0.45, k = 439, N = 105,608) in the text and Tables 5 and 7; 0.34 for older groups and 0.48 for emergent ones; morality 0.29, 0.39 and 0.36; footnote 3 (four studies, 565 + 146 + 252 + 246 = 1,209; 0.26, 0.60, 0.56, 0.29); no meta-analysis found for that approach; footnote 5 for the 0.30; pooling weighted by N; the warning on near-tautology. The solid identification claim does not count this note. No 7-word run with the paper. Fix in place: the map line no longer calls the figures independent, which the critique section denies.", verdict: minor}
---
## Thesis
Pulling together this century’s meta-analyses and systematic reviews gives a consistent list of what predicts joining collective behaviour. It also shows that the old picture of crowds as uniform, excited and panic-prone is not supported.

## Method
A review of reviews. Searches of Web of Science, Scopus, ProQuest, ScienceDirect, Wiley, EBSCO and JSTOR for 1969 to 2022 returned 494 records, of which the authors kept 16 (systematic reviews and meta-analyses). The authors then averaged the correlations of the earlier meta-analyses, factor by factor, weighted by sample size. Abstract read on OpenAlex; full text opened on 2026-12-27 through NCBI (PMC10162496).

## Key findings
- Studies contradict the ideas that collective behaviour shows unanimity of belief, identification and action, general excitement, or mass panic and riot after catastrophes.
- About two in ten collective behaviour events are violent.
- Correlations with participation, as listed in the abstract: a favourable attitude, hopes of success, or agreement with the shared goals r = 0.44 (one label covers all of these); collective efficacy r = 0.36; emotions and felt deprivation r = 0.35; collective identity r = 0.34; conflict with, and material threat from, another group r = 0.30; moral conviction or a threat to one's morals r = 0.29; judged group deprivation r = 0.25; system-justifying beliefs r = -0.26 (people who defend the system join less).
- **The abstract and the body disagree on two of these.** For collective identity the body gives r = 0.41 (95% CI 0.37 to 0.45, 439 studies, N = 105,608; Tables 5 and 7) and calls it the strongest factor. The abstract's 0.34 is not explained; the body uses 0.34 only for identification with groups that already existed, against 0.48 for newly formed protest or opinion groups. For morality the summary table gives r = 0.39 and the text 0.36, against 0.29 in the abstract.
- The 0.44 rests on little. A footnote traces it to four studies with 1,209 people in all: two on how much people valued the goal and expected success (r = 0.26 and 0.60) and two on agreement with goals or values (r = 0.56 and 0.29). It is not in the summary table, and the text says no meta-analysis of that approach was found. A review author, Páez, led one of the four.
- The 0.30 for threat comes from a meta-analysis of readiness for violent political action, not of protest in general.
- One to three people in ten take part in protest-type collective behaviour, per the World Values Survey as cited.
- The authors note a lack of systematic studies of collective behaviour itself.

## Replication and critique
No retraction on the record. The authors are at universities in Spain, Chile and France, outside the British identity network and outside the lab behind [[vanzomeren-2008-simca]] and [[agostini-2021-collective-action-meta]]. It is filed as a review. It does average earlier meta-analyses, but it adds no new studies for identity, efficacy, deprivation or morality, so its figures are not independent of the meta-analyses it summarises. Three cautions for grading. Any use of the identity figure must say which one it takes: 0.34 puts identity in the middle of the abstract's list, 0.41 puts it first in the body's table. The authors warn that some predictors, such as a politicized identity, come close to restating the outcome. And the statement that crowds do not show unanimity of identification cuts against a strong reading of the shared-identity claim as well as against Le Bon.

## What it changes in the map
Review-level support, from an outside team but not from new data, for two things: crowds are not uniform or mindless, and identification goes with joining (r = 0.34 in the abstract, 0.41 in the body). Also a counted statement that mass panic after catastrophes is not what studies find.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[collective-action-framing]]`, `[[collective-euphoria]]`, `[[mcphail-critique]]`, `[[social-identity-model-of-crowds]]`; claims: `[[crowds-follow-shared-identity-and-norms]]`, `[[identification-predicts-collective-action-participation]]`, `[[mass-panic-in-disasters-is-rare]]`, `[[the-group-mind]]`; frontier: `[[frontier-movements-and-mobilization]]`, `[[review]]`.
