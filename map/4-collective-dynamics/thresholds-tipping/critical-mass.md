---
id: critical-mass
type: model-card
title: Critical mass
branch: 4
grade: contested
sources: [oliver-1985-critical-mass, centola-2018-tipping-points, andreoni-2021-social-tipping, xie-2011-committed-minorities, iacopini-2022-critical-mass-groups, efferson-2019-harmful-traditions, chenoweth-2020-three-point-five-rule, lohmann-1994-informational-cascades, pfaff-2003-exit-voice-dynamics, ehret-2022-group-identities-tipping, ye-2021-inertia-trend-seeking, mlakar-2026-consistent-minorities-tipping, anisin-2020-debunking-nonviolent-myths, everall-2025-pareto-tipping, onken-2021-criticisms-civil-resistance, chenoweth-2020-future-nonviolent-resistance, ashery-2025-llm-conventions, dworschak-2023-civil-resistance-streetlight]
related: [threshold-models, schelling-tipping, committed-minorities, minority-influence-and-conversion, informational-cascades, preference-falsification, diffusion-of-innovations, bass-diffusion-model, resource-mobilization, feedback-loops]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-27
o3_p8: {date: 2026-12-27, added: [dworschak-2023-civil-resistance-streetlight], changed: "Best counter-evidence, protest-threshold bullet: the peer-reviewed re-analysis of the parent dataset added from its note and the accepted manuscript (same campaign data as the 3.5% figure, failed nonviolent campaigns argued to be under-recorded, logged peak participation the firm predictor as a graded effect, no test of a threshold, same data and simulated cases); the line on the recoding now names whose recoding it is. Grade paragraph: the no-replication line names the one replication among the sources and what it concerns. Grade unchanged"}
skeptic_o3_p8: {date: 2026-12-27, checked: "git diff HEAD read. Every added sentence compared with the dworschak-2023 note and with the accepted manuscript downloaded afresh (White Rose eprint 196441, 34 PDF pages; OpenAlex record opened, not retracted): outside author on the team's own files, 134 campaigns in the two fullest models, 0.387 (0.123) and 0.520 (0.166) at three stars and the nonviolence marker at one star and none (Table A.1), the missing-cases argument and the simulated cases (pp. 6-9). That the 3.5% figure was computed from the same 323 campaigns of 1900 to 2006: the chenoweth-2020-three-point-five-rule note and its PDF opened again (p. 1). Text search of the hyphen-joined manuscript for 3.5, percent rule, critical mass and tipping repeated: one hit, an axis label. Impact file bullets L7, L89 and L83: all cured. Absence lines tried by grep over library/: no note on tipping typed replication, meta-analysis or large-preregistered; one replication among the sources, on campaign success. Grade rule: contested stands. Sibling claims the-3-5-percent-rule (dead) and committed-minorities-flip-conventions (contested) read as they stand; labels correct and no disagreement. wording_check --offline --cross: 0 prose hits; own 7-word run check against the manuscript: 0.", verdict: minor, fixes: ["Best counter-evidence, protest-threshold bullet: 'the firm predictor' now reads 'a firm predictor' with the 1% level stated (Table A.1 shows other covariates at three stars too).", "Same bullet: 'That is a graded effect of size' now says that size enters the models as one continuous logged term, so they estimate a graded association; the graded form is set by the model and is not a finding against a cut-off."]}
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 and 884960f. Sign-5 fail cured. everall-2025: note and the article page (esd-16-189-2025) opened; 24%, 27% and 28% hold for tipping events only, 10% to 43% and the referee warning match. onken-2021, chenoweth-2020-future and ashery-2025 (2% to 67%, leakage reply) match their notes. Absence lines tried by grep of library notes on tipping: no replication, meta-analysis or large preregistered study. Claim committed-minorities-flip-conventions and card committed-minorities read; carryback at score 3 opened. wording_check --offline --cross: 0 prose hits.", verdict: minor, fixes: ["Evidence, everall bullet: 'That share averages' now reads 'Among the results that tipped, that share averages'; the paper gives 21% over all results."]}
carryback_p8: {date: 2026-12-26, added: [ehret-2022-group-identities-tipping, ye-2021-inertia-trend-seeking, mlakar-2026-consistent-minorities-tipping, anisin-2020-debunking-nonviolent-myths], thin_lines_changed: 1, r2_sign5: {date: 2026-12-27, added: [everall-2025-pareto-tipping, onken-2021-criticisms-civil-resistance, chenoweth-2020-future-nonviolent-resistance, ashery-2025-llm-conventions], thin_lines_changed: 2, changed: "pooled review of take-off shares and the reply to the recoding carried in; grade paragraph names the review and what each laboratory can show; wording of the group-size model held to its abstract"}}
skeptic_recheck_p8: {date: 2026-12-26, checked: "git diff ebc3b01: one sentence added to the Real example (Leipzig) and one source added. Compared with the Method and Key findings of the pfaff-2003-exit-voice-dynamics note (verified) and with the abstract re-fetched at OpenAlex (doi 10.1086/378342, 200, not retracted): a county-level study of East Germany in 1989-90; protest rose with emigration up to a point and fell beyond it. The card says abstract only and offers exit as a second rival, not as a finding about Leipzig alone. Grade contested unchanged. Grade labels: no mislabelled link. wording_check --offline --cross --paths: 0 prose hits in this file.", verdict: pass}
theorist_fix_r6:
  date: 2026-12-20
  agent: theorist
  answers: "Pass T-L item 3 (optional twin): the Evidence bullet cited Centola from the editor's summary; centola-2018-tipping-points (verified: true, status verified), as extended by the librarian from the accepted manuscript, now holds the counts and the 21%/25% bracket."
  changed:
    - {where: "Evidence, centola-2018 bullet", old: "confederates overturned the convention past a critical size; the editor's summary puts it at roughly 25%; the size should vary with the setting", new: "194 people in 10 groups of 20 to 30; below 25%, about 6% switched by the last round and switchers went back; at 25% to 31%, a majority every time; largest failure 21%, smallest success 25%, so the critical size lies between them for this design; authors say 25% is not universal", note: "centola-2018-tipping-points Method (p. 4) and Key findings (p. 5; Figure 1 caption p. 9; p. 6)", finding: "twin of the centola note's librarian fix (sweep g3 F6-2)"}
  not_changed: "Grade contested. 'roughly 25%' in Why this grade and Best counter-evidence still fits the bracket. No new source."
