---
id: katsagounos-2021-superforecasting-reality-check
type: source-note
title: "Superforecasting reality check: Evidence from a small pool of experts and expedited identification"
authors: ["Katsagounos, Ilias", "Thomakos, Dimitrios D.", "Litsiou, Konstantia", "Nikolopoulos, Konstantinos I."]
year: 2021
venue: "European Journal of Operational Research, 289(1), 107-117"
doi_or_url: 10.1016/j.ejor.2020.06.042
verified: true
verified_via: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A%2210.1016%2Fj.ejor.2020.06.042%22&format=json&resultType=core
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: replication
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-30
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched; metadata, numbers and wording compared with the opened abstract"
    - "added to Replication and critique: the replication label is conceptual, not direct"
    - "2026-12-13: sample, question counts and confirmed-forecaster counts added from the full text (PMC7333631); replication type kept as conceptual"
redteam_r7:
  verdict: fail
  date: '2026-12-20'
  reviewer: skeptic
  opened:
  - 'https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A%2210.1016%2Fj.ejor.2020.06.042%22&format=json&resultType=core (200): title, four authors, EJOR 289(1) 107-117, PMC7333631; abstract read.'
  - 'https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7333631 (200, 120,192 bytes): full text read, sections 3, 4.1, 4.3 and 5.'
  - 'https://api.openalex.org/works/doi:10.1016/j.ejor.2020.06.042 (200) and https://api.crossref.org/works/10.1016/j.ejor.2020.06.042 (200): is_retracted false; no update-to or relation; updates filter empty; 28 citing works, none a reply.'
  reasons:
  - 'Key findings, second bullet: ''A 20-minute training session was associated with more superforecasters being identified. The authors call this evidence preliminary.'' The full text the note cites says otherwise (section 4.3, Fig. 3 and the text after it): each group had the same number of superforecasters, one; group B, with the extra training, had more top forecasters in the 10% bin (9 against 7) and the 25% bin (24 against 14), but the authors state these differences are not statistically significant, for all four metrics, and conclude that extra training need not yield more top forecasters. Only the stochastic-dominance tests on the whole score distribution favour group B, and section 5 says the RQ2 evidence was sufficient only for the whole distribution. The bullet repeats the abstract''s framing against the body of the paper. Fix: state the equal superforecaster count, the non-significant bin differences and the distribution-level result, each at its section.'
  - 'Copied wording. Method: ''The abstract reports a starting pool of 314 experts and an identification phase of 9 months.'' It shares the 9-word run ''pool of 314 experts and an identification phase of'' with the abstract. Fix: rewrite in own words.'
  - 'Twins that repeat the training reading and need the same fix: library/bench/chang-2016-forecasting-training.md line 46 (''reports a positive training signal from a different team, labelled preliminary''); map/5-judgment-uncertainty/forecasting-mimesis/forecasting-and-calibration.md line 61; ledger/claims/forecasting-skill-is-real-and-trainable.md line 14 (grade_history reason).'
  checked: '195 of 314 fully engaged (64%), 86 and 109 by group, 14 questions (6 and 8), Brier scoring, 2 confirmed in the top 2% and 8, 16 and 38 in the 5%, 10% and 25% bands, more than 5,000 participants and 260 superforecasters: all match the full text. No preregistration found.'
  not_changed: Body not edited.
