---
id: van-den-bulte-2001-medical-innovation-revisited
type: source-note
title: "Medical Innovation Revisited: Social Contagion versus Marketing Effort"
authors: ["Van den Bulte, Christophe", "Lilien, Gary L."]
year: 2001
venue: "American Journal of Sociology, 106(5), 1409-1435"
doi_or_url: 10.1086/320819
verified: true
verified_via: https://api.crossref.org/works/10.1086/320819
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: critique
independence_group: van-den-bulte-lab
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
skeptic_twin_r3: {date: 2026-12-27, checked: "git diff 0345544 read. Abstracts opened on OpenAlex: 10.1086/320819, 10.1126/science.1236498, 10.1126/science.1185231 and 10.1126/science.1215842; the design named for each network study matches (Banerjee is not randomized, the lender chose the leaders). Library grep for tetracycline: only this note reports the case. wording_check --notes: 0 prose hits.", verdict: pass}
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "removed 'four towns in the 1950s', not in the opened abstract"
    - "added that the null result itself rests on one observational reanalysis"
librarian_twin_r2: {date: 2026-12-27, changed: "Replication and critique: the network studies are described by design, from the four abstracts opened today at OpenAlex, with the microfinance study as observational; deps line lists citing files"}
---
## Thesis
The classic evidence that doctors adopted a new drug by copying colleagues does not hold up. The Coleman, Katz and Menzel study of tetracycline, and later reanalyses of it, mixed up social contagion with the drug makers' marketing.

## Method
Two steps, as described in the abstract returned by OpenAlex (https://api.openalex.org/works/doi:10.1086/320819). First, a situational analysis: what doctors already knew about tetracycline and how it was sold. Second, a reanalysis of the original adoption data set, with newly collected advertising data added as a control. Sample size and effect sizes are not in the abstract.

## Key findings
- The situational analysis found no reason to expect contagion for this drug, and signs of aggressive marketing.
- Once marketing effort was controlled, the contagion effect disappeared.
- The authors conclude that diffusion studies must control for common outside influences before claiming contagion.

## Replication and critique
OpenAlex shows no retraction. This is a reanalysis that overturns a founding case, so it counts as a failed re-test of the original claim. It is one reanalysis by one team, with observational data; no independent confirmation of the null is recorded here. It concerns one drug and one data set. It does not show that contagion is absent in general. In [[centola-2010-online-network-experiment]], an online experiment whose network was built by the researcher, people adopted far more often after signals from several neighbours. [[aral-2012-influential-susceptible]], a randomized Facebook experiment, finds that influence on the adoption of a product differs by age, sex and marital status. [[banerjee-2013-diffusion-microfinance]] is not randomized: the lender picked the village leaders who heard first. Their place in the network helped predict take-up, but once the passing of information was allowed for, the number of neighbours who had joined made no significant difference to a household's choice. The same confound problem, for homophily, is shown in [[aral-2009-influence-homophily]]. It shares an author with [[van-den-bulte-2004-contagion-income-heterogeneity]].

## What it changes in the map
The opinion-leader and interpersonal-influence part of [[rogers-2003-diffusion-innovations]] loses one of its best-known supports. Observational adoption curves cannot separate peer influence from advertising that reaches everyone at once.

## Cards that depend on it
As of 2026-12-27 these files cite the note: cards [[diffusion-of-innovations]], [[bass-diffusion-model]], [[tarde-imitation]].