glossary: {critical mass: "the set of early contributors whose action makes a collective effort self-sustaining", production function: "the rule that turns added contributions into more of the shared good", accelerating returns: "each added contribution yields more than the one before", decelerating returns: "each added contribution yields less than the one before", start-up cost: "what the first contributors pay before the effort returns anything"}
recheck_r6:
  date: 2026-12-20
  auditor: skeptic
  verdict: minor
  scope: "Skeptic recheck of theorist_fix_r6 (pass T-L item 3: Evidence, centola-2018 bullet), work/gate5/recheck-r6.md."
  checked:
    - "centola-2018-tipping-points (library/bench; verified: true, status verified): Method p. 4, 194 people, 10 groups of 20 to 30; Key findings p. 5, on average 6% of the non-committed players used the new name by the last round below 25%, converts went back, majority in every group at 25% to 31%; Figure 1 caption p. 9, largest failure 21%, smallest success 25%; p. 6, 25% not universal. Each matches the card's sentence and locator."
    - "Accepted manuscript re-opened and read at PDF pp. 4, 5, 6 and 9: 194 subjects, 10 groups of 20 to 30 (p. 4); 'on average only 6% of the non-committed population' by the final round, converts reverted, majority in all groups at 25% to 31% (p. 5); 25% 'not expected to be a universal value' (p. 6); dashed lines at 21% and 25% (p. 9). OpenAlex: not retracted."
    - "Twins agree: ledger/claims/committed-minorities-flip-conventions.md:128 and map/2-social-influence/minority-influence/committed-minorities.md:82 give 194, 10 groups of 20 to 30, about or on average 6%, majority every time at 25% to 31%, 21%/25%, not universal. Grade contested matches the ledger claim."
    - "Wording: 7-word shingle check of the body against the OpenAlex abstract and the manuscript text: 0 shared."
  opened:
    - "https://openaccess.city.ac.uk/id/eprint/20031/1/CM_CRO_Version.pdf (200; accepted manuscript)"
    - "https://api.openalex.org/works/doi:10.1126/science.aas8827 (200; abstract; is_retracted false)"
  fixes:
    - "Evidence, centola-2018 bullet: 'about 6% by the last round' changed to 'on average 6% of the other players by the last round'. The 6% is an average over the five low groups and its base is the non-committed players (note, Key findings; manuscript p. 5); the old wording left both unstated."
