---
id: rennung-2016-synchrony-prosociality-meta
type: source-note
title: "Prosocial Consequences of Interpersonal Synchrony: A Meta-Analysis"
authors: ["Rennung, Miriam", "Göritz, Anja S."]
year: 2016
venue: "Zeitschrift für Psychologie, 224(3), 168-189"
doi_or_url: 10.1027/2151-2604/a000252
verified: true
verified_via: https://api.openalex.org/works/doi:10.1027/2151-2604/a000252
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: meta-analysis
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
skeptic_twin_r3: {date: 2026-12-27, checked: "git diff 0345544 read against the full text (PMC5137339): pooled g, attitudes and behaviour with k, blinded and unblinded estimates with intervals and p, intentional against incidental synchrony, trim-and-fill, the two asymmetry tests, median n of 48, and the paper's own slip on unblinded in its closing paragraph. All match. wording_check --notes: 0 prose hits.", verdict: pass}
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched at OpenAlex, Crossref, PubMed, GOV.UK, Open Library or the publisher page; metadata, numbers and wording compared with the opened record"
    - "added to Replication and critique: Atwood, Schachner and Mehr 2022 expectancy critique (abstract opened at OpenAlex)"
librarian_wording_p8: {date: 2026-12-20, runs: 2, change: "reworded runs shared with the source text; no fact changed"}
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'absence-triage-T1 X0063 (L-A); Appendix A'
  opened:
  - 'https://api.openalex.org/works/doi:10.1162/opmi_a_00067 (200): Atwood, Schachner and Mehr, abstract read.'
  changed:
  - 'Replication and critique: the name-and-DOI citation of the expectancy critique became a link to its note; the stale no-note clause was cut.'
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. Links that replace name-and-DOI citations: each target note exists, is verified: true and carries the same DOI; the kept sentence agrees with that note. atwood-2022 note: missing controls for experimenter bias and failed replications with controls match.", verdict: pass}
librarian_twin_r2: {date: 2026-12-27, changed: "the direction and size of the experimenter effect, the pooled estimates and the bias tests now come from the open full text (PMC5137339); the behavioural effect with blinded experimenters is stated; deps line lists citing files"}
---
## Thesis
Across experiments, acting in time with other people makes participants more prosocial, in what they say they feel and in what they do. The authors hold the second half as provisional, because it fades when the experimenter is blinded.

## Method
Meta-analysis of 60 published and unpublished experiments. Each set a synchrony condition against one or more control conditions. Synchrony means an overlap, in time and in form, between the movements or sensations of at least two people. Abstract read on OpenAlex. The open full text (PMC5137339) was read on 2026-12-27 through NCBI. It pools 48 experiments on attitudes (such as closeness, liking and trust) and 35 on behaviour (such as cooperation and helping); some measured both. The median sample was 48 people.

## Key findings
- Pooled over all 60 experiments: Hedges' g = 0.48, 95% interval 0.39 to 0.56. For attitudes g = 0.49 (0.40 to 0.57, k = 48); for behaviour g = 0.45 (0.30 to 0.60, k = 35).
- **Blinding matters.** Effects were larger when the experimenter was not blinded (Results; Table 5):
  - Attitudes: g = 0.60 (0.51 to 0.69, k = 27) unblinded, against 0.31 (0.13 to 0.48, k = 11) blinded. The blinded effect is still above zero.
  - Behaviour: g = 0.63 (0.44 to 0.82, k = 17) unblinded, against 0.07 (-0.19 to 0.33, k = 9) blinded. The blinded effect cannot be told apart from zero (p = .58).
- Intentional synchrony had a larger effect than incidental synchrony on behaviour (0.64 against 0.31), not on attitudes.
- Groups and pairs did not differ, for either outcome.
- The authors note that the single experiments were sometimes contradictory.

## Replication and critique
No retraction on the record. The experimenter effect is the key caution, and the authors press it themselves. They say the behavioural effect may be a product of method, call that finding preliminary because it rests on nine blinded experiments, and advise against rushing into practical programmes. The closing paragraph of the paper says at one point that the behavioural effect was lost with unblinded experimenters; the Results and Table 5 show that this is a slip for blinded. Publication bias: no sign for attitudes; for behaviour two asymmetry tests were significant, and trim-and-fill lowers g from 0.45 to 0.31 (0.15 to 0.47). Almost all experiments were run in laboratories, with pairs or small groups. They stand in for crowds here. A second meta-analysis, by another team, is [[mogan-2017-synchrony-meta]]; its text was not read. [[atwood-2022-expectancy-synchrony]] argues that experimenter and participant expectancy may explain the synchrony effect. It reports that most published studies do not control for experimenter bias and that several independent replications with added controls did not find the original effects. The two papers are not fully separate: 4 of the 15 experiments coded as blinded here (Table 4) come from a 2015 manuscript by Schachner and Mehr, two of the three authors of that critique.

## What it changes in the map
The experimental backbone for one claim: moving in time makes people report feeling closer, in controlled settings. It does not secure the claim that synchrony makes people act more prosocially, since that effect is close to zero when the experimenter is blinded. The step from a tapping task to a ritual crowd is an extrapolation.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[collective-effervescence]]`, `[[festival-crowds]]`, `[[pilgrimage-crowds]]`; claims: `[[collective-effervescence-bonds-ritual-crowds]]`; other notes: `[[atwood-2022-expectancy-synchrony]]`, `[[durkheim-1912-elementary-forms]]`, `[[mogan-2017-synchrony-meta]]`, `[[pizarro-2022-collective-effervescence-meta]]`.
