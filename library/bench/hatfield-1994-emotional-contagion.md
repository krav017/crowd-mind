---
id: hatfield-1994-emotional-contagion
type: source-note
title: Emotional Contagion
authors: ["Hatfield, Elaine", "Cacioppo, John T.", "Rapson, Richard L."]
year: 1994
venue: Cambridge University Press (Studies in Emotion and Social Interaction)
doi_or_url: 10.1017/CBO9781139174138
verified: true
verified_via: https://api.crossref.org/works/10.1017/cbo9781139174138
verified_on: 2026-12-13
unverified_reason:
access: book
tier: bench
evidence_type: book
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'absence-triage-T1 X0097, X0178, X0179 (L-B); Appendix A'
  opened:
  - 'https://api.openalex.org/works/doi:10.1177/1745691616674458 (200): Wagenmakers and colleagues, abstract read; 17 replications, 0.03 units, interval -0.11 to 0.16, original 0.82.'
  - 'https://api.openalex.org/works/doi:10.1111/j.1751-9004.2011.00365.x (200): Parkinson, abstract read.'
  - 'https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=25891260&rettype=abstract&retmode=text (200): Dezecache, Jacob and Grezes, abstract read.'
  - 'https://api.openalex.org/works/doi:10.1177/1088868312472607 (200): Hess and Fischer, abstract read.'
  - 'https://api.openalex.org/works/doi:10.1038/s41562-022-01458-9 (200): Coles and colleagues, record read; no abstract served.'
  changed:
  - 'Replication and critique: bullets added for the 17-lab registered replication of the pen-in-mouth study (Wagenmakers 2016), the Parkinson 2011 review and the Dezecache 2015 opinion article.'
  - 'Replication and critique: the Many Smiles study and the Hess and Fischer review are now linked to their notes.'
redteam_fix_r1: {date: 2026-12-26, changed: "Method: the Crossref dates are now given as print 1993 and online 2012 (record re-opened today); the pen-in-mouth result is worded as in the coles-2022 note; deps line lists citing files"}
skeptic_redteam_fix_r1: {date: 2026-12-27, checked: "Fresh full review: git diff ebc3b01 read and the whole body checked. Fixed in place: the last Replication bullet had no source and is now marked as the note-taker's reading. The three-step chain is on no opened page and the note already says so. Crossref record opened: print 1993-09-24, online 2012-06-05, three authors, Cambridge University Press. OpenAlex: publisher abstract (five fields of evidence), not retracted; the 1993 article, 2(3), 96-100. Open Library search: 1994, LCCN 93003921. Abstracts opened: Coles 2022 on PubMed 36266452 (3,878 participants, 19 countries, mimicry and voluntary action raise happiness, pen task less conclusive); Wagenmakers 2016 (17 replications, 0.03, -0.11 to 0.16, 0.82); Hess and Fischer 2013; Parkinson 2011; Dezecache 2015 on PubMed 25891260. All match. Deps line compared with a grep of the repo.", verdict: minor}
---
## Thesis
Moods pass from person to person. The authors call the basic form primitive emotional contagion. People copy the faces, voices and postures of those around them without intending to. Feedback from the copied expression then shifts their own feeling toward the other person's.

## Method
A book-length review, not a single study. The publisher abstract says it draws evidence from several fields: history, psychopathology, and the social, developmental, cross-cultural and experimental branches of psychology. Record note: Crossref gives 24 September 1993 as the print date and 5 June 2012 as the date of the online edition (record re-opened 2026-12-26); Open Library dates the print edition 1994 (Library of Congress number 93003921). The same authors published a short article with the same title in Current Directions in Psychological Science in 1993 (DOI 10.1111/1467-8721.ep10770953).

## Key findings
- Contagion is proposed as a chain of three steps: mimicry, bodily feedback, convergence of feeling.
- The book argues that people differ in how strongly they transmit and how easily they catch emotion.
- These points summarise the book's argument. The records opened confirm the topic and the fields of evidence, not each step.
- No effect sizes are given in the records opened. Not verified.

## Replication and critique
- No retraction. OpenAlex lists the record as not retracted (https://api.openalex.org/works/doi:10.1017/cbo9781139174138).
- The feedback step rests on the facial feedback hypothesis, which has a mixed record. The Many Smiles Collaboration, [[coles-2022-many-smiles]], ran a preregistered test with 3,878 participants in 19 countries. Mimicking and posing a smile raised reported happiness. The pen-in-mouth method gave less conclusive evidence (PubMed 36266452).
- Before that, [[wagenmakers-2016-facial-feedback-rrr]] pooled 17 direct replications of the original pen-in-mouth study. The smile and pout conditions differed by 0.03 units of rated funniness (95% interval -0.11 to 0.16), against 0.82 in the original.
- [[hess-2013-emotional-mimicry-social-regulation]] argues that evidence supports mimicry of pleasant versus unpleasant tone only, not of specific emotions, and that mimicry depends on context and on the relation between the two people.
- [[parkinson-2011-interpersonal-emotion-transfer]] reviews the evidence and concludes that the passing of emotion between people does not seem to hinge directly on mimicry; it sets social appraisal beside contagion as a second route. [[dezecache-2015-contagion-limits]], a short opinion article, probes the limits of the contagion model from the view that emotional expressions are communication.
- Mimicry and felt convergence are often measured separately, so the full causal chain remains weakly tested. This is the note-taker's reading; it is not stated on an opened page.

## What it changes in the map
It gives the standard name and the standard three-step mechanism for mood transfer in face-to-face groups. Treat the automatic, context-free version as contested. Treat the weaker claim, that expressed emotion shifts the emotion of observers, as better supported. Digital extensions are covered in [[goldenberg-2020-digital-emotion-contagion]].

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[emotional-contagion-appraisal]]`, `[[emotional-contagion-mimicry]]`, `[[mcdougall-group-emotion]]`; claims: `[[emotional-contagion-through-feeds]]`; other notes: `[[dezecache-2015-contagion-limits]]`, `[[goldenberg-2020-digital-emotion-contagion]]`, `[[hess-2013-emotional-mimicry-social-regulation]]`, `[[holland-2021-facial-mimicry-meta]]`, `[[mcdougall-1920-group-mind]]`, `[[parkinson-2011-interpersonal-emotion-transfer]]`, `[[wagenmakers-2016-facial-feedback-rrr]]`.
