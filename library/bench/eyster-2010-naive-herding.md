---
id: eyster-2010-naive-herding
type: source-note
title: "Naïve Herding in Rich-Information Settings"
authors: ["Eyster, Erik", "Rabin, Matthew"]
year: 2010
venue: "American Economic Journal: Microeconomics, 2(4), 221-243"
doi_or_url: 10.1257/mic.2.4.221
verified: true
verified_via: https://api.openalex.org/works/doi:10.1257/mic.2.4.221
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: bench
evidence_type: theory
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-26
librarian_wording_p8: {date: 2026-12-20, runs: 2, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. Wording-only change.", verdict: pass}
---
## Thesis
The rational cascade model assumes each person works out how much of a predecessor's choice is copied. This paper drops that assumption. People instead read every earlier action as if it showed only that person's own private signal. The result is herding that is worse than the rational kind.

## Method
Theory paper. The authors define naive inference in a social-learning model and compare its outcomes with those of fully rational players. They focus on settings with rich information, where rational players would learn the truth. There is no data.

## Key findings
- Naive herders count the first movers' signals many times over. Each later copier's action carries those same signals again, and the naive observer treats it as fresh evidence.
- The authors name this "social confirmation bias".
- Naive herders settle on a wrong action with positive probability. This holds even when information is rich enough that rational players would never do so.
- Being wrong does not stop them from becoming fully confident.
- Watching others can therefore leave them worse off on average.

## Replication and critique
- No retraction (OpenAlex record, opened 2026-12-13).
- This is a model, not a test. Its direction disagrees with the laboratory record: [[weizsacker-2010-follow-others]] and [[kubler-2004-limited-depth-reasoning]] find that subjects lean too much on their own signal and follow others too little.
- A later working paper by Eyster, Rabin and Weizsäcker, "An Experiment on Social Mislearning" (2015, doi 10.2139/ssrn.2704746), tests the idea. Its record was seen on OpenAlex, which returns no abstract. Its results were not read. Not verified.
- Skeptic addition: a direct test went against the model. Angrisani, Guarino, Jéhiel and Kitagawa (2021, American Economic Journal: Microeconomics, 13(3), 163-197, doi 10.1257/mic.20180394; abstract opened at https://api.openalex.org/works/doi:10.1257/mic.20180394) ran a sequential belief-statement experiment. They compared the rational benchmark, a redundancy-neglect model of this kind and an overconfidence model. The data fitted overconfidence and not the other two. That paper has no note yet.
- The rational benchmark it departs from is [[bikhchandani-1992-informational-cascades]] and [[banerjee-1992-herd-behavior]].

## What it changes in the map
It gives the cascade card a rival mechanism. Rational cascades are fragile and stop short of certainty. Naive herds are confident and hard to reverse. The two predict different responses to a public correction.

## Cards that depend on it
Informational cascades; correlation neglect; reputational herding (as a contrast).
