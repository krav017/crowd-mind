---
id: frey-2021-sequential-wisdom
type: source-note
title: "Social Influence Undermines the Wisdom of the Crowd in Sequential Decision Making"
authors: ["Frey, Vincenz", "van de Rijt, Arnout"]
year: 2021
venue: "Management Science, 67(7), 4273-4286"
doi_or_url: 10.1287/mnsc.2020.3713
verified: true
verified_via: https://api.openalex.org/works/doi:10.1287/mnsc.2020.3713
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: van-de-rijt-lab
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "wording moved further from the abstract: fourth key finding"
librarian_fix_l5:
  date: 2026-12-20
  agent: librarian
  answers: "work/gate5/sweep-r6-g4.md F1-4 (optional request): Tables 1 and 2."
  opened:
    - "https://pure.rug.nl/ws/files/201842991/mnsc.2020.3713.pdf (HTTP 200, 1,767,207 bytes, application/pdf): the version of record (Management Science 67(7) page headers), 16 PDF pages (a repository cover page, a publisher download page, then pp. 4273-4286), text layer on all. Read: sections 3.1-3.2 and 4.1-4.2, pp. 4277-4281, with Tables 1 and 2."
  changes:
    - "Method: lab and online designs with counts."
    - "Key findings: Table 1 and Table 2 values with tests; the online collective result holds in 15-person groups and, in 100-person groups, only on harder questions."
    - "status verified to draft; reviewer_agent cleared."
  not_confirmed:
    - "Online appendices (Tables A1, A2, Figure A1) were not opened; values attributed to them are as the main text states."
  wording_check: "Script check of the whole file against the extracted text: no run of 7 or more words shared apart from the title. No quotation used."
review_r6sign:
  date: 2026-12-20
  verdict: minor
  reviewer: skeptic
  opened:
    - "https://api.openalex.org/works/doi:10.1287/mnsc.2020.3713 (HTTP 200): title, Frey and van de Rijt, Management Science 67(7) 4273-4286, online 2020-10-08, is_retracted false, green open access at pure.rug.nl."
    - "https://api.crossref.org/works/10.1287/mnsc.2020.3713 (HTTP 200): print July 2021, no update or relation."
    - "https://pure.rug.nl/ws/files/201842991/mnsc.2020.3713.pdf (HTTP 200, 1,767,207 bytes, application/pdf): 16 PDF pages; PDF page 3 is p. 4273; text on every page (1,734 to 7,672 characters). Read abstract (p. 4273) and pp. 4277-4281 in full, with Tables 1 and 2."
    - "https://api.datacite.org/dois/10.17605/osf.io/5f2cm (HTTP 200) and https://api.openalex.org/works/doi:10.17605/osf.io/5f2cm (HTTP 200): 'Replication Package' for this article by van de Rijt and Frey, OSF Registries, 2025. The article PDF does not name it; the record confirms the note's sentence."
  checked:
    - "p. 4277: groups of 10 to 14, 30 two-option questions, 20 seconds, answered in sequence. p. 4278: pay per group-majority and own correct answer; 8 sessions, 192 participants, mostly undergraduates, two groups per session, one per condition; main analysis on the 25 questions with d < 0.5; 74.0% against 71.2%, Mann-Whitney n = 192, p = 0.040; 89.5% against 80.0%. p. 4279: Table 1 values; 7 easy questions right in every group, 13 hurt, 4 helped; Wilcoxon n = 8, p = 0.014; online design 15 and 100, 25 groups per size per condition. p. 4280: one person active at a time; 15 of 30 questions; Table 2 (70.5, 71.6, p 0.409; 91.5, 82.0, p 0.001; 68.6, 74.7, p 0.000; 94.3, 92.1, p 0.823); n = 50 groups for the majority tests. p. 4281: all 100-person groups right on d < 0.3; harder questions 6 against 3; easy false starts corrected; hard wrong majorities persisted (39.6% after 60 and 100 subjects). Abstract: individual votes more accurate with social information; easy mistakes corrected; hard wrong majorities perpetuate."
    - "Own words: no run of 7 or more tokens shared with the PDF text apart from the title (script, whole file). No quotation."
    - "evidence_type primary-study, access open (green), independence_group empty: acceptable; van-de-rijt-2019-self-correcting shares an author and is named in the body."
  fixes:
    - "Method, laboratory bullet: locator (p. 4277) became (pp. 4277-4278); the pay scheme and the session counts are on p. 4278."
    - "librarian_fix_l5 opened item: 'text layer on all but the last (empty)' corrected; the last PDF page (p. 4286, references) has text."
