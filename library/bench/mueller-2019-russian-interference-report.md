---
id: mueller-2019-russian-interference-report
type: source-note
title: "Report On The Investigation Into Russian Interference In The 2016 Presidential Election, Volume I"
authors: ["Mueller, Robert S., III"]
year: 2019
venue: "U.S. Department of Justice, Special Counsel's Office"
doi_or_url: https://www.justice.gov/archives/sco/file/1373816/dl
verified: true
verified_via: https://www.justice.gov/archives/sco/file/1373816/dl
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: report
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-20
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "PDF re-fetched from the Department of Justice address (HTTP 200) and converted to text. Every figure in Key findings found in the executive summary or Section II: as early as 2014; early to mid-2016; 470 accounts and 80,000 posts, January 2015 to August 2017; 126 million; at least 29 million; over 3,500 advertisements for about 100,000 US dollars; 3,814 accounts and about 1.4 million notified; dozens of rallies, earliest November 2015."
    - "No change to the text. Wording is not close to the source."
librarian_fix_r7:
  date: '2026-12-20'
  agent: librarian
  opened:
  - 'https://www.justice.gov/archives/sco/file/1373816/dl (200, 11,446,227 bytes): Volume I PDF; no abstract, so the run check used the converted full text.'
  changed:
  - location: Replication and critique, fourth sentence
    old_gist: 'Individual-level studies found no measurable attitude effect (eady-2023, bail-2020).'
    new_gist: 'Scoped to the library: the two individual-level studies with notes here (eady-2023, bail-2020). Outside find Dutta et al. 2021 (doi 10.1145/3449164) reports behaviour change, not attitude change, and is recorded in ruck-2019 and bail-2020; this sentence is about attitudes, so it holds once scoped.'
  - location: Key findings, third bullet
    old_gist: 'Pre-existing wording shared a run of 7 or more words with the source text.'
    new_gist: 'Same facts reworded; no meaning or number changed.'
  run_check: 'Whole body (frontmatter excluded) against the source text named above, fetched 2026-12-20, lowercase word tokens: no shared run of 7 or more words.'
skeptic_fix_r7:
  date: '2026-12-20'
  agent: skeptic
  verdict: minor
  second_key_needed: librarian
  status_note: 'Status kept draft: the skeptic edited the body, so a second key from another agent is needed before verified (two-key rule; recheck brief 2026-12-20).'
  scope: librarian_fix_r7 (Replication and critique sentence 4, Key findings bullet 3) and the whole note
  opened:
  - 'https://www.justice.gov/archives/sco/file/1373816/dl (200, 11,446,227 bytes): Volume I converted to text; printed pp. 14, 15, 25, 26, 28, 29 read (PDF page minus 8).'
  checked:
  - As early as 2014 and by early to mid-2016 (p. 14); 470 accounts, 80,000 posts, January 2015 to August 2017, up to 126 million (p. 15); over 3,500 ads, about 100,000 dollars (p. 25); 3,814 Twitter accounts, about 1.4 million notified (p. 15); dozens of rallies, earliest November 2015, few or none to hundreds (p. 29); no evidence any US person knowingly coordinated (p. 14). Match.
  - Scoped null sentence agrees with bail-2020 and the twins.
  - 'Copied-run check, body against the converted full text: no shared run of 7 words.'
  - 'Strict YAML loader: no duplicate keys.'
  changed:
  - location: Key findings, bullet 3, last sentence
    old: Posts reached at least 29 million people directly.
    new: The sentence now attributes the reach figure to Facebook, as a floor of 29 million US persons, with no 'directly' (exact wording in git history).
    why: On p. 26 the report gives 29 million as a floor ('at least') on the US persons the posts reached; 'directly' is not on the opened page.
