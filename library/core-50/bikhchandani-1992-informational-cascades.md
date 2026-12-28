---
id: bikhchandani-1992-informational-cascades
type: source-note
title: "A Theory of Fads, Fashion, Custom, and Cultural Change as Informational Cascades"
authors: ["Bikhchandani, Sushil", "Hirshleifer, David", "Welch, Ivo"]
year: 1992
venue: "Journal of Political Economy, 100(5), 992-1026"
doi_or_url: 10.1086/261849
verified: true
verified_via: https://api.openalex.org/works/doi:10.1086/261849
verified_on: 2026-12-13
unverified_reason:
access: open
tier: D
evidence_type: theory
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-26
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'absence-triage-T1 Appendix A'
  opened:
  - 'No page: link-only change; each DOI in the sentence was matched to the doi_or_url field of the linked note.'
  changed:
  - 'Appendix A (absence-triage-T1): study named by DOI now linked to its note; no fact changed.'
  followup_2026_12_26:
    agent: librarian
    triage: 'work/resign-a-b-fails.md, For the librarian (two studies named without links; one stale batch line); phase 8 step 2, R1 follow-up item 5'
    opened:
    - 'https://api.openalex.org/works/W2130330641 (200): Anderson and Holt 1997, abstract read; the record equals the doi_or_url of the note anderson-1997-cascades-laboratory.'
    - 'https://api.openalex.org/works/doi:10.2307/2118364 (200): Banerjee 1992, abstract read; the DOI equals the doi_or_url of the note banerjee-1992-herd-behavior.'
    changed:
    - 'Replication and critique: Anderson and Holt 1997 is now a link to its note; the locator text about a title search is dropped because the note holds it.'
    - 'Replication and critique: Banerjee 1992 is now a link to its note; the stale line that it was not opened is replaced by what its abstract says.'
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; link-only change: each DOI in the old sentence equals the doi_or_url of the note now linked; every number in the sentence is the same before and after; wording_check offline: 0 prose hits, 0 quote-rule hits. Linked: weizsacker-2010-follow-others, celen-2004-cascades-vs-herds.", verdict: pass}
skeptic_resign_followup_p8: {date: 2026-12-26, agent: skeptic, checked: "git diff 385627e read line by line: one paragraph, two changes. (1) Anderson and Holt 1997 named in text became a link to anderson-1997-cascades-laboratory: that note exists, is verified: true and status verified, and its doi_or_url is the OpenAlex work W2130330641. The skeptic opened https://api.openalex.org/works/W2130330641 today (200): Anderson and Holt, American Economic Review 87(5), 847-862, not retracted; the abstract says subjects guess in sequence which of two urns was used, and that rational cascades formed in most periods where early decisions were lopsided. The two kept sentences are unchanged and match it. The dropped text was a locator only, and the linked note holds it. (2) Banerjee 1992 became a link to banerjee-1992-herd-behavior (exists, verified: true, status verified, doi 10.2307/2118364), and the stale line that it was not opened was replaced. The skeptic opened https://api.openalex.org/works/doi:10.2307/2118364 today (200): Quarterly Journal of Economics 107(3), 797-817, year 1992, not retracted; the abstract describes a sequential decision model in which optimizing people do what others do and do not use their own information, with an inefficient equilibrium. The new sentence matches, and 'same year' is right (both 1992). No number added or moved. No run of six or more words shared with either abstract (own n-gram check); wording_check offline: 0 prose hits, 0 quote-rule hits. Frontmatter parses; required fields kept.", verdict: pass}
---
## Thesis
The model shows that people who decide in sequence, each with a private signal and a view of earlier choices, can rationally stop using their own information. Once the visible choices of predecessors outweigh any single private signal, copying is optimal. From then on actions carry no new information, so the whole group can lock onto the same choice, right or wrong. The authors argue this explains both local conformity and why mass behaviour is fragile.

## Method
A formal Bayesian model of sequential choice. No experiment or field data. Each actor sees a noisy private signal and the actions, not the signals, of those ahead. The abstract was read at the OpenAlex URL above; Crossref (https://api.crossref.org/works?query.bibliographic=Bikhchandani+Hirshleifer+Welch+theory+of+fads+fashion+custom+cultural+change+informational+cascades) confirms volume and pages. OpenAlex lists an open-access copy. The skeptic opened that copy (http://www.dklevine.com/archive/refs41193.pdf) and confirmed that the paper treats incorrect cascades and the public release of information; the published abstract is only two sentences and covers neither.

## Key findings
- A cascade starts when following the predecessor is optimal whatever one's own signal says.
- Cascades can form on the wrong option, because they rest on the few signals revealed before copying began.
- Because so little information sits under a cascade, small shocks such as new public information can overturn it. Conformity is brittle.
- This yields fads: fast convergence, then fast reversal.
- No numbers recorded from the paper. These are results of a model, not observations of real crowds.

## Replication and critique
No retraction is flagged. Laboratory tests support the basic effect and qualify the rationality assumption. [[anderson-1997-cascades-laboratory]] had subjects guess in turn which of two urns their private draws came from. When the first guesses agreed, later subjects usually followed them, as the model says a rational player should. [[weizsacker-2010-follow-others]] pooled 13 social-learning experiments. In the cases where copying others against one's own signal paid better, most players still did not copy. On average they went against their signal only when the odds that it was wrong exceeded 2 to 1. So real people overweight private information, and cascades are shorter and less complete than the model predicts. [[celen-2004-cascades-vs-herds]] separates true cascades from mere herding by eliciting beliefs. [[banerjee-1992-herd-behavior]] is an independent parallel derivation from the same year. In that model people who decide in turn copy earlier choices and leave their own information unused, and the outcome is inefficient (abstract, read at OpenAlex on 2026-12-26).

## What it changes in the map
It gives the informational route to herding, distinct from the payoff route in [[granovetter-1978-threshold]] and the reputational route in [[kuran-1995-private-truths]]. It predicts that uniform behaviour can be shallow and easy to reverse. Grade the mechanism as supported in the lab; grade its use as an explanation of specific market or fashion episodes as contested.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[informational-cascades]]`; claims: `[[rational-herding-and-fragile-cascades]]`; other notes: `[[anderson-1997-cascades-laboratory]]`, `[[banerjee-1992-herd-behavior]]`, `[[bikhchandani-2000-herd-behavior-financial-markets]]`, `[[bikhchandani-2024-cascades-social-learning]]`, `[[easley-2010-networks-crowds-markets]]`, `[[eyster-2010-naive-herding]]`, `[[frey-2021-sequential-wisdom]]`, `[[goeree-2007-self-correcting-cascades]]`, `[[lohmann-1994-informational-cascades]]`, `[[welch-2000-herding-security-analysts]]`, `simulations/cascade/README.md`.

Informational cascade. Herding in markets. Fragility of fads. Social proof with real versus empty information. Observational learning. Cascade breakers and public information release.
