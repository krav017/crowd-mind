---
id: forecasting-skill-is-real-and-trainable
type: claim
claim: Some people forecast world events with consistent, trainable accuracy
grade: contested
supporting: [tetlock-2015-superforecasting, mellers-2014-forecasting-tournament, mellers-2015-superforecasters, chang-2016-forecasting-training, katsagounos-2021-superforecasting-reality-check, mandel-2014-strategic-intelligence-forecasts, benjamin-2023-hybrid-forecasting]
opposing: [hauenstein-2024-teams-training]
status: verified
author_agent: skeptic
reviewer_agent: librarian
last_checked: 2026-12-27
librarian_countersign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read; the body is unchanged. The phase 8 edit is in the frontmatter record ledger_edit_r7: the stored old wording of the Chang sentence and its why line, which carried a run copied from the Chang abstract, now hold pointers. Nothing new is stated, so nothing new needed a source. Body Chang sentence re-read against the chang-2016 note, Key findings (Brier accuracy better by 6 to 11% against control, four years): match. Lists: 7 slugs exist, all verified true (katsagounos-2021 reads draft pending the g-k signatures). Units: supporting 3, opposing 1. Grade contested unchanged; history rows for solid and contested on 2026-12-13 present. wording_check offline cross: one 7-token run left in the same record, in an opened line (the figure and the words that follow it in the Chang abstract). Fixed in place: that line reworded, same figure and meaning. Re-run after the fix: 0 prose hits.", verdict: minor}
grade_history:
  - {date: 2026-12-13, grade: solid, reason: "seed grade from the build brief"}
  - {date: 2026-12-13, grade: contested, reason: "The trainable half rests on one project. A 2024 reanalysis of that project's own data found the training and teaming effects reduced, removed or reversed, and no reply was found. The one outside replication calls its training result preliminary and its abstract shows no accuracy scores."}
skeptic_fix_r7:
  date: 2026-12-20
  trigger: "Red-team round 7 on katsagounos-2021: the file read the study as showing that a 20-minute training identified more superforecasters. The full text (PMC7333631) says otherwise."
  note_on_grade_history: "The 2026-12-13 contested reason is kept as dated. It overstated Katsagounos: 'calls its training result preliminary' implies a positive training result. The full text reports the same number of superforecasters (1) in each group and non-significant differences in the 10% and 25% bands; only the whole score distribution favoured the trained group (section 4.3, Fig. 3 to Fig. 5; section 5)."
  changes:
    - "Half two, last sentence: the Katsagounos training result restated at its sections: random allocation (section 3); 1 superforecaster per group, 9 against 7 in the 10% band and 24 against 14 in the 25% band, not significant on all four metrics (section 4.3, Fig. 3); the trained group's score distribution stochastically dominates (section 4.3, Fig. 5); RQ2 evidence sufficient only for the whole distribution (end of section 4)."
    - "2026-12-13 paragraph: 'No outside randomized training trial on resolved world-event questions was found' was wrong. Katsagounos allocated experts at random to two training arms on 14 geopolitical questions (section 3, section 3.1). Restated: one outside randomized trial exists, it is not preregistered, its arms lost members unevenly, and its headline count was null."
    - "What would change the grade, first bullet: note added that Katsagounos meets randomization but not preregistration and does not show the effect on the count it set out to test."
    - "Stale sentence on the narrower claim (full text not yet read) replaced: the full text was read and the narrow claim was split off."
  grade_effect: "none. Re-judged against the solid rule: the trainable half has one project (Chang 2016 and its parent studies), a reanalysis of that project's data that weakens it (Hauenstein 2024), and one outside randomized trial whose top-forecaster counts show no significant training effect and whose only tested positive result is distribution-level (section 4.3, Fig. 5), with an untested Fig. 4 median that also favours the trained arm, unregistered, on 195 completers. No replication, meta-analysis or large preregistered study supports training. Not dead: Chang 2016 and the Katsagounos distribution result are real evidence for. contested stands."
  checked: "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7333631 (200, 120,192 bytes) opened 2026-12-20; sections 3, 3.1, 4.3 and 5 read. The section 4.3 text gives group A as 89; section 3 and the Fig. 3 caption give 86. The file uses neither number for group A."
  status_change: "verified to draft; reviewer_agent cleared for librarian countersign"