second_key_r7:
  date: '2026-12-20'
  agent: librarian
  verdict: pass
  scope: skeptic_fix_r7 (Key findings bullet 3, last sentence)
  opened:
  - 'https://www.justice.gov/archives/sco/file/1373816/dl (200, 11,446,227 bytes): Volume I PDF; PDF pages 33 to 35 converted, printed page numbers 25, 26 and 27 read at the page foot.'
  checked:
  - 'Printed p. 26 (PDF page 34): the page attributes three figures to Facebook: more than 80,000 posts by the accounts the IRA controlled, made before they were deactivated in August 2017; a floor of 29 million US persons reached; and a possible reach estimated at 126 million people. "Directly" is not on the page; the attribution to Facebook and the floor of 29 million US persons match.'
  - 'Copied-run check, body against the converted full text: no shared run of 7 words. One 6-word run, the reach figure with its verb and its hedge, is a number phrase below the 7-word bar; left as is.'
  status_change: 'draft to verified, reviewer_agent skeptic: the skeptic recheck passed and this is the second key from another agent.'
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  trigger: 'New library note dutta-2021-ira-contact-behavior (phase 8, the one new note the owner allowed; HANDOFF.md W57). Lines that called the study an outside find with no note, or counted the library''s individual-level studies as two, are brought in line with it.'
  opened:
  - 'https://api.crossref.org/works/10.1145/3449164 (200): Dutta and colleagues, record.'
  - 'https://arxiv.org/pdf/2008.01273v2 (200, 5,933,487 bytes): Dutta and colleagues, full text read; page labels 90:1 to 90:22.'
  changed:
  - location: 'Replication and critique, sentence on individual-level studies'
    old_gist: 'Counted the individual-level studies with notes in the library as two.'
    new_gist: 'The library now holds three. The two that measured attitudes are named as before; dutta-2021-ira-contact-behavior is added as a third that measured posting behaviour only (its Method, p. 90:9, lists six outcomes, none an attitude or vote).'
  run_check: 'Whole body, lower-case letter-and-digit tokens, against the arXiv v2 full text and the OpenAlex abstract of doi 10.1145/3449164: the changed sentences share no run of 7 words. One older, unchanged phrase coincides for 7 tokens; it is the agency''s name with its abbreviation and nationality, and was left as it is.'
  status_change: 'verified to draft, reviewer_agent cleared (was skeptic); the skeptic re-signs.'
librarian_wording_p8: {date: 2026-12-20, runs: 5, change: "reworded runs shared with the source text; quoted source spans cut to at most one; no fact changed"}
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits Reach sentence: attribution to Facebook, 29 million and the floor kept. New sentence on dutta-2021-ira-contact-behavior checked against that note and the cached OpenAlex abstract of doi 10.1145/3449164: outcomes are tweet counts, tweet sentiment and candidate mentions, no attitude or vote measure. Reworded r7 records say what they said before.", verdict: pass}
---
## Thesis
The Internet Research Agency (IRA), a Russian organisation, ran a social media campaign aimed at US audiences that favoured one candidate and attacked the other in 2016.

## Method
A criminal investigation by the Special Counsel, dated March 2019. Section II of Volume I covers the IRA. Parts are redacted. The numbers below were read in the PDF opened at the Department of Justice address above (executive summary and Section II).

## Key findings
- IRA operations aimed at the United States began as early as 2014.
- By early to mid-2016 the operation backed the Trump campaign and disparaged Clinton.
- Facebook reported 470 IRA-controlled accounts that posted 80,000 times from January 2015 through August 2017, and estimated a reach of up to 126 million people. Facebook also put the number of US persons the posts reached at 29 million at least.
- The IRA bought over 3,500 Facebook advertisements for about 100,000 US dollars.
- Twitter identified 3,814 IRA accounts and notified about 1.4 million people who may have been in contact with one.
- The IRA organised dozens of US rallies while posing as US activists. The earliest found was in November 2015. Some drew few or no people, others hundreds.
- Investigators found no evidence that any US person knowingly coordinated with the IRA operation.

## Replication and critique
No retraction. The report documents activity and reach, not persuasion. It makes no estimate of votes or attitudes changed. Reach figures come from the platforms themselves. The two individual-level studies in this library that measured attitudes found no measurable attitude effect: [[eady-2023-ira-exposure-2016]] and [[bail-2020-ira-twitter-attitudes]]. A third, [[dutta-2021-ira-contact-behavior]], measured posting behaviour only. [[ruck-2019-ira-twitter-polls]] points the other way but is weak.

## What it changes in the map
It fixes the timeline and the scale of the operation from an official record. It separates reach from persuasion.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): claims: `[[troll-farms-shift-opinion]]`; cases: `[[ira-troll-farm-2016]]`; frontier: `[[frontier-generative-ai-and-synthetic-crowds]]`, `[[review]]`; other notes: `[[linvill-2020-troll-factories]]`, `[[ssci-2019-russian-social-media]]`.

Troll farms and opinion change. Reach versus persuasion. Fabricated social proof, for detection only.
