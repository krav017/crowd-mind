---
id: mercier-2020-not-born-yesterday
type: source-note
title: "Not Born Yesterday: The Science of Who We Trust and What We Believe"
authors: ["Mercier, Hugo"]
year: 2020
venue: Princeton University Press
doi_or_url: 10.1515/9780691198842
verified: true
verified_via: https://api.crossref.org/works/10.1515/9780691198842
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
librarian_wording_p8: {date: 2026-12-20, runs: 2, change: "reworded runs shared with the abstract of another library source; no fact changed"}
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'absence-triage-T1 Appendix A; wording-flags-4 (unlinked study)'
  opened:
  - 'library notes pfander-2025-news-judgements-meta (DOIs match the ones named here; statements compared with each note).'
  changed:
  - 'Studies named by DOI or record address are now links to their notes: pfander-2025-news-judgements-meta. No fact changed.'
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits Links that replace a DOI or record address: doi_or_url of each linked note matches the DOI removed; the sentences about those studies are otherwise unchanged. Checked: 10.1038/s41562-024-02086-1; 303, 67, 194,438, 40, d 1.12 and d 0.32 unchanged.", verdict: pass}
redteam_fix_r1: {date: 2026-12-26, changed: "Key findings: three details that are not in the publisher description are marked as not read on an opened page (OpenAlex record re-opened today); Replication and critique: the article it expands and the held counter-evidence linked; deps line lists citing files"}
skeptic_redteam_fix_r1: {date: 2026-12-27, checked: "git diff 81371a7 read. Publisher description opened on OpenAlex (10.1515/9780691198842): it speaks of a variety of cues without listing them and of staying open to the right evidence; it holds neither the default-rejection line nor the repetition line, so the three not-read marks are right. mercier-2017 note read: one source with this book, and the three counter-cases it lists are the three linked. Abstracts opened: DellaVigna 2007 (votes), Yanagizawa-Drott 2014 (killings), Adena 2015 (Nazi support, denunciations), Dechene 2010 (repetition raises truth ratings, 51 studies): directions match. Deps line compared with a grep of the repo.", verdict: pass}
---
## Thesis
People are not gullible. Humans carry evolved filters, which Mercier calls open vigilance, that weigh who is speaking and whether the message fits what they already know. Mass persuasion by preachers, politicians and advertisers therefore mostly fails.

## Method
A synthesis for general readers. The publisher description says it draws on experimental psychology, political science, history and anthropology. It collects no new data. Crossref holds a second DOI for the same book on JSTOR (10.2307/j.ctvn1tbqq).

## Key findings
- The publisher description says people weigh a variety of cues to decide whom to trust and what to believe. It does not list the cues. Competence, shared interest and argument quality are the ones usually named in accounts of the book; they were not read on an opened page.
- That rejection is the default reaction to an unwelcome message is likewise from accounts of the book, not from an opened page.
- Cases that look like gullibility, for example believing a forced confession or a bogus remedy, are explained as misfires of filters that usually work.
- The description says people stay open enough to change their minds when given the right evidence. That repetition and volume are weak is from accounts of the book, not from an opened page.
- No numbers in the records opened.

## Replication and critique
- No retraction issue. Book reviews exist in Social Forces (DOI 10.1093/sf/soaa040) and the International Journal of Press/Politics (Jungherr, DOI 10.1177/1940161220983777). Only the records were opened, not the full reviews.
- Related later evidence: Pfänder and Altay (2025, [[pfander-2025-news-judgements-meta]]) published a meta-analysis, preregistered, that pooled 303 effect sizes drawn from 67 articles, with 194,438 participants in 40 countries. True news got higher accuracy ratings than false news did (Cohen's d = 1.12). Their errors leaned toward doubting true news rather than accepting false news (d = 0.32). This fits the book's thesis for news judgements only. Abstract read on Crossref.
- The book expands the article [[mercier-2017-how-gullible]]; the two count as one source. That note lists the main counter-evidence, cases where media exposure shifted votes or violence: [[dellavigna-2007-fox-news]], [[yanagizawa-drott-2014-propaganda-rwanda]] and [[adena-2015-radio-nazis]]. On repetition, [[dechene-2010-truth-effect-meta]] found that repeating a statement raises how true it is rated, which cuts against the claim that repetition is weak.
- Limits to hold in mind. Stating a belief and acting on it differ, and the book leans on that gap. Small persuasion effects can still decide close contests. Whether behaviour follows others without belief change is a separate question, covered by the conformity and cascade sources.

## What it changes in the map
It sets the prior for any influence claim: expect small effects, and expect persuasion to work through trust and reasons. It is the strongest modern counterweight to the Le Bon picture of a suggestible crowd. It does not cancel behavioural herding, which needs no belief change.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[bernays-engineering-consent]]`, `[[ellul-total-propaganda]]`, `[[epistemic-vigilance]]`; claims: `[[mass-persuasion-is-easy]]`; other notes: `[[mercier-2017-how-gullible]]`, `[[selb-2018-hitler-speeches]]`, `[[sperber-2010-epistemic-vigilance]]`.
