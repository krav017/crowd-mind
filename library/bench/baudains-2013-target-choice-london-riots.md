---
id: baudains-2013-target-choice-london-riots
type: source-note
title: "Target Choice During Extreme Events: A Discrete Spatial Choice Model of the 2011 London Riots"
authors: ["Baudains, Peter", "Braithwaite, Alex", "Johnson, Shane D."]
year: 2013
venue: "Criminology, 51(2), 251-285"
doi_or_url: 10.1111/1745-9125.12004
verified: true
verified_via: https://api.openalex.org/works/doi:10.1111/1745-9125.12004
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: primary-study
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
librarian_twin_r7: {date: 2026-12-27, changed: "the Davies 2013 model is named as an outside find without weight, with what its abstract says on the layout of London; deps line lists the citing files"}
skeptic_twin_r7: {date: 2026-12-27, checked: "Abstract of the outside simulation (Davies and colleagues 2013) opened at OpenAlex: contagion, distance, police deterrence and the layout of London match; own abstract re-opened, not retracted. Evidence type and group unchanged. wording_check offline: 0 prose hits", verdict: pass}
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "OpenAlex and Crossref re-fetched: Criminology 51(2), 251-285, 2013. Near-home, hubs, Thames and 24-hour repeat findings match the abstract. Not retracted."
    - "Davies et al. DOI 10.1038/srep01303 confirmed in Crossref."
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits.", verdict: pass}
---
## Thesis
Rioters choose where to offend in patterned ways. The old view held that riot decisions were irrational and belonged to a collective mind. This study tests that view against theories built for everyday urban crime, and against contagion.

## Method
Police data on all riot-related incidents detected in London in August 2011. The authors fit a random utility (discrete choice) model. It relates each offender's choice of area to features of the area, the home location and offender traits. The abstract gives no sample size.

## Key findings
- Target choice was far from random.
- Three families of theory gained support: crime pattern theory, social disorganisation theory and contagion. Crime pattern theory did best.
- Rioters tended to offend near home.
- They favoured areas with routine activity nodes and transport hubs.
- Crossing the River Thames was something they were less likely to do.
- Areas that had seen rioting in the previous 24 hours were more likely to be picked again.
- The abstract reports directions of effects, not effect sizes.

## Replication and critique
No retraction flag in OpenAlex. The sample is offenders the police detected, which is the bias [[ball-2012-representing-riots]] describes for arrest data. A separate team simulated the same events with contagion, travel distance and police deterrence (Davies and colleagues, DOI 10.1038/srep01303, abstract read at OpenAlex on 2026-12-27; no note in the library, so it is an outside find without weight here). Its abstract adds that the layout of London leaves some areas at higher risk by nature. That is not a replication. The model treats choice as individual and says little about crowd-police interaction, the focus of [[stott-2017-tottenham-hackney-riots]].

## What it changes in the map
It gives an independent, quantitative rebuttal of "mindless" rioting, from a lab outside the social identity network. It also adds geography: distance, hubs and barriers shape where a riot goes.

## Cards that depend on it
As of 2026-12-27 these files cite the note (grep of `map`, `ledger`, `cases`, `frontier`, `mind`, `synthesis`, `exams`, `methods`, `applications`): cards [[le-bon-group-mind]], [[mcphail-critique]], [[riot-escalation]], [[social-identity-model-of-crowds]]; claims [[crowds-follow-shared-identity-and-norms]], [[the-group-mind]]; cases [[london-riots-2011]].
