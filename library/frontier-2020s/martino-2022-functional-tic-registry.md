---
id: martino-2022-functional-tic-registry
type: source-note
title: "The spectrum of functional tic-like behaviours: Data from an international registry"
authors: ["Martino, Davide", "Hedderly, Tammy", "Murphy, Tara", "Müller-Vahl, Kirsten R.", "Dale, Russell C.", "Gilbert, Donald L.", "Rizzo, Renata", "Hartmann, Andreas", "Nagy, Peter", "Anheim, Mathieu", "Owen, Tamsin", "Malik, Osman", "Duncan, Morvwen", "Heyman, Isobel", "Liang, Holan", "McWilliams, Andrew", "O'Dwyer, Shauna", "Fremer, Carolin", "Szejko, Natalia", "Han, Velda X.", "Kozlowska, Kasia", "Pringsheim, Tamara M."]
year: 2022
venue: "European Journal of Neurology, 30(2), 334-343"
doi_or_url: 10.1111/ene.15611
verified: true
verified_via: https://api.crossref.org/works/10.1111/ene.15611
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: frontier
evidence_type: dataset
independence_group: tic-clinic-network
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-14
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched at Crossref, OpenAlex, PubMed or arXiv; metadata, numbers and wording compared with the opened abstract"
    - "print date tied to the Crossref record"
redteam_round4:
  date: 2026-12-14
  verdict: minor
  auditor: skeptic
  scope: "gate 5 red-team round 4, part B (seed 20261220), from scratch"
  checked:
    - "Crossref (verified_via) and OpenAlex re-opened: title, 22 authors in order, European Journal of Neurology 30(2) 334-343, online 6 November 2022, print February 2023; no update relations; is_retracted false."
    - "Every number checked against the abstract: 10 centres; last quarter of 2019 to June 2022; 294 patients; 97%; 87%; 70% peak within 1 month; 20% remission; 85% and 81%; under one fifth prior tic disorder; 66%, 28%, 24%, 23%; almost 60% exposure; drugs mostly no benefit. All match."
    - "Gary and colleagues 2026 (doi 10.3389/frcha.2026.1936806) re-opened at OpenAlex: 39 studies, multiple reports from the same data repositories. Matches the note."
    - "Citing works (63) scanned: no comment, reply, erratum or critique. Two follow-up studies (Nilles and colleagues 2023, doi 10.1111/ene.16051; Tomczak and colleagues 2024, doi 10.1002/brb3.3451) report improvement over 6 to 12 months in other samples; they do not revise this paper. evidence_type dataset (a registry) and independence_group tic-clinic-network are acceptable."
  fixes:
    - "'Almost 60% explicitly reported exposure to tic-related social media content' shared a 9-word run with the abstract; reworded, number unchanged."
    - "'No correction found' now gives its searched list."
---
## Thesis
Pooled data from specialist centres confirm that functional tic-like behaviours differ clinically from primary tic disorders, and point to social modelling as the main contributing factor during the pandemic.

## Method
A retrospective international registry. Ten tertiary tic centres audited patients with functional tic-like behaviours who sought specialist care between late 2019 and June 2022. Data covered demographics, course, triggers, symptoms, comorbidity and drug response. Online in November 2022; Crossref dates the print issue February 2023. Abstract read at OpenAlex.

## Key findings
- 294 patients; 97% adolescents or young adults; 87% female.
- Severity peaked within 1 month in 70%; 20% remitted spontaneously.
- Complex movements in 85%, vocalizations in 81%.
- Fewer than one in five had a prior primary tic disorder.
- Comorbidity: anxiety 66%, depression 28%, autism 24%, ADHD 23%.
- Close to 60% said outright that they had watched tic content on social media.
- Tic-suppressing drugs mostly did not help.

## Replication and critique
No retraction or correction (searched: OpenAlex `is_retracted` field, Crossref update relations for the DOI, and OpenAlex titles of the 63 citing works for comment, reply, letter, erratum and retraction, 2026-12-14). The registry is the largest sample located, but it is retrospective, has no control group, and relies on self-reported exposure. About 40% reported no exposure to tic content, and base rates of such viewing among unaffected teenagers are not given, so the exposure figure cannot be turned into a risk. High anxiety and depression rates support a vulnerability-plus-stress reading. Authors overlap with [[pringsheim-2021-functional-tic-like-behaviors]] and [[mueller-vahl-2022-social-media-illness]], so it is not independent of them. A 2026 systematic review counted 39 studies and noted that many draw on the same data repositories (Gary and colleagues, 10.3389/frcha.2026.1936806, abstract read at Crossref).

## What it changes in the map
It gives the claim its best numbers and its main limit in the same line: most patients, not all, had seen the content.

## Cards that depend on it
Mass sociogenic illness. Symptom contagion through social media. Vulnerability and comorbidity.