theorist_fix_p8:
  date: '2026-12-20'
  agent: theorist
  triage:
  - 'absence-triage-T1: X0107 (downstream)'
  opened:
  - 'https://api.openalex.org/works/doi:10.1086/378342 (200): Pfaff abstract.'
  - Note pfaff-2003-exit-voice-dynamics read.
  changes:
  - 'Real example, Leipzig: added exit as a second rival (county-level inverted U between emigration and protest; abstract only).'
  run_check: 'Copied-run check, new sentences, lower-case letter-and-digit tokens, 7 words, against every abstract or text listed under opened: no shared run.'
  status_change: verified to draft, reviewer_agent cleared; needs the skeptic recheck.
  sources_added:
  - pfaff-2003-exit-voice-dynamics
---
## Claim
A collective effort becomes self-sustaining once a core of early contributors passes a critical size, but that size depends on payoffs and on who the contributors are, so no fixed share of a population holds.

## Mechanism
1. A shared good needs contributions: a protest, a standard, a norm, a network.
2. People differ in interest and resources. A small set cares more, or can afford more, than the typical member.
3. That set acts first and pays the start-up cost.
4. What happens next depends on the production function ([[oliver-1985-critical-mass]]).
5. With accelerating returns, each contribution raises the value of the next. Once the core has paid the early cost, joining pays for wider and wider circles. Participation takes off.
6. With decelerating returns, the first contributions buy most of the good. Others then free-ride. The effort is supplied by a few and does not grow.
7. Below the critical size, early contributions are wasted and the effort dies back. Above it, the process feeds itself. See [[threshold-models]].

## Boundary conditions
- Accelerating cases have a hard start. Contracts or conventions are the fitting remedy ([[oliver-1985-critical-mass]]).
- The critical size moves with the cost of deviating first ([[andreoni-2021-social-tipping]]).
- In a model, it moves with group size and with how readily people change ([[iacopini-2022-critical-mass-groups]]).
- It can vanish when the choice carries a group identity. In one experiment, groups whose options carried partisan labels stayed in costly disagreement after an intervention that moved neutrally labelled groups to the new norm ([[ehret-2022-group-identities-tipping]]). The trigger there was a payoff change for about half of each group, not a planted minority.
- It depends on who the core are. A core made of the easiest converts may not reach the rest ([[efferson-2019-harmful-traditions]]).
- Results from coordination tasks do not carry over to contests over power, where the other side can use force.

