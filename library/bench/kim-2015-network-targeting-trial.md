---
id: kim-2015-network-targeting-trial
type: source-note
title: "Social network targeting to maximise population behaviour change: a cluster randomised controlled trial"
authors: ["Kim, David A.", "Hwong, Alison R.", "Stafford, Derek", "Hughes, D. Alex", "O'Malley, A. James", "Fowler, James H.", "Christakis, Nicholas A."]
year: 2015
venue: "The Lancet, 386(9989), 145-153"
doi_or_url: 10.1016/S0140-6736(15)60095-2
verified: true
verified_via: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=25952354&rettype=abstract&retmode=text
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: large-preregistered
independence_group: christakis-fowler-honduras
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-13
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched by the skeptic at https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=25952354&rettype=abstract&retmode=text; title, authors, year, venue, pages and every number compared with the opened abstract; no retraction flag; wording is not close to the abstract"
    - "added the 2024 follow-up trial by the same group (Airoldi and Christakis, Science), abstract opened on OpenAlex; flagged as not independent"
    - "evidence_type large-preregistered kept: the trial is registered (NCT01672580) and covers 5773 people, but it has only 32 clusters and comes from one group"
---
## Thesis
If seeding a few people can spread a behaviour, who should be seeded? The trial compares three rules: random villagers, the best-connected villagers, and friends named by random villagers.

## Method
Cluster randomised trial in rural Honduras, registered at ClinicalTrials.gov (NCT01672580). The PubMed abstract reports 32 villages and 5773 people. Two products were offered: chlorine for water and multivitamins. For each product, 9 villages were assigned to each targeting rule, and 5% of villagers were seeded. The outcome was the share of available product tickets redeemed by the whole village. Participants and data collectors were blind to the rule. PubMed record and abstract opened; the accepted manuscript is free on PubMed Central.

## Key findings
- Multivitamin tickets redeemed: 74.3% in friend-nomination villages, 66.2% in random villages, 61.0% in highest-indegree villages.
- Friend nomination beat random seeding by 12.2% (95% CI 6.9 to 17.9) for multivitamins.
- Seeding the most connected people did no better than random seeding for either product.
- Friend nomination needs no network map, so it scales.

## Replication and critique
No retraction flag on OpenAlex. PubMed lists one published comment in the same Lancet issue; I did not open it. Limits: one region, small villages (25 to 541 people), and the nomination gain is reported for one of two products. The authors belong to the group behind [[christakis-2007-spread-obesity]], but this is a randomised design and a different dataset. Added by the skeptic: a later and larger trial from the same group, Airoldi and Christakis (2024, Science 384(6695), doi 10.1126/science.adi5147, abstract opened at https://api.openalex.org/works/doi:10.1126/science.adi5147), randomised 176 Honduran villages with 24,702 people and again found that friendship-nomination targeting cut the number of households needed to reach a given village-wide uptake. It shares an author and a region with this trial, so it is not independent confirmation, and it has no source note yet. No independent replication of the null result for high-indegree seeding was found. It agrees with the simulation argument in [[watts-2007-influentials]] and conflicts with a simple reading of [[barabasi-1999-emergence-scaling]].

## What it changes in the map
High degree alone is a poor targeting rule. The friendship paradox (your friends have more friends than you) gives a cheap route to well-placed seeds.

## Cards that depend on it
Degree and hubs. Also seeding and influencer cards.
