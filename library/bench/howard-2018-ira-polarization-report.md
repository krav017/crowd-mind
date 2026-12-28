---
id: howard-2018-ira-polarization-report
type: source-note
title: "The IRA, Social Media and Political Polarization in the United States, 2012-2018"
authors: ["Howard, Philip N.", "Ganesh, Bharath", "Liotsiou, Dimitra", "Kelly, John", "François, Camille"]
year: 2018
venue: "Computational Propaganda Research Project, University of Oxford; United States Senate Documents series"
doi_or_url: https://digitalcommons.unl.edu/senatedocs/1/
verified: true
verified_via: https://digitalcommons.unl.edu/senatedocs/1/
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: report
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-26
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "Repository page and OpenAlex record W2904943091 re-fetched. Five authors, title, 2018 report type and 2019 posting date confirmed. Every Key findings line is in the abstract."
    - "Fixed: 'a stated aim' overstated the abstract, which gives the authors' reading of the design, not an IRA statement."
librarian_fix_r7:
  date: '2026-12-20'
  agent: librarian
  opened:
  - 'https://api.openalex.org/works/W2904943091 (200): abstract rebuilt and read.'
  changed:
  - location: Replication and critique, fourth sentence
    old_gist: 'Individual-level tests found no attitude effect (eady-2023, bail-2020).'
    new_gist: 'Scoped to the library: the two individual-level studies with notes here (eady-2023, bail-2020). Outside find Dutta et al. 2021 (doi 10.1145/3449164) reports behaviour change, not attitude change, and is recorded in ruck-2019 and bail-2020; this sentence is about attitudes, so it holds once scoped.'
  - location: Method, second sentence
    old_gist: 'Pre-existing wording shared a run of 7 or more words with the source text.'
    new_gist: 'Same facts reworded; no meaning or number changed.'
  run_check: 'Whole body (frontmatter excluded) against the source text named above, fetched 2026-12-20, lowercase word tokens: no shared run of 7 or more words.'
recheck_r7:
  date: '2026-12-20'
  agent: skeptic
  verdict: pass
  scope: librarian_fix_r7 (Replication and critique sentence 4, Method sentence 2) and the whole note
  opened:
  - 'https://api.openalex.org/works/W2904943091 (200): report, 2018, is_retracted false; abstract rebuilt.'
  checked:
  - 'Every Key findings bullet against the abstract: 2013 to 2018 reach of tens of millions; over 30 million sharers 2015 to 2017; Twitter first in 2013, then Facebook, Instagram, YouTube; peaks on political dates and crises; African American boycott and wrong-procedure messages; far-right confrontation; ad peak April 2017; post-election rise. Match.'
  - Scoped null sentence agrees with bail-2020 (no substantial change on six attitude and behaviour measures) and eady-2023.
  - 'Copied-run check, body against the abstract: no shared run of 7 words.'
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
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read by the skeptic; OpenAlex abstract of doi 10.1145/3449164 and the Method of the Dutta note (six outcomes, p. 90:9): posting behaviour only.", verdict: pass, signature: "signature written 2026-12-27 by the orchestrator on the owner's approval, from the skeptic's verdict recorded in commit 4dd8e51; note unchanged since"}
---
## Thesis
The Internet Research Agency (IRA) ran a multi-year, multi-platform campaign to polarise US voters. Unpaid posts carried further than advertisements, and the campaign grew after 2016 instead of stopping.

## Method
A descriptive report by researchers at Oxford and Graphika. It analyses the account data that the Senate Select Committee on Intelligence received from social media firms. OpenAlex dates it 2018 and types it as a report. The repository page opened here gives a 2019 posting date. The abstract was read on that page and at OpenAlex. No DOI was found.

## Key findings
- Between 2013 and 2018 the IRA campaigns on Facebook, Instagram and Twitter reached tens of millions of US users.
- Over 30 million users shared IRA Facebook and Instagram posts between 2015 and 2017.
- US-focused activity started on Twitter in 2013, then spread to Facebook, Instagram and YouTube.
- Peaks in activity tracked dates in the US political calendar and crises.
- Messages urged African American voters to boycott the election or follow wrong voting procedures, and pushed far-right voters towards confrontation.
- Facebook advertisement volume peaked in April 2017. Posting on Instagram and Facebook rose after the election.

## Replication and critique
No retraction found. The report counts shares and reach. It does not test whether anyone changed a view or a vote. The data set was selected by the platforms, so coverage is unknown. The two individual-level tests in this library that measured attitudes found no attitude effect: [[eady-2023-ira-exposure-2016]], [[bail-2020-ira-twitter-attitudes]]. A third, [[dutta-2021-ira-contact-behavior]], measured posting behaviour only. The committee's own volume is [[ssci-2019-russian-social-media]].

## What it changes in the map
It supplies the descriptive base: platforms, order of entry, target groups. It shows that, on the authors' reading, the campaign was designed to suppress votes as well as to persuade.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cases: `[[ira-troll-farm-2016]]`; frontier: `[[frontier-generative-ai-and-synthetic-crowds]]`, `[[review]]`; other notes: `[[ssci-2019-russian-social-media]]`.

Troll farms and opinion change. Identity-targeted messaging. Reach versus persuasion.
