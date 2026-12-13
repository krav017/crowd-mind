---
id: bybee-2023-narrative-asset-pricing
type: source-note
title: "Narrative Asset Pricing: Interpretable Systematic Risk Factors from News Text"
authors: ["Bybee, Leland", "Kelly, Bryan", "Su, Yinan"]
year: 2023
venue: "The Review of Financial Studies, 36(12), 4759-4787"
doi_or_url: 10.1093/rfs/hhad042
verified: true
verified_via: https://api.openalex.org/works/doi:10.1093/rfs/hhad042
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-13
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Record and abstract re-fetched on OpenAlex and Crossref. Dataverse DOI confirmed on DataCite. No effect sizes claimed."
---
## Thesis
The themes that fill business news can be measured and used as risk factors for stock returns. News narratives carry information about priced risk that standard firm characteristics miss.

## Method
The authors use the text of The Wall Street Journal. They extract topics with a topic model, estimate latent pricing factors from them, and use a selection method to keep the topics that matter. They test the model out of sample against standard characteristic-based factor models. Only the abstract was read.

## Key findings
- Factors built from news topics reach higher out-of-sample Sharpe ratios than standard characteristic-based factor models.
- They also leave smaller pricing errors.
- The factors predict future investment opportunities, which fits an intertemporal risk-based reading.
- The authors interpret each factor through the article text behind it.
- Sample period and the size of the Sharpe ratios were not read on an opened page. Not verified.

## Replication and critique
- No retraction (OpenAlex and Crossref records). Data and code are public (Harvard Dataverse, DOI 10.7910/dvn/viwctk). No independent replication was opened.
- [[roos-2024-narratives-economics]] argues that a topic is not a narrative. A topic model finds what is discussed, not a causal story that tells a group how to act.
- The result is about priced risk. It does not show that stories spread like epidemics or cause price moves, which is the claim in [[shiller-2019-narrative-economics]]. News may simply report risks that investors already price.
- One newspaper is the only text source.

## What it changes in the map
It is the best quantitative support that news themes relate to returns, with an out-of-sample test. It supports a weak form of narrative economics, that text measures something real, and leaves the contagion claim untested.

## Cards that depend on it
Narrative economics; news and attention in markets; sentiment measurement.
