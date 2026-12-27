---
id: cohen-cole-2008-implausible-network-effects
type: source-note
title: "Detecting implausible social network effects in acne, height, and headaches: longitudinal analysis"
authors: ["Cohen-Cole, Ethan", "Fletcher, Jason M."]
year: 2008
venue: "BMJ, 337, a2533"
doi_or_url: 10.1136/bmj.a2533
verified: true
verified_via: https://api.crossref.org/works/10.1136/bmj.a2533
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: critique
independence_group: add-health-cohen-cole-fletcher
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
redteam_fix_r1: {date: 2026-12-26, changed: "Replication and critique: the same-issue statement now covers only the happiness paper; deps line lists citing files"}
skeptic_redteam_fix_r1: {date: 2026-12-27, checked: "git diff 81371a7 read. Opened today on OpenAlex: this paper (BMJ 337, issue dec04 2, a2533), Fowler and Christakis 2008 (BMJ 337, issue dec04 2, a2338) and Christakis and Fowler 2007 (New England Journal of Medicine 357(4), July 2007): the same-issue line now covers the happiness paper only, and the obesity paper is a 2007 article in another journal. Deps line compared with a grep of the repo: one claim, one methods guide, no card.", verdict: pass}
---
## Thesis
A placebo test. If the standard network model also finds contagion in traits that cannot plausibly spread between friends, the model is not measuring contagion.

## Method
The authors applied the usual specification, logistic regression with a person's own and a friend's lagged health status, to the National Longitudinal Study of Adolescent Health (Add Health). Subsamples held 4300 to 5400 adolescents who named a friend and were both followed. Outcomes were self-reported headache severity, acne severity and height across three survey waves from 1994-5 to 2000-1. They then added controls for shared environment. Abstract read on OpenAlex.

## Key findings
- Before environmental controls, the model produced apparent network effects for all three traits.
- Acne: odds ratio 1.62 (95% CI 0.91 to 2.89). Headaches: 1.47 (0.93 to 2.33). Height: coefficient 0.18 (0.15 to 0.26).
- After adjustment for environmental confounders, every estimate shrank and lost significance.
- Note that the abstract calls the unadjusted acne and headache effects significant although both intervals include 1.

## Replication and critique
No retraction listed. The test targets the method behind [[christakis-2007-spread-obesity]] and [[fowler-2008-spread-happiness]]. The happiness paper appeared in the same BMJ issue as this one; the obesity paper is a 2007 article in another journal. [[vanderweele-2011-sensitivity-contagion]] examined the critique and concluded that the height, acne and headache effects are easily explained away by confounding, while the obesity estimate is harder to explain away. So the placebo test shows the method can mislead, not that every result from it is false. [[christakis-2013-social-contagion-theory]] is the original authors' general reply. Add Health follows adolescents and their named friends, a different population from the Framingham cohort. Companion paper: [[cohen-cole-2008-obesity-contagious]].

## What it changes in the map
It is the simplest demonstration that shared environment can pass for contagion. Any network contagion claim should be asked what a placebo outcome would show.

## Cards that depend on it
As of 2026-12-26 these files cite the note: claim [[network-contagion-of-obesity-and-happiness]]; methods guide [[evidence-literacy]]. No card cites it.
