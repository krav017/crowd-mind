---
id: crowd-wisdom-needs-independence
type: claim
claim: Crowd averages are accurate only when individual errors are independent; social influence can shrink the edge
grade: contested
supporting: [galton-1907-vox-populi, lorenz-2011-social-influence-wisdom, frey-2021-sequential-wisdom, simoiu-2019-wisdom-at-scale, becker-2021-crowd-classification]
opposing: [becker-2017-network-dynamics-wisdom, jayles-2017-social-information, navajas-2018-debates, farrell-2011-social-influence-letter, becker-2021-crowd-classification]
status: verified
author_agent: skeptic
reviewer_agent: librarian
last_checked: 2026-12-26
librarian_countersign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read; four changed passages and two list entries. Simoiu paragraph against the simoiu-2019 note (Method; Key findings): 1,000 questions, 50 domains, about 510,000 answers, 1,707 people, four arms, control crowd rank 66 numerical and 60 categorical (Table 3), consensus below control in all four cells and significantly in three, no rebound under consensus, the two other displays not significantly different, absolute error 0.19 against 0.22 not reconciled by the paper, conference paper, no preregistration stated: all match. Becker 2021 sentences against the becker-2021 note: preregistered vote-only experiment, 60 trials of 20, wrong-start groups lost 6.3 points and right-start groups gained 9.3 (preprint pp. 15-16), the mean-against-vote point rests on a reanalysis of three data sets with thresholds set after the fact, same lab as the 2017 paper: match. The count sentence (three teams for the harm side, one of them for a single display) follows from the Lorenz, Frey and Simoiu paragraphs. Lists: 9 slugs exist, all verified true (galton-1907 reads draft pending the g-k signatures). becker-2021 on both lists is fair: wrong starts got worse and right starts got better. Units: supporting 5, opposing 4; no supporting note is a replication, meta-analysis or large preregistered study. Grade contested follows. History rows for solid and contested on 2026-12-13 present. wording_check offline cross: 0 prose hits.", verdict: pass}
grade_history:
  - {date: 2026-12-13, grade: solid, reason: "seed grade from the build brief"}
  - {date: 2026-12-13, grade: contested, reason: "The word 'only' is contradicted by three independent experimental teams that found social influence improved crowd accuracy. The second half is supported under sequential or centralised influence. Lorenz 2011 has no replication."}
review:
  date: 2026-12-13
  by: skeptic
  note: "Mechanical update by the author: the grade beside the link to exchange-after-first-estimates-helps changed from solid to contested after that claim's downgrade, and one sentence narrowed to match. This claim's own grade is unchanged. A librarian must re-sign before status returns to verified."