librarian_fix_r7:
  date: '2026-12-20'
  agent: librarian
  opened:
  - 'https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7333631 (200, 120,192 bytes): full text re-read, section 4.3 with Fig. 3 to Fig. 5, and section 5.'
  - 'https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A%2210.1016%2Fj.ejor.2020.06.042%22&format=json&resultType=core (200): abstract re-read.'
  changed:
  - location: Key findings, second bullet
    old_gist: 'Extra 20-minute training was associated with more superforecasters; the authors call it preliminary.'
    new_gist: 'Abstract framing named, then corrected from the full text: 1 superforecaster per group; more top forecasters in group B at the 10% band (9 vs 7) and 25% band (24 vs 14), not significant on all four metrics (section 4.3, Fig. 3); only whole-distribution stochastic-dominance tests favour group B (section 4.3, Fig. 5); section 5 calls the training analysis inconclusive.'
  - location: Method, second sentence
    old_gist: 'Starting pool of 314 experts and 9-month identification phase, worded with a 9-word run from the abstract.'
    new_gist: 'Same facts reworded: 314 experts signed up; the stage that picked out top forecasters ran 9 months.'
  - location: Method, third sentence, and Key findings, second bullet (opening)
    old_gist: 'Some participants received about 20 minutes of extra training; group sizes 86 and 109.'
    new_gist: 'Confirmed in the full text and added: random allocation to two arms from an equal split (section 3); 14 geopolitical questions (section 3.1); no preregistration stated; uneven attrition, 86 and 109 (section 3, Fig. 3 caption), against 89 for group A in the section 4.3 text, recorded as an inconsistency.'
  - location: What it changes in the map, last sentence
    old_gist: 'Trainability has a preliminary outside confirmation.'
    new_gist: 'Trainability has no outside confirmation at the level of top-forecaster counts; only a whole-distribution shift. Made stale by the Key findings fix.'
  - location: Replication and critique, fourth sentence
    old_gist: 'Not checked whether questions and scoring match the original tournament.'
    new_gist: 'Section 3.1 says the questions were written to match the original difficulty; no item-level comparison made.'
  run_check: 'Whole body (frontmatter excluded) against the Europe PMC abstract and against the PMC7333631 full text, both re-fetched 2026-12-20, lowercase word tokens: no shared run of 6 or more words.'
skeptic_fix_r7:
  date: '2026-12-20'
  agent: skeptic
  verdict: minor
  second_key_needed: librarian
  status_note: 'Status kept draft: the skeptic edited the body, so a second key from another agent is needed before verified (two-key rule; recheck brief 2026-12-20).'
  scope: librarian_fix_r7 (Key findings training bullet, Method, What it changes, Replication and critique) and the whole note
  opened:
  - 'https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7333631 (200, 120,192 bytes): Table 1, Table 2, sections 3, 3.1, 4.3 with Fig. 3 to Fig. 5, and 5 read.'
  checked:
  - 'librarian_fix_r7 holds: random allocation to two groups (section 3); 195 of 314 engaged, 86 and 109 (section 3, Fig. 3 caption) against 89 in the section 4.3 text; 14 questions of similar difficulty (section 3.1); 40 against 60 minutes of training (Table 2); 1 superforecaster per group, 9 against 7 and 24 against 14, not significant on all four metrics (section 4.3, Fig. 3); stochastic dominance for group B (Fig. 5); RQ2 evidence sufficient only for the whole distribution (end of section 4.3); section 5 calls the training analysis inconclusive.'
  - 'Twins agree: chang-2016 and mellers-2014 Replication and critique; card Best counter-evidence; exam Q99; ledger forecasting-skill-is-real-and-trainable (not edited).'
  - 'Copied-run check, body against the abstract and the full text, after the edits: no shared run of 7 words, and none of 6.'
  - 'Strict YAML loader: no duplicate keys.'
  changed:
  - location: Key findings, training bullet, sentence 2
    old: Section 3 states that the experts were randomly allocated, from an equal split, to two arms
    new: Section 3 states that the experts were randomly allocated to two arms, and section 4.3 says the initial split was equal
    why: The equal initial split is stated in section 4.3, not section 3.
  - location: Key findings, training bullet, near the end
    old: The only result favouring group B is a set of bootstrap stochastic-dominance tests on the whole score distribution (section 4.3, Fig. 5).
    new: A boxplot shows a slightly better median score in group B, with no test reported (section 4.3, Fig. 4). The only tested result favouring group B is a set of bootstrap stochastic-dominance tests on the whole score distribution (section 4.3, Fig. 5).
    why: Fig. 4 and the bin counts also favour group B descriptively; only the dominance tests are a tested result. Section 4.3 calls the Fig. 4 difference preliminary evidence of slightly better overall performance.