## Evidence
- [[oliver-1985-critical-mass]]: the founding sociological paper. Formal analysis and simulation, no field or laboratory data. Its abstract gives no share of the population as a threshold. The note records one attempt to measure production functions, with no source note: a survey experiment on a hypothetical student protest with 880 undergraduates found decelerating functions on average, the case in which the paper expects free-riding. It measured stated intentions, not behaviour.
- [[centola-2018-tipping-points]]: an online experiment with an artificial naming convention, 194 people in 10 groups of 20 to 30 (section Method, p. 4). Confederates who never gave way pushed a new name. In the five groups with a committed share below 25%, few players switched, on average 6% of the other players by the last round, and those who did later switched back. In the five groups at 25% to 31%, the new name reached a majority every time (section Key findings, p. 5). The largest share that failed was 21% and the smallest that succeeded was 25%, so for this design the critical size lies between them (same section, Figure 1 caption, p. 9). The authors say 25% is not a universal value (same section, p. 6).
- [[ye-2021-inertia-trend-seeking]]: another lab, a different coordination game with money paid on consensus, 148 players in 20 groups. Computer bots held 2, 3 or 4 of the 12 seats (17%, 25% or 33%). The regular players all moved to the alternative at some point in 6 of 7, 4 of 6 and 6 of 7 groups. The rate did not rise with the share, three of the switches in the 17% groups did not last, and there are too few groups per level to locate a threshold.
- [[mlakar-2026-consistent-minorities-tipping]]: the same group as the study above, preregistered, 826 players in 112 groups of 12 with a 25% bot minority. With a consistent minority, 37 of 56 groups tipped on the main outcome and 30 of 56 on the preregistered one, full conversion. The share was held fixed, so this is a success rate at 25%, not a threshold.
- [[andreoni-2021-social-tipping]]: an independent laboratory experiment with real payoffs. A threshold model predicted success or failure in abandoning a norm in 96% of instances. It did not test a fixed share.
- [[xie-2011-committed-minorities]]: a physics model with no human data. Its critical committed fraction is about 10%.
- [[everall-2025-pareto-tipping]]: a review that pools 86 model and experimental results from 13 papers, 59 of which tipped. It reads the adopter share at the moment uptake speeds up most. Among the results that tipped, that share averages 24% in models and 27% in experiments by the abstract (28% in the main text), and tipping occurred anywhere from 10% to 43%. This is everyone who has adopted by then, not a committed core, so it is a different quantity from the 2018 threshold.

Three unrelated laboratories in this list show groups of people tipping. The two bot-minority studies come from one of them and cannot place a critical point; only the 2018 study brackets a share. No held note on this question is typed as a replication, meta-analysis or large preregistered study. One note among this card's sources is typed as a replication, [[dworschak-2023-civil-resistance-streetlight]]; it re-runs regressions of campaign success and tests no threshold. The one pooled review is not a formal meta-analysis: it weights no effect sizes, and the 2018 experiment is among its inputs. The library holds no independent replication, with people, of the naming-game threshold: the other lab ran a 25% share in a different game, and it tipped some groups and not others. The ledger claim [[committed-minorities-flip-conventions]] is graded contested, and this card takes the same grade. The ledger claim [[the-3-5-percent-rule]] is graded dead.