ledger_edit_r7:
  date: '2026-12-20'
  agent: skeptic
  trigger: 'Librarian request on countersigning katsagounos-2021 (second_key_r7), and coordinator request on a copied run with the Chang abstract.'
  opened:
  - 'https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7333631 (200, 120,192 bytes): section 4.3 re-read. Fig. 4 text: the sAvg_mean median is slightly lower, so better, for group B (-0.437 against -0.252), the authors call it preliminary evidence, and no test is attached. Fig. 5: stochastic-dominance tests. End of section 4.3, the last subsection of section 4: RQ2 evidence sufficient only for the whole distribution.'
  - 'https://api.openalex.org/works/doi:10.1017/s1930297500004599 (200): Chang 2016 abstract rebuilt; Brier scores, with a gain of 6 to 11% against the control arm.'
  changes:
  - location: skeptic_fix_r7.grade_effect
    old: whose only positive result is distribution-level, unregistered, on 195 completers
    new: whose only tested positive result is distribution-level (section 4.3, Fig. 5), with an untested Fig. 4 median that also favours the trained arm, unregistered, on 195 completers
    why: Fig. 4 also favours the trained arm descriptively; only the dominance tests are a tested positive result. Matches the katsagounos note as countersigned.
  - location: Why this grade, half two, Katsagounos result
    old: The one result that favours training is that the trained arm's whole score distribution stochastically dominates the other's (section 4.3, Fig. 5).
    new: A boxplot shows a slightly better median score for the trained arm, with no test reported (section 4.3, Fig. 4). The one tested result that favours training is that the trained arm's whole score distribution stochastically dominates the other's (section 4.3, Fig. 5).
    why: Same.
  - location: Why this grade, half two, Chang sentence
    old: '(old wording removed 2026-12-26; see git history)'
    new: gave Brier scores 6 to 11% better than control
    why: 'The old text shared a 7-token run with the Chang abstract; the new text shares only the number phrase.'
  grade_effect: none; contested stands. No changelog row.
  run_check: 'Body against the Chang abstract and the Katsagounos full text, lower-case letter-and-digit tokens, after the edits: no shared run of 7 words.'
  status_note: Kept draft for the librarian countersign.
