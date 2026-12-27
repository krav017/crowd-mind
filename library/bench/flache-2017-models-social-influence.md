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
last_checked: 2026-12-27
skeptic_twin_r3: {date: 2026-12-27, checked: "git diff 0345544 read; the two held experiments compared with their notes. Abstracts opened on OpenAlex: 10.18564/jasss.3521, 10.1073/pnas.1703695114 and 10.1371/journal.pone.0140406; the call for empirical tests and both distance results match; no retraction. wording_check --notes: 0 prose hits.", verdict: pass}
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Record and abstract re-fetched on OpenAlex; seven authors, year and findings match. No numbers in the note."
librarian_twin_r2: {date: 2026-12-27, changed: "Replication and critique: the held Jayles experiments, where influence rose with opinion distance, are carried beside Chacoma 2015; deps line lists citing files"}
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
A review, so replication does not apply. No retraction (OpenAlex). Its central complaint matches earlier critiques: [[windrum-2007-empirical-validation-abm]] on validation in general and [[sobkowicz-2009-opinion-physics-reality]] on opinion models. Two held experiments test one micro assumption, the bounded-confidence rule that distant opinions carry less weight, and neither supports it. [[chacoma-2015-opinion-experiments]] found opinion change unrelated to initial distance. [[jayles-2017-social-information]] found that people used social information more, not less, when their own estimate was further from the group's (abstract re-opened on OpenAlex, 2026-12-27). Both concern estimates of quantities, not political views.

## What it changes in the map
This is the best single overview for the simulation sub-branch. It sets the honest status of opinion-dynamics models: internally well understood, externally weakly tested. Cards built on them should not be graded as if the simulations were evidence about people.

## Cards that depend on it
As of 2026-12-27 these files cite the note: cards [[agent-based-models]], [[bounded-confidence-models]], [[voter-model]]; methods note [[simulation]].
