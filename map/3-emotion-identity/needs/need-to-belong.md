---
id: need-to-belong
type: model-card
title: Need to belong
branch: 3
grade: contested
sources: [baumeister-1995-need-to-belong, hartgerink-2015-cyberball-meta, blackhart-2009-rejection-meta, pfundmair-2022-exclusion-radicalism, ernst-2022-loneliness-meta-analysis, buecker-2021-loneliness-covid-review, mcadam-1986-high-risk-activism, sun-2023-mental-health-134-cohorts, mcadam-1993-social-ties-activism, wolfowicz-2021-radicalization-risk-factors, prati-2021-lockdown-meta-analysis, rebechi-2024-loneliness-five-countries, opp-1993-dissident-groups-networks, satyanath-2017-bowling-for-fascism, da-silva-2023-significance-quest-meta]
related: [status-seeking, uncertainty-identity, significance-quest, arendt-mass-atomization, hoffer-true-believer, social-identity-theory, identity-fusion, normative-conformity, clustering-and-weak-ties, resource-mobilization, fandoms, parasocial-bonds, companion-bots, collective-effervescence]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-27
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 and 0345544 against the notes: wolfowicz-2021 (low integration .20, .18, .11, the last from two samples), opp-1993, satyanath-2017, prati-2021, rebechi-2024, da-silva-2023 (.15), blackhart-2009. The rival meta-analysis abstract opened on OpenAlex (10.1111/j.1745-6924.2009.01158.x): 88 studies, d -0.50 and -0.70. Absence lines tried by grep over library/ and ledger/ for Cyberball, ostracism and belonging: they hold. Replication and critique sections and carryback at score 3 read. wording_check --offline --cross: 0 prose hits.", verdict: pass}
carryback_p8: {date: 2026-12-26, added: [sun-2023-mental-health-134-cohorts, mcadam-1993-social-ties-activism], thin_lines_changed: 0, twins_14: {date: 2026-12-27, added: [], thin_lines_changed: 2, changed: "McAdam 1986: accepted, the voter-registration purpose and shared values cut, none is in the abstract"}, r2_sign34: {date: 2026-12-27, added: [wolfowicz-2021-radicalization-risk-factors, prati-2021-lockdown-meta-analysis, rebechi-2024-loneliness-five-countries, opp-1993-dissident-groups-networks, satyanath-2017-bowling-for-fascism, da-silva-2023-significance-quest-meta], thin_lines_changed: 1, changed: "the crowd step now rests on field correlations too, not only on laboratory intentions"}}
glossary:
  ostracism: Being ignored or left out by others, with or without explanation.
  Cyberball: An online ball-tossing game in which programmed players stop throwing to the participant.
  need-threat scale: A self-report measure of how far belonging, control, self-esteem and meaning feel reduced.
theorist_fix_r5:
  date: 2026-12-19
  agent: theorist
  scope: "Theorist fix pass 1, gate 5: twin from round 5 part A."
  changes:
    - "Kept from the 2026-12-14 partial pass, checked against the note on 2026-12-19: Evidence, mass isolation bullet: the baseline-timing dependence was credited to ernst-2022, which found its results held across bias ratings, designs and baseline timing (Key findings); the dependence is now credited to buecker-2021 (Key findings)."
