---
id: haidt-2024-anxious-generation
type: source-note
title: "The Anxious Generation: How the Great Rewiring of Childhood Is Causing an Epidemic of Mental Illness"
authors: ["Haidt, Jonathan"]
year: 2024
venue: "Penguin Press"
doi_or_url: https://openlibrary.org/works/OL37575384W
verified: true
verified_via: https://openlibrary.org/works/OL37575384W/editions.json?limit=20
verified_on: 2026-12-13
unverified_reason:
access: book
tier: G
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
    - "red-team 2026-12-13: the list of study designs in Method (experiments, natural experiments, no new study) was not on any opened page; cut back to what the summary shows"
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'absence-triage-T1 L-C; Appendix A'
  opened:
  - 'https://www.nature.com/articles/d41586-024-00902-2 (200, 255,202 bytes): Odgers, review text read.'
  changed:
  - 'Replication and critique: the Odgers review is now linked to its note and summarized from the review text; the stale sentence that only its title could be used is cut.'
redteam_fix_r1: {date: 2026-12-26, changed: "The author's held reply to the Odgers review and the two held pooled analyses of reduction experiments are carried into Replication and critique from their notes, with the reply marked as coming from an interested party; dependents line regenerated."}
skeptic_redteam_fix_r1: {date: 2026-12-27, checked: "Full fresh review; git diff ebc3b01 read line by line. Opened: the Open Library editions record (Penguin Press, 26 March 2024; 2025 paperback subtitle), the Wikipedia summary, the World Happiness Report chapter by Haidt and Rausch (its answer to the Nature review, the longitudinal claim, its objection to the Ferguson pool), and the abstracts of Lemahieu, Ferguson, Thrul (d = 0.156 and -0.175), Capraro and Dienlin. The Nature page of the Odgers review answered 503 on every try; its sentence was compared with the held, signed note odgers-2024 and with the chapter that quotes the review. Dependents line compared with grep. No run of 7 or more words shared with the chapter, the abstracts or the summary. Fixed in place: Method said the note rests on 'the records of two reviews'; it rests on the text of one and the abstract of the other.", verdict: minor}
---
## Thesis
Adolescent mental health worsened sharply from the early 2010s. Haidt attributes this to two linked shifts: less free, unsupervised play, and a childhood moved onto smartphones and social media. He calls the result a rewiring of childhood and says girls were hit harder. This is the author's argument, not an established finding.

## Method
A trade book, published by Penguin Press on 26 March 2024 (Open Library edition record). Per the opened summary, it assembles trend statistics on youth mental health, time-use and sleep figures, and leaked company documents into one causal story. It is advocacy. Which study designs it draws on was not read on an opened page. This note rests on the Open Library record, the Wikipedia summary, the text of one review and the abstract of another, not on a reading of the book's full text. A 2025 paperback edition in the same Open Library record changes the subtitle verb to "Caused".

## Key findings
As described in the summary opened at https://en.wikipedia.org/wiki/The_Anxious_Generation:
- Youth anxiety, depression, self-harm and suicide indicators turn upward around 2010, when smartphones spread.
- Four harms are named: social deprivation, sleep loss, fragmented attention and addiction.
- Overprotective parenting cut the risky play that builds resilience.
- The fix needs collective action, because one family acting alone leaves its child excluded. Proposals include phone-free schools, later access to smartphones and social media, and more independent play.

## Replication and critique
The causal claim is disputed. [[odgers-2024-great-rewiring]], a review in Nature by a researcher in the field, argues that trends rising together do not show cause, that the search for large effects has turned up null, small or inconsistent associations in mostly correlational data, and that other causes of poor youth mental health are on record. The book's author answered that review. In [[haidt-2026-social-media-harm]], Haidt and Rausch say the three longitudinal studies the review cites do not support its reading, and that most recent high-quality longitudinal studies find use predicting later depression, mainly in girls. That reply comes from an interested party and was not checked against the three studies. On experiments, two pooled analyses of social media reduction are in the library and neither finds a reliable average gain: [[lemahieu-2025-social-media-abstinence]] found no significant effect of abstinence on affect or life satisfaction, and [[ferguson-2025-social-media-experiments]] reports a pooled effect that could not be told apart from zero; the Haidt and Rausch chapter disputes the second as a blend of unlike studies. A reanalysis of that second pool, [[thrul-2025-reanalysis-abstinence-length]], splits it by length and reports a small gain for breaks of 1 week or longer (d = 0.156) and a small worsening for shorter ones; the split was chosen after the results were known. Tobias Dienlin's review in Journalism and Mass Communication Quarterly (10.1177/10776990241268990, abstract opened via OpenAlex) says the book leans on anecdote and selected studies and passes over research showing smaller effects. The expert Delphi panel in [[capraro-2025-consensus-statement]], which Haidt co-authored, found agreement on a mental health decline and on sleep harm, and judged most other claims short of sufficient evidence. Grade the strong causal claim as contested.

## What it changes in the map
The book matters twice. First as a claim about social media and youth distress, to be held loosely. Second as a crowd event in itself: a single narrative that moved parents, schools and legislators. Its collective-action argument is a clean coordination-problem example.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): claims: `[[lasting-isolation-residue]]`, `[[social-media-harms-teen-mental-health]]`; other notes: `[[braghieri-2022-social-media-mental-health]]`, `[[capraro-2025-consensus-statement]]`, `[[lemahieu-2025-social-media-abstinence]]`, `[[orben-2022-windows-developmental-sensitivity]]`, `[[valkenburg-2022-umbrella-review]]`.
