---
id: ssci-2019-russian-social-media
type: source-note
title: "Russian Active Measures Campaigns and Interference in the 2016 U.S. Election, Volume 2: Russia's Use of Social Media, with Additional Views"
authors: ["United States Senate Select Committee on Intelligence"]
year: 2019
venue: "United States Senate, 116th Congress, 1st Session (later printed in Senate Report 116-290)"
doi_or_url: https://www.intelligence.senate.gov/sites/default/files/documents/Report_Volume2.pdf
verified: true
verified_via: https://www.intelligence.senate.gov/sites/default/files/documents/Report_Volume2.pdf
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
    - "PDF re-fetched from the committee address (HTTP 200) and converted to text. Cover reads 116th Congress, 1st Session. Findings section confirms: over 66 percent race-related term; about 100,000 US dollars on advertisements over two years; about 1.25 million US dollars a month; Facebook posts over 61,500, Instagram posts 116,000, tweets 10.4 million; post-election rises of 238, 59 and 52 percent."
    - "The Senate Report 116-290 numbering was not re-opened by the skeptic; it is not used by any case."
librarian_fix_r7:
  date: '2026-12-20'
  agent: librarian
  opened:
  - 'https://www.intelligence.senate.gov/sites/default/files/documents/Report_Volume2.pdf (200, 7,490,823 bytes): Volume 2 PDF; no abstract, so the run check used the converted full text.'
  changed:
  - location: Replication and critique, fourth sentence
    old_gist: 'Individual-level studies found no detectable attitude change (eady-2023, bail-2020).'
    new_gist: 'Scoped to the library: the two individual-level studies with notes here (eady-2023, bail-2020). Outside find Dutta et al. 2021 (doi 10.1145/3449164) reports behaviour change, not attitude change, and is recorded in ruck-2019 and bail-2020; this sentence is about attitudes, so it holds once scoped.'
  - location: Key findings, fourth bullet
    old_gist: 'Pre-existing wording shared a run of 7 or more words with the source text.'
    new_gist: 'Same facts reworded; no meaning or number changed.'
  run_check: 'Whole body (frontmatter excluded) against the source text named above, fetched 2026-12-20, lowercase word tokens: no shared run of 7 or more words.'
recheck_r7:
  date: '2026-12-20'
  agent: skeptic
  verdict: pass
  scope: librarian_fix_r7 (Replication and critique sentence 4, Key findings bullet 4) and the whole note
  opened:
  - 'https://www.intelligence.senate.gov/sites/default/files/documents/Report_Volume2.pdf (200, 7,490,823 bytes): converted to text; cover page (116th Congress, 1st Session), pp. 3-8 read.'
  checked:
  - 'Numbers at their pages: overtly and almost invariably supportive of Trump (p. 4); African Americans the most targeted, over 66 percent of ads with a race term (p. 6); about 100,000 dollars on ads over two years against about 1.25 million dollars a month (p. 7); Facebook posts over 61,500, Instagram posts 116,000, tweets 10.4 million (p. 7); Instagram up 238, Facebook 59, Twitter 52 percent after Election Day (p. 8); unwitting Americans drawn offline (p. 7); two independent working groups, one led with Graphika and Howard (p. 3). Match.'
  - Scoped null sentence agrees with the twins.
  - 'Copied-run check, body against the full text: no shared run of 7 words.'
  - 'Strict YAML loader: no duplicate keys.'
  fixes: []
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
  run_check: 'Whole body, lower-case letter-and-digit tokens, against the arXiv v2 full text and the OpenAlex abstract of doi 10.1145/3449164: no shared run of 7 words.'
  status_change: 'verified to draft, reviewer_agent cleared (was skeptic); the skeptic re-signs.'
librarian_wording_p8: {date: 2026-12-20, runs: 2, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. The three counts (over 61,500, 116,000, 10.4 million) keep their platforms after the reorder. New Dutta sentence checked against dutta-2021-ira-contact-behavior: six outcomes, all posting behaviour, none an attitude or a vote.", verdict: pass}
---
## Thesis
A bipartisan Senate committee concluded that the Internet Research Agency (IRA) worked to hurt Clinton and help Trump in 2016, with Kremlin tasking and support, and that its aims went beyond one election result.

## Method
A committee inquiry. It used data that Facebook, Twitter and Google handed to the committee, two commissioned outside analyses (one is [[howard-2018-ira-polarization-report]]), hearings and staff interviews. The cover page of the opened PDF places it in the 116th Congress, 1st Session. The committee's publication page lists the five volumes together as Senate Report 116-290. Figures below were read in the Findings section of the opened PDF.

## Key findings
- IRA activity was overtly and almost always supportive of Trump and harmful to Clinton.
- No single group was targeted more than African Americans. Over 66 percent of IRA Facebook advertisements contained a race-related term.
- Paid advertising was a small part. The IRA spent about 100,000 US dollars on advertisements over two years, against running costs of about 1.25 million US dollars a month.
- Unpaid content dominated. Facebook posts numbered over 61,500, Instagram posts 116,000, and tweets 10.4 million.
- Activity rose after Election Day 2016: Instagram up 238 percent, Facebook 59 percent, Twitter 52 percent.
- The IRA drew unwitting Americans into offline activity.

## Replication and critique
No retraction. The report measures output and engagement. It does not estimate any effect on votes. It leans on data chosen and supplied by the platforms. The two individual-level studies in this library that measured attitudes found no detectable attitude change: [[eady-2023-ira-exposure-2016]], [[bail-2020-ira-twitter-attitudes]]. A third, [[dutta-2021-ira-contact-behavior]], measured posting behaviour only. See also [[mueller-2019-russian-interference-report]].

## What it changes in the map
It moves attention from advertisements to unpaid posting, and from election day to a longer campaign that continued afterwards.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cases: `[[ira-troll-farm-2016]]`; frontier: `[[frontier-generative-ai-and-synthetic-crowds]]`, `[[review]]`; other notes: `[[howard-2018-ira-polarization-report]]`, `[[linvill-2020-troll-factories]]`.

Troll farms and opinion change. Reach versus persuasion. Identity-targeted messaging.