## Best counter-evidence
- In [[andreoni-2021-social-tipping]] harmful norms persisted widely, because deviating first cost too much.
- The numbers disagree: about 10% in one model, roughly 25% as a sharp line in one experiment, a 25% bot minority that tipped only about half to two thirds of groups in another lab's game, and sometimes very small in the model of [[iacopini-2022-critical-mass-groups]]. The pooled average near a quarter hides a band of 10% to 43%, and a referee in that paper's open review warned that offering 20% to 25% as a general critical mass could mislead ([[everall-2025-pareto-tipping]], Replication and critique). Among language-model agents the share ran from 2% to 67% depending on the model ([[ashery-2025-llm-conventions]]); these are machines, and a preprint reply asks whether they were recalling known games.
- [[efferson-2019-harmful-traditions]] shows in models that converting a seed group can produce anything from negligible to decisive spillover. The note records adjacent field evidence, with no source note: a cluster-randomized trial in Pakistan reports that which spouse was targeted changed whether reductions in child marriage spread to the village level.
- [[chenoweth-2020-three-point-five-rule]]: the author of the best-known protest threshold records two campaigns above it that failed. Bahrain in 2011 to 2014 exceeded 6% at its peak. Brunei in 1962 reached about 4%. She calls the rule "a tendency, rather than a law". She also reports that nonviolent campaigns had become less effective before 2020, so the older sample is a poor base rate ([[chenoweth-2020-future-nonviolent-resistance]]). A reanalysis of the parent dataset with added cases disputes its coding ([[anisin-2020-debunking-nonviolent-myths]]). A reply grants that the dataset may fairly be questioned, but says that both the dataset and its critic leave out other factors that shape outcomes ([[onken-2021-criticisms-civil-resistance]]). That recoding has not been independently replicated. A peer-reviewed re-analysis by an outside author works on the files of the team that built the dataset, not on the recoding ([[dworschak-2023-civil-resistance-streetlight]]; accepted manuscript read in full). Its data are the 323 campaigns from 1900 to 2006 that the 3.5% figure was computed from. It argues that failed nonviolent campaigns are the cases most likely to be missing from that list, and it tests the argument with simulated cases, not newly coded ones. It re-runs that team's regressions of campaign success. In the two fullest models, on 134 campaigns, logged peak participation is a firm predictor, at 0.387 (standard error 0.123) and 0.520 (0.166), significant at the 1% level in both (Table A.1). The marker for a nonviolent campaign is significant at the 10% level in one of the two and not significant in the other. Size enters those models as one continuous logged term, so what they estimate is a graded association of size with success. The paper tests no threshold and does not mention the rule (text search of the manuscript on 2026-12-27 for 3.5, percent rule, critical mass and tipping: no hit in the text).

## Rival explanations
- **Independent people responding to the same signal.** A border opens, a price falls or a law changes. Everyone's payoff shifts at once. The early core were only the fastest responders.
- **Selection, not influence.** The people who join later already wanted to. They waited for safety. See [[preference-falsification]].
- **Information.** Turnout reveals facts about the opponent's weakness. People update beliefs. See [[informational-cascades]].
- **Organisation.** Resources, leaders and prior networks produce the growth. See [[resource-mobilization]].

## Real example
Leipzig, 1989 to 1991. A case study covers 42 Monday demonstrations in five protest cycles ([[lohmann-1994-informational-cascades]]). Turnout grew, the regime's position collapsed, and turnout later dwindled. The case is often told as a critical mass story. The study itself argues for the information rival: the size of each march told the wider public something hidden about the regime. The same note lists Soviet non-intervention and the opening of the Hungarian border as outside causes a turnout series cannot rule out. A county-level study of East Germany in 1989 and 1990 adds a second rival, exit: protest rose with emigration up to a point and fell beyond it ([[pfaff-2003-exit-voice-dynamics]], Key findings; abstract only).

## How to use it
- Analysis: first ask whether returns accelerate or decelerate. Only the first kind can take off.
- Marketing and sales: products whose value grows with the number of users face the start-up problem. Concentrate early real users in one interacting group so they meet each other. Report true counts only.
- Markets: liquidity and attention can show accelerating returns, since each participant makes a venue more useful to the next. The model gives no threshold and no timing.

## How it fails or backfires
- Quoting 25%, 10% or 3.5% as a rule. Each figure comes from one model, one design or one dataset.
- Faking the mass. Invented counts and planted supporters are deception, and discovery destroys trust. Describe them only to detect them.
- Recruiting the already convinced. The count rises and the resistant majority does not move.

## Diagnostic questions
1. Does each added participant make joining more valuable for the next, or less?
2. Who paid the start-up cost, and what did they get back?
3. Was a critical size stated before take-off, or named afterwards?
4. Did an outside change shift everyone's payoff at the same time?
5. Can the opposing side impose costs that grow with participation?
