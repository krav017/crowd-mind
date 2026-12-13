---
id: broido-2019-scale-free-rare
type: source-note
title: "Scale-free networks are rare"
authors: ["Broido, Anna D.", "Clauset, Aaron"]
year: 2019
venue: "Nature Communications, 10, 1017"
doi_or_url: 10.1038/s41467-019-08746-5
verified: true
verified_via: https://api.openalex.org/works/doi:10.1038/s41467-019-08746-5
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: primary-study
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-13
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched by the skeptic at https://api.openalex.org/works/doi:10.1038/s41467-019-08746-5; title, authors, year, venue, pages and every number compared with the opened abstract; no retraction flag; wording is not close to the abstract"
    - "added two published responses that the note lacked: Holme 2019 and Voitalov et al. 2019, records and abstracts opened on OpenAlex"
  redteam:
    - "red-team 2026-12-13: record re-fetched at OpenAlex and Crossref; second author corrected to the Crossref form (no middle initial); Holme and Voitalov records re-opened and match"
---
## Thesis
The belief that most real networks have power-law degree distributions does not survive a strict statistical test. Strongly scale-free structure is the exception.

## Method
Large comparative study. The authors sort the competing definitions of "scale-free" into a graded scheme, then fit and test degree distributions with modern statistical tools. The abstract reports a corpus of nearly 1000 networks from social, biological, technological, transportation and information domains. Power-law fits are compared against alternatives such as the log-normal. Record and abstract opened on OpenAlex.

## Key findings
- Strong scale-free structure is rare across the corpus.
- For most networks a log-normal distribution fits as well as a power law, or better.
- Social networks are, in the authors' words, "at best weakly scale free".
- A small number of technological and biological networks do look strongly scale-free.

## Replication and critique
No retraction flag on OpenAlex. This paper is itself the main critique of [[barabasi-1999-emergence-scaling]]. Its limits should be stated fairly. It tests a functional form, not the existence of hubs: a log-normal network still has very unequal degrees. The result also depends on how strict the definition is, which is why the authors grade it. Added by the skeptic: two published responses exist and have no source notes yet. Holme (2019, Nature Communications 10, 1016, doi 10.1038/s41467-019-09038-8, abstract opened at https://api.openalex.org/works/doi:10.1038/s41467-019-09038-8) is a commentary printed beside the paper. It argues that much of the dispute is about terminology. Voitalov, van der Hoorn, van der Hofstad and Krioukov (2019, Physical Review Research 1, 033034, doi 10.1103/PhysRevResearch.1.033034, record opened at https://api.openalex.org/works/doi:10.1103/PhysRevResearch.1.033034) define a power law as a regularly varying distribution and test that definition. The opened summary does not state their result, so it is not given here. Neither is cited as support in the map.

## What it changes in the map
Cards should say "heavy-tailed degree" rather than "scale-free" for social networks. Results that need an exact power law, such as a vanishing epidemic threshold, should not be carried over to human crowds without a check on the actual degree data.

## Cards that depend on it
Degree and hubs, as the strongest counter-evidence to universal scale-free claims.
