---
id: the-3-5-percent-rule
type: claim
claim: Any campaign that mobilizes 3.5% of the population in protest wins
grade: dead
supporting: [chenoweth-2011-why-civil-resistance-works, stephan-2008-why-civil-resistance-works, chenoweth-2019-physics-dissent]
opposing: [chenoweth-2020-three-point-five-rule, chenoweth-2020-future-nonviolent-resistance, anisin-2020-debunking-nonviolent-myths, lehoucq-2016-does-nonviolence-work]
status: verified
author_agent: skeptic
reviewer_agent: librarian
last_checked: 2026-12-27
grade_history:
  - {date: 2026-12-13, grade: contested, reason: "seed grade from the build brief"}
  - {date: 2026-12-13, grade: dead, reason: "the claim is a universal law; the rule's own author documents two campaigns above 3.5% that failed and calls it a tendency, and no independent test exists"}
  - {date: 2026-12-27, grade: dead, reason: "re-checked after the dworschak-2023, crabtree-2026 and chenoweth-2026 notes were added: none of the three tests or states a participation threshold, so the lists are unchanged; the two documented failures above 3.5% stand; the re-analysis reproduces the participation coefficient on the same data, which bears on the weaker statement that wide participation goes with success and not on a threshold; the up-to-contested test for the narrow form is untouched. Grade unchanged"}
carryback_p8: {date: 2026-12-27, added: [lehoucq-2016-does-nonviolence-work, kadivar-2018-unarmed-collective-violence], thin_lines_changed: 2}
librarian_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 read. The nine notes behind the text opened (three Chenoweth, stephan-2008, anisin, lehoucq, kadivar, onken) with their Replication and critique sections. Crabtree and Holbein abstract and the Chenoweth and Stephan reply opened: neither states a threshold. Units: 1 team for, 3 against (the later papers of the same team, Anisin, Lehoucq). Dead as a rule stands. wording_check --offline --cross: 0 prose hits.", verdict: pass}
o3_p8: {date: 2026-12-27, added: [dworschak-2023-civil-resistance-streetlight, crabtree-2026-peaceful-resistance-evidence, chenoweth-2026-evidence-surprisingly-strong], changed: "the three new notes are linked in the text only, supporting and opposing lists unchanged; the re-analysis of the parent dataset is stated from its note and the accepted manuscript (same data as the rule, coefficients reproduce, lead not robust, estimate moves with the participation covariate, participation coefficient reproduces, no test of a threshold); the two 2026 preprints are linked as abstracts with no bearing on the threshold; the search record names the two held notes typed as replications of the book; grade_history row added, grade unchanged"}
librarian_o3_p8: {date: 2026-12-27, checked: "Second key on the o3_p8 change. git diff HEAD read, whole file re-read, every impact bullet for this file ticked: all cured, and the caution on the streetlight argument is kept. Opened afresh: the accepted manuscript at White Rose (eprint 196441), Table A.1 and Table A.3 (rendered, read by eye): logged participants 0.387 (0.123) and 0.520 (0.166), three stars in both; nonviolence 0.963 with the covariate and 1.620 without it in Model 7; NAVCO 1.1, 323 campaigns, 1900 to 2006. A text search of the manuscript for 3.5, rule, percent and threshold finds only significance thresholds and an axis tick. The three-point-five note names NAVCO 1.1 as the source of the figure. The Crossref abstracts of the preprint and of both records of the reply: no participation threshold in any. Lists unchanged, as ruled. Units recomputed: 1 for, 3 against. Dead stands: two documented failures above the line, no test of the threshold. Library grep: two notes typed replication touch this dataset, both on the success regressions. OpenAlex title search for the rule since 2015 run again: no test or replication by title. The label on the sibling claim is right (contested). wording_check --offline --cross: 0 prose hits.", verdict: pass}
---
## Why this grade

The claim as popularly stated is refuted by the person who coined it. A weaker statement survives and is described below.

