---
id: frey-2010-titanic-lusitania
type: source-note
title: "Interaction of natural survival instincts and internalized social norms exploring the Titanic and Lusitania disasters"
authors: ["Frey, Bruno S.", "Savage, David A.", "Torgler, Benno"]
year: 2010
venue: "Proceedings of the National Academy of Sciences, 107(11), 4862-4865"
doi_or_url: 10.1073/pnas.0911303107
verified: true
verified_via: https://api.openalex.org/works/doi:10.1073/pnas.0911303107
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: primary-study
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-13
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Record and abstract re-fetched on OpenAlex: title, authors, year, volume and pages match; no retraction flag. 18 min and 2 h 40 min are in the abstract."
    - "OpenAlex citing-works search for comment, reply, replication, critique, correction and retraction run on 2026-12-13. Nothing found."
    - "Wartime torpedoing of the Lusitania confirmed on the Wikipedia summary for the sinking (https://en.wikipedia.org/api/rest_v1/page/summary/Sinking_of_the_RMS_Lusitania)."
  redteam:
    - "red-team 2026-12-13: record and abstract re-fetched at OpenAlex and Crossref; 18 min and 2 h 40 min match; the note left the reuse of the Titanic data unconfirmed, so two further Titanic papers by the same authors and the 2011 JEP correspondence record were opened and added"
  fixes:
    - "Critique: the detail that the ship listed and lifeboats were blocked was not on any opened page; removed."
    - "Critique: the JEBO record (title 'Noblesse oblige? Determinants of survival in a life-and-death situation') does not name the Titanic and has no abstract; the sentence now says so."
---
## Thesis
Time decides which wins: the urge to save oneself or the social norm. With minutes to act, self-interest ruled. With hours, norms and class rank ruled.

## Method
Econometric comparison of individual passenger and crew records from two ships with similar size and passenger mix. Survival is modelled on sex, age, class and other traits. Abstract read on OpenAlex. Two ships only; behaviour is inferred from who survived.

## Key findings
- The Lusitania sank in 18 minutes. Survival patterns there fit selfish behaviour.
- The Titanic took 2 hours 40 minutes. Survival there followed social norms and class.
- The authors attribute the difference to time pressure and a short-run flight impulse.
- The abstract gives no coefficients; none are recorded here.

## Replication and critique
No retraction on the PNAS record. The same three authors published other survival analyses around the same time. Two name the Titanic and were opened at Crossref: one in Rationality and Society (2011, 23(1), 35-49, doi 10.1177/1043463110396059) and one in the Journal of Economic Perspectives (2011, 25(1), 209-222, doi 10.1257/jep.25.1.209). A third, in the Journal of Economic Behavior and Organization (2010, doi 10.1016/j.jebo.2010.02.005, record seen on OpenAlex), has a title that does not name the ship and no abstract there. So the Titanic passenger data are reported in at least three papers by one team. Count them as one source, not as independent confirmations. The Journal of Economic Perspectives later printed a correspondence between its editor, David Autor, and Frey (2011, 25(3), 239-240, doi 10.1257/jep.25.3.239; title page opened at https://www.aeaweb.org/articles?id=10.1257/jep.25.3.239). Its text was not opened, so its content is not described here. The comparison has n = 2 ships, and the ships differ in more than time: the Lusitania was torpedoed in wartime, the Titanic struck ice in peacetime. [[elinder-2012-maritime-disasters]] tested duration across 18 wrecks and found no link to norm strength, which fails to confirm the time-pressure account on a wider sample. The word selfish describes a survival pattern, not observed acts.

## What it changes in the map
Sets a boundary condition to test, not a settled one: cooperation may need time. With the Elinder result against it, the time-pressure rule stays unconfirmed.

## Cards that depend on it
Panic myth. Helping in emergencies. Time pressure and norms.
