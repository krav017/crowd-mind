---
id: richerson-2004-not-by-genes-alone
type: source-note
title: "Not By Genes Alone: How Culture Transformed Human Evolution"
authors: ["Richerson, Peter J.", "Boyd, Robert"]
year: 2004
venue: "University of Chicago Press"
doi_or_url: 10.7208/chicago/9780226712130.001.0001
verified: true
verified_via: https://api.crossref.org/works/10.7208/chicago/9780226712130.001.0001
verified_on: 2026-12-13
unverified_reason:
access: book
tier: E
evidence_type: book
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  redteam:
    - "2026-12-13 red-team re-audit: minor; the word ceremonial is not in the jacket text opened at Open Library; removed. Crossref, OpenAlex and all four cited DOIs re-fetched and match"
    - "2026-12-13 red-team re-audit, second pass: a key-findings bullet on who copies whom was presented as jacket content but is in neither description opened; replaced with what the publisher description says"
librarian_wording_p8: {date: 2026-12-20, runs: 2, change: "reworded runs shared with the source text; no fact changed"}
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'absence-triage-T1 X0131 (L-B)'
  opened:
  - 'https://api.openalex.org/works/doi:10.1556/jep.2007.1009 (200): Eriksson, Enquist and Ghirlanda, abstract read.'
  changed:
  - 'Replication and critique: sentences added for the modelling critique of conformist bias.'
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. New Eriksson, Enquist and Ghirlanda sentences checked against the abstract re-fetched at OpenAlex (doi 10.1556/jep.2007.1009): two models without the assumption that all variants are known to all, random copying ahead of conformity unless cultural evolution is very slow, no strong empirical or theoretical case for a general conformist bias.", verdict: pass}
redteam_fix_r1: {date: 2026-12-26, changed: "The count of held critiques of the conformist-bias argument is corrected to two, and the second, a simulation critique of the population-level evidence, is carried in from its note; stale planned-cards wording in the dependents line replaced by the citing files."}
skeptic_redteam_fix_r1: {date: 2026-12-27, checked: "git diff 81371a7 read line by line. Abstracts of Eriksson and colleagues 2007 (10.1556/jep.2007.1009) and Acerbi and colleagues 2016 (10.1038/srep36068) opened at OpenAlex: both descriptions match, including that the simulation shows what could produce an S-shaped curve and not what does. Library grep for conformist: 12 notes, and only these two are critiques of the conformist-bias argument, so the count of two is right. Book record re-opened at Crossref and OpenAlex. Dependents line compared with grep. No shared run of 7 words with the abstracts opened.", verdict: pass}
---
## Thesis
Culture is part of human biology. It is neither a free-floating layer above individuals nor a mere servant of the genes. Humans evolved a psychology built to acquire, store and transmit complex culture, and that psychology explains both the species' ecological reach and its unusual social systems. Genes and culture evolve together and each alters the other's path.

## Method
A book-length theoretical synthesis by two founders of cultural evolution theory. It draws on economics, sociology, political science and anthropology, and argues through worked examples such as kayaks, corporations, knots and yams too heavy for one person to carry. The jacket description was read at https://openlibrary.org/works/OL20545660W.json. The Crossref record lists the authors as Richerson then Boyd and gives 2004 as the issue year; Open Library editions show print dates from December 2004 to 2006, and the book is often cited as 2005.

## Key findings
These are the authors' theoretical positions as the jacket describes them, not measured results.
- Culture is essential to human adaptation, on a par with walking upright.
- Human adaptability and the scale of human cooperation can be explained only by a theory of cultural evolution built on Darwinian lines (publisher description, read at https://api.openalex.org/works/doi:10.7208/chicago/9780226712130.001.0001). The copying rules themselves are in the book, which was not read.
- Human behaviour cannot be explained by genes alone or by culture alone; the interaction is the unit to study.
- The book reports no single headline statistic; no numbers are given here.

## Replication and critique
A book of theory cannot be replicated or retracted in the usual sense. No retraction notice was found in Crossref. Crossref search returned published reviews, among them Gifford (2008, Journal of Bioeconomics, DOI 10.1007/s10818-008-9031-z) and Sokol (2007, Lide mesta, DOI 10.14712/12128112.3774); their texts were not read, so their verdicts are not reported. A related empirical dispute concerns demographic models of cultural complexity in this tradition: Vaesen and colleagues (2016, DOI 10.1073/pnas.1520288113, abstract read via OpenAlex) say such models fit the archaeological record poorly; Henrich, Boyd and co-authors replied in the same journal (2016, DOI 10.1073/pnas.1610005113, record confirmed in Crossref, text not read). Two critiques that bear on the conformist-bias argument are in the library (library grep for conformist, 2026-12-26). The first is aimed at the models. [[eriksson-2007-conformist-critique]] presents two models that drop the assumption that every person knows every variant. In them, copying at random does better than copying the majority unless culture changes very slowly. The authors' review of the evidence finds no strong empirical or theoretical case for a general conformist bias. The second is aimed at the evidence, not at the book's models. [[acerbi-2016-conformity-signatures]], a simulation, shows that the S-shaped curve usually read as the sign of conformist copying can appear in a population where nobody has a conformist bias. It shows what could produce such data, not what does. Specific critiques of the book's group-selection arguments are not verified here.

## What it changes in the map
It supplies the formal vocabulary for social transmission: biased copying, cultural variants, selection among groups with different norms. Crowd behaviour becomes one fast, visible case of the same copying rules that build traditions over centuries.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): claims: `[[conformist-and-prestige-biased-learning]]`; other notes: `[[eriksson-2007-conformist-critique]]`, `[[schlag-1998-why-imitate]]`.
