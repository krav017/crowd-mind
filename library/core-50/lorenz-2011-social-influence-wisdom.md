---
id: lorenz-2011-social-influence-wisdom
type: source-note
title: "How social influence can undermine the wisdom of crowd effect"
authors: ["Lorenz, Jan", "Rauhut, Heiko", "Schweitzer, Frank", "Helbing, Dirk"]
year: 2011
venue: "Proceedings of the National Academy of Sciences, 108(22), 9020-9025"
doi_or_url: 10.1073/pnas.1008636108
verified: true
verified_via: https://api.crossref.org/works/10.1073/pnas.1008636108
verified_on: 2026-12-13
unverified_reason:
access: open
tier: E
evidence_type: primary-study
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-20
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'absence-triage-T1 Appendix A'
  opened:
  - 'library notes farrell-2011-social-influence-letter, becker-2017-network-dynamics-wisdom (DOIs match the ones named here; statements compared with each note).'
  changed:
  - 'Studies named by DOI or record address are now links to their notes: farrell-2011-social-influence-letter, becker-2017-network-dynamics-wisdom. No fact changed.'
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line. Links that replace a DOI or record address: doi_or_url of each linked note matches the DOI removed; the sentences about those studies are otherwise unchanged. Checked: 10.1073/pnas.1109947108 and 10.1073/pnas.1615978114. wording_check offline: 0 prose hits, 0 quote-rule hits", verdict: pass}
---
## Thesis
A crowd's averaged guess is good only while the guesses stay diverse. Letting people see what others estimated, even in a mild form, makes estimates converge. The crowd looks more certain but is no closer to the truth.

## Method
A single laboratory experiment with 144 participants, not preregistered as far as the opened records show. They answered factual estimation questions over five consecutive rounds. In two treatment conditions they could revise after seeing either the average of others' answers or the full set of others' answers. A control condition gave no information about others. The authors compared convergence and accuracy gains across conditions. The abstract was read at https://api.openalex.org/works/doi:10.1073/pnas.1008636108.

## Key findings
- Before any exchange, the groups' aggregate estimates were good.
- Social influence effect: diversity of estimates fell, while collective error did not improve.
- Range reduction effect: the true value drifted toward the edge of the range of estimates, so the group became a worse guide for an outside observer.
- Confidence effect: participants grew more confident after converging, with no gain in accuracy.
- The only number taken from the abstract is the sample size of 144.

## Replication and critique
OpenAlex marks the paper as not retracted. No direct replication of this experiment was located. Farrell (2011, PNAS letter, [[farrell-2011-social-influence-letter]]) replied that the same data show information sharing helping the individuals in the crowd. Becker, Brackbill and Centola (2017, [[becker-2017-network-dynamics-wisdom]]) ran network experiments and report that in decentralised networks group estimates became more accurate after exchange, while centralised networks tended to raise error. Almaatouq and colleagues (2020 preprint, DOI 10.31234/osf.io/f5ky3) reanalysed four experimental datasets with 2,885 participants and conclude the result depends on network centralisation interacting with the distribution of initial estimates. The convergence result itself is not what the later papers dispute; the dispute is whether convergence harms group accuracy. So the finding is one side of a live dispute, not a settled law.

## What it changes in the map
It is the standard experimental counterweight to [[surowiecki-2004-wisdom-of-crowds]]. The loss of diversity and the rise of unwarranted confidence are the mechanisms to carry forward. The claim that influence always harms crowd accuracy should be graded contested.

## Cards that depend on it
Planned cards on wisdom of crowds, herding in estimates, the confidence effect, independence of judgments and network centralisation.