second_key_r7:
  date: '2026-12-20'
  agent: librarian
  verdict: pass
  scope: skeptic_fix_r7 (two edits in the Key findings training bullet)
  opened:
  - 'https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7333631 (200, 120,192 bytes): section headings mapped to positions; sections 3 and 4.3 re-read in full.'
  checked:
  - 'Edit 1, locator: the random allocation of experts to groups A and B sits in section 3 (Methodology); the phrase on the equal initial split sits in the first paragraph of section 4.3. The new locators are right.'
  - 'Edit 2, Fig. 4: section 4.3 says the sAvg_mean median of group B is slightly lower, so better, than that of group A (-0.437 against -0.252), as is the whole boxplot, and calls this preliminary evidence of slightly better overall performance. No test is attached to the boxplot; the only test results reported for the arms are the non-significant bin counts and the bootstrap stochastic-dominance tests (Fig. 5). "Only tested result" and "no test reported" are accurate.'
  - 'Copied-run check, body (frontmatter and quoted spans excluded) against the full text, lowercase letter-and-digit tokens: no shared run of 6 or more words.'
  status_change: 'draft to verified, reviewer_agent skeptic: the skeptic recheck passed and this is the second key from another agent.'
librarian_wording_p8: {date: 2026-12-20, runs: 2, change: "reworded runs shared with the source text; no fact changed"}
redteam_fix_r1: {date: 2026-12-26, changed: "The line that called this the single outside test now names the second outside test held in the library, with its figures and its stated limits on independence, written from that note; dependents line regenerated."}
skeptic_redteam_fix_r1: {date: 2026-12-27, checked: "Full fresh review; git diff ebc3b01 read line by line. Crossref and OpenAlex: EJOR 289(1) 107-117, four authors, not retracted, 28 citing titles, none a reply. Full text opened (PMC7333631, NCBI efetch): 314 and 195; 86 and 109 against 89 in section 4.3; 14 questions as 6 and 8; 40 minutes of training plus 20; 1 superforecaster per group; 9 against 7 and 24 against 14, not significant on four metrics; Fig. 4 medians; dominance tests; section 5 inconclusive; 2, 8, 16 and 38 confirmed. Himmelstein 2021 opened at Cambridge: 0.29 to 0.41 (Table 2, 326 forecasters) and 0.49 to 0.66 (Table 8, 547 forecasters). Library grep for superforecast: 12 notes, only these two are outside tests. Citing works of hauenstein-2024 (4) screened: none bears on this study. Type replication kept as conceptual. Dependents line compared with grep. No shared run of 7 words with either full text.", verdict: pass}
redteam_fix_r2: {date: 2026-12-30, changed: "Replication and critique: the second outside test of training held in the library, which favours training, is named with its figures and limits from the benjamin-2023 note, and the first project's training studies are linked; the map line on trainability is scoped to this study and names both tests"}
skeptic_redteam_r2: {date: 2026-12-30, checked: "benjamin-2023 note, Method, Key findings (section 5.5) and critique: one session of about 30 minutes, reading control, d = 0.56, no group sizes or test statistic, 29 authors, one shared with mellers-2014, same competition as himmelstein-2021; chang-2016 and mellers-2014 notes for the first project. The claim forecasting-skill-is-real-and-trainable counts the same two outside tests and stays contested", verdict: pass}
---
## Thesis
The superforecaster result should hold in ordinary organisations, with few experts and little time, or it has little practical use. This study tests that and reports that it holds.

## Method
A forecasting experiment run by a team outside the original project. Per the abstract, 314 experts signed up at the start, and the stage used to pick out top forecasters ran for 9 months. Participants were randomly split into two training arms, one of which received about 20 minutes of extra training (section 3). There were 14 geopolitical questions, written by the authors to be of similar difficulty to the original tournament's (section 3.1). No preregistration is stated in the full text. Record opened on OpenAlex, which dates online publication to July 2020; abstract read on Europe PMC.

