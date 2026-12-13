---
id: simoiu-2019-wisdom-at-scale
type: source-note
title: "Studying the \"Wisdom of Crowds\" at Scale"
authors: ["Simoiu, Camelia", "Sumanth, Chiraag", "Mysore, Alok", "Goel, Sharad"]
year: 2019
venue: "Proceedings of the AAAI Conference on Human Computation and Crowdsourcing, 7, 171-179"
doi_or_url: 10.1609/hcomp.v7i1.5271
verified: true
verified_via: https://api.openalex.org/works/doi:10.1609/hcomp.v7i1.5271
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
---
## Thesis
Earlier demonstrations of crowd wisdom used different tasks, sample sizes and methods, so nobody could say how far the effect generalises. This study runs one design across many domains to find out.

## Method
A large online experiment. Participants answered 1,000 questions spread over 50 topic domains. Nearly 2,000 people gave more than 500,000 responses. Some conditions added social influence. In one of them, a participant saw the running crowd answer before giving an own answer.

## Key findings
- Averaged over all questions, the crowd answer beat the average individual.
- The size of the advantage varied a lot from question to question.
- Crowd performance was steadier than individual performance. So when a whole domain's questions are scored together, the crowd's lead over single members is clearly larger than on one question.
- Social influence sometimes produced herding, which lowered crowd performance.
- The opened abstract gives no effect sizes. The paper is not described there as preregistered, so it is filed as a primary study.

## Replication and critique
OpenAlex and Crossref list no retraction. The work is a conference paper, with lighter peer review than a journal article. It acts as a broad conceptual replication of [[galton-1907-vox-populi]] and of the herding result in [[lorenz-2011-social-influence-wisdom]], by an unrelated team. The benchmark matters: the crowd is compared with the average member, not with the best member or with experts. Results that social information can help, as in [[becker-2017-network-dynamics-wisdom]] and [[jayles-2017-social-information]], are not contradicted; the abstract says herding occurred only in some instances.

## What it changes in the map
It turns crowd wisdom from a set of anecdotes into a measured average with wide spread. The claim becomes: reliable across many questions, unreliable on any single one.

## Cards that depend on it
Wisdom of crowds and its conditions. Herding and information cascades.
