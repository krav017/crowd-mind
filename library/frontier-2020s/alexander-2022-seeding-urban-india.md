---
id: alexander-2022-seeding-urban-india
type: source-note
title: "Algorithms for seeding social networks can enhance the adoption of a public health intervention in urban India"
authors: ["Alexander, Marcus", "Forastiere, Laura", "Gupta, Swati", "Christakis, Nicholas A."]
year: 2022
venue: "Proceedings of the National Academy of Sciences, 119(30), e2120742119"
doi_or_url: 10.1073/pnas.2120742119
verified: true
verified_via: https://api.openalex.org/works/doi:10.1073/pnas.2120742119
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: christakis-lab
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-26
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Crossref and OpenAlex re-fetched: metadata match; no retraction flag. 2,491 women, 50 buildings and 20% are in the abstract."
    - "Full text opened at Europe PMC (PMC9335263): Table 2 coefficients 0.0129, 0.0269 and 0.0379 round to the note's figures; OSF preregistration of the analysis plan is stated; exogeneity caveat confirmed."
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; wording_check offline before and after the fix: 0 prose hits, 0 quote-rule hits. Minor, fixed in place: today's rewording of Method sentence 2 read as if every woman living in the 50 buildings was mapped. The abstract (OpenAlex) gives the 2,491 women and the 50 buildings and does not say they are all the women there; the full text (Europe PMC, PMC9335263, Sample Characteristics, opened today) calls the sample female household heads, so not every woman resident. Now: 'In Mumbai, the team mapped ties among 2,491 women who lived in 50 residential buildings.' No number or finding changed.", verdict: minor}
---
## Thesis
Simple seeding rules that need no full network map can raise adoption of a health product. Treating a person together with a friend works through influence and through reinforcement.

## Method
Cluster-randomized field trial. In Mumbai, the team mapped ties among 2,491 women who lived in 50 residential buildings. Buildings were randomized to four arms: target 20% of women at random, target friends of randomly chosen women, target pairs made of a random woman and a friend, or no targeting. The outcome was uptake of iron-fortified salt against anemia. The analysis plan was preregistered on OSF, as stated in the full text opened at Europe PMC (PMC9335263). Record and abstract opened via OpenAlex.

## Key findings
- Friend targeting and pair targeting both enhanced adoption of the salt.
- Among women who were not targeted, the estimated effect on coupon redemption grew with treated contacts: about 0.013 for one, 0.027 for an unconnected pair and 0.038 for a connected pair (coefficients in the paper's Table 2).
- The unconnected pair is about twice the single contact, which simple additive influence also predicts. The extra step for connected pairs is what the authors read as reinforcement.
- The authors note the number of treated contacts was fully exogenous only in the randomly targeted buildings, so they adjusted for degree.

## Replication and critique
No retraction in OpenAlex. No replication or critique found. The trial is preregistered, but its main preregistered contrast is between seeding rules. The reinforcement estimate is a secondary analysis, so this note is typed primary-study, not large-preregistered. Fifty clusters is a modest number. The related village trial by Airoldi and Christakis (2024, Science, doi 10.1126/science.adi5147; abstract opened via OpenAlex, no note yet) reports that outcomes that were easier to adopt showed larger spillovers. Compare [[beaman-2021-network-targeting]] for costly farm technology.

## What it changes in the map
A preregistered field trial, from a lab unrelated to the complex contagion theory, finds that connected pairs of sources add something beyond two separate sources. It is supporting but not decisive evidence for reinforcement.

## Cards that depend on it
Complex contagion. Seeding strategies. Friendship paradox targeting.