countersign: {by: librarian, date: 2026-12-13, result: verified, note: "Opened all seven supporting and opposing notes plus becker-2019, da-2020, almaatouq-2020 and almaatouq-2022 cited in the body. Statements and numbers (787 guesses, 1,207 and 1,198 lb; 144; N = 5,180; 35% and 31%; 18% lower group error) match the notes. Three independent labs report gains and two unrelated teams report harm, so real evidence on both sides: contested follows the rule. Farrell 2011 is correctly described as a letter."}
skeptic_fix_r6c:
  date: 2026-12-20
  agent: skeptic
  trigger: "Theorist T-B2 pass corrected frey-2021 twins in frontier/hypothesis-blind-first-forecast-gain.md and frontier/hypothesis-exchange-helps-mean-hurts-vote.md. This claim stated the Frey result without its size limits."
  opened:
    - "library/frontier-2020s/frey-2021-sequential-wisdom.md: Method (lab, 192 people, 8 sessions, groups of 10 to 14, pp. 4277-4278; online, groups of 15 and 100, 25 per size per condition, pp. 4279-4280); Key findings (Table 1, p. 4279: 89.5% against 80.0%, Wilcoxon n = 8, p = 0.014; individual 71.2% to 74.0%, p = 0.040. Table 2, p. 4280: groups of 15, 91.5% against 82.0%, p = 0.001; groups of 100, 94.3% against 92.1%, p = 0.823; differences only on harder questions, 6 against 3, pp. 4280-4281; wrong majorities on hard tasks persisted)."
    - "galton-1907, lorenz-2011, becker-2017, jayles-2017, navajas-2018, farrell-2011, becker-2019, da-2020, almaatouq-2020 and almaatouq-2022 notes: body numbers and descriptions re-read and matched (787 guesses, 1,207 and 1,198 lb; 144; decentralised against centralised; France and Japan; N = 5,180, four group answers; letter; 1,120, 35% and 31%; randomized, blind forecasts gave a better consensus; 18% lower group error; 2,885 in four data sets)."
  changes:
    - "Support paragraph, frey-2021 sentence. Old: majorities wrong more often with earlier votes visible; on hard tasks the wrong majority stayed wrong. New: same, plus the gap by setting: significant in the lab (89.5% against 80.0%, Table 1, p. 4279) and in online groups of 15 (91.5% against 82.0%, Table 2, p. 4280); in groups of 100 94.3% against 92.1%, p = 0.823, and only on harder questions, 6 against 3 (pp. 4280-4281); individual accuracy up with social information in the lab and in groups of 100, no significant change in groups of 15 (frey note, Key findings, Tables 1 and 2)."
  grade_effect: "none. contested stands: 'only' is still contradicted by three labs, and the harm half now reads narrower, since the Frey majority loss fades in groups of 100 outside hard questions."
  wording_check: "7-token script check of the body and this block against OpenAlex abstracts (re-fetched 2026-12-20) of every cited note, with PubMed abstracts for ehret-2022 (PMID 36138223) and mercier-2022 (PMID 34620497); 0 shared runs of 7 tokens. No abstract was served for navajas-2018 (OpenAlex, Crossref, Semantic Scholar) or galton-1907 (OpenAlex); not checked against those two. None of the 23 records is marked retracted."
  status_change: "verified to draft; reviewer_agent cleared; last_checked 2026-12-13 to 2026-12-20, for a librarian countersign."
countersign_r6c:
  date: 2026-12-20
  agent: librarian
  opened:
    - "frey-2021-sequential-wisdom note, read in full (verified, reviewer skeptic, last_checked 2026-12-20)."
    - "galton-1907, lorenz-2011, becker-2017, jayles-2017, navajas-2018, farrell-2011, becker-2019, da-2020, almaatouq-2020 and almaatouq-2022 notes, at the lines that carry the body's numbers and descriptions."
    - "OpenAlex records for all eleven cited DOIs (HTTP 200, 2026-12-20). Abstracts served for nine; navajas-2018 from its arXiv record 1703.00045 (export.arxiv.org API, HTTP 200); galton-1907 has no abstract anywhere checked. None is marked retracted."
  checked:
    - "Frey sentence against the note's Key findings: lab, 89.5% against 80.0% (Table 1, p. 4279); online groups of 15, 91.5% against 82.0% (Table 2, p. 4280); groups of 100, 94.3% against 92.1%, p = 0.823; every 100-person group right on the easier items, with independent groups ahead on 6 hard items and influenced groups on 3 (pp. 4280-4281); individual accuracy 71.2% to 74.0%, p = 0.040 (lab), 68.6% to 74.7% (groups of 100), 70.5% to 71.6%, p = 0.409 (groups of 15). Each figure, test and locator matches. Direction checked: the note lists the independent condition first, so 'rose' and 'did not change significantly' are right."
    - "Frey independence: the note carries no group, and its two authors share no name with lorenz-2011, galton-1907, da-2020 or the Becker papers, so 'a separate team' holds."
    - "Other body numbers match their notes: 787 guesses, 1,207 lb against 1,198 lb (galton-1907); 144 (lorenz-2011); decentralised gains and centralised losses (becker-2017); France and Japan (jayles-2017); N = 5,180 and four group answers (navajas-2018); a letter on diversity against accuracy (farrell-2011, evidence_type critique); 1,120, 35% and 31% (becker-2019); randomized field test, blind forecasts giving a better consensus (da-2020); 18% lower group error (almaatouq-2020); 2,885 in four data sets (almaatouq-2022)."
    - "Grade contested is justified. 'Only when independent' is contradicted by becker-2017 and becker-2019 (one lab, centola-lab), jayles-2017 and navajas-2018: three independent units. The harm half has frey-2021 and da-2020 from unrelated teams but no replication, meta-analysis or large preregistered study, and the Frey majority loss now reads as small-group or hard-item only. Real evidence on both sides, so not solid and not dead."
    - "Lists: all seven supporting and opposing notes are verified true with status verified."
    - "7-token check of the whole file against the abstracts above, plus the ehret-2022 and mercier-2022 PubMed abstracts: 0 shared runs."
    - "Frontmatter loads under a strict loader with no duplicate keys."
  verdict: "signed; status verified"
