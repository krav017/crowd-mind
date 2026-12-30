---
id: reicher-2012-working-toward-experimenter
type: source-note
title: "Working Toward the Experimenter: Reconceptualizing Obedience Within the Milgram Paradigm as Identification-Based Followership"
authors: ["Reicher, Stephen D.", "Haslam, S. Alexander", "Smith, Joanne R."]
year: 2012
venue: "Perspectives on Psychological Science, 7(4), 315-324"
doi_or_url: 10.1177/1745691612448482
verified: true
verified_via: https://api.crossref.org/works/10.1177/1745691612448482
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: bench
evidence_type: theory
independence_group: haslam-reicher
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-30
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "added the Meta-Milgram synthesis (2014) that the note missed, abstract read on OpenAlex"
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'absence-triage-T1 X0194 (L-B); L-A twin of X0044; Appendix A'
  opened:
  - 'https://api.openalex.org/works/doi:10.1371/journal.pone.0093927 (200): Haslam, Loughnan and Perry, abstract read; 21 conditions, N = 740, 43.6%, eight factors.'
  - 'https://api.openalex.org/works/doi:10.1111/bjso.12206 (200): Hollander and Turowetz, abstract read; 91 recordings.'
  changed:
  - 'Replication and critique: the name-and-DOI citation of the pooled reanalysis of the Yale conditions is now a link; the stale no-note sentence was cut.'
  - 'Replication and critique: sentences added for the study of post-session interviews, which goes against the account.'
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. Links that replace name-and-DOI citations: each target note exists, is verified: true and carries the same DOI; the kept sentence agrees with that note. New Hollander and Turowetz sentences checked against the abstract re-fetched at OpenAlex (doi 10.1111/bjso.12206): 91 archived recordings, interviews straight after the sessions, identification with science was not the usual reason obedient participants gave; both authors are outside the engaged-followership group.", verdict: pass}
librarian_twin_r4: {date: 2026-12-27, changed: "the absence line on outside tests replaced by the preregistered 2026 outside study, abstract opened on PubMed, with its limits; deps line lists the citing files"}
skeptic_twin_r4: {date: 2026-12-27, checked: "Whole diff against HEAD. PubMed abstract 42174339 opened: orders to give real, mildly painful shocks; low and high groups by median split of the identification score; no effect on refusal; preregistered per its open practices statement; authors at East Anglia and Ghent, outside the group; journal, volume, issue, pages and DOI match. The birney-2022 note (verified) holds the sizes and the two further outside tests, one for and one against. Deps line equals a grep of the repo. wording_check 0 prose hits. Fix in place: outside support is now called mostly indirect, since birney-2022 lists one outside experiment in favour.", verdict: minor}
redteam_fix_r2: {date: 2026-12-30, changed: "the line on how the two databases record the title is corrected"}
skeptic_redteam_r2: {date: 2026-12-30, checked: "diff read; Crossref record re-fetched: title and subtitle in separate fields; OpenAlex title holds both", verdict: pass}
---
## Thesis
Milgram's participants were followers, not order-takers. They went on to the extent that they identified with the experimenter and the scientific cause, and stopped when they identified with the learner.

## Method
A theoretical reinterpretation supported by reanalysis across Milgram's experimental variations. The authors relate the share of participants who went to 450 volts in each variation to how far that variation encouraged identification with the experimenter or with the learner. They draw on historical work about how agents of tyranny behave. Crossref gives the short title and the subtitle in separate fields; OpenAlex gives them as one title. Abstract read on OpenAlex.

## Key findings
- Willingness to give the 450-volt shock changed sharply across variations.
- The change was predictable from the conditions that shape identification with the experimenter and the scientific community, or with the learner and the wider community.
- The authors reject the reading that participants hand over responsibility and passively obey.
- They recast the studies as showing the power of identity-based leadership to produce active, committed followers.
- The abstract gives no correlation or sample figures.

## Replication and critique
No retraction listed. Milgram's variations were not designed to manipulate identification, so the test is after the fact. The paper is by the proponents of the theory; treat it with [[haslam-2012-contesting-conformity]] and [[haslam-2014-nothing-by-mere-authority]] as one group. The prod experiment in the latter is the group's own experimental follow-up. Support from outside the group is mostly indirect: [[packer-2008-systematic-disobedience]] shows refusals follow the learner's appeal, and [[burger-2009-replicating-milgram]] shows the behaviour persists. [[perry-2019-credibility-incredulity]] is a competing account that needs no identification at all. One outside preregistered study speaks against the identification account. Le and Caspar (2026, Cognitive, Affective, & Behavioral Neuroscience 26(5), 2205-2228, DOI 10.3758/s13415-026-01447-9; abstract opened on PubMed on 2026-12-27, PMID 42174339) had an experimenter order people to give a victim real, mildly painful shocks. People who identified more with the experimenter refused about as often as those who identified less. Identification was not assigned: the groups came from a median split of a rating. Sizes, the small sample and two further outside tests, one for and one against, are in [[birney-2022-toxic-science]]. A synthesis from a different team bears on the variation itself: [[haslam-2014-meta-milgram]] (first author Nick Haslam) pooled 21 of Milgram's conditions (N = 740). The overall rate of going to the maximum was 43.6%, and eight coded features of the set-up predicted it. A direct challenge comes from two outside authors: [[hollander-2017-normalizing-trust]] examined 91 archived recordings of the interviews held straight after the sessions. Obedient participants mostly did not give identification with science as their reason, although this account predicts that they would.

## What it changes in the map
It states the main rival to the agentic state. It explains the variation across conditions, which the automatic obedience story cannot.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[engaged-followership]]`; claims: `[[automatic-obedience]]`; other notes: `[[birney-2022-toxic-science]]`, `[[blass-1999-milgram-paradigm]]`, `[[burger-2009-replicating-milgram]]`, `[[caspar-2016-coercion-agency]]`, `[[haslam-2014-happy-service]]`, `[[haslam-2014-nothing-by-mere-authority]]`, `[[hollander-2017-normalizing-trust]]`, `[[milgram-1963-behavioral-study]]`, `[[packer-2008-systematic-disobedience]]`.
