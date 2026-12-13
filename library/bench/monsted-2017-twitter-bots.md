---
id: monsted-2017-twitter-bots
type: source-note
title: "Evidence of complex contagion of information in social media: An experiment using Twitter bots"
authors: ["Mønsted, Bjarke", "Sapieżyński, Piotr", "Ferrara, Emilio", "Lehmann, Sune"]
year: 2017
venue: "PLOS ONE, 12(9), e0184148"
doi_or_url: 10.1371/journal.pone.0184148
verified: true
verified_via: https://api.openalex.org/works/doi:10.1371/journal.pone.0184148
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
  redteam:
    - "red-team 2026-12-13: one finding tracked the abstract's wording and was rewritten; 'hashtag' is not in the abstract and was removed"
    - "red-team 2026-12-13 (second pass): minor: 'the same finding is why coordinated fake accounts work' went beyond the abstract; replaced with what the abstract states"
---
## Thesis
On Twitter, the chance that a user passes on a piece of information rises with the number of distinct sources that expose the user to it. A complex contagion model fits better than a model in which each exposure has the same independent chance.

## Method
Field experiment. The authors ran social bots on Twitter that acted together to push chosen pieces of information, which let them control how many sources reached a user. They wrote two Bayesian models, one for simple and one for complex contagion, and compared their fit to the observed spread. Record and abstract opened via OpenAlex. Numbers of bots and users are not in the abstract and are not verified here.

## Key findings
- Of the two models, the one in which adoption depends on the number of sources fit the measured spread better.
- The design addresses confounds that limit observational work, which the abstract lists as social reinforcement, homophily, limited attention and community structure.
- The abstract reports no effect size.

## Replication and critique
No retraction (OpenAlex). This is the main experimental confirmation by a group with no link to the lab behind [[centola-2010-online-network-experiment]]. It is a conceptual replication, not a direct one: it tests the reinforcement step for information sharing, not the network-structure step, and passing on a piece of information on Twitter is a cheap act. The experiment used coordinated bots on real users; it is cited here as evidence about diffusion. The abstract names defence against propaganda campaigns as one use of the result; it does not measure how well real coordinated fake accounts work. Contrast with [[weng-2013-virality-community]], where the most viral memes look like simple contagions.

## What it changes in the map
Supplies independent causal evidence that multiple sources raise adoption. It supports the first half of the claim. The second half, that clustered networks spread such behaviour better, still rests mainly on one lab.

## Cards that depend on it
Complex contagion. Social reinforcement. Coordinated inauthentic behaviour, for detection and defence. Seeding with multiple sources.
