---
id: asch-1956-minority-of-one
type: source-note
title: "Studies of independence and conformity: I. A minority of one against a unanimous majority"
authors: ["Asch, Solomon E."]
year: 1956
venue: "Psychological Monographs: General and Applied, 70(9), 1-70"
doi_or_url: 10.1037/h0093718
verified: true
verified_via: https://api.crossref.org/works/10.1037/h0093718
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: C
evidence_type: primary-study
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-30
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'absence-triage-T1 Appendix A'
  opened:
  - 'No page: link-only change; each DOI in the sentence was matched to the doi_or_url field of the linked note.'
  changed:
  - 'Appendix A (absence-triage-T1): study named by DOI now linked to its note; no fact changed.'
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; link-only change: each DOI in the old sentence equals the doi_or_url of the note now linked; every number in the sentence is the same before and after; wording_check offline: 0 prose hits, 0 quote-rule hits. Linked: franzen-2023-asch-replication, perrin-1981-asch-child-of-time, friend-1990-asch-misinterpretation.", verdict: pass}
redteam_fix_r2: {date: 2026-12-30, changed: "Replication and critique: lalancette-1990 (second failed replication) and mori-2010 added; the dissenter result now worded as Asch's own, with the held study that did not find it"}
skeptic_redteam_r2: {date: 2026-12-30, checked: "the two added bullets and the dissenter sentence against the lalancette-1990 and mori-2010 notes: no conformity with more ambiguous stimuli; 104 students, women yes, men no, unanimity almost no difference; the ledger claim conformity-under-ambiguity-and-unanimity says the same", verdict: pass}
---
## Thesis
A lone person facing a unanimous group that gives an obviously wrong answer is under real pressure. Some people give in on some trials. Most answers stay correct. Asch framed the work as a study of independence as much as of yielding.

## Method
Laboratory experiment. Small groups of male college students judged which of three lines matched a standard line. All but one member were instructed confederates. On set critical trials the confederates all gave the same wrong answer, and the real participant answered near the end. A control condition judged alone. Participants were interviewed afterwards. The Crossref and OpenAlex records carry no abstract, and the monograph itself was not opened. The description here rests on the bibliographic record and a secondary summary (https://en.wikipedia.org/wiki/Asch_conformity_experiments), which gives the 1956 sample as 123 male students from three universities.

## Key findings
- Every finding below comes from the secondary summary, which mixes Asch's 1951, 1955 and 1956 reports. None was read in the monograph.
- Participants went with the wrong majority on about one-third of critical trials. Exact figures from the monograph are not verified.
- Alone, people almost never erred on the same lines.
- Individual differences were large. Some never yielded, a few yielded nearly always.
- One ally who gave the correct answer cut yielding sharply.
- Interviews showed several routes to yielding: doubting one's eyes, doubting one's judgment, or knowingly going along to avoid standing out.

## Replication and critique
- No retraction (OpenAlex is_retracted: false).
- The basic effect replicates. [[bond-1996-culture-conformity]] pooled 133 Asch-type studies. [[franzen-2023-asch-replication]] ran a replication with N = 210 and found a 33% error rate, falling to 25% when correct answers were paid.
- Failed replication: [[perrin-1981-asch-child-of-time]] repeated the procedure with British students and saw compliance on 1 of 396 critical trials. Asch-level yielding returned in samples where defying the majority was costly, such as youths on probation facing probation officers. The effect depends on time, place and stakes.
- A second failed replication is held. [[lalancette-1990-asch-fails-again]] made the stimuli more ambiguous, which should raise yielding, and saw no conformity.
- [[mori-2010-asch-without-confederates]] used sincere majorities in place of confederates (104 Japanese students). Women in the minority conformed and men did not. Whether the majority was unanimous made almost no difference, which contradicts Asch's result on the lone ally.
- [[friend-1990-asch-misinterpretation]] reviewed 99 textbook accounts and found that they overstate conformity and understate independence, increasingly over time.
- Limits: students, a trivial task, strangers, public answers. Bond and Smith report that conformity in US studies fell after the 1950s.

## What it changes in the map
It is the anchor for public compliance under unanimous pressure. It does not show that people are sheep. The correct reading is mixed: a minority of answers bend and most hold. That one dissenter breaks most of the effect is Asch's own result, known here from the secondary summary; the one held study without confederates did not find it.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[minority-influence-and-conversion]]`, `[[normative-conformity]]`; claims: `[[asch-minority-yields-to-wrong-majority]]`, `[[conformity-under-ambiguity-and-unanimity]]`; other notes: `[[bond-1996-culture-conformity]]`, `[[friend-1990-asch-misinterpretation]]`, `[[sherif-1936-social-norms]]`.

Normative conformity (public compliance). Unanimity and the lone dissenter. Informational versus normative influence. Pluralistic ignorance. Textbook myths about conformity (ledger claim).
