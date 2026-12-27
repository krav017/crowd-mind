---
id: holliday-2025-depolarization-hard
type: source-note
title: "Why depolarization is hard: Evaluating attempts to decrease partisan animosity in America"
authors: ["Holliday, Derek E.", "Lelkes, Yphtach", "Westwood, Sean J."]
year: 2025
venue: "Proceedings of the National Academy of Sciences, 122(39)"
doi_or_url: 10.1073/pnas.2508827122
verified: true
verified_via: https://api.crossref.org/works/10.1073/pnas.2508827122
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: meta-analysis
independence_group: westwood-lab
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-26
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'wording-flags-2 (W44)'
  opened:
  - 'https://api.openalex.org/works/doi:10.1073/pnas.2508827122 (200): abstract read; the average effect is 5.4 points on a scale of 101, called modest.'
  - 'https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12501179&rettype=xml (200, 75,746 bytes): full text read for the measure and direction of the 5.4 points (out-party warmth, increase; Figure 1 gives SE 0.4).'
  changed:
  - 'Key findings: the 5.4-point effect now names its measure and direction (a rise in out-party warmth), read in the full text.'
  - 'Method: the full-text page opened for that point is recorded.'
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read by the skeptic; PMC12501179 full text (75,746 bytes): out-party warmth up 5.4 points on 101; Figure 1 caption ATE 5.4, SE 0.4.", verdict: pass, signature: "signature written 2026-12-27 by the orchestrator on the owner's approval, from the skeptic's verdict recorded in commit 4dd8e51; note unchanged since"}
---
## Thesis
Short interventions can lower hostility toward the other party, but the drop is small and fades fast. They are tools for testing mechanisms, not a scalable cure for affective polarization.

## Method
Two parts. First, a meta-analysis of 77 treatments drawn from 25 published studies. Second, two large experiments by the authors that test whether combining several treatments in one session, or repeating them over time as boosters, makes the effect larger or longer. Record read at Crossref; abstract read there and at https://api.openalex.org/works/doi:10.1073/pnas.2508827122. The abstract does not give the sample sizes of the two experiments. On 2026-12-20 the open full text at PubMed Central (PMC12501179) was opened for one point only, the measure and direction of the average effect.

## Key findings
- Average treatment effect, measured on a scale of 101 points: out-party warmth rose by 5.4 points (SE 0.4 in Figure 1). The abstract calls this effect on animosity modest. Measure and direction were read in the open full text at PubMed Central (PMC12501179).
- The effect decays within two weeks.
- Stacking several treatments in one sitting did not produce a substantially larger or more durable reduction.
- Repeating treatments over time did not either.
- The authors conclude that lasting change probably needs action on elite behavior and structural incentives.

## Replication and critique
No retraction on the OpenAlex record. The paper is recent, and no independent replication was found. One study points the other way: Hall and colleagues (2025) report that three brief treatments over a week lowered animosity for at least a month (abstract opened at https://api.openalex.org/works?search=megastudy+partisan+animosity+antidemocratic+attitudes; DOI 10.1073/pnas.2424414122; no source note). A megastudy of 25 treatments with 32,059 participants found that many did reduce animosity in the short run (Voelkel and colleagues 2024, DOI 10.1126/science.adh4764, abstract opened on the same search page; no source note). The meta-analysis covers survey treatments on Americans only. Westwood also co-wrote [[broockman-2022-affective-polarization-norms]]; treat the two as one group.

## What it changes in the map
It sets the size of what messaging can do. Out-party feeling is movable by about 5 points and snaps back in days. Compare the 2-point shift from feed reranking in [[piccardi-2025-feed-reranking]].

## Cards that depend on it
Affective polarization; depolarization interventions; how interventions fail.
