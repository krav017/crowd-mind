---
id: evidence-literacy
type: note
title: "Evidence literacy: how to judge a crowd-psychology study"
status: verified
author_agent: modeler
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "Kahneman was called an originator of the priming findings; the claim file and source note call him the populariser, so the sentence now says so"
    - "all stated grades and numbers traced to the linked claim, card or source note; no other change"
modeler_fix_p8:
  date: 2026-12-20
  agent: modeler
  location: "section 7, the points after the grade table"
  why: "The example said the claim loss-aversion is solid for direction only. The ledger lowered that claim from solid to contested on 2026-12-20 (ledger/changelog.md, last row; ledger/claims/loss-aversion.md, grade_history and Why this grade)."
  changes:
    - "The wording example is rewritten from the claim file as it stands: the file grades direction only, never the size, and the direction is now contested."
    - "The sentence that a split often gives one solid half and one dead half had no ledger example behind it. It now names a split the ledger records: forecasting-accuracy-differences-persist (solid) and forecasting-skill-is-real-and-trainable (contested)."
    - "One point added: meeting the count rule for solid is not enough when real evidence sits on both sides. Three points became four."
  numbers: "Three teams, two meta-analyses, five balanced studies and the coefficient of about 1.07 are read from ledger/claims/loss-aversion.md, Why this grade. The 2025 re-analysis has no library note; the sentence says so and points to the note that records its abstract."
  grades_checked: "Every line in methods/ that states a grade beside a linked card or claim was compared with that file's grade field by script (50 lines in six guides). Only this line was stale."
  status_change: "verified to draft; reviewer_agent cleared pending a new review"