skeptic_fix_p8:
  date: 2026-12-20
  agent: skeptic
  triage:
  - 'absence-triage-T1: X0151 (L-B downstream, Simoiu)'
  - 'absence-triage-T1: X0085 (L-B downstream, Becker 2021)'
  - 'work/fix-theorist-1-handoffs.md: Becker 2017 line'
  opened:
  - 'library/bench/simoiu-2019-wisdom-at-scale.md and library/frontier-2020s/becker-2021-crowd-classification.md, read in full (both verified: true, status verified).'
  - 'ledger/claims/exchange-after-first-estimates-helps.md, Limits and counter-evidence: its becker-2021 passage read for agreement.'
  - 'https://api.openalex.org/works/doi:10.1609/hcomp.v7i1.5271 (200): abstract rebuilt; 1,000 questions, 50 domains, over 500,000 responses, social influence lowering crowd performance in some instances; is_retracted false.'
  - 'https://api.openalex.org/works/doi:10.1287/mnsc.2021.4127 (200): abstract rebuilt; majority vote share grows whatever its accuracy; votes-only data and a reanalysis of three earlier data sets; is_retracted false.'
  changes:
  - 'Support: one paragraph added on simoiu-2019 (sample, four arms, Table 3 ranks, the consensus display result, the unreconciled absolute-error figures).'
  - 'Counter-evidence, Becker 2017 sentence: the becker-2021 limit added (6.3 and 9.3 points in the vote-only experiment; the mean-against-vote split rests on a same-team reanalysis).'
  - 'Summary sentence and new-search paragraph: counts of teams on the harm side updated from two to three, one for a single display.'
  lists: 'simoiu-2019-wisdom-at-scale added to supporting. becker-2021-crowd-classification added to supporting and to opposing: wrong-start groups got worse with influence, right-start groups got better. It is centola-lab, one unit with becker-2017.'
  grade_effect: none; contested stands. The harm half gains a third primary study and still has no replication, meta-analysis or large preregistered study; "only" is still contradicted by three labs.
  twins: 'python3 tools/twins.py --slug simoiu-2019-wisdom-at-scale and --slug becker-2021-crowd-classification: copies in map/5-judgment-uncertainty/vigilance-wisdom/wisdom-of-crowds.md, the frontier collective-intelligence files and ledger/claims/exchange-after-first-estimates-helps.md agree on the figures used here.'
  status_change: verified to draft; reviewer_agent cleared; needs the librarian countersign.
---
## Why this grade

The claim has two halves. The first is too strong. The second holds under stated conditions.

Support. [[galton-1907-vox-populi]] is the origin: 787 separate guesses, median 1,207 lb against a true 1,198 lb. It is one contest and an illustration, not a test. [[lorenz-2011-social-influence-wisdom]] had 144 people revise estimates after seeing others. Diversity fell and collective error did not improve. No replication of it was found. [[frey-2021-sequential-wisdom]], a separate team, showed that when people vote in sequence with earlier votes visible, majorities are wrong more often. The gap was significant in the lab, 89.5% of group majorities right without visible counts against 80.0% with them (frey note, Key findings, Table 1, p. 4279), and in online groups of 15, 91.5% against 82.0% (Table 2, p. 4280). In online groups of 100 it was 94.3% against 92.1%, not significant (p = 0.823, same table), and it appeared only on harder questions: every group was right on the easier ones, and on the harder ones independent groups did better on 6 questions and influenced groups on 3 (Key findings, pp. 4280-4281). On hard tasks the wrong majority stayed wrong. Individual accuracy, by contrast, rose with social information in the lab (71.2% to 74.0%, p = 0.040) and in groups of 100 (68.6% to 74.7%), and did not change significantly in groups of 15 (70.5% to 71.6%, p = 0.409) (Key findings, Tables 1 and 2).

