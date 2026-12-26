---
id: bond-1996-culture-conformity
type: source-note
title: "Culture and conformity: A meta-analysis of studies using Asch's (1952b, 1956) line judgment task"
authors: ["Bond, Rod", "Smith, Peter B."]
year: 1996
venue: "Psychological Bulletin, 119(1), 111-137"
doi_or_url: 10.1037/0033-2909.119.1.111
verified: true
verified_via: https://api.openalex.org/works/doi:10.1037/0033-2909.119.1.111
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: C
evidence_type: meta-analysis
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-26
librarian_wording_p8: {date: 2026-12-20, runs: 2, change: "reworded runs shared with the source text and with the abstract of another library source; no fact changed"}
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'absence-triage-T1 Appendix A; wording-flags-4 (unlinked study)'
  opened:
  - 'No page: link-only change; each DOI in the sentence was matched to the doi_or_url field of the linked note.'
  changed:
  - 'Appendix A (absence-triage-T1): study named by DOI now linked to its note; no fact changed.'
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; link-only change: each DOI in the old sentence equals the doi_or_url of the note now linked; every number in the sentence is the same before and after; wording_check offline: 0 prose hits, 0 quote-rule hits. Linked: perrin-1981-asch-child-of-time, franzen-2023-asch-replication, capuano-2024-conformity-systematic-review, bond-2005-group-size-conformity. Two reworded sentences compared with their old wording: meaning unchanged.", verdict: pass}
---
## Thesis
Conformity in the Asch line task is not a fixed human constant. Its size depends on when and where the study was run. It is larger in collectivist cultures and has shrunk in the United States since the 1950s.

## Method
Meta-analysis. The authors collected studies that used an Asch-type line judgment task with a wrong majority. The abstract (read via OpenAlex) reports 133 studies from 17 countries. Country-level individualism-collectivism scores came from three separate value surveys. The authors tested whether effect size varied with study date within the US and with culture scores across countries. Title, authors, year and pages were also confirmed at https://api.crossref.org/works/10.1037/0033-2909.119.1.111.

## Key findings
- The Asch effect appears across the pooled studies, so the original result is not a one-off.
- In US studies, conformity declined from the 1950s onward.
- Conformity was significantly related to all three culture measures. It tended to be higher in collectivist countries than in individualist ones.
- The authors conclude that work on social influence must treat culture as a core variable.
- Pooled effect sizes and moderator coefficients are in the full text, which was not opened. They are not verified here.

## Replication and critique
- No retraction (OpenAlex is_retracted: false).
- Culture scores are country averages. The analysis cannot say that collectivist individuals conform more, only that studies from such countries show larger effects.
- Samples are mostly students, and study procedures differ between countries, so culture is confounded with method.
- Single studies swing far from the pooled pattern in both directions. [[perrin-1981-asch-child-of-time]] found compliance on 1 of 396 critical trials among British students.
- The time trend is correlational. Later direct replications still find sizeable conformity: [[franzen-2023-asch-replication]] reports a 33% error rate in a Swiss sample.
- A later systematic review of conformity research since 2004 ([[capuano-2024-conformity-systematic-review]]) confirms conformity across contexts and calls for new meta-analyses and replications.
- Bond followed up on majority size with a meta-analysis that covered 125 studies of the Asch type ([[bond-2005-group-size-conformity]]). The link between group size and conformity differed between public and private answers, so no single curve fits.

## What it changes in the map
This is the meta-analytic key for the Asch effect. With [[asch-1956-minority-of-one]] and a modern replication it can support a solid grade for the bare claim that unanimous majorities shift public answers. It also sets the boundary: expect smaller effects in individualist settings and in later decades.

## Cards that depend on it
Normative conformity (public compliance). Cultural moderators of conformity. Historical drift in conformity levels. Unanimity and the lone dissenter.
