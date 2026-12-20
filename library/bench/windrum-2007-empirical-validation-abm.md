---
id: windrum-2007-empirical-validation-abm
type: source-note
title: "Empirical Validation of Agent-Based Models: Alternatives and Prospects"
authors: ["Windrum, Paul", "Fagiolo, Giorgio", "Moneta, Alessio"]
year: 2007
venue: "Journal of Artificial Societies and Social Simulation, 10(2), article 8"
doi_or_url: https://www.jasss.org/10/2/8.html
verified: true
verified_via: https://www.jasss.org/10/2/8.html
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: critique
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-20
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Journal page re-fetched (200); title, authors, issue and abstract match. No numbers in the note."
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits.", verdict: pass}
---
## Thesis
Agent-based modellers have no agreed way to check their models against data. The paper maps the problem and compares the main attempts to solve it.

## Method
Methodological review, no new data. The authors work from agent-based economics but state that the difficulties apply to every agent-based modeller. They build a taxonomy of the dimensions on which modellers differ when they validate, then discuss three approaches in detail: the history-friendly approach, indirect calibration and the Werker-Brenner approach. Record and abstract read on the journal page.

## Key findings
- Validation problems are generic to the method, not special to economics.
- Modellers differ on several identifiable dimensions, which the taxonomy sets out.
- Three validation strategies exist as working alternatives; none is presented as the settled answer.
- The paper closes with a list of validation issues it calls unresolved and in need of research.
- No numbers are reported in the abstract.

## Replication and critique
Not an empirical study, so replication does not apply. No retraction found (OpenAlex search record). The diagnosis has been repeated a decade later for opinion models: [[flache-2017-models-social-influence]] reports many theoretical studies and little empirical work. [[sobkowicz-2009-opinion-physics-reality]] makes the same complaint about physics-style opinion models. The other side of the argument is that simple models are useful as proofs of possibility even when unvalidated, as with [[schelling-1971-dynamic-models-segregation]].

## What it changes in the map
It is the strongest methodological caution for the agent-based models card. A simulation that reproduces a pattern has not shown that its mechanism is the real one: different rule sets can produce the same aggregate output. Any card that leans on a simulation should say how the model was calibrated and against what data.

## Cards that depend on it
Agent-based models. Voter model. Bounded-confidence models. Simulation methods notes.
