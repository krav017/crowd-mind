---
id: anderson-1997-cascades-laboratory
type: source-note
title: "Information Cascades in the Laboratory"
authors: ["Anderson, Lisa R.", "Holt, Charles A."]
year: 1997
venue: "American Economic Review, 87(5), 847-862"
doi_or_url: https://openalex.org/W2130330641
verified: true
verified_via: https://api.openalex.org/works?filter=title.search:%22Information%20Cascades%20in%20the%20Laboratory%22,publication_year:1997
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: bench
evidence_type: primary-study
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-26
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'absence-triage-T1 X0051 (L-A), X0148 (L-B optional); Appendix A'
  opened:
  - 'https://api.openalex.org/works/doi:10.1257/000282805775014317 (200): Drehmann and colleagues, abstract read; more than 6,400 subjects.'
  - 'https://api.openalex.org/works/doi:10.1111/1468-0297.00091 (200): Noth and Weber, abstract read.'
  changed:
  - 'Replication and critique: the Drehmann 2005 study is now linked to its note; the stale no-note sentence is cut.'
  - 'Replication and critique: one sentence added for Noth and Weber 2002, a further laboratory that observed cascades.'
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; wording_check offline: 0 prose hits, 0 quote-rule hits. Drehmann link: DOI equals doi_or_url of drehmann-2005-herding-contrarian-internet; abstract re-fetched at OpenAlex today: more than 6,400 subjects, flexible price prevents herding, contrarian behaviour distorts prices. New Noth and Weber sentence: abstract of doi 10.1111/1468-0297.00091 re-fetched at OpenAlex today: with random ordering, cascades are observable; authors differ from this paper's.", verdict: pass}
---
## Thesis
Information cascades are not only a theorem. Paid subjects in a controlled urn task form them when early choices line up.

## Method
A laboratory experiment. One of two urns is chosen in secret. Each subject draws a private signal from it, then announces a guess in public, in sequence. Correct guesses are paid. Later subjects know all earlier guesses but not the draws. Crossref holds no DOI for this article, so the record was confirmed on OpenAlex, which lists authors, journal, volume 87, issue 5 and pages 847-862 and returns the abstract.

## Key findings
- When the first announcements coincided, later subjects mostly followed the pattern even against their own draw.
- According to the abstract, in most of the periods where early guesses were lopsided, a cascade formed that the authors count as rational.
- The abstract gives no counts or percentages, so none are recorded here.

## Replication and critique
OpenAlex flags no retraction. Direct replication: [[hung-2001-cascades-replication]] reproduced the result and showed it depends on how people are paid. Limits and opposing evidence: [[kubler-2004-limited-depth-reasoning]] finds the equilibrium prediction fails once signals cost money. [[goeree-2007-self-correcting-cascades]] runs long sequences and finds cascades break and reform. [[weizsacker-2010-follow-others]] pools 13 such experiments and shows subjects follow others too rarely when following is the better bet. [[ziegelmeyer-2010-fragility-cascades]] finds lab cascades sturdier than theory says. [[noth-2002-cascades-overconfidence]], from another laboratory, also observed cascades when subjects decided in random order. The sequences here are short and the stakes small. Skeptic addition: the task has no price. [[drehmann-2005-herding-contrarian-internet]] ran an internet experiment with more than 6,400 subjects and found that a flexible market price prevented herding, while contrarian trading distorted prices.

## What it changes in the map
It is the first experimental support for [[bikhchandani-1992-informational-cascades]] and [[banerjee-1992-herd-behavior]]. It anchors the claim that herding on thin information happens with real people, while the later studies set its limits.

## Cards that depend on it
Informational cascade. Rational herding. Cascade fragility.
