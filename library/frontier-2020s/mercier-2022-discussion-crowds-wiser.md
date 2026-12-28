---
id: mercier-2022-discussion-crowds-wiser
type: source-note
title: "Does discussion make crowds any wiser?"
authors: ["Mercier, Hugo", "Claidière, Nicolas"]
year: 2022
venue: "Cognition, 222, 104912"
doi_or_url: 10.1016/j.cognition.2021.104912
verified: true
verified_via: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=34620497&rettype=abstract&retmode=text
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "PubMed efetch re-opened (PMID 34620497; N = 1958, groups 22 to 212, mean 59; Cognition 222, May 2022, online 5 October 2021); Crossref record matches. HAL manuscript re-read: 11 cities, 2017, 33 groups of 20 to 208 (mean 58), 2 of 13 then all 13 groups with correct majorities, Elevators all six groups lower error (binomial p = 0.03), World Cup two up and two down, all but one of 10 factual groups moved more toward the truth (Table S3), ethical problems in ESM only, OSF doi 10.17605/OSF.IO/CFWV2. All match. The note's reading (partial aggregate gain, large rooms not small groups) is fair."
librarian_twin_r7: {date: 2026-12-27, changed: "Key findings: the manuscript itself prints both group-size ranges (PDF pp. 3, 4, 11, 19), and the note now says which one goes with N = 1,958; deps line regenerated"}
skeptic_twin_r7: {date: 2026-12-27, checked: "Manuscript PDF opened, pp. 3, 4, 11, 18 and 19: both ranges stand as the note says. Fixed in place: the Method prints 1,958 beside 20 to 208 as well, so the note now says that pairing it with 22 to 212 rests on arithmetic (33 times 59 is 1,947). wording_check offline: 0 prose hits", verdict: minor}
---
## Thesis
Open discussion in large groups does not destroy the wisdom of crowds on questions with a right answer. It improved individual answers on every problem type with a right answer, and it improved or left unchanged the answer reached by aggregating the group.

## Method
Field experiment at a French science fair in 2017, in 11 cities. Visitors sat in large groups. Each group got one problem: demonstrative (logic or arithmetic puzzles, such as the bat-and-ball item), factual (numeric estimates taken from [[navajas-2018-debates]]: goals in a World Cup, elevators in the Empire State Building), or ethical. Each person answered alone, then reflected silently, then the room discussed freely. Answers were collected at each stage. For factual problems the aggregate was the group mean; for demonstrative problems it was the majority answer. Data are public on OSF (doi 10.17605/OSF.IO/CFWV2). No preregistration is mentioned in the text read.

Sources opened: PubMed record above (abstract; PMID 34620497; issue May 2022, online 5 October 2021). Crossref record at https://api.crossref.org/works/10.1016/j.cognition.2021.104912. Full text read in the author manuscript on HAL, https://hal.science/hal-03447665v1/file/Does%20discussion%20make%20crowds%20any%20wiser%20-%20Main.pdf

## Key findings
From the abstract: N = 1,958, in groups of 22 to 212 (mean 59). The HAL manuscript carries both ranges: its abstract and introduction give 1,958 people in 33 groups of 22 to 212 (mean 59), while its Method says 20 to 208 (mean 58) and its conclusion 20 to 208 (re-opened 2026-12-27, PDF pp. 3, 4, 11 and 19). It does not explain the difference. Each range is printed beside the same 1,958 people in 33 groups. The total fits the mean of 59 better (33 times 59 is 1,947; 33 times 58 is 1,914), so this note pairs 1,958 with 22 to 212. The published full text was not read.
- Demonstrative problems: discussion improved individual answers and the majority answer. In the results text, 2 of 13 groups had a correct majority after silent reflection and 13 of 13 after discussion.
- Factual problems (results text, Figure 2): on Elevators, the error of the group mean fell in all six groups (binomial test p = 0.03). On World Cup it did not: two groups improved and two got worse.
- The authors explain the split. On Elevators most people started too low and discussion moved the room toward the true value. On World Cup answers converged without moving toward the truth, so individual error fell and the error of the mean stayed.
- In nine of the ten factual groups, people moved more toward the correct answer than toward the group's starting average (ESM Table S3, as reported in the text).
- Ethical problems are reported only in the supplement; the authors draw no firm conclusion from them.

## Replication and critique
- No retraction (OpenAlex is_retracted false). No replication or direct critique found among 49 citing works in OpenAlex (searched 2026-12-13).
- Different team from [[navajas-2018-debates]] and from the Centola lab. The demonstrative part extends the authors' own earlier study.
- Aggregate evidence for numeric questions is thin: two questions, four to six groups each, one positive and one null.
- The one aggregate gain came where most people shared a downward bias. That is the route flagged in [[jayles-2017-social-information]] and named as a test in the claim: discussion correcting a shared bias rather than pooling independent errors.
- The discussion was in large rooms, not small groups, so it tests a different format from Navajas.

## What it changes in the map
For [[exchange-after-first-estimates-helps]]: an independent test of discussion after private first answers that measures the crowd mean. It shows a gain on one of two numeric questions and no loss on the other. That supports "discussion does not harm the aggregate" more firmly than "discussion usually improves it". It does not on its own meet the bar for a second independent confirmation of the small-group route.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[wisdom-of-crowds]]`; claims: `[[crowd-wisdom-needs-independence]]`, `[[exchange-after-first-estimates-helps]]`; frontier: `[[frontier-collective-intelligence-and-forecasting]]`, `[[hypothesis-blind-first-forecast-gain]]`, `[[hypothesis-exchange-helps-mean-hurts-vote]]`, `[[review]]`; mind: `[[00-identity]]`, `[[04-rival-explanations]]`, `[[05-forecasting-protocol]]`, `[[write-a-forecast]]`; methods: `[[forecasting]]`; exams: `[[exam-predict-and-forecast]]`; other notes: `[[navajas-2018-debates]]`.
