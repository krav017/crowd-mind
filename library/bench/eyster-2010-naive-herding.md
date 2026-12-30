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
last_checked: 2026-12-30
librarian_wording_p8: {date: 2026-12-20, runs: 2, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. Wording-only change.", verdict: pass}
redteam_fix_r2: {date: 2026-12-30, changed: "Replication and critique: the laboratory record is described as mixed, with ziegelmeyer-2010 linked; the results of the authors' own later experiment added from the abstract of its 2018 version"}
skeptic_redteam_r2: {date: 2026-12-30, checked: "OpenAlex abstracts of 10.1007/s10683-009-9232-x, 10.1257/aer.100.5.2340 and W4301508684 re-opened: beliefs, one third, 75%, 25%, 35%, 16% and the late-entry result match, and 10.2139/ssrn.2704746 serves no abstract; the claim rational-herding-and-fragile-cascades agrees", verdict: pass}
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
- This is a model, not a test. The laboratory record is mixed. [[weizsacker-2010-follow-others]] and [[kubler-2004-limited-depth-reasoning]], which share an author, find that subjects lean too much on their own signal and follow others too little. [[ziegelmeyer-2010-fragility-cascades]] points the other way. Stated beliefs moved further with every extra matching guess, unlike in equilibrium, and better-informed subjects broke only about one third of the cascades their own signal contradicted. That is the direction this model predicts, but that paper does not test the model.
- A later working paper by the two authors with Weizsäcker, "An Experiment on Social Mislearning", tests the idea. OpenAlex returns no abstract for the 2015 SSRN version (doi 10.2139/ssrn.2704746) but does for a 2018 version (https://api.openalex.org/works/W4301508684, opened 2026-12-30). Moving one at a time, 75% of participants did what the equilibrium benchmark predicts; the other 25% tended to neglect redundancy, which caused some excess imitation. Moving four at a time, most players should go against some of the entries they see. They did so 16% of the time overall and 35% where the need was plainest. Late entries were far too extreme, and participants would on average have earned more had they ignored those before them. So the test finds the predicted error, weakly in the simple setting and strongly in the complex one. It comes from the model's own authors. Abstract only; no note yet.
- Skeptic addition: an outside direct test went against the model. Angrisani, Guarino, Jéhiel and Kitagawa (2021, American Economic Journal: Microeconomics, 13(3), 163-197, doi 10.1257/mic.20180394; abstract opened at https://api.openalex.org/works/doi:10.1257/mic.20180394) ran a sequential belief-statement experiment. They compared the rational benchmark, a redundancy-neglect model of this kind and an overconfidence model. The data fitted overconfidence and not the other two. That paper has no note yet.
- The rational benchmark it departs from is [[bikhchandani-1992-informational-cascades]] and [[banerjee-1992-herd-behavior]].

## What it changes in the map
It gives the cascade card a rival mechanism. Rational cascades are fragile and stop short of certainty. Naive herds are confident and hard to reverse. The two predict different responses to a public correction.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): claims: `[[rational-herding-and-fragile-cascades]]`.

Informational cascades; correlation neglect; reputational herding (as a contrast).
