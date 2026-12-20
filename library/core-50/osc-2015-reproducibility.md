---
id: osc-2015-reproducibility
type: source-note
title: "Estimating the reproducibility of psychological science"
authors: ["Open Science Collaboration"]
year: 2015
venue: "Science, 349(6251), aac4716"
doi_or_url: 10.1126/science.aac4716
verified: true
verified_via: https://api.crossref.org/works/10.1126/science.aac4716
verified_on: 2026-12-13
unverified_reason:
access: open
tier: E
evidence_type: replication
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-20
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits", verdict: pass}
---
## Thesis
Nobody had measured how often published psychology findings hold up when repeated. This project measured it directly. The answer was that a large share of results did not reproduce at their original strength.

## Method
A coordinated, many-team replication project with a corporate author; Crossref lists only the collective name. Teams reran 100 experimental and correlational studies from three psychology journals. They used high-powered designs and the original materials where these could be obtained. Success was judged by several yardsticks, not one. The abstract was read at https://api.openalex.org/works/doi:10.1126/science.aac4716. Crossref links a preprint at DOI 10.31219/osf.io/447b3.

## Key findings
- 97% of the original studies had reported statistically significant results; 36% of the replications did.
- Replication effect sizes were about half the size of the originals.
- 47% of original effect sizes fell inside the replication's 95% confidence interval.
- 39% were rated by the teams as having replicated.
- Pooling original and replication data left 68% significant, assuming no bias in the originals.
- Strength of the original evidence predicted success better than traits of the teams did.

## Replication and critique
OpenAlex marks the paper as not retracted. Gilbert, King, Pettigrew and Wilson (2016, Science, DOI 10.1126/science.aad7243, abstract read via OpenAlex) claim the paper has three statistical errors and that its data fit high reproducibility. Members of the original team answered (Anderson and colleagues, 2016, Science, DOI 10.1126/science.aad9163, abstract read via OpenAlex): they say the comment rests on statistical misconceptions and selective reading, and that the data do not yet warrant either an optimistic or a pessimistic verdict. So the 36% figure is a measured outcome of this project, not an agreed estimate of the true replication rate in psychology. An independent project points the same way as the original: Camerer and colleagues (2018, Nature Human Behaviour, DOI 10.1038/s41562-018-0399-z, abstract read via Europe PMC) replicated 21 social science experiments from Nature and Science with preregistered plans and found 13 (62%) significant in the original direction, with effects near half the original size. Camerer's project shares at least one author with the collaboration (Nosek), so it is a separate dataset but not a fully separate team.

## What it changes in the map
It sets the prior for every single-study claim in the repository. A lone famous experiment is graded contested at best, and published effect sizes should be expected to shrink on replication. It justifies the rule that solid needs independent confirmation.

## Cards that depend on it
Planned methods notes on evidence literacy and the replication crisis, and every card whose evidence rests on classic social psychology experiments from before 2015.
