---
id: lu-2023-inoculation-meta
type: source-note
title: "Psychological Inoculation for Credibility Assessment, Sharing Intention, and Discernment of Misinformation: Systematic Review and Meta-Analysis"
authors: ["Lu, Chang", "Hu, Bo", "Li, Qiang", "Bi, Chao", "Ju, Xing-Da"]
year: 2023
venue: "Journal of Medical Internet Research"
doi_or_url: 10.2196/49255
verified: true
verified_via: https://api.openalex.org/works/doi:10.2196/49255
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: meta-analysis
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-14
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched (OpenAlex, Crossref, PubMed, CORE, Semantic Scholar, Open Library or the publisher PDF); metadata, numbers and wording compared with the opened abstract or page"
redteam_round2:
  date: 2026-12-14
  verdict: pass
  auditor: skeptic
  scope: "gate 5 red-team round 2, part B, from scratch"
  checked:
    - "Crossref (JMIR 25, e49255, 2023, five authors; no update-to) and OpenAlex (verified_via; is_retracted false) re-opened. Every number checked against the abstract: 42 studies, 42,530 participants, four databases; d -0.36 (-0.50 to -0.23), 0.20 (0.06 to 0.33), 0.20 (0.13 to 0.28), 0.18 (0.12 to 0.24), -0.35 (-0.79 to 0.09, P = .12). All match. evidence_type meta-analysis is right."
    - "Correction 10.2196/80134 (Crossref and OpenAlex, erratum, 13 August 2025): clarifications to Methods, as the note says. Loughnan and colleagues 2025, 10.2196/64430 (OpenAlex text): at least 11 studies, weighted 35.7%, should have been excluded from the misinformation-credibility analysis; matches the note. Crossref search found no author reply. A 2026 signal detection re-analysis (simchon-2026-inoculation-sdt-meta, already in the library, Cambridge group) supports discernment gains; it is not a critique of this paper."
    - "Wording: the only 7-word runs with the abstract are the statistics themselves (d and confidence intervals). No defect found."
---
## Thesis
Across studies, inoculation lowers the credibility people give to misinformation and improves their discernment. Its effect on the intention to share misinformation is not established.

## Method
A PRISMA systematic review and meta-analysis. Four databases were searched. The pool is 42 independent studies with 42,530 participants. Moderators include intervention type, topic, measurement time and research team. Record and abstract were read via OpenAlex; volume 25, article e49255 via Crossref.

## Key findings
- Misinformation credibility: d = -0.36, 95% CI -0.50 to -0.23.
- Real information credibility: d = 0.20, 95% CI 0.06 to 0.33.
- Credibility discernment: d = 0.20, 95% CI 0.13 to 0.28.
- Sharing discernment: d = 0.18, 95% CI 0.12 to 0.24.
- Misinformation sharing intention: d = -0.35, 95% CI -0.79 to 0.09, not significant.

## Replication and critique
Not retracted. A 2025 correction (doi 10.2196/80134, abstract opened via OpenAlex) clarified the Methods section. Loughnan and colleagues (2025, doi 10.2196/64430, abstract opened via OpenAlex) raise serious concerns: by their count at least 11 studies in the misinformation credibility analysis should have been excluded. Treat the pooled numbers as provisional. The abstract reports no pooled estimate of durability. The authors are outside the Cambridge group, which helps independence.

## What it changes in the map
An outside meta-analysis that supports a small immediate effect on discernment, with disputed methods. It does not support the durability half of the claim.

## Cards that depend on it
Prebunking and inoculation. Discernment versus blanket scepticism. Effect sizes of misinformation interventions.