[[simoiu-2019-wisdom-at-scale]], a third unrelated team, is the largest test in the library: 1,000 questions in 50 domains and about 510,000 answers from 1,707 people, each randomly assigned to answer blind or to see one of three displays of earlier answers (simoiu note, Method, pp. 173 to 176). Blind, the crowd answer ranked at the 66th percentile of individual answers on numerical questions and the 60th on categorical ones (Key findings, Table 3, p. 177). A running consensus lowered the crowd's rank in all four cells of that table, significantly in three, and questions that started badly under it did not recover (Key findings, p. 178). Showing the last three answers, or the three most confident, made no significant difference. So one display out of three hurt and two did no harm. The same table prints a lower absolute error on numerical questions under the consensus display, 0.19 against 0.22, which the paper does not reconcile with the fall in rank. It is a conference paper and states no preregistration.

Counter-evidence. Three teams found influence helping. [[becker-2017-network-dynamics-wisdom]] found group estimates improved after exchange in decentralised networks and worsened in centralised ones. A later paper by the same first author marks a limit: [[becker-2021-crowd-classification]]. In its preregistered vote-only experiment, 60 trials of 20 people, groups whose first majority was wrong lost 6.3 points of accuracy and groups that started right gained 9.3 (becker-2021 note, Key findings, preprint pp. 15-16). So exchange tends to enlarge whichever side leads at the start. The further point, that a vote can worsen while the mean estimate improves, rests on a reanalysis by the same team of three earlier data sets, the 2017 one among them, with vote thresholds set after the fact (note, Replication and critique). Same lab as the 2017 paper; not independent of it. [[jayles-2017-social-information]], in France and Japan, found social information improved collective accuracy. [[navajas-2018-debates]], N = 5,180, found the average of four discussed group answers beat the average of thousands of individual first answers. [[farrell-2011-social-influence-letter]] argues that Lorenz's data show less diversity, not less accuracy. It is a letter, not a study.

These results fit one rule. Influence helps when it follows an independent first judgment and is spread evenly. It hurts when early movers or a few central voices dominate. Independence still matters in Navajas, one level up: the groups stayed independent of each other.

So "only when errors are independent" is contradicted by experiments from three labs. "Social influence can shrink the edge" is supported by three teams in the first paragraphs above, one of them for a single display only. Real evidence on both sides is contested. The claim as worded should not be cited as fact.

Boundary: all these tasks have known numeric or factual answers. Opinion questions may behave differently.

New search, 2026-12-13. The benefit side, for averaged peer information, meets the solid rule; the separate narrow claim also covers small-group discussion and is contested (see below). [[becker-2019-wisdom-partisan-crowds]] is preregistered, has 1,120 people and repeats its own design; the error of the group mean fell 35% and 31%. Unrelated labs agree. The harm side does not meet the rule. [[da-2020-harnessing-wisdom-crowds]] adds a randomized field experiment in which forecasts made without sight of others gave a more accurate consensus. With [[frey-2021-sequential-wisdom]] that makes two unrelated teams for "exposure before the first answer hurts the aggregate", and [[simoiu-2019-wisdom-at-scale]] adds a third for one display. None is a replication, a meta-analysis or a large preregistered study, so that half stays contested. The rewording suggested below should not include "centralised influence lowers accuracy". [[almaatouq-2020-adaptive-networks]] found that networks which rewire toward accurate members had 18% lower group error than fixed ones. [[almaatouq-2022-initial-estimates]] found that the effect of network shape depends on how first estimates are distributed. The claim as worded still fails on "only". The grade stays contested.

Narrow version: [[exchange-after-first-estimates-helps]], `contested` since its 2026-12-13 re-check (the discussion route rests on one study).

## What would change the grade

Up to solid, for a reworded claim: "Sequential or centralised social influence lowers crowd accuracy; evenly spread influence after independent first judgments does not."
- A preregistered multi-lab study that crosses influence structure (none, decentralised, centralised, sequential) with task difficulty.
- A direct replication of Lorenz 2011 with a larger sample.
- A meta-analysis of crowd error before and after social exchange.

Down to dead, for the claim as worded: a meta-analysis showing that exchange after independent first estimates improves crowd accuracy in most designs.
