---
id: szaszi-2022-no-large-consistent-nudge-effects
type: source-note
title: "No reason to expect large and consistent effects of nudge interventions"
authors: ["Szaszi, Barnabas", "Higney, Anthony", "Charlton, Aaron", "Gelman, Andrew", "Ziano, Ignazio", "Aczel, Balazs", "Goldstein, Daniel G.", "Yeager, David S.", "Tipton, Elizabeth"]
year: 2022
venue: "Proceedings of the National Academy of Sciences, 119(31), e2200732119"
doi_or_url: 10.1073/pnas.2200732119
verified: true
verified_via: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9351519/fullTextXML
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: critique
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
librarian_twin_r7: {date: 2026-12-27, changed: "Replication: the original authors' reply read (PMC9351449) and summarised; deps line lists the citing files"}
skeptic_twin_r7: {date: 2026-12-27, checked: "Reply of the meta-analysis authors opened (PMC9351449); the new sentences match. wording_check offline: 0 prose hits", verdict: pass}
---
## Thesis
Nudges may work under some conditions, but effects vary widely and the literature barely identifies those conditions. An average effect is the wrong thing to report.

## Method
A published letter responding to [[mertens-2021-effectiveness-of-nudging]]. The authors reread that meta-analysis's own bias-adjusted figures and add three bias-correction methods to the same database. Record opened at Crossref; full open-access text read at Europe PMC.

## Key findings
- The original authors' own adjusted averages were d = 0.08 under severe publication bias and d = 0.31 under moderate bias.
- The letter's three methods give d = -0.01 (Andrews-Kasy), d = 0.07 (weighted average of adequately powered studies) and d = 0.08 (trim and fill).
- Under severe bias, 95% of study effects would fall within about 1.00 either side of the 0.08 average. Heterogeneity is very large.
- The data are consistent with many studies having near-zero true effects.
- The authors name defaults as an exception where larger effects are plausible.

## Replication and critique
No retraction listed. The original authors replied to this and two other letters (doi 10.1073/pnas.2202928119; full text read through NCBI, PMC9351449, 2026-12-27). They agree on publication bias and agree with this letter that the spread of effects has to be understood. They say their dataset held too little information to test many of the likely moderators. They do not dispute the figures here. The companion letter [[maier-2022-nudging-publication-bias]] reaches a similar result with Bayesian model averaging. Both rely on bias-correction models, which rest on assumptions and behave poorly under high heterogeneity; the letter itself says some of the spread may come from variation in publication bias. Field data that need no such correction point the same way: [[dellavigna-2022-rcts-to-scale]]. Support for the defaults exception: [[jachimowicz-2019-default-effects-meta-analysis]].

## What it changes in the map
It reframes the claim. The word to drop is reliably: some nudges in some settings work well, and the average tells a practitioner little about the next one.

## Cards that depend on it
As of 2026-12-27 these files cite the note (grep of `map`, `ledger`, `cases`, `frontier`, `mind`, `synthesis`, `exams`, `methods`, `applications`): cards [[cialdini-principles]], [[descriptive-and-injunctive-norms]], [[social-proof]]; claims [[nudges-reliably-change-behaviour]], [[social-proof-messaging-effects]]; other file `methods/evidence-literacy.md`.