The figure comes from one analysis of one dataset. [[chenoweth-2020-three-point-five-rule]] explains that it was computed in 2013 from 323 campaigns between 1900 and 2006. Peak-event participants were divided by national population. Every campaign at or above 3.5% in that sample had succeeded. The same paper then reports two failures above the line. Bahrain in 2011 to 2014 failed with more than 6% at its peak. An armed revolt in Brunei in 1962 reached about 4% and failed. The author calls the rule "a tendency, rather than a law". She adds that most successful nonviolent campaigns won below 3.5%, and that the sample holds only campaigns to remove a government or win territory. A universal claim with two counterexamples is false. In fairness, the same paper says the pattern still holds in every other case in her data, and treats the two failures as an unusual kind of state.

The supporting sources are one research programme, not independent lines. [[chenoweth-2011-why-civil-resistance-works]] and [[stephan-2008-why-civil-resistance-works]] show that wide participation goes with success. Neither states a threshold. [[chenoweth-2019-physics-dissent]] finds that the pace of events matters alongside size, which weakens a pure headcount rule.

Three more sources cut against it. [[chenoweth-2020-future-nonviolent-resistance]] reports that success rates fell in the 2010s, so the old sample is a poor base rate. [[anisin-2020-debunking-nonviolent-myths]] recodes the data and gets 48% success for nonviolent campaigns. His coding is disputed in [[onken-2021-criticisms-civil-resistance]] and has not been replicated. [[lehoucq-2016-does-nonviolence-work]], a review essay read as an abstract, argues that civil disobedience fails as often as violence when the aim is to topple an authoritarian regime. Neither tests the threshold. The wider success claim has its own file: [[nonviolent-campaigns-succeed-more-often]] (contested).

One peer-reviewed re-analysis works on the rule's own dataset. [[dworschak-2023-civil-resistance-streetlight]] re-runs the regressions of the 2011 book on NAVCO 1.1, 323 campaigns from 1900 to 2006, the data that [[chenoweth-2020-three-point-five-rule]] names as the source of the figure. The accepted manuscript was read in full. The coefficients reproduce. The nonviolent lead is not statistically robust. The nonviolence estimate moves a lot with whether participation is held constant: 0.963 with the covariate and 1.620 without it, in Model 7 (Table A.3). The peak number of participants, logged, reproduces with three stars in the two fullest models, at 0.387 (standard error 0.123) and 0.520 (0.166) (Table A.1, manuscript opened again on 2026-12-27). That is an outside reproduction, from the same files, of the finding that wide participation goes with success, and of nothing more. The paper tests no threshold and does not mention the rule.

Two 2026 preprints are held as notes, both read as abstracts only. In [[crabtree-2026-peaceful-resistance-evidence]] two outside authors re-run the 2011 book's models and report misreported results and unstable estimates. [[chenoweth-2026-evidence-surprisingly-strong]] is the reply of the book's authors. Neither abstract mentions a participation threshold, so neither bears on this claim.

The data are observational. Large crowds may mark regimes that were already weak. Crowds coded as nonviolent may also hold riots: unarmed violence was prominent across 80 democratic transitions ([[kadivar-2018-unarmed-collective-violence]]). No independent replication or meta-analysis of the threshold was found (searched again on 2026-12-27: OpenAlex titles since 2015 for the 3.5 percent rule, participation threshold and peak participation; library grep for 3.5%). Two held notes are typed as replications of the 2011 book, Dworschak's and the Crabtree and Holbein preprint. Both concern its success regressions, and neither tests the threshold.

Independent lines. The three supporting notes are one team. On the other side stand that team's own later papers, Anisin, and Lehoucq.

## What would change the grade

Up to contested, for a narrower claim only: "regime-change campaigns with very large peak participation usually succeed".
- An independent team recodes participation for campaigns after 2006 and reports the success rate above and below 3.5% with a stated error margin.
- The team that built the dataset and its critics agree on a shared coding of riots and mixed campaigns.

The universal form cannot come back. Two documented exceptions stand. A third failure above 3.5% outside small monarchies with foreign military backing would weaken even the narrow form.
