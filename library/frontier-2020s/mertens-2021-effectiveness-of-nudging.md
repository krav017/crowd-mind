---
id: mertens-2021-effectiveness-of-nudging
type: source-note
title: "The effectiveness of nudging: A meta-analysis of choice architecture interventions across behavioral domains"
authors: ["Mertens, Stephanie", "Herberz, Mario", "Hahnel, Ulf J. J.", "Brosch, Tobias"]
year: 2021
venue: "Proceedings of the National Academy of Sciences, 119(1), e2107346118"
doi_or_url: 10.1073/pnas.2107346118
verified: true
verified_via: https://api.crossref.org/works/10.1073/pnas.2107346118
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: meta-analysis
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-20
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "named the third critical letter"
    - "flagged that the headline d is quoted as 0.43 in the critiques and 0.45 in the indexed abstract"
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits", verdict: pass}
---
## Thesis
Nudges work across domains, with a small to medium average effect. Changing the structure of a choice works better than giving information.

## Method
A meta-analysis of choice architecture interventions. It draws on more than 200 studies with over 450 effect sizes and n = 2,149,683. Interventions are grouped by technique (decision information, decision structure, decision assistance) and by behavioural domain. Record opened at Crossref, which dates it 30 December 2021 in the first issue of 2022; the brief and most citations say 2022. Abstract read at OpenAlex.

## Key findings
- Average effect: Cohen's d = 0.45, 95% CI 0.39 to 0.52.
- Decision-structure nudges, such as defaults, consistently beat information and assistance nudges.
- Food choices respond most, with effects up to 2.5 times those in other domains.
- Effects depend little on location or target population.
- The authors report publication bias that favours positive results and is moderate in size.

## Replication and critique
Not retracted. A publisher correction followed (doi 10.1073/pnas.2204059119, read at OpenAlex): the dataset had included four observations from a paper that was later retracted, two erroneous values and several coding errors. Three critical letters appeared in the same journal. The third is Bakdash and Marusich, 'Left-truncated effects and overestimated meta-analytic means' (doi 10.1073/pnas.2203616119, OpenAlex record opened; text not read; no note). The letter by Szaszi and colleagues quotes the headline value as d = 0.43, and the Maier reanalysis also starts from 0.43; the abstract indexed at OpenAlex says 0.45. The correction notice was read only in part, so the reason for the difference is not verified. [[maier-2022-nudging-publication-bias]] finds the average falls to near zero after bias correction. [[szaszi-2022-no-large-consistent-nudge-effects]] calls the headline average implausibly large and stresses heterogeneity. The authors replied (doi 10.1073/pnas.2202928119, Crossref record opened; text not read). Trials run at scale by government units show much smaller effects: [[dellavigna-2022-rcts-to-scale]].

## What it changes in the map
It is the main supporting source for the claim and also the dataset on which the main critiques were run. Its uncorrected average should not be quoted as the expected effect of a nudge.

## Cards that depend on it
Nudges and choice architecture; defaults; publication bias; effect size shrinkage from journals to field.