skeptic_recheck_p8: {date: 2026-12-26, checked: "git diff ebc3b01: section 7, 'Three points' to 'Four points' (four bullets counted), the rewritten grade-wording bullet and the new count-rule bullet. Each sentence compared with the source notes and with abstracts re-fetched today, not only with the claim file. loss-aversion claim: grade contested, grade_history row of 2026-12-20 solid to contested, scope direction only. Split example: forecasting-accuracy-differences-persist is solid and its grade_history names forecasting-skill-is-real-and-trainable (contested) as the claim it was split from. Three teams, two meta-analyses: brown-2024 (607 estimates, 150 articles; OpenAlex abstract 10.1257/jel.20221698), walasek-2024 (interval above 1) and mrkva-2020 (five samples; OpenAlex abstract 10.1002/jcpy.1156), three different author teams. zeif-2022: five studies with symmetric, randomly ordered items, no loss aversion for small amounts (OpenAlex abstract 10.1017/s193029750000930x). 2025 re-analysis: abstract re-opened at https://ideas.repec.org/a/eee/joepsy/v107y2025ics0167487025000133.html (200): Brown dataset, symmetric and unordered items, about 1.07, not significantly above 1.0. One lab: zeif-2022 independence_group yechiam-lab and the walasek-2024 note. No note of its own: no library note carries doi 10.1016/j.joep.2025.102801 as its doi_or_url; the walasek-2024 note records the abstract. Grade labels: validate.py reports no mislabelled link. wording_check --offline --cross --paths: 0 prose hits. Fixed in place: 'the largest pooled dataset' had no opened page behind the superlative (the Brown abstract says large-scale; the walasek-2024 note calls Brown the larger meta-analysis); now 'the larger pooled dataset, the one in [[brown-2024-loss-aversion-meta-analysis]]', which is what the RePEc abstract and the walasek-2024 note state. No number, grade or direction changed. The linked claims loss-aversion and forecasting-skill-is-real-and-trainable are status draft (librarian countersign owed).", verdict: minor}
r6_p8: {date: 2026-12-27, changed: "Section 3: the Mertens average is given after the publisher correction with the earlier figure beside it, the Maier interval and the original authors own bias checks and reply are added, the one-dataset caution names its two held cases (the two letters on the Mertens data; the re-analysis and the 2026 preprint in the nonviolent-campaigns claim, conditional as that claim states it), and the two multi-lab depletion projects are given with their sizes, their ten shared authors and the length of their first tasks. Section 4: the reproducibility figure carries the dispute its note records, the power-pose admission carries the second author's 2018 defence, and a new paragraph states that a multi-lab null bounds only the manipulation tested, with the 2025 long-task result, its limits and the new narrower claim. Section 5: the sensitivity analysis that answers the height and acne test is added, and a new passage reports the four held assigned-roommate studies on the worked case with two cautions from their notes. Section 6: the costly-act test of reinforcement is named, the measure line is scoped to the four supporting studies and carries the held test of word counts and a feed trial that asked people how they felt while they read, the duration line is rewritten from the 2025 note with a dated search for field tests, and the weak-ties line is scoped to jobs. Section 7: independence now covers shared authors and same-file re-runs, the loss-aversion point follows the claim on team overlap and carries the reply recorded in the zeif-2022 note, and the complex-contagion point gives the claim's own reasons. No grade label changed. status verified to draft; reviewer_agent cleared"}
skeptic_r6_p8: {date: 2026-12-27, checked: "git diff e38ced7 read line by line and the whole file re-read. Every changed or added sentence compared with the note or claim it rests on, as they stand today: the three nudge notes and the nudge claim (0.43 with 0.45 before the correction, 0.04 with 0.00 to 0.14, -0.01 to 0.08, 0.31 and 0.08, the reply); the nonviolent-campaigns claim and its two re-analysis notes (one line if the preprint used the same files); the seven depletion notes and both depletion claims (0.04 in 23 labs, 0.06 in 36, ten shared authors, first tasks under ten minutes by the 2025 paper, 0.35 with 0.25 to 0.45 in 14 samples, five registered, one team, no outside repeat, no supply measured, grades dead and contested); osc-2015, carney-2016, cuddy-2018 and carney-2010 (second author); vanderweele-2011 and cohen-cole-2008; the four roommate notes and the network-contagion claim (104, 214 and 1,641 students, signs, about seven months, the matched assignment and P = 0.048, closeness); aral-2017, kross-2019, piccardi-2025 and the claims on feeds, complex contagion and weak ties; zeif-2022 and the loss-aversion claim (three separate teams, pools not compared, reply at 1.25 to 1.45). Opened afresh today: OpenAlex abstracts for the 2025 depletion paper, the 36-lab project, the sensitivity analysis, the running study, the emotion-word study, the 2023 reply on stake size, the happiness roommate study and the 2016 comment on the reproducibility project; PubMed abstracts for the two roommate weight studies from 2011 and 2019; full texts through NCBI for the Maier letter (Table 1), the 2020 roommate study and the 2013 roommate study. All match. The author copy of the 2025 depletion paper did not load today (timeout, then 503), so its page 2 line and Table 2 interval rest on the note, the abstract (0.31 to 0.35, 14 samples, 2,078 people) and the librarian and skeptic checks of earlier today. Leads: all 9 lines of r6-leads and all 17 of r6-o3-leads for this file are cured; the optional lead on lines 40 to 42 is rightly declined (the held roommate assignments are matched or abstract-only, so none is a clean rung example). The round 1 audit holds no failed unit for this file. Grade words: 11 labelled links compared with the grade fields today, all equal; validate.py reports no mislabelled link. Absence and thinness lines tried by grep over library, map, ledger/claims, cases and frontier: four roommate notes and no fifth; no field test of long strain among 11 hits for depletion, self-control, willpower, decision fatigue and parole; one held test of the emotion-word measure; one randomized test of jobs among the weak-tie notes; no note with the 2025 re-analysis or the 2023 reply as its own record; all eight supporting notes of complex-contagion typed primary-study. Ruling asked by the owner on section 7, point 1: the sentence on same-file re-runs follows the DECISIONS rows of 2026-12-13 (stricter test) and 2026-12-27 (batch N3 watch items). The 12 solid claims and cards were listed by script with their replication-typed notes (seven notes): each brought new data, none is a same-file re-run, so the sentence and the grades agree. Four places: carryback at 3 screened (44 candidates, 16 inline), Replication and critique of every cited note read, sibling claims read. No held study contradicts a sentence of the guide. Fixed in place, wording only: the measure bullet said the four supporting studies read emotion from the text of posts, but the YouTube study scored videos and comments, so it now says from text as the claim does; the same bullet and the r6_p8 record counted one feed trial that asked about feeling, while the claim file holds other trials with mood or well-being measures, so both now speak of a trial that asked people how they felt while they read. Advisories, no change: the behaviour bullet names the costly-act test that went against reinforcement and not the held seeding trial of a costly farm technique that fits it indirectly (covered by the word mostly); the 2016 rebuttal recorded in the carter-2015 note and the reply recorded in the hagger-2016 note are not carried. wording_check --offline --cross --paths: 0 prose hits, 0 long quotes.", verdict: minor}
---
# Evidence literacy: how to judge a crowd-psychology study

This guide tells you how much weight one study can carry, and how this repository turns that weight into a grade. Every example comes from the ledger.

## 1. The design hierarchy

Ask first: what kind of study is this? Designs differ in how many rival explanations they remove. The list runs from strongest to weakest.