librarian_twin_r1: {date: 2026-12-27, changed: "independence_group set to van-de-rijt-lab (van de Rijt is second of the two authors on the OpenAlex record opened today) and the notes that share the label named; deps line lists citing files"}
skeptic_twin_r1: {date: 2026-12-27, checked: "git diff HEAD read. OpenAlex author lists of all five papers opened: van de Rijt is on each, Frey also on the 2023 rating study. All five notes carry the label. Unit counts run on HEAD and on the working tree: no card or claim changes. Side effect, for the better: the note no longer joins frey-2010 and frey-2014, whose first authors only share the surname. Deps line matches a grep.", verdict: pass}
---
## Thesis
Social information helps crowds when people first vote independently and then revise. It hurts when people vote one after another with earlier votes visible, because early mistakes cascade.

## Method
Theoretical model and two experiments. In a laboratory experiment, participants chose in sequence which of two answers was correct, with or without seeing how often each answer had been chosen before them. A second experiment ran over the internet with larger groups and longer sequences. Record and abstract opened via OpenAlex; Crossref gives print publication in July 2021. Design from the version of record (Groningen repository copy, pp. 4277-4281):
- Laboratory: 192 participants, mostly undergraduates, in 8 sessions; each session split into two groups of 10 to 14, one per condition. 30 two-option questions with a 20-second limit, answered in sequence; pay for group-majority and own correct answers (pp. 4277-4278). The main analysis keeps the 25 questions a majority got right in the independent condition.
- Online (Mechanical Turk): groups of 15 and of 100, 25 groups per size in each condition, 15 questions each from a pool of 30, one person active at a time (pp. 4279-4280).

A replication package is listed on the Open Science Framework (doi 10.17605/osf.io/5f2cm).

## Key findings
- Majorities were wrong more often when participants could see earlier choices than when they could not.
- **Table 1, laboratory** (p. 4279). Correct group majorities: 89.5% independent against 80.0% with visible counts (Wilcoxon signed-rank, n = 8 sessions, p = 0.014). Individual accuracy rose from 71.2% to 74.0% (Mann-Whitney, n = 192, p = 0.040). Social information hurt on 13 questions and helped on 4; 7 easy ones were right in every group.
- **Table 2, online** (p. 4280). 15-person groups: correct majorities 91.5% against 82.0% (Mann-Whitney, n = 50 groups, p = 0.001); individual accuracy 70.5% against 71.6% (p = 0.409). 100-person groups: correct majorities 94.3% against 92.1%, not significant (n = 50, p = 0.823); individual accuracy 68.6% against 74.7% (p < 0.001 as printed, 0.000).
- In 100-person groups every group was right on the easier questions in both conditions; differences appeared only on the harder ones, where independent groups did better on 6 questions and influenced groups on 3 (pp. 4280-4281). So the online majority loss is clear in small groups and, in large groups, confined to hard questions.
- This happened even though using social information made each individual vote more accurate.
- For easy tasks, early mistakes were eventually corrected in long enough sequences.
- For difficult tasks, a wrong majority, once formed, stayed wrong to the end of the sequence.

## Replication and critique
No retraction (OpenAlex). This is the strongest recent experimental support for the claim, from a team separate from [[lorenz-2011-social-influence-wisdom]]. It also explains the opposing results: [[becker-2017-network-dynamics-wisdom]] and [[navajas-2018-debates]] collected independent first judgments before any influence, and found gains. The mechanism is the information cascade of [[bikhchandani-1992-informational-cascades]]. One of the authors has also published on cascades that self-correct, [[van-de-rijt-2019-self-correcting]], so task difficulty is a known moderator within this literature. Arnout van de Rijt is an author here and of that paper, of [[van-de-rijt-2014-success-breeds-success]], of [[bol-2018-matthew-effect-funding]] and, with Frey, of [[stein-2023-realtime-user-ratings]] (OpenAlex author lists of all five, opened on 2026-12-27). The five notes carry one group label and count as one independent unit.

## What it changes in the map
Pins the damage on sequence and visibility, not on influence as such. Independent first judgments protect the crowd; public running tallies on hard questions do not.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[wisdom-of-crowds]]`; claims: `[[crowd-wisdom-needs-independence]]`, `[[exchange-after-first-estimates-helps]]`; frontier: `[[frontier-collective-intelligence-and-forecasting]]`, `[[hypothesis-blind-first-forecast-gain]]`, `[[hypothesis-exchange-helps-mean-hurts-vote]]`, `[[review]]`; methods: `[[forecasting]]`; other notes: `[[almaatouq-2022-initial-estimates]]`, `[[becker-2017-network-dynamics-wisdom]]`, `[[becker-2021-crowd-classification]]`, `[[da-2020-harnessing-wisdom-crowds]]`, `[[farrell-2011-social-influence-letter]]`, `[[kontalexi-2026-mean-vs-median]]`, `[[markou-2025-fda-voting-protocols]]`, `[[stein-2023-realtime-user-ratings]]`.
