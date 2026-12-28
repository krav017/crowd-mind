---
id: drury-2015-chile-earthquake
type: source-note
title: "Emergent social identity and observing social support predict social support provided by survivors in a disaster: Solidarity in the 2010 Chile earthquake"
authors: ["Drury, John", "Brown, Rupert", "González, Roberto", "Miranda, Daniel"]
year: 2015
venue: "European Journal of Social Psychology, 46(2), 209-223"
doi_or_url: 10.1002/ejsp.2146
verified: true
verified_via: https://api.openalex.org/works/doi:10.1002/ejsp.2146
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: bench
evidence_type: primary-study
independence_group: sussex-social-identity-crowds
shares_authors_with: [drury-2009-everyone-for-themselves]
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Record and abstract re-fetched on OpenAlex: title, authors, year, volume and pages match; no retraction flag. N = 1240 is in the abstract. Crossref gives online 2015-08-31, print March 2016."
    - "The 21 interviews mentioned are in the verified note drury-2009-everyone-for-themselves."
    - "OpenAlex citing-works search for comment, reply, replication, critique, correction and retraction run on 2026-12-13. No failed replication found."
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. Wording-only change.", verdict: pass}
redteam_fix_r1: {date: 2026-12-26, changed: "duplicate record merged: the second note for DOI 10.1002/ejsp.2146 (slug drury-2016-chile-earthquake, now deleted) is folded in with its critique lines and map line; shares_authors_with joins it to drury-2009-everyone-for-themselves (same first author on both records); deps line lists citing files"}
skeptic_redteam_fix_r1: {date: 2026-12-27, checked: "OpenAlex and Crossref records of 10.1002/ejsp.2146 opened: authors, N = 1240, online 31 August 2015, print March 2016, 46(2) 209-223; abstracts of ntontis-2020, drury-2009, drury-2018, aguirre-2011, dezecache-2021 and Guevara Beltran 2024 opened and compared with the merged lines; shares_authors_with confirmed from both author lists; the largest-test line tried by a grep of library/ and holds; deps line matches a grep. Fixed in place, both narrowed to what the designs support: ntontis-2020 (19 interviews) reports that togetherness can fade, not shows that it fades; seeing help is a second predictor in a cross-sectional survey, not proof that people copy it.", verdict: minor}
---
## Thesis
After a large earthquake, people who felt at one with other survivors, and who saw others helping, gave more help themselves. The proposed chain: exposure to the disaster creates a sense of common fate, common fate creates identification with other survivors, and identification, together with seeing others help, drives giving help.

## Method
Cross-sectional survey after the 2010 earthquake in Chile; the sample was 1240 adults whom it had affected. Measures: disaster exposure, common fate, identification with other survivors, support observed, support expected, support given, collective efficacy. Path analysis. Abstract read on OpenAlex. Published online on 31 August 2015; the issue, 46(2), is dated March 2016. This note is the library's one record for DOI 10.1002/ejsp.2146; a second note for the same DOI, filed under 2016, was merged into it on 2026-12-26.

## Key findings
- Giving emotional support was associated with identification with other survivors.
- Exposure predicted identification through a sense of common fate.
- Seeing others help predicted giving emotional support and joining coordinated practical help.
- Expected support carried much of these links. It also predicted collective efficacy.
- Identification changed the size of the link between seeing help and giving it.
- The abstract gives no effect sizes.

## Replication and critique
No retraction on the record. The sample is large, but everything is self-report at one time point, so the paths are correlations and the order of exposure, common fate and identification is assumed, not shown. It covers the aftermath of a disaster, not the minutes of flight where panic is said to occur. No preregistration is mentioned in the abstract. The interview study that came before it is [[drury-2009-everyone-for-themselves]]; the review of the whole line is [[drury-2018-emergency-identity]]. All three share the lead author, so they are not independent of each other. [[ntontis-2020-emergent-groups]], from an overlapping team, reports that the togetherness can fade once the common fate ends. Independent field evidence on cooperation under threat is in [[aguirre-2011-station-fire]] and [[dezecache-2021-mass-shooting]]. An outside team (Guevara Beltran and colleagues 2024, PLoS ONE, DOI 10.1371/journal.pone.0307829; abstract re-opened on OpenAlex on 2026-12-26; no note here) tracked 1,006 people over 14 time points from March to August 2020. People who perceived more interdependence with others kept their stated willingness to cooperate steadier, while stated willingness fell overall. That is perceived shared fate and stated intent in a pandemic, not emergent identity in a sudden disaster.

## What it changes in the map
A large-N quantitative version of the Sussex claim, in a non-European setting. It moves the identity mechanism from 21 interviews to 1240 respondents but not to an independent lab. It is the largest quantitative test in this library of the chain from shared threat to shared identity to mutual aid. It also adds a second predictor besides identity: people who saw others help gave more help themselves.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[collective-resilience]]`, `[[shared-fate]]`; claims: `[[mass-panic-in-disasters-is-rare]]`; other notes: `[[cocking-2013-talking-hillsborough]]`, `[[drury-2009-london-bombings]]`, `[[drury-2018-emergency-identity]]`, `[[ntontis-2020-emergent-groups]]`.