1. **Preregistered multi-lab replication.** Many labs run one protocol that was fixed before the data came in. Selective reporting has little room. Example: [[hagger-2016-ego-depletion-rrr]] ran one protocol in 23 labs with 2,141 participants and found d = 0.04. See [[ego-depletion]].
2. **Meta-analysis with bias correction.** It pools many studies and then models which results went missing. Example: [[maier-2022-nudging-publication-bias]]. A meta-analysis without correction ranks lower. It inherits the bias of the published record.
3. **Field experiment.** Random assignment in a real setting, with real stakes. Example: [[dellavigna-2022-rcts-to-scale]] covers all 126 trials of two US nudge units.
4. **Natural experiment.** Chance or policy assigns the treatment, not the researcher. Example: [[coviello-2014-detecting-emotional-contagion]] used rain as an outside shock to the tone of posts.
5. **Lab experiment.** Random assignment, tight control, an artificial task. Example: [[anderson-1997-cascades-laboratory]], a paid urn-guessing task behind [[informational-cascades]]. Strong on cause, weak on realism.
6. **Observational study.** No assignment. Example: [[christakis-2007-spread-obesity]] followed 12,067 people for 32 years. Large and long is not the same as causal.
7. **Case study.** One event, one group. Example: [[haney-1973-simulated-prison]], the origin of [[stanford-prison-experiment-roles-create-cruelty]], graded dead. A case can raise a question. It cannot settle one.
8. **Armchair.** Argument with no data. Examples: the theory paper [[granovetter-1973-weak-ties]], and the crowd theory behind [[the-group-mind]], graded dead. Useful as a source of ideas only.

Rank sets a starting weight, not a verdict. Adjust it with the sections below.

## 2. Effect size versus significance

A significant result says the data are unlikely if the true effect is zero. It says nothing about size, and size is what an intervention needs.

- Read the estimate and its interval, not the p-value. In [[network-contagion-of-obesity-and-happiness]] the headline is a 57% higher chance of obesity. The 95% interval runs from 6 to 123. The lower end is near zero.
- A result at the edge of significance is fragile. The first author of the power-pose study later listed the flexible choices behind it, including reporting the smaller of two p-values, .05 against .052 ([[carney-2016-power-poses-position]], in [[power-posing]]).
- Compare sizes across designs. Academic nudge papers averaged 8.7 percentage points. The complete set of trials from two nudge units averaged 1.4 ([[dellavigna-2022-rcts-to-scale]]). Both are "significant". Only one is a planning number.

## 3. Publication bias and what correction does

Journals favour positive results. Authors drop analyses that fail. The published record then overstates the truth, and an average of that record overstates it too.

The nudge claim shows the pattern. [[mertens-2021-effectiveness-of-nudging]] pooled more than 200 studies and reports d = 0.43 (0.45 before a publisher correction in 2022). After correction for publication bias, [[maier-2022-nudging-publication-bias]] gets d = 0.04, with an interval from 0.00 to 0.14. [[szaszi-2022-no-large-consistent-nudge-effects]] gets values from -0.01 to 0.08. The original authors' own checks give 0.31 if the bias is moderate and 0.08 if it is severe, and their reply agrees that the bias is a problem. See [[nudges-reliably-change-behaviour]], graded contested.

Three cautions.

- Correction models rest on assumptions. The claim file says so.
- Two reanalyses of one dataset are one line of evidence, not two. The two letters above both use the Mertens data. The ledger reads [[nonviolent-campaigns-succeed-more-often]] (contested) the same way. One peer-reviewed re-analysis ran the files behind the original team's 2011 book ([[dworschak-2023-civil-resistance-streetlight]]). A 2026 preprint re-runs the same book, and its abstract names no dataset ([[crabtree-2026-peaceful-resistance-evidence]]). If it used those files too, the claim file counts the two as one line.
- The best check is a set of studies with no selection at all. For nudges that set exists, and it shows a small effect above zero.

The same sequence ran for ego depletion. [[hagger-2010-ego-depletion-meta-analysis]] pooled 83 published studies and found d = 0.62. [[carter-2015-depletion-meta-analysis]] applied bias-sensitive tests and found little evidence of a real effect. Two preregistered multi-lab projects then found effects near zero: d = 0.04 in 23 labs ([[hagger-2016-ego-depletion-rrr]]) and d = 0.06 in 36 labs ([[vohs-2021-ego-depletion-multisite]]). The two share ten authors, so the ledger counts them as one unit. By the account of a later paper, most first tasks in these projects ran under ten minutes ([[dang-2025-revisiting-ego-depletion]]). Section 4 gives that paper's result with a longer task.

