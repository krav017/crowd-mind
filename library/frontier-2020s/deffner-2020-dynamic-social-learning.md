---
id: deffner-2020-dynamic-social-learning
type: source-note
title: "Dynamic social learning in temporally and spatially variable environments"
authors: ["Deffner, Dominik", "Kleinow, Vivien", "McElreath, Richard L."]
year: 2020
venue: "Royal Society Open Science, 7(12), 200734"
doi_or_url: 10.1098/rsos.200734
verified: true
verified_via: https://api.openalex.org/works/doi:10.1098/rsos.200734
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-26
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Crossref and OpenAlex records and abstract re-fetched. 237 participants, preregistered, laboratory, mostly German: all in the abstract. No retraction flag."
    - "evidence_type primary-study is honest: preregistered but not large."
    - "Wording checked against the abstract by 5-word overlap; only short technical phrases match."
    - "Added by skeptic: null conformity result of Watson et al. 2021. Note for the orchestrator: McElreath also leads mcelreath-2008-payoff-frequency-strategies, so this note is not independent of the efferson-richerson-lab group."
librarian_wording_p8: {date: 2026-12-20, runs: 2, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. Wording-only change.", verdict: pass}
---
## Thesis
How much people lean on others, and whom they copy, shifts with the kind of change they face. Moving to a new place calls for copying the locals. A change in the world that hits everyone calls for less of it.

## Method
A laboratory experiment, preregistered, with 237 participants who were mostly German, per the abstract. Unlike earlier fixed-group designs, the groups had migration between them, members with different amounts of experience, and optimal behaviour that varied both across places and over time. The authors fitted multi-level computational learning models with time-varying parameters, backed by simulation. Record and abstract opened on OpenAlex. With 237 people it is preregistered but not large, so it is filed as a primary study.

## Key findings
- As theory predicted, a spatial change pushed participants toward conformist social learning more than a temporal change did.
- After either kind of change they weighted more experienced group members more heavily.
- Social learning rates fell quickly in the rounds after migration.
- Even so, people stayed conformist toward the behaviour typical of their group.
- The abstract gives no effect sizes.

## Replication and critique
No retraction flag on OpenAlex. No direct replication was found. Watson and colleagues (2021), Games 12(4), 89, DOI 10.3390/g12040089, abstract opened on OpenAlex, found no evidence of conformity in an online social dilemma game, so the result here may not carry over to cooperation tasks. The third author also co-wrote [[efferson-2008-conformists-mavericks]], so this is not independent of that line of work. The sample is one country and one lab. The conformity estimate comes from a fitted model, and [[acerbi-2016-conformity-signatures]] warns that conformity is hard to identify from aggregate patterns; here it is estimated per individual, which partly answers that worry.

## What it changes in the map
It is the best preregistered support for conformist transmission in the library. It also adds a boundary condition: conformity is strongest for newcomers who lack local knowledge.

## Cards that depend on it
Conformist transmission (modern evidence, boundary conditions). Also relevant to payoff-biased learning through the experience bias.