countersign_r7:
  date: '2026-12-20'
  agent: librarian
  verdict: pass
  opened:
  - 'https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7333631 (200, 120,192 bytes): Katsagounos full text; sections 3, 3.1, 4.1, 4.3 and 5 and the abstract read.'
  - 'https://api.openalex.org/works/doi:10.1016/j.ejor.2020.06.042 (200): Katsagounos record, is_retracted false.'
  - 'https://api.openalex.org/works/doi:10.1017/s1930297500004599 (200): Chang 2016 abstract rebuilt, is_retracted false.'
  checked:
  - 'ledger_edit_r7 grade_effect: section 4.3 gives the Fig. 4 sAvg_mean median as slightly lower (better) for group B, -0.437 against -0.252, called preliminary evidence, with no test attached; Fig. 5 reports the bootstrap stochastic-dominance tests; the last paragraph of section 4 says RQ2 evidence was sufficient only for the whole distribution. "Only tested positive result" plus "untested Fig. 4 median" is accurate.'
  - 'Half two, Katsagounos sentences: random allocation to two arms (section 3); 40 against 60 minutes of training, so 20 extra minutes (section 3.3, Table 2); 1 superforecaster per group, 9 against 7 (10% band) and 24 against 14 (25% band), not significant on all four metrics (section 4.3, Fig. 3). The abstract says 20 minutes of training can positively influence the number of superforecasters; the body does not support that, as the claim says. All match.'
  - 'Half two, Chang sentence: the abstract says under one hour of training improved Brier-score accuracy by 6 to 11% over control in a four-year series. "Gave Brier scores 6 to 11% better than control across 4 years" matches.'
  - 'Half one and the 2026-12-13 paragraph: 314 registered, 195 fully engaged (86 and 109), 14 questions, 2 confirmed in the 2% band and 38 in the 25% band (section 3, Table 1, section 4.1). No preregistration stated anywhere in the text. All match.'
  - 'Run check, body only, lower-case letter-and-digit tokens: no 7-word run with the Chang abstract or the Katsagounos full text. Frontmatter change records quote the old wording and the opened abstract, as in earlier rounds.'
  - 'Every supporting and opposing note is status verified on 2026-12-20: tetlock-2015-superforecasting, mellers-2014-forecasting-tournament, mellers-2015-superforecasters, chang-2016-forecasting-training, katsagounos-2021-superforecasting-reality-check, mandel-2014-strategic-intelligence-forecasts, hauenstein-2024-teams-training. Also linked in the body and verified: himmelstein-2021-forecasting-forecaster-accuracy, tetlock-2005-expert-political-judgment, and the claim forecasting-accuracy-differences-persist.'
  - 'Grade: contested stands. Under the solid rule the training half has one project, a weakening reanalysis and one unregistered outside trial with a null headline count.'
  status_change: 'draft to verified; reviewer_agent librarian (second key on the skeptic edits).'
skeptic_fix_p8:
  date: 2026-12-26
  agent: skeptic
  triage:
  - 'work/cross-triage-rest.md, item R5: lines 44 and 46, class reword (frontmatter record ledger_edit_r7)'
  opened:
  - 'This file, record ledger_edit_r7, third change entry. No source text was needed: the edit removes stored wording and states nothing new.'
  changes:
  - 'ledger_edit_r7, change entry for the Chang sentence: the old value held the copied wording and the why line repeated the copied run. Both now hold a pointer. The body is unchanged.'
  grade_effect: 'none; contested stands. No changelog row.'
  status_change: 'verified to draft; reviewer_agent cleared; needs the librarian countersign.'
carryback_p8: {date: 2026-12-27, added: [benjamin-2023-hybrid-forecasting, grossmann-2023-societal-change-forecasts], thin_lines_changed: 2}
librarian_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7; benjamin-2023 checked in the arXiv text 2412.10981, section 5.5: random assignment, about 30 minutes of training, d = 0.56, no group sizes; an author is also on mellers-2014. Units: 7 notes, 4 units, 1 against. Contested right. Fixed: the third point under Up to solid was already met by a held study for the persistence half and now says so; the grossmann line now carries the disputed 2026 code rerun, from its held note. wording_check --offline --cross: 0 prose hits.", verdict: minor}
---
## Why this grade

The claim has two halves. They do not stand equally.

Half one: some people are consistently accurate. [[mellers-2015-superforecasters]] reports that top forecasters kept their lead for 2 further years across hundreds of questions. That paper, [[mellers-2014-forecasting-tournament]], [[chang-2016-forecasting-training]] and [[tetlock-2015-superforecasting]] all come from one project, so they count as one source. Outside sources add to it; a third is described further down. [[katsagounos-2021-superforecasting-reality-check]] tested the idea with a pool of 314 experts over 9 months and reports support. [[mandel-2014-strategic-intelligence-forecasts]] scored 1,514 real intelligence forecasts and found good discrimination and calibration. Limits: the Katsagounos abstract gives no accuracy scores, and it is a conceptual replication, not a direct one. Mandel shows analysts as a group forecast well. It does not track the same person over time. In the original project the best forecasters were also moved into elite teams, so person and setting are confounded. The claim also says world events in general. In two tournaments on societal trends, with 86 and 120 teams, social scientists did on average no better than simple statistical rules ([[grossmann-2023-societal-change-forecasts]]). That speaks to the average expert team, not to the best people. A 2026 attempt to rerun that paper's code failed; its authors answer that the code runs when their instructions are followed ([[martinovici-2026-forecasting-collaborative-reproduction]]).