## 4. Replication failures

One study, however famous, is a single draw. [[osc-2015-reproducibility]] reran 100 psychology studies. 97% of the originals had reported significant results. 36% of the replications did. Replication effect sizes were about half the originals. The 36% is what this project measured. It is not an agreed replication rate for psychology: the osc-2015 note records a published critique of the project's statistics and the team's reply.

Read a failed replication with care.

- **Is it close and powered?** A direct replication uses the original materials. A small one says little.
- **Is the failure specific?** In [[klein-2014-many-labs]], 10 of 13 effects replicated in the same samples while two priming effects failed. That points at the effects, not at careless replicators. See [[behavioural-priming]].
- **Who ran the successes?** The priming claim file reports that successful replications came from teams that included an original author.
- **Has an originator or main populariser changed position?** That is an admission against interest. See [[carney-2016-power-poses-position]], by the first author of the original study, and [[kahneman-2017-priming-comment]], by the populariser of priming, who ran none of the studies. One author's change of mind is not the whole team's. The second author of the power-pose study published a defence in 2018 ([[cuddy-2018-postural-feedback-p-curve]]; only its title was opened).

A failed replication does not always mean zero. [[dang-2021-ego-depletion-multilab]] found d = 0.10 in 12 labs. That is a small after-effect. It is not the popular claim.

A multi-lab null bounds the effect for the manipulation that was tested. It does not bound a stronger one. The first author of that 12-lab study later led a test with a hard first task of 30 to 40 minutes. Against an equally long easy task it found d = 0.35 (95% interval 0.25 to 0.45) in 14 samples ([[dang-2025-revisiting-ego-depletion]]). Read it with its limits. Five of the 14 samples were preregistered. It comes from one team, and its note records no repeat by an outside team (searched there on 2026-12-27: the titles of the 8 works OpenAlex lists as citing it). It measured no supply of self-control. So the ledger keeps [[ego-depletion]] dead, since that claim includes a supply that runs down. The behavioural half now has its own claim, [[mental-effort-lowers-later-self-control]], graded contested.

## 5. Contagion versus homophily

This is the central identification problem in crowd research. Friends behave alike. There are three explanations.

1. Influence: one changed the other.
2. Homophily: similar people chose each other. See [[homophily]].
3. Shared context: both face the same surroundings.

[[shalizi-2011-homophily-contagion]] shows that observational network data cannot in general separate the first two. [[cohen-cole-2008-implausible-network-effects]] used the contested method to find "spread" of height and acne. That test shows the method can mislead. It does not show that each result from the method is false: an independent sensitivity analysis found the height and acne results easy to explain by confounding and the obesity estimate harder to explain that way ([[vanderweele-2011-sensitivity-contagion]]). [[aral-2009-influence-homophily]] found that naive methods overstated peer influence by 300% to 700% in one large network. Some influence remained after matching, so the result is a shrinkage and not a null.

What separates them: random assignment of exposure, random assignment of peers, or an outside shock that hits one person and not the friend. Without one of these, read "spreads through networks" as "clusters in networks". More detail is in [[networks]].

Assignment of peers has been run on this guide's worked case, [[network-contagion-of-obesity-and-happiness]] (contested). The library holds four studies of roommates assigned by a college.

- Weight, three studies, and the signs disagree. A heavier roommate went with more gain among 104 students at one US university ([[van-woerden-2020-roommate-bmi]]). It went with less gain among women at another ([[yakusheva-2011-freshman-15-peer-effects]], read as an abstract only, no number), and a weak negative link appeared among 214 men at a college in Kolkata ([[frijters-2019-roommate-health-outcomes]]; its abstract reports no significant effect on weight gain).
- Happiness, one study. A roommate's happiness score did not predict the student's own score about seven months later, among 1,641 students ([[eisenberg-2013-roommate-mental-health-contagion]]).

So the better design did not settle the case. Roommates are not chosen friends, and the claim file keeps the grade at contested. Two cautions come from the same notes.

- Ask how the tie was assigned. In the first study above, students who named no roommate were matched, in principle, on a short survey of habits. Roommates were more alike in race or ethnicity than floormates (P = 0.048).
- Selection can return inside an assigned tie. In the happiness study, roommates who started with similar mental health were more likely to grow close.

## 6. Ecological validity

Ask whether the lab task resembles the crowd you care about.