## Key findings
- Consistently accurate forecasters could be identified in a small pool and in a short period.
- Training. Section 3 states that the experts were randomly allocated to two arms, and section 4.3 says the initial split was equal: group A got the standard training, and group B also got about 20 minutes of extra training. The arms then lost members unevenly. Section 3 and the Fig. 3 caption count the fully engaged forecasters as 86 (A) and 109 (B); the text of section 4.3 gives group A as 89, an internal inconsistency in the paper. The abstract reads this as preliminary evidence that the extra training raised the number of superforecasters found. The full text does not support that reading. Section 4.3 and Fig. 3: each group produced the same number of superforecasters, 1. Group B had more top forecasters in the 10% band (9 against 7) and the 25% band (24 against 14), but the authors state that these gaps are not statistically significant, on all four of their scoring metrics, and conclude that extra training did not necessarily yield more top forecasters. A boxplot shows a slightly better median score in group B, with no test reported (section 4.3, Fig. 4). The only tested result favouring group B is a set of bootstrap stochastic-dominance tests on the whole score distribution (section 4.3, Fig. 5). The end of section 4.3 says the training evidence was sufficient only at that whole-distribution level, and section 5 calls the training analysis inconclusive.
- The abstract gives no accuracy scores.
- Added by the skeptic from the full text (PMC7333631, opened at https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7333631 on 2026-12-13): 195 of the 314 registered experts stayed fully engaged. There were 14 questions, 6 to identify top forecasters and 8 to confirm them, scored with Brier scores. 2 forecasters were confirmed in the top 2% band. 8, 16 and 38 were confirmed in the top 5%, 10% and 25% bands. No significance test of persistence was found in the text and no preregistration is stated. The elite result rests on 2 people; the 25% band is the broader evidence that early rank carried over.
- The abstract describes the original project as having more than 5,000 participants and 260 superforecasters.

## Replication and critique
No retraction (OpenAlex). This is one of two outside tests of the superforecasting result held in the library. The other, [[himmelstein-2021-forecasting-forecaster-accuracy]], used a later tournament with new forecasters and new questions. It found that accuracy on the first half of a season's questions predicted accuracy on the second half: correlations of 0.29 to 0.41 in its first season and 0.49 to 0.66 in its second. That note limits its own independence: its second author worked on the original project and the funder is the same. It tests persistence across all forecasters and does not single out a top 2% band, which is the test run here (searched: library grep for superforecast, 2026-12-26, 12 notes; the other ten are the original project's own papers and books, a critique of its analysis, or studies of other questions). Limits: one study, a small pool, 9 months, and no accuracy numbers in the abstract. The authors say they wrote their questions to match the difficulty of the original tournament's (section 3.1); no item-level comparison with [[mellers-2015-superforecasters]] was made here. The training result is weaker than the identification result and faces the critique in [[hauenstein-2024-teams-training]]. On training the library holds a second test from outside the first project, and it favours training. [[benjamin-2023-hybrid-forecasting]] assigned users at random to one session of about 30 minutes or to a reading control, and trained users were more accurate afterwards (d = 0.56; arXiv full text, section 5.5). That result fills one paragraph, with no group sizes, no test statistic and no preregistration stated. It comes from the tournament that the Himmelstein study uses, and one of its 29 authors is also an author of [[mellers-2014-forecasting-tournament]], so the same limits on independence apply. The first project's own training studies are [[mellers-2014-forecasting-tournament]] and [[chang-2016-forecasting-training]] (searched: library grep for notes that hold both forecast and train, 2026-12-30). Added by the skeptic: the replication label is kept because an outside team ran a new test of the same hypothesis. It is a conceptual replication in a different setting, not a direct one, and the abstract shows no accuracy scores. A search of works citing [[hauenstein-2024-teams-training]] on OpenAlex found no reply that bears on this study.

## What it changes in the map
It lets the claim rest on more than one lab. The existence of consistent forecasters now has an outside confirmation. This study does not confirm trainability: extra training produced no significant gain in the count of superforecasters or top forecasters, only a shift in the whole score distribution. The one other outside test held, [[benjamin-2023-hybrid-forecasting]], found a gain from a short session. Together the two do not settle the question.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[forecasting-and-calibration]]`; claims: `[[forecasting-accuracy-differences-persist]]`, `[[forecasting-skill-is-real-and-trainable]]`; frontier: `[[frontier-collective-intelligence-and-forecasting]]`, `[[review]]`; mind: `[[05-forecasting-protocol]]`; methods: `[[forecasting]]`; exams: `[[exam-evidence-and-dead-claims]]`; other notes: `[[chang-2016-forecasting-training]]`, `[[hauenstein-2024-teams-training]]`, `[[himmelstein-2021-forecasting-forecaster-accuracy]]`, `[[mellers-2014-forecasting-tournament]]`, `[[mellers-2015-superforecasters]]`, `[[tetlock-2015-superforecasting]]`.
