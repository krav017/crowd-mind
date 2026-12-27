---
id: chacoma-2015-opinion-experiments
type: source-note
title: "Opinion Formation by Social Influence: From Experiments to Modeling"
authors: ["Chacoma, Andrés", "Zanette, Damián H."]
year: 2015
venue: "PLoS ONE, 10(10), e0140406"
doi_or_url: 10.1371/journal.pone.0140406
verified: true
verified_via: https://api.openalex.org/works/doi:10.1371/journal.pone.0140406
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
skeptic_twin_r3: {date: 2026-12-27, checked: "git diff 0345544 read. Abstracts opened on OpenAlex: 10.1371/journal.pone.0140406, 10.18564/jasss.4947 (Carpentras) and 10.1073/pnas.1703695114 (Jayles); 85 subjects, 20 questions, the null on distance, the weak influence and the rise of influence with distance match; none retracted. One slip fixed in place: the Carpentras abstract reports nothing on distance, so the disagreement is between this study and Jayles only. wording_check --notes: 0 prose hits.", verdict: minor}
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Record and abstract re-fetched on OpenAlex; 85 subjects and 20 questions match. Carpentras 2022 abstract opened and matches."
    - "Open request to librarian: the earlier experiment this one varies is not named in the abstract; add a note for it once identified from the full text."
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. Wording-only change.", verdict: pass}
librarian_twin_r2: {date: 2026-12-27, changed: "Replication and critique and map lines: the held Jayles experiments, where influence rose with opinion distance, are set beside this null; deps line lists citing files"}
---
## Thesis
Opinion-dynamics models rest on untested assumptions about how one person shifts another. This study measures the shift in the laboratory and builds a model from the measurements.

## Method
Experiment plus simulation. 85 subjects gave quantitative answers to 20 questions, and rated their confidence, before and after seeing another opinion. The design is a variant of an earlier experiment. The measured response patterns then set the parameters of an agent-based model of a large population. Record and abstract read on OpenAlex.

## Key findings
- Changes in confidence were largely independent of the other recorded quantities.
- Opinion change depended strongly on the subject's initial confidence.
- Opinion change did not depend on the initial gap between the subject's answer and the reference opinion.
- Opinion moved on much longer time scales than confidence.
- The fitted model was used to study two things: how opinions converge to consensus, and what effect opinion leaders have.

## Replication and critique
No retraction (OpenAlex). The sample is small and the questions are quantitative estimates, not political attitudes, so transfer to value-laden opinions is not shown. The abstract notes both similarities and differences with the earlier version of the experiment, so this is a variant, not a clean replication. A later experiment by other authors, Carpentras and colleagues (2022, JASSS, doi 10.18564/jasss.4947; abstract opened on OpenAlex, no note yet), found very weak influence overall and less movement among people with extreme opinions. A held experiment by another team points the opposite way from the model. In [[jayles-2017-social-information]], with estimation questions in France and Japan, people were more open to social information the further their own estimate lay from the group's (abstract re-opened on OpenAlex, 2026-12-27). None of the three supports a sharp distance cut-off. This study and the Jayles experiments disagree on whether distance matters at all, and none of the three settles the question for political attitudes.

## What it changes in the map
Counter-evidence for the bounded-confidence card, together with [[jayles-2017-social-information]]. The defining assumption of [[deffuant-2000-mixing-beliefs]] and [[hegselmann-2002-bounded-confidence]] is that influence depends on opinion distance. Here distance did not matter; confidence did. In the Jayles experiments distance did matter, and it raised influence. This is one small study; hold it loosely.

## Cards that depend on it
As of 2026-12-27 these files cite the note: card [[bounded-confidence-models]]; methods note [[simulation]].
