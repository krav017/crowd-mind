---
id: evidence-literacy
type: note
title: "Evidence literacy: how to judge a crowd-psychology study"
status: verified
author_agent: modeler
reviewer_agent: skeptic
last_checked: 2026-12-26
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

The nudge claim shows the pattern. [[mertens-2021-effectiveness-of-nudging]] pooled more than 200 studies and reported d = 0.45. After correction for publication bias, [[maier-2022-nudging-publication-bias]] gets d = 0.04. [[szaszi-2022-no-large-consistent-nudge-effects]] gets values from -0.01 to 0.08. See [[nudges-reliably-change-behaviour]], graded contested.

Three cautions.

- Correction models rest on assumptions. The claim file says so.
- Two reanalyses of one dataset are one line of evidence, not two.
- The best check is a set of studies with no selection at all. For nudges that set exists, and it shows a small effect above zero.

The same sequence ran for ego depletion. [[hagger-2010-ego-depletion-meta-analysis]] pooled 83 published studies and found d = 0.62. [[carter-2015-depletion-meta-analysis]] applied bias-sensitive tests and found little evidence of a real effect. Two preregistered multi-lab projects then found effects near zero.

## 4. Replication failures

One study, however famous, is a single draw. [[osc-2015-reproducibility]] reran 100 psychology studies. 97% of the originals had reported significant results. 36% of the replications did. Replication effect sizes were about half the originals.

Read a failed replication with care.

- **Is it close and powered?** A direct replication uses the original materials. A small one says little.
- **Is the failure specific?** In [[klein-2014-many-labs]], 10 of 13 effects replicated in the same samples while two priming effects failed. That points at the effects, not at careless replicators. See [[behavioural-priming]].
- **Who ran the successes?** The priming claim file reports that successful replications came from teams that included an original author.
- **Has an originator or main populariser changed position?** That is an admission against interest. See [[carney-2016-power-poses-position]], by the first author of the original study, and [[kahneman-2017-priming-comment]], by the populariser of priming, who ran none of the studies.

A failed replication does not always mean zero. [[dang-2021-ego-depletion-multilab]] found d = 0.10 in 12 labs. That is a small after-effect. It is not the popular claim.

## 5. Contagion versus homophily

This is the central identification problem in crowd research. Friends behave alike. There are three explanations.

1. Influence: one changed the other.
2. Homophily: similar people chose each other. See [[homophily]].
3. Shared context: both face the same surroundings.

[[shalizi-2011-homophily-contagion]] shows that observational network data cannot in general separate the first two. [[cohen-cole-2008-implausible-network-effects]] used the contested method to find "spread" of height and acne. [[aral-2009-influence-homophily]] found that naive methods overstated peer influence by 300% to 700% in one large network. Some influence remained after matching, so the result is a shrinkage and not a null.

What separates them: random assignment of exposure, random assignment of peers, or an outside shock that hits one person and not the friend. Without one of these, read "spreads through networks" as "clusters in networks". More detail is in [[networks]].

## 6. Ecological validity

Ask whether the lab task resembles the crowd you care about.

- **Stakes.** The cascade experiments are small-stakes tasks with a known right answer ([[informational-cascades]]).
- **Behaviour.** Support for reinforcement in [[complex-contagion]] comes mostly from cheap acts such as sharing a hashtag. The claim is about costly ones.
- **Measure.** Studies in [[emotional-contagion-through-feeds]] count emotional words in posts. None measures felt emotion.
- **Duration.** The ego depletion tests cover short tasks in sequence. Long real-world strain was not tested.
- **Population and platform.** One platform and one algorithm is one setting, as the file for [[weak-ties-carry-novel-opportunities]] notes of its only causal test.

## 7. How the grades map onto the hierarchy

| grade | what it needs | typical evidence base |
|---|---|---|
| `solid` | two verified, independent sources, one a replication, meta-analysis or large preregistered study | levels 1 to 3, agreeing |
| `contested` | real evidence on both sides, or one famous study | levels 4 to 6, or level 1 to 3 results that disagree |
| `dead` | the popular form failed replication, was refuted by archives, or has no trace | levels 7 and 8 on one side, levels 1 to 3 against |
| `hypothesis` | plausible, mostly post-2020, untested | no direct test yet; must name one |

Four points follow.

- Independence means different first authors or labs and different data. Two papers on one cohort count once.
- A grade attaches to the claim as worded. The file for [[loss-aversion]] grades the direction only: a loss moves choices more than an equal gain. It never graded "twice as much". Narrow wording did not protect it: on 2026-12-20 the direction fell from solid to contested. A split can still leave halves with different grades. [[forecasting-accuracy-differences-persist]] is solid. The wider claim it was split from, [[forecasting-skill-is-real-and-trainable]], is contested.
- Meeting the count rule does not make a claim solid. Three independent teams support the direction in [[loss-aversion]], and two of them ran meta-analyses. The claim is contested because real evidence now sits on both sides. [[zeif-2022-loss-aversion-small-losses]] balanced the task in five studies and found no asymmetry for small amounts. A 2025 re-analysis of the larger pooled dataset, the one in [[brown-2024-loss-aversion-meta-analysis]], put the coefficient near 1.07 where gains and losses were equal in size and unordered. Both tests come from one lab, which is one reason the grade is not lower. The 2025 paper has no note of its own; its abstract is recorded in [[walasek-2024-loss-aversion-meta]].
- Large samples do not lift a grade alone. [[complex-contagion]] cites a field experiment with about 4 million people and stays contested, because no replication or preregistration exists.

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