recheck_r5:
  date: 2026-12-19
  auditor: skeptic
  verdict: minor
  scope: "Skeptic recheck of theorist_fix_r5 (mass-isolation bullet), plus card template and grade."
  checked:
    - "Best counter-evidence, mass isolation: ernst-2022 abstract re-opened at OpenAlex: results robust to risk of bias, pseudolongitudinal designs and timing of the pre-pandemic assessment; 34 studies, 215,026 participants, SMD 0.27 in 19 longitudinal studies, I-squared 98%. buecker-2021 abstract re-opened: rises mainly with baselines months or years before, stable or falling loneliness with baselines days or weeks before. The baseline-timing dependence is now credited to buecker-2021 and the robustness to ernst-2022. Match."
    - "Other numbers traced to the notes: 120 Cyberball studies, 11,869 participants, d above 1.4 (hartgerink-2015); 192 studies (blackhart-2009); 'initial' (pfundmair-2022); 720 and 241 (mcadam-1986). All 7 sources verified: true and status: verified."
    - "Template: all ten sections present. Grade contested still fits: exclusion registers in two meta-analyses, but the step from unmet belonging to joining has laboratory intentions on one side and field data on the other. No 7-word run with the ernst-2022 or buecker-2021 abstracts."
  fixes:
    - "Boundary conditions: 'in early 2020' became 'in the early phase of the pandemic'; the buecker-2021 note says the abstract gives no dates."
skeptic_cut_2026_12_19h:
  date: 2026-12-19
  auditor: skeptic
  verdict: minor
  scope: "The three statements that cite hartgerink-2015-cyberball-meta, read against the note as the librarian corrected it today and against the open full text (PMC4449005, through NCBI efetch). One narrowed. last_checked left as it was."
  cuts:
    - "Best counter-evidence, fourth bullet: 'measured on scales that ask directly about feeling excluded. That invites demand effects.' now reads 'measured mostly by self-report within minutes of the game. That leaves room for demand effects; the caution is the source note's, and the paper does not raise it.' The note does not say what the scales ask. It says outcomes are mostly self-reports (0.84 of first measures, 0.79 of last) and that the demand caution is its own. The paper's inclusion criteria left manipulation checks out."
  not_changed:
    - "Evidence, second bullet: 120 studies, 11,869 participants, across game versions, samples and outcome types, and 'mostly self-reports minutes after the game' match the note (Method, Key findings, Replication and critique). The last measure came a mean of 4.85 minutes after the game."
    - "Mechanism, step 2: matches the note's reading that even trivial exclusion by strangers registers, measured straight after the game."
  open_item: "Evidence, second bullet, 'd above 1.4': matches the note, which takes it from the abstract. The note was not signed today (its review_2026_12_19h) because the Results section gives d = -1.36 for the first measure. This bullet should follow the note once the librarian settles the wording."
  grade_effect: "none. Status stays verified."
skeptic_align_2026_12_19i:
  date: 2026-12-19
  auditor: skeptic
  verdict: minor
  scope: "Evidence, second bullet, aligned to the Key findings bullet of hartgerink-2015-cyberball-meta as it stands today, and read against the open full text (PMC4449005, through NCBI efetch). Closes the open item in skeptic_cut_2026_12_19h. The change restates the note; no claim is added."
  changes:
    - "Evidence, second bullet: 'large, d above 1.4, across game versions, samples and outcome types' now gives the figures with their place: the abstract's d above 1.4 in absolute size, and the primary-analysis figures, d = -1.36 on the first measure and an intercept of d = -0.76 on the last. Both were read in the full text (Results, Primary analyses, Simple ostracism effect, Hypothesis 1: k = 120, 95% CI -1.54 to -1.18; k = 95, 95% CI -0.91 to -0.61)."
  not_changed:
    - "The other two statements that cite the note (Mechanism, step 2; Best counter-evidence, fourth bullet) carry no figure."
    - "The 'd above 1.4' inside recheck_r5 is a record of what was checked at the time and stays as written."
  open_item: "The note itself was not signed today (its review_2026_12_19i). The same Results section gives a higher figure for a subset of 19 typical studies, d = -2.05 (Secondary analyses, Homogeneity), which the note does not carry yet. This bullet is worded so that it does not say the Results are lower throughout. Once the librarian adds the subset figure, the theorist should decide whether the card carries it."
  grade_effect: "none. Grade stays contested and status stays verified."
---
## Claim
People want a few stable bonds with regular pleasant contact, they notice exclusion at once, and groups that offer acceptance draw on that want, but exclusion alone does not push people into crowds.

