---
id: flache-2017-models-social-influence
type: source-note
title: "Models of Social Influence: Towards the Next Frontiers"
authors: ["Flache, Andreas", "Mäs, Michael", "Feliciani, Thomas", "Chattoe-Brown, Edmund", "Deffuant, Guillaume", "Huet, Sylvie", "Lorenz, Jan"]
year: 2017
venue: "Journal of Artificial Societies and Social Simulation, 20(4)"
doi_or_url: 10.18564/jasss.3521
verified: true
verified_via: https://api.openalex.org/works/doi:10.18564/jasss.3521
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: review
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-13
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Record and abstract re-fetched on OpenAlex; seven authors, year and findings match. No numbers in the note."
---
## Thesis
Formal models of social influence have multiplied, but they are rarely compared with each other or tested against data. The field needs integration and empirical work more than new model variants.

## Method
Narrative review by seven modellers, including an author of the original bounded-confidence paper. It starts from Axelrod's 1997 puzzle: if interaction makes people more alike, why does diversity persist? The authors review three prominent families of models and the ingredients added to classic influence models to keep diversity alive. Record and abstract read on OpenAlex. The abstract does not name the three families; they are not listed here.

## Key findings
- Many models explain how diversity can coexist with influence that reduces differences.
- First frontier: theoretical work that compares, relates and integrates the rival models.
- Second frontier: empirical work. The authors describe a strong imbalance between theory and data.
- Tests are needed at two levels: the micro assumptions about how one person shifts another, and the macro predictions about consensus or polarization.
- The authors argue that empirically grounded models could inform questions such as social media and polarization.

## Replication and critique
A review, so replication does not apply. No retraction (OpenAlex). Its central complaint matches earlier critiques: [[windrum-2007-empirical-validation-abm]] on validation in general and [[sobkowicz-2009-opinion-physics-reality]] on opinion models. Experiments that do test micro assumptions give mixed support; [[chacoma-2015-opinion-experiments]] found opinion change unrelated to initial distance, against the bounded-confidence rule.

## What it changes in the map
This is the best single overview for the simulation sub-branch. It sets the honest status of opinion-dynamics models: internally well understood, externally weakly tested. Cards built on them should not be graded as if the simulations were evidence about people.

## Cards that depend on it
Agent-based models. Bounded-confidence models. Voter model. Polarization cards.
