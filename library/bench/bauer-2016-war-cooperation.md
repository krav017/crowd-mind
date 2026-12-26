---
id: bauer-2016-war-cooperation
type: source-note
title: "Can War Foster Cooperation?"
authors: ["Bauer, Michal", "Blattman, Christopher", "Chytilová, Julie", "Henrich, Joseph", "Miguel, Edward", "Mitts, Tamar"]
year: 2016
venue: "Journal of Economic Perspectives, 30(3), 249-274"
doi_or_url: 10.1257/jep.30.3.249
verified: true
verified_via: https://api.openalex.org/works/doi:10.1257/jep.30.3.249
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: meta-analysis
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-26
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Record and abstract re-fetched on OpenAlex and Crossref: title, six authors, year, 30(3), pages 249-274 match; no retraction flag. 'Nearly 20 studies' and 'over 40 countries' are in the abstract."
    - "Opened the full text of the HiCN working-paper version to settle the librarian's open question: it contains a section titled Meta-analysis covering 16 studies, with a pooled coefficient of 0.07-0.08 SD (p < 0.01)."
    - "Searched for counter-evidence: Hager et al. 2019 (riot exposure lowers prosociality) confirmed on Crossref."
  fixes:
    - "evidence_type changed from review to meta-analysis on the strength of the opened working-paper text."
    - "Added the pooled estimate, labelled as from the working-paper version."
    - "Added Hager et al. 2019 as counter-evidence in Replication and critique."
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits.", verdict: pass}
---
## Thesis
People exposed to war violence tend to cooperate more with those around them afterwards. Shared lethal threat leaves a legacy of local participation and prosocial behaviour, not only damage.

## Method
A synthesis and reanalysis of a body of work from economics, political science and anthropology. The abstract describes nearly 20 studies, using surveys and behavioural experiments, drawn from more than 40 countries. The authors pool and re-examine the results and weigh rival explanations. The abstract does not use the word meta-analysis. The full text of the working-paper version (HiCN Working Paper 224, July 2016, opened at https://www.hicn.org/wp-content/uploads/2012/06/HiCN-WP-224.pdf) does: the authors run a fixed-effects and a random-effects meta-analysis on the original data of 16 studies. The published journal text was not opened, so the numbers below are from the working paper.

## Key findings
- Across the studies, personal exposure to war violence goes with more local-level cooperation, community participation included.
- The pattern is described as strong and persistent.
- There are signs that the gain is strongest toward the in-group. The authors flag this as tentative.
- Working-paper version: war exposure goes with a rise of 0.07 to 0.08 standard deviations in a summary index of cooperative and prosocial behaviour, significant at p < 0.01 in both models. The authors call the size moderate.
- The same text reports a similar pattern for victims of crime.

## Replication and critique
OpenAlex flags no retraction. The team is independent of the social identity school, which makes this a second line for the claim that common threat raises cooperation. Limits: the exposure is war, measured years later, not a sudden civilian emergency. Selection is a risk, since who is exposed to violence is not random, and the pooled studies are observational. Counter-evidence outside the pooled set: a study of the 2010 Osh riot in Kyrgyzstan found substantially lower prosocial behaviour in victimised neighbourhoods, both within and across groups (Hager, Krakowski and Schaub 2019, American Political Science Review, doi 10.1017/s000305541900042x, abstract opened at https://api.crossref.org/works/10.1017/s000305541900042x; no note yet). The in-group tilt is the main caution: more cohesion inside a group need not help outsiders. For decay of support after a disaster see [[kaniasty-1993-support-deterioration]].

## What it changes in the map
It supports the mechanism behind collective resilience with multi-study evidence from another field, and it marks the boundary: the solidarity is parochial. Compare [[drury-2009-london-bombings]], where the in-group was everyone on the train.

## Cards that depend on it
Collective resilience in emergencies. Common fate and in-group cooperation. Parochial altruism.