## Mechanism
1. A person needs two things together: frequent pleasant contact, and a lasting bond in which the contact happens. [[baumeister-1995-need-to-belong]]
2. Signs of exclusion are detected fast, even from strangers in a trivial game. [[hartgerink-2015-cyberball-meta]]
3. The excluded person reports that belonging and related needs feel threatened. Mood moves less than the theory implies. [[blackhart-2009-rejection-meta]]
4. An offer of acceptance is rewarding. In one pooled analysis of laboratory work, acceptance lifted self-esteem and rejection did not sink it; a rival meta-analysis disputes the second half. [[blackhart-2009-rejection-meta]]
5. A crowd, club, fandom or movement supplies contact at once and can supply a bond if it meets again.
6. The route into a group runs through people already known. The want supplies appetite; ties supply the door. [[mcadam-1986-high-risk-activism]]

## Boundary conditions
- A one-off gathering gives contact without a bond. By the two-part definition it should not satisfy the need for long.
- The need is said to satiate: people with enough bonds seek fewer new ones. [[baumeister-1995-need-to-belong]]
- Laboratory exclusion is mild and brief. It says little about expulsion from a valued group.
- Population-level isolation is absorbed quickly. The reported shortfall in contact in the early phase of the pandemic shrank over time. [[buecker-2021-loneliness-covid-review]] General mental health barely moved: a meta-analysis of 134 cohorts gives a standardized mean difference of 0.11 for the general population (95% interval -0.00 to 0.22). A correction notice to that paper is on record; its text could not be read, so the figure is that of the original version. [[sun-2023-mental-health-134-cohorts]]
- The need predicts wanting a group. It does not predict which group.

## Evidence
- Founding statement: a narrative review that tested belonging against criteria for a basic motive. No pooled effect. Health links are correlational. [[baumeister-1995-need-to-belong]]
- Meta-analysis of 120 Cyberball studies, 11,869 participants. The average effect of ostracism was large across game versions, samples and outcome types. The abstract gives d above 1.4 in absolute size. The primary analyses in the Results give d = -1.36 on the first measure, taken straight after the game, and an intercept of d = -0.76 on the last. Outcomes are mostly self-reports minutes after the game. [[hartgerink-2015-cyberball-meta]]
- Narrative review of experiments: brief exclusion raised stated willingness to fight for a cause and approval of extreme groups. The authors call the evidence "initial". [[pfundmair-2022-exclusion-radicalism]]
- Pooled field correlations, from an outside review of radicalization: low integration goes with radical attitudes at r = .20, with intentions at .18 and with behaviour at .11, the last from two samples and self-report. Most of the studies are one-time surveys. Isolation is a weak correlate, not nothing. [[wolfowicz-2021-radicalization-risk-factors]]
- Meta-analysis of 34 studies, 215,026 participants: loneliness scores rose during the pandemic by a standardized mean difference of 0.27 in longitudinal studies, with very high heterogeneity. [[ernst-2022-loneliness-meta-analysis]] A smaller early meta-analysis, 25 studies and 72,004 participants, found no significant change in loneliness. [[prati-2021-lockdown-meta-analysis]] A panel in five European countries, with no measurement from before the pandemic, saw loneliness peak in April 2020 and stay fairly level through 2021 and 2022. [[rebechi-2024-loneliness-five-countries]]

Grade: contested. Two independent meta-analyses exist, so the base is strong for one narrow point: exclusion registers. The crowd-relevant step, that unmet belonging moves people into groups, has laboratory intentions and small pooled correlations on one side, and field studies of existing ties on the other. No large preregistered replication of Cyberball was found. No ledger claim covers belonging yet.

