---
id: barabasi-1999-emergence-scaling
type: source-note
title: "Emergence of Scaling in Random Networks"
authors: ["Barabási, Albert-László", "Albert, Réka"]
year: 1999
venue: "Science, 286(5439), 509-512"
doi_or_url: 10.1126/science.286.5439.509
verified: true
verified_via: https://api.openalex.org/works/doi:10.1126/science.286.5439.509
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: theory
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-13
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched by the skeptic at https://api.openalex.org/works/doi:10.1126/science.286.5439.509; title, authors, year, venue, pages and every number compared with the opened abstract; no retraction flag; wording is not close to the abstract"
---
## Thesis
Many large networks have a few very highly connected nodes and many poorly connected ones. The paper says this pattern is a power law in node degree and that two simple rules produce it: the network keeps growing, and newcomers prefer to link to nodes that already have many links.

## Method
Theory paper with a generative model, later called preferential attachment. The authors point to large real networks, including gene networks and the World Wide Web, as examples of the pattern. They then show that a model with growth plus preferential linking settles into the same kind of degree distribution. Record and abstract opened on OpenAlex. No sample sizes or exponents are given in the abstract, so none are recorded here.

## Key findings
- Growth and preferential attachment together are enough to generate a stable, heavy-tailed degree distribution.
- The authors read this as a general self-organizing process that does not depend on the details of each system.
- The practical reading for crowds: rich-get-richer linking creates hubs without any planner.

## Replication and critique
No retraction flag on OpenAlex. The universality claim is the weak point. [[broido-2019-scale-free-rare]] tested close to 1000 networks and found strict power laws uncommon, with social networks only weakly scale-free at best. The mechanism (cumulative advantage) is better supported than the exact functional form. Whether hubs actually drive spread is a separate question: see [[watts-2007-influentials]] and [[kim-2015-network-targeting-trial]].

## What it changes in the map
It is the founding statement of the hub idea in network science. The map should keep the mechanism (attention and links accumulate on the already popular) and treat the claim that all networks are scale-free as contested.

## Cards that depend on it
Degree and hubs. Also relevant to cumulative advantage and to cards on influencers.
