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
evidence_type: primary-study
independence_group: christakis-lab
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched by the skeptic at https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=25952354&rettype=abstract&retmode=text; title, authors, year, venue, pages and every number compared with the opened abstract; no retraction flag; wording is not close to the abstract"
    - "added the 2024 follow-up trial by the same group (Airoldi and Christakis, Science), abstract opened on OpenAlex; flagged as not independent"
    - "evidence_type large-preregistered kept: the trial is registered (NCT01672580) and covers 5773 people, but it has only 32 clusters and comes from one group"
redteam_fix_r1: {date: 2026-12-26, changed: "evidence_type set to primary-study after the registry record and the full text were opened (first submission after the interventions; no dated analysis plan found); the two later seeding trials held in the library added to Replication and critique; independence_group now shared with alexander-2022; deps line lists citing files"}
skeptic_redteam_fix_r1: {date: 2026-12-27, checked: "Full fresh review. Opened: PubMed abstract (all counts, percentages and the interval match), ClinicalTrials.gov record NCT01672580 (first submitted 2012-08-20, start August 2012, one loose primary outcome, no analysis plan), PMC4638320 full text (registered protocol, no deviation from plan, ticket redemption primary, survey after six weeks), OpenAlex abstracts of Airoldi and Christakis 2024, alexander-2022 and beaman-2021. primary-study and the shared group are right. The no-independent-replication line was tried by a library grep and an OpenAlex citing-works search: Banerjee 2019 seeds by nomination, so the line holds. The registry version history returned 403 and was left closed. Fixed in place: the last sentence of the critique now names this trial as its subject, and the deps line adds diffusion-of-innovations.", verdict: minor}
---
## Thesis
If seeding a few people can spread a behaviour, who should be seeded? The trial compares three rules: random villagers, the best-connected villagers, and friends named by random villagers.

## Method
Cluster randomised trial in rural Honduras, registered at ClinicalTrials.gov (NCT01672580). The registration is not prospective. The registry record (https://clinicaltrials.gov/api/v2/studies/NCT01672580, opened 2026-12-26) gives a first submission date of 20 August 2012 and a start date of August 2012; the PubMed abstract says the villages received the interventions between 4 and 14 August 2012. So the record was first submitted six days after the last village was treated, while ticket redemptions were already being collected. The record names one primary outcome in loose terms, tracked use of the health product, with a time frame of October 2012, and holds no analysis plan. The full text (PubMed Central, PMC4638320, opened 2026-12-26) says the protocol was registered and that the authors did not deviate from their original analytic plan; no dated plan was found on an opened page, and the registry's version history returned 403. For that reason this note is typed primary-study, not large-preregistered: a registered randomised trial whose outcome and analysis cannot be shown to have been fixed before it began. The PubMed abstract reports 32 villages and 5773 people. Two products were offered: chlorine for water and multivitamins. For each product, 9 villages were assigned to each targeting rule, and 5% of villagers were seeded. The outcome was the share of available product tickets redeemed by the whole village. Participants and data collectors were blind to the rule. PubMed record and abstract opened; the accepted manuscript is free on PubMed Central and was opened on 2026-12-26 for the registration and outcome passages. Ticket redemption was the primary measure; a follow-up survey six weeks after the interventions gave the knowledge scores.

## Key findings
- Multivitamin tickets redeemed: 74.3% in friend-nomination villages, 66.2% in random villages, 61.0% in highest-indegree villages.
- Friend nomination beat random seeding by 12.2% (95% CI 6.9 to 17.9) for multivitamins.
- Seeding the most connected people did no better than random seeding for either product.
- Friend nomination needs no network map, so it scales.

## Replication and critique
No retraction flag on OpenAlex. PubMed lists one published comment in the same Lancet issue; I did not open it. Limits: one region, small villages (25 to 541 people), and the nomination gain is reported for one of two products. The authors belong to the group behind [[christakis-2007-spread-obesity]], but this is a randomised design and a different dataset. Added by the skeptic: a later and larger trial from the same group, Airoldi and Christakis (2024, Science 384(6695), doi 10.1126/science.adi5147, abstract opened at https://api.openalex.org/works/doi:10.1126/science.adi5147), randomised 176 Honduran villages with 24,702 people and again found that friendship-nomination targeting cut the number of households needed to reach a given village-wide uptake. It shares an author and a region with this trial, so it is not independent confirmation, and it has no source note yet. A second later trial from the same group is [[alexander-2022-seeding-urban-india]]: 2,491 women in 50 Mumbai buildings, where targeting friends of random women and targeting pairs both raised adoption of a fortified salt. That is the friend-nomination rule again, in a city, and again not independent. No independent replication of the null result for high-indegree seeding was found. The nearest independent trial in the library points the other way for a different centrality rule: [[beaman-2021-network-targeting]], by another team in 200 Malawian villages, found that targeting network-central farmers mattered for getting diffusion of a farming technique started. Its abstract does not describe seeds chosen by raw indegree, and it gives no comparison with random seeds, so it is contrary evidence on central seeding in general and not a failed replication of the indegree null. The indegree null in this trial agrees with the simulation argument in [[watts-2007-influentials]] and conflicts with a simple reading of [[barabasi-1999-emergence-scaling]].

## What it changes in the map
High degree alone is a poor targeting rule. The friendship paradox (on average, a person's friends are better connected than the person) gives a cheap route to well-placed seeds.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[diffusion-of-innovations]]`, `[[network-degree-and-hubs]]`; claims: `[[influencers-start-cascades]]`; methods: `[[networks]]`; synthesis: `[[unified-model]]`; other notes: `[[barabasi-1999-emergence-scaling]]`, `[[greenhalgh-2004-diffusion-service-organizations]]`.