## Best counter-evidence
- A meta-analysis of 192 exclusion studies found that rejected people end up emotionally flat, not distressed, and that their self-esteem equals that of neutral controls. Baumeister co-wrote it, so the limit comes from inside the camp. An independent meta-analysis of 88 experiments from the same year found the opposite: lower mood (d = -0.50) and lower self-esteem (d = -0.70) after rejection. It has no source note; the dispute is recorded in the note below and is not settled. [[blackhart-2009-rejection-meta]]
- Real joiners were not the lonely. Among Freedom Summer applicants, those who went had more memberships and stronger ties to other volunteers than those who withdrew. [[mcadam-1986-high-risk-activism]] The author's later paper on the same applicant files calls earlier tie research imprecise and models a tie as something that supports or opposes the decision, not as mere contact. Its specific results were not read, and it shares the applicant pool, so the two count as one source. [[mcadam-1993-social-ties-activism]] Other teams and places fit. In a Leipzig survey about the 1989 protests, networks of friends were the main setting for mobilization. [[opp-1993-dissident-groups-networks]] In 229 German towns between the wars, denser club life went with people joining the Nazi Party faster; the note records a 2025 critique, and that dispute is open. [[satyanath-2017-bowling-for-fascism]]
- Mass isolation produced a small average rise in loneliness, and that result held across bias ratings, designs and the timing of the baseline. [[ernst-2022-loneliness-meta-analysis]] An earlier review found rises mainly where the baseline lay months or years before the pandemic, and stable or falling loneliness where it lay only days or weeks before. [[buecker-2021-loneliness-covid-review]]
- The large Cyberball effect is measured mostly by self-report within minutes of the game. That leaves room for demand effects; the caution is the source note's, and the paper does not raise it. [[hartgerink-2015-cyberball-meta]]

## Rival explanations
- Selection, not influence. People with many ties get asked more often and join more. The group did not fill a gap; it recruited along existing bonds.
- Independent people responding to the same signal. A cause, a price or a star attracts each person separately. They arrive together and look bonded.
- Status, not belonging. People may join for rank and respect. See [[status-seeking]].
- Certainty or significance. The group may be answering "who am I" or "do I matter" instead. See [[uncertainty-identity]] and [[significance-quest]]. The need for significance by itself is a weak correlate of violent intentions, r = .15 in one meta-analysis. [[da-silva-2023-significance-quest-meta]]
- Information. Friends carry news of the event. Ties predict joining because they inform, not because they comfort. See [[clustering-and-weak-ties]].

## Real example
Freedom Summer, Mississippi, 1964. The project sent volunteers to Mississippi. The study compared the applications of 720 people who went with those of 241 who withdrew. Strong identification with the movement's values disposed people to take part, but the abstract names structure as what mainly separated the two groups. Those who went belonged to more organizations, had more past civil rights activity, and had stronger ties to other volunteers. Belonging worked as a pull through existing bonds, not as a push from isolation. [[mcadam-1986-high-risk-activism]]

## How to use it
- Marketing: a community forms when members meet repeatedly and recognise each other. One launch event gives contact only. Build the repeat, and use real members, never invented ones.
- Sales: referrals from a known person carry acceptance as well as information. Welcome signals at entry matter more than warnings about being left out, by the acceptance result above.
- Trading: retail forums give company as well as tips, which may keep holders in a position after the facts change. See [[meme-stocks]]. This is an extension; no source here measures belonging among traders.
- Forecasting movements: count ties to current members, not lonely people.

## How it fails or backfires
- Exclusion campaigns aimed at opponents can raise their appetite for a rival group. [[pfundmair-2022-exclusion-radicalism]]
- Fear-of-missing-out messages assume rejection stings hard. One pooled reading of the mood data says the sting is mild; a rival one says moderate. [[blackhart-2009-rejection-meta]]
- A group that satisfies belonging raises the cost of dissent inside it. See [[normative-conformity]].
- Reading every joiner as lonely misidentifies the target and misses the recruiters.

## Diagnostic questions
1. Did members know someone inside before they joined?
2. Does the group meet repeatedly, or was it one occasion?
3. Do members name people when they explain why they stay, or do they name the cause, the price or the leader?
4. Is the supposed isolation measured, and against what baseline?
5. What does leaving cost in lost relationships?
6. Would the same people have come for the event alone, with no social contact?
