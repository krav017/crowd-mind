---
id: aral-2012-influential-susceptible
type: source-note
title: "Identifying Influential and Susceptible Members of Social Networks"
authors: ["Aral, Sinan", "Walker, Dylan"]
year: 2012
venue: "Science, 337(6092), 337-341"
doi_or_url: 10.1126/science.1215842
verified: true
verified_via: https://api.crossref.org/works/10.1126/science.1215842
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: bench
evidence_type: primary-study
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-26
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "red-team 2026-12-13: record re-fetched on Crossref and OpenAlex. Added the mismatch between the authors' abstract (1.3 million users, on OpenAlex) and the editor's summary deposited at Crossref (12 million users)"
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits.", verdict: pass}
---
## Thesis
Influence and susceptibility are separate, measurable traits. Some people really are more influential, and they sit together in the network.

## Method
A randomized field experiment on Facebook. The authors randomized inside the live network so that influence could be estimated without the biases of observational contagion estimates. The abstract does not describe the manipulation in detail. The abstract gives the sample as 1.3 million users and calls it representative. Outcome: adoption of the product by peers. No preregistration is mentioned in the record. Abstract read on OpenAlex. The Crossref record carries a different text, an editor's summary. It gives the sample as 12 million users and describes the age and sex results differently from the authors' abstract. This note follows the authors' abstract; the full text was not opened to settle the difference.

## Key findings
- Younger users were more susceptible than older users.
- Men were more influential than women. Women influenced men more than they influenced other women.
- Married people were the least susceptible.
- Influential people were less susceptible than non-influential people.
- Influentials clustered together in the network; susceptibles did not.
- The abstract gives no effect sizes.

## Replication and critique
No retraction listed. Crossref links a review of the paper, which I did not open. One product, one platform, one outcome. The experiment measures who is influential among adopters of an app; it does not show that most cascades begin with such people. It still contradicts the strong reading of [[watts-2007-influentials]]: influence differs between individuals in a stable, structured way, and influentials with influential friends may matter for spread. It answers the identification problem raised in [[shalizi-2011-homophily-contagion]] and [[aral-2009-influence-homophily]] by randomizing. [[banerjee-2013-diffusion-microfinance]] is independent field evidence that the position of first movers predicts later adoption.

## What it changes in the map
It is the best causal evidence that influentials exist. The claim that they start most cascades is a further step that this study does not test.

## Cards that depend on it
Influentials hypothesis. Susceptibility versus influence. Seeding strategy in marketing.