Half two: the skill is trainable. [[chang-2016-forecasting-training]] reports that a module under one hour gave Brier scores 6 to 11% better than control across 4 years. That is the same project again. [[hauenstein-2024-teams-training]] reanalysed the first 2 years of that data with item response models. With extraneous variables added as controls, the gains from training and teaming shrank, vanished or, in some models, flipped sign. I searched the works citing that reanalysis and found no reply from the original authors. Two randomized tests come from outside the original project team. The fuller one is Katsagounos. Its experts were assigned at random to the standard training or to the standard training plus a 20-minute session (section 3). Each arm produced 1 superforecaster. The trained arm had more forecasters in the 10% band (9 against 7) and the 25% band (24 against 14), but the authors find these gaps not significant on all four of their scores (section 4.3, Fig. 3). A boxplot shows a slightly better median score for the trained arm, with no test reported (section 4.3, Fig. 4). The one tested result that favours training is that the trained arm's whole score distribution stochastically dominates the other's (section 4.3, Fig. 5). The authors judge the training evidence sufficient only at that level (end of section 4). The abstract's framing, that training raised the number of superforecasters found, goes beyond the body.

The second favours training but fills one paragraph. In a 2019 tournament built by another team for the same funder, forecasters were assigned at random to one session of about 30 minutes or to reading popular articles on forecasting. The trained group was more accurate afterwards, d = 0.56 ([[benjamin-2023-hybrid-forecasting]], arXiv version 1, section 5.5, opened 2026-12-27). The passage gives no group sizes and no test statistic, and names no preregistration. One of its authors also wrote for the first project.

So half one is close to solid and half two is disputed. The claim as stated joins them. The lower grade stands.

[[tetlock-2005-expert-political-judgment]] carries no weight here. Only its record was opened.
New search, 2026-12-13. Half one gained an outside study with numbers. [[himmelstein-2021-forecasting-forecaster-accuracy]] followed forecasters in a later tournament: accuracy in the first half of the questions correlated with accuracy in the second half at 0.29 to 0.41 in one season and 0.49 to 0.66 in the next. The Katsagounos full text was read: 195 engaged experts, 14 questions, 2 forecasters confirmed in the top 2% band and 38 in the top 25% band. Half two gained nothing in that search. Katsagounos is one outside randomized training trial on geopolitical questions (section 3.1), but it is not preregistered, its arms lost members unevenly (86 and 109 of an equal split), and its count of top forecasters showed no significant training effect. No reply to the 2024 reanalysis was found. The 2019 training result above was missed then and added on 2026-12-27. The parent stays contested because it still joins the two halves.

Narrow version graded solid: [[forecasting-accuracy-differences-persist]]

## What would change the grade

Up to solid:
- A preregistered experiment by a team outside the original project that randomly assigns forecasters to training or control and scores accuracy on resolved questions. Katsagounos randomized but did not preregister, and its significant result is on the whole distribution only. The 2019 result randomized too, but it is one paragraph with no group sizes, and one author links it to the first project.
- A published reply to the 2024 reanalysis showing the training effect survives the added controls, checked by a third party.
- An outside study that follows the same forecasters across at least two periods and reports rank stability with numbers. [[himmelstein-2021-forecasting-forecaster-accuracy]] now does this inside each of two seasons, so this point is met for persistence and leaves training open.

The Katsagounos full text has been read, and the narrower claim, that some people forecast geopolitical questions more accurately than others over time, was split off as [[forecasting-accuracy-differences-persist]].

Down:
- A second independent reanalysis that removes the persistence result as well as the training result.
- Outside trials in which trained and untrained forecasters score the same.
