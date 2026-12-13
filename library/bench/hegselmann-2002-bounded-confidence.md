---
id: hegselmann-2002-bounded-confidence
type: source-note
title: "Opinion dynamics and bounded confidence: models, analysis and simulation"
authors: ["Hegselmann, Rainer", "Krause, Ulrich"]
year: 2002
venue: "Journal of Artificial Societies and Social Simulation, 5(3), article 2"
doi_or_url: https://www.jasss.org/5/3/2.html
verified: true
verified_via: https://www.jasss.org/5/3/2.html
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: theory
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-13
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Journal page re-fetched (200); metadata and abstract match. Bernardo 2023 survey abstract opened and matches."
  fixes:
    - "red-team 2026-12-13: reworded a model list that tracked the abstract"
---
## Thesis
The paper asks when a group that keeps exchanging opinions ends in consensus, in two camps, or in many fragments. Its answer centres on a model where each agent listens only to opinions near its own.

## Method
Mathematical analysis plus computer simulation, no human data. The authors place several models of continuous opinion change in one framework: the classical consensus model, the Friedkin and Johnsen variant, a variant whose weights change over time, and the nonlinear bounded-confidence model. They give analytical results for each, then explore the bounded-confidence version at length by simulation. Record and abstract read on the journal page. Parameter values were not in the abstract.

## Key findings
- One framework covers the linear consensus models and the nonlinear bounded-confidence model.
- Analytical results are available for all the models treated.
- The bounded-confidence model is studied mainly by simulation, because it is nonlinear.
- The outcomes of interest are consensus, polarization and fragmentation.
- The abstract reports no numbers.

## Replication and critique
No retraction found (OpenAlex search record). The model is among the most reused in the field; a 2023 survey in Automatica (Bernardo and colleagues, doi 10.1016/j.automatica.2023.111302; abstract opened on OpenAlex, no note yet) reviews convergence results for it. That work is mathematical. Empirical support for the confidence bound is weak: [[chacoma-2015-opinion-experiments]] found no effect of initial opinion distance on opinion change. [[flache-2017-models-social-influence]] and [[sobkowicz-2009-opinion-physics-reality]] both fault the field for few empirical tests.

## What it changes in the map
Second founding source for the bounded-confidence card, next to [[deffuant-2000-mixing-beliefs]]. The difference is the update rule: here every agent averages all nearby opinions at each step, there agents meet in pairs. Both give clustering from a tolerance limit alone.

## Cards that depend on it
Bounded-confidence models. Agent-based models.