- **Stakes.** The cascade experiments are small-stakes tasks with a known right answer ([[informational-cascades]]).
- **Behaviour.** Support for reinforcement in [[complex-contagion]] comes mostly from cheap acts such as sharing a hashtag. The claim is about costly ones. On one costly, repeated act, running, the link with the number of running friends disappeared once structural diversity was controlled ([[aral-2017-exercise-contagion]]).
- **Measure.** The four supporting studies in [[emotional-contagion-through-feeds]] read emotion from text. None measures felt emotion. The one held test of that measure found that emotion words in Facebook posts did not track how people said they felt ([[kross-2019-counting-emotion-words]]). A later feed trial in the claim file did ask people how they felt while they read ([[piccardi-2025-feed-reranking]]). It changed the share of hostile political posts, not emotional tone alone, so the file counts it on neither side.
- **Duration.** By the account of a later paper, most first tasks in the three earlier multi-lab ego depletion projects ran under ten minutes. One team's study used 30 to 40 minutes ([[dang-2025-revisiting-ego-depletion]]). All of these are laboratory or online tasks. No held source tests long real-world strain (searched: `library/` on 2026-12-27 for depletion, self-control, willpower and decision fatigue).
- **Population and platform.** One platform and one algorithm is one setting, as the file for [[weak-ties-carry-novel-opportunities]] notes of its only causal test of jobs, a set of experiments on LinkedIn.

## 7. How the grades map onto the hierarchy

| grade | what it needs | typical evidence base |
|---|---|---|
| `solid` | two verified, independent sources, one a replication, meta-analysis or large preregistered study | levels 1 to 3, agreeing |
| `contested` | real evidence on both sides, or one famous study | levels 4 to 6, or level 1 to 3 results that disagree |
| `dead` | the popular form failed replication, was refuted by archives, or has no trace | levels 7 and 8 on one side, levels 1 to 3 against |
| `hypothesis` | plausible, mostly post-2020, untested | no direct test yet; must name one |

Four points follow.

- Independence means different first authors or labs and different data. Two papers on one cohort count once. So do two projects with different first authors and many shared authors: the 23-lab and 36-lab ego depletion projects share ten authors and are one unit in [[ego-depletion]]. A re-run of the original team's files tests how robust a result is. It brings no new data, so under the stricter reading (different lab, different data) it is not a second source, even where its note is typed `replication`.
- A grade attaches to the claim as worded. The file for [[loss-aversion]] grades the direction only: a loss moves choices more than an equal gain. It never graded "twice as much". Narrow wording did not protect it: on 2026-12-20 the direction fell from solid to contested. A split can still leave halves with different grades. [[forecasting-accuracy-differences-persist]] is solid. The wider claim it was split from, [[forecasting-skill-is-real-and-trainable]], is contested.
- Meeting the count rule does not make a claim solid. Three separate teams support the direction in [[loss-aversion]], and two of them ran meta-analyses. The claim file adds that the abstracts opened do not say how far the two pools share studies. The claim is contested because real evidence now sits on both sides. [[zeif-2022-loss-aversion-small-losses]] balanced the task in five studies and found no asymmetry for small amounts. A 2025 re-analysis of the larger pooled dataset, the one in [[brown-2024-loss-aversion-meta-analysis]], put the coefficient near 1.07 where gains and losses were equal in size and unordered. Both tests come from one lab, which is one reason the grade is not lower. The 2025 paper has no note of its own; its abstract is recorded in [[walasek-2024-loss-aversion-meta]]. The small-stakes result is itself disputed. The zeif-2022 note records a published reply that found coefficients of 1.25 to 1.45 at small and at high stakes. The reply has no note of its own either.
- Large samples do not lift a grade alone. [[complex-contagion]] cites a field experiment with about 4 million people and stays contested. That paper states no preregistration and does not replicate the 2010 design. The claim file finds no replication, meta-analysis or large preregistered study for the claim.

## 8. Ten-item checklist for auditing a claim

1. **Wording.** State the claim in one sentence. Mark the strong words: "reliably", "most", "alone", "causes".
2. **Design.** Place each supporting study on the hierarchy in section 1.
3. **Assignment.** Was exposure randomized? If not, list what else differs between groups.
4. **Size.** Find the effect size and interval. Is the lower bound of practical interest?
5. **Preregistration.** Was the analysis fixed in advance? If not, count the choices the authors had.
6. **Selection.** Could failed studies be missing? Look for a bias-corrected synthesis or an unselected set of trials.
7. **Replication.** Search for direct replications, failures, critiques and retractions. Note who ran each.
8. **Independence.** Group sources by team and dataset. Count groups, not papers.
9. **Rivals.** Name the two strongest rival explanations. For network claims, homophily and shared context come first.
10. **Transfer.** List the gaps between the study setting and your crowd: stakes, cost of the act, measure, duration, platform. Then assign the grade and write what would change it.

