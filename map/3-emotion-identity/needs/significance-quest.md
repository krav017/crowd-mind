---
id: significance-quest
type: model-card
title: Quest for significance
branch: 3
grade: contested
sources: [kruglanski-2014-significance-quest, kruglanski-2022-significance-quest-theory, da-silva-2023-significance-quest-meta, wolfowicz-2021-radicalization-risk-factors, pfundmair-2022-exclusion-radicalism, mcadam-1986-high-risk-activism, satyanath-2017-bowling-for-fascism, mcadam-1993-social-ties-activism]
related: [need-to-belong, status-seeking, uncertainty-identity, hoffer-true-believer, arendt-mass-atomization, identity-fusion, collective-narcissism, collective-action-framing, resource-mobilization, moral-outrage, propaganda, demagoguery, conspiracy-belief, clustering-and-weak-ties]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-27
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7: one added sentence on mcadam-1993-social-ties-activism, compared with its note (ties can support or oppose joining; same applicant pool as the 1986 study, so one source). carryback.py candidates read and none tests the claim. Known-line twin cured. The line that no ledger claim covers the theory still holds. Sources verified and cited; wording_check 0 prose hits.", verdict: pass}
carryback_p8: {date: 2026-12-26, added: [mcadam-1993-social-ties-activism], thin_lines_changed: 0}
glossary:
  significance: Having worth in the eyes of others who share one's values.
  3N model: Need, narrative and network, the three parts of significance-quest theory.
  significance loss: Humiliation, failure or rejection that lowers a person's felt worth.
theorist_fix_r5c:
  date: 2026-12-19
  agent: theorist
  scope: "Theorist fix pass 3, 2026-12-19: wolfowicz-2021 lines rewritten from the full-text note."
  changes:
    - "Best counter-evidence, first bullet: the abstract-era sentence ('attitudinal and experiential factors too small for interventions ...; criminogenic and psychological factors were largest') is not in the note's body any more. Rewritten from the note: .63 (2 effect sizes), .35, .30 and .30 for behaviour (section 6.3.3, Table 7); individual relative deprivation .11 (attitudes, k = 15, Table 5); collective relative deprivation .16 and .36 (k = 19 and 17, Tables 5 and 6); commitment to a cause in the moderate tier for intentions (6.3.2); the authors' statement on changing a factor (6.2.7, 7.4.1). The link from relative deprivation to lost significance is marked as this card's reading."
    - "Rival explanations, ordinary incentives: located figures added (.35, .19; Table 7) and the limit that the review has no measure of pay or protection."
    - "How to use it, Prevention: 'warns that gains from attitude-level work are small' replaced by what the note carries."
    - "Grade unchanged: contested. The rewrite adds mixed evidence on the motive (small for individual deprivation, moderate for collective deprivation on intentions) and does not meet the solid rule or the dead rule."
    - "wolfowicz-2021-radicalization-risk-factors was verified: true and status: verified when this was written; every figure was re-read in the note after the edit."
theorist_fix_r5d:
  date: 2026-12-19
  agent: theorist
  scope: "Theorist fix pass 4, 2026-12-19: ranking of behaviour estimates."
  changes:
    - "Best counter-evidence, first bullet: 'the largest estimates belong to factors tied to ordinary crime' replaced by the Table 7 order (.63 with 2 effect sizes; male gender .39; recent job loss .37 with 2 effect sizes; criminal history .35, interval .10 to .56). The reading of recent job loss as a loss of standing is marked as the card's own."
    - "Grade unchanged: contested."
recheck_r5:
  date: 2026-12-19
  agent: skeptic
  verdict: fail
  reasons:
    - "Best counter-evidence, first bullet, says the review 'records no factor under that name' and offers relative deprivation as a stand-in for lost significance. That is true of the library note and false of the source. Wolfowicz and colleagues pool a factor named Significance quest: r = .14 for radical attitudes (95% interval .08 to .21, k = 10, N = 2,165; Table 5) and r = .11 for radical intentions (.06 to .17, k = 4, N = 1,603; Table 6), with no row for behaviour in Table 7; trim-and-fill gives .09 and .12 (Table 13). Both sit in the review's small tier. This is the most direct outside estimate of the card's own motive, it is smaller than the r = .34 the card cites from da-silva-2023, and the card does not state it. Read by the skeptic in the Europe PMC full text of PMC10121227 on 2026-12-19."
    - "Same bullet: 'Recent job loss could be read as a loss of standing. That reading is this card's.' The review's authors make that link themselves: their discussion names job loss and discrimination as events that bring a loss of significance, and says the quest may not show the strongest direct link to radicalization by itself but mediates other factors (discussion around Figure 9; section 2.2.5 defines the factor). The attribution is wrong."
  fix_needed:
    - "Librarian first: add to wolfowicz-2021-radicalization-risk-factors the Significance quest rows of Tables 5, 6 and 13, the absence of a Table 7 row, the section 2.2.5 definition and the discussion passage on loss of significance."
    - "Theorist then: replace the relative-deprivation stand-in and the two 'this card's reading' sentences with the direct estimates and the authors' own reading; say in Evidence that the two meta-analyses differ on the size of the quest link (.34 against .14 and .11) and why that may be (different samples and outcome definitions; state only what the notes record). The grade stays contested."
  checked:
    - "All other figures in the three wolfowicz passages match the full text: .63 (k = 2), .39, .37 (k = 2), .35 (.10 to .56), deviant peers .30 and radical attitudes .30 (Table 7); individual relative deprivation .11 (k = 15), collective .16 (k = 19) and .36 (k = 17); commitment in the moderate tier for intentions; thrill-seeking .19 for behaviour; sections 6.2.7 and 7.4.1. No p < .001 is cited for unemployment; 'largest estimates belong to ordinary crime' is gone. Template sections complete. No 7-word run shared with the full text."
  fixes:
    - "'found no single strong one' was wrong as worded (the review has a large tier, for example prior incarcerations .63); now 'no single factor that marks the person who radicalizes', the note's thesis."
    - "'only the top estimate is clearly crime-linked' reworded to 'of the three largest estimates only the first is crime-linked', since criminal history (.35) follows in the same sentence."
theorist_fix_r5f:
  date: 2026-12-19
  agent: theorist
  scope: "Theorist fix pass 5, gate 5 (work/gate5/theorist-pass5.md), item 8, answering recheck_r5 (fail)."
  changes:
    - "Evidence: new bullet with the review's direct pooled estimates for significance quest. r = .14, interval .08 to .21, k = 10, N = 2,165 (wolfowicz-2021-radicalization-risk-factors, Key findings, block 'Significance quest, as this review pools it', Table 5); r = .11, .06 to .17, k = 4, N = 1,603 (Table 6); small tier .10 to .30 (Method, Tiers, section 6.3; Key findings, 'Where the rows sit'); no Table 7 row (Key findings, 'Behaviour'); trim-and-fill .09 attitudes and .12 intentions (section 6.3.6, Table 13); leave-one-out .17 and .12 (section 6.3.5, Table 12); observational studies from OECD countries (Method)."
    - "Evidence: new bullet on the gap between the two meta-analyses. .34 is the quest estimate of da-silva-2023-significance-quest-meta (Key findings; all 42 studies measured intention, Replication and critique, OSF preprint p. 13), so it belongs to intentions; .11 is the like-for-like figure and .14 is for attitudes (wolfowicz-2021, Tables 5 and 6). Possible reasons are limited to what the notes record (da-silva-2023: 17 reports, many primary studies from the theory's authors, 9 experiments, measurement-dependent results; wolfowicz-2021: observational only; section 7.1.1 remark on excluded studies). The absence of a test of the gap carries a searched list."
    - "Evidence, Grade paragraph: rewritten with the check against the solid rule. Two independent meta-analyses exist; the grade stays contested because they disagree on size, are correlational on attitudes and intentions with no behaviour estimate, the mediation step is untested (wolfowicz-2021, Key findings, 'What that passage is and is not'), and the first pool leans on the theory's authors (da-silva-2023, Replication and critique). The two absence statements in the paragraph now end in searched lists."
    - "Best counter-evidence, first bullet: 'Recent job loss could be read as a loss of standing. That reading is this card's ...' replaced by the authors' own remark that recent job loss and unemployment can bring a loss of significance, citing Jasko and colleagues 2016, labelled a remark and not a pooled estimate (wolfowicz-2021, Key findings, 'How the authors read these results', section 7.1.1)."
    - "Best counter-evidence, first bullet: the relative-deprivation stand-in and 'the note records no factor under that name' removed. In their place: the direct estimates (.14 and .11, Tables 5 and 6), no behaviour row (Table 7), trim-and-fill (.09 and .12, Table 13), the gap to da-silva's .34, and relative deprivation kept only as a labelled comparison: collective .36 (.26 to .44, k = 17, Table 6) against .11 for intentions, intervals not overlapping; .16 and .11 against .14 for attitudes (Key findings, 'Read side by side'). The authors' mediation remark added as interpretation with no mediation test and a concept diagram only (section 7.1.1, passage around Figure 9; Key findings, 'How the authors discuss it' and 'What that passage is and is not')."
    - "On the brief's '.34 (relative deprivation)': the card never printed .34 for relative deprivation. Its .34 is the quest estimate from da-silva-2023 (Evidence). The largest relative deprivation estimate in the note is .36 (collective, intentions, Table 6), which the card already carried and still carries."
    - "Grade unchanged: contested."
recheck_r5f:
  date: 2026-12-19
  agent: skeptic
  verdict: minor
  scope: "Every sentence listed in theorist_fix_r5f, checked against the wolfowicz-2021 and da-silva-2023 notes and against both full texts. The whole card was read once for sentences the rewrite left inconsistent; the rest was not re-audited."
  checks:
    - "Sources opened 2026-12-19: Wolfowicz 2021 full text, PMC10121227, through NCBI efetch db=pmc (HTTP 200, 1,215,979 bytes); da Silva 2023 open preprint, osf.io/6muyd (20 pages)."
    - "Table 5: significance quest .14, .08 to .21, k = 10, N = 2,165; individual relative deprivation .11, .06 to .16, k = 15; collective .16, .12 to .19, k = 19. Table 6: significance quest .11, .06 to .17, k = 4, N = 1,603; collective relative deprivation .36, .26 to .44, k = 17; commitment .43 (moderate tier). Table 7: 33 rows read, none for significance quest; .63 (k = 2), .39, .37 (k = 2), .35 (.10 to .56), .30, .30, thrill-seeking .19. Table 13: .09 (attitudes, 4 imputed) and .12 (intentions, 1 imputed). Table 12: .17 and .12. Tiers in section 6.3. All match the card."
    - "Section 7.1.1: the job-loss remark (recent job loss and unemployment can bring a loss of significance, citing Jasko and colleagues 2016) is in the behaviour paragraph and is a discussion remark. The mediation sentence follows Figure 9, which is a concept diagram of masculinity-related factors; the review reports no mediation test. The remark on studies left out for setting or outcome is in the same passage. The card presents all three as the authors' interpretation."
    - "da Silva preprint: r = .34 for the quest; all assessments of violent extremism were behavioural intentions; 33 cross-sectional and 9 experimental studies. So .34 and .11 are both intention figures, as the card says."
    - "Reasons for the .34 against .11 gap: each one is in the two notes (17 reports, primary studies from the theory's authors, 9 experiments, measurement-dependent results; observational only; excluded studies). The card adds none of its own, and its absence statement is scoped to the two notes."
    - "Grade paragraph: follows the rules. Two verified meta-analyses with different first authors exist, but the card's claim (motive, narrative and network deciding action) is wider than what they cover, they disagree on size, neither has a behaviour estimate and the mediation step is untested. Contested stands."
    - "Absence statements re-run: library grep for preregist in notes that mention significance, radicalization or extremism (16 notes; only kruglanski-2022 concerns this theory and says none was found); ledger/claims grep for significance quest (no hit)."
    - "Template: all ten sections present. All seven sources are verified: true. Copying: no 7-word run shared with the Wolfowicz full text or the da Silva preprint (script check)."
  fixes:
    - "Evidence and Best counter-evidence: 'leaves intentions at .12' read as if the figure had been .12 before; it was .11. Now 'puts intentions at .12, about where it was'."
  advisory:
    - "For the librarian, then the theorist: the da Silva preprint says its 13 quest studies mostly measured the quest with an obsessive-passion subscale, that the link was stronger with that measure, and that those items may reflect commitment to an ideology more than a quest for significance. The Wolfowicz review pools obsessive passion as a separate factor (.50 for intentions, k = 5, Table 6). This likely explains much of the .34 against .11 gap. It is not in the da-silva-2023 note, so the card could not state it."
---
## Claim
People want to matter to those who share their values, and when that want is switched on, a narrative and a network decide what they do about it; the motive taken alone predicts extreme action weakly.

## Mechanism
1. Need. Every person wants worth in the eyes of a valued group. [[kruglanski-2022-significance-quest-theory]]
2. Activation. The quest is switched on by a loss of significance or by a chance to gain it. [[kruglanski-2022-significance-quest-theory]]
3. Narrative. A story endorsed by the group names the act that earns worth. In violent movements the story names violence. [[kruglanski-2014-significance-quest]]
4. Network. People around the person validate the story and reward the act.
5. Commitment. The person acts to show devotion to the value. Other concerns are pushed aside.
6. The result is graded. Approving of an act is a lower degree than doing it. [[kruglanski-2014-significance-quest]]

## Boundary conditions
- All three parts are required. A person with the need but no narrative and no network has no route.
- The need is constant across people; the act varies with the group's values. The same motive is said to drive sacrifice for a charity and for a militia. [[kruglanski-2022-significance-quest-theory]]
- Evidence is mostly on attitudes and stated intentions, not on violent acts. [[da-silva-2023-significance-quest-meta]]
- Evidence concentrates on violent extremism. The general version is mostly argued.
- How the variables are measured changes the result more than who is sampled. [[da-silva-2023-significance-quest-meta]]

## Evidence
- Founding papers: a 2014 theory paper on radicalization and a 2022 general statement. Both come from the theory's own team and cite its own studies. No pooled effect in either abstract. [[kruglanski-2014-significance-quest]] [[kruglanski-2022-significance-quest-theory]]
- Outside meta-analysis, 17 reports with 42 studies. All pooled links to violent extremism were significant. The quest showed a strong association, narrative and network moderate ones, and the need itself a low one. Pooled correlations in the authors' open preprint: quest r = .34, network r = .26, narrative r = .24, need r = .15. Of the 42 studies, 33 were cross-sectional. [[da-silva-2023-significance-quest-meta]]
- A second outside meta-analysis pools the factor by name. A Campbell review of observational studies from OECD countries reports significance quest at r = .14 for radical attitudes (95% interval .08 to .21, k = 10 effect sizes, N = 2,165; Table 5) and r = .11 for radical intentions (.06 to .17, k = 4, N = 1,603; Table 6). Both sit in the review's small tier, .10 to .30. Its behaviour table has no row for the factor, so the review gives no estimate linking the quest to radical behaviour (searched: the note's record of Table 7, 33 rows, none for significance quest). Bias checks: trim-and-fill lowers the attitudes figure to .09 and puts intentions at .12, about where it was (section 6.3.6, Table 13); leave-one-out gives .17 and .12 (section 6.3.5, Table 12). ([[wolfowicz-2021-radicalization-risk-factors]], Key findings, block on significance quest; Method for the inclusion rule.)
- The two meta-analyses differ on the size of the quest link. The first puts it at r = .34, and every one of its 42 studies measured violent extremism as an intention ([[da-silva-2023-significance-quest-meta]], Key findings; Replication and critique). The second puts it at .11 for radical intentions, the like-for-like outcome, and .14 for radical attitudes ([[wolfowicz-2021-radicalization-risk-factors]], Tables 5 and 6). So .34 and .11 belong to intentions and .14 to attitudes; neither review has a figure for acts. What the notes record that could bear on the gap: the first pool has 17 reports, many from the theory's own authors, includes 9 experiments, and found that results turned on how variables were measured or manipulated; the second pools observational studies only, and its authors say the quest's role was shown at length in studies their review left out, for setting or for outcome ([[wolfowicz-2021-radicalization-risk-factors]], Key findings, section 7.1.1). Neither note records a test of why the two figures differ, or how far the two pools share studies (searched: both notes, sections Method, Key findings and Replication and critique).
- Narrative review of exclusion experiments: brief exclusion, one form of significance loss, raised stated willingness to fight and die for a cause. Called initial evidence by its authors. [[pfundmair-2022-exclusion-radicalism]]

Grade: contested. Checked against the rule for solid on 2026-12-19: two verified meta-analyses from different first authors and labs now bear on the quest link, and both find it positive and significant. That would cover a narrow statement, that the quest correlates with radical attitudes and intentions. It does not cover this card's claim, for four reasons. The two reviews disagree on size, .34 against .11 for intentions. Both rest mostly or wholly on correlational designs and on attitudes or intentions, with no estimate for behaviour. The step the theory needs, that the quest carries the effect of a loss through a narrative and a network, is argued and not tested: the second review states it as the authors' interpretation and runs no mediation test. And in the first review many primary studies come from the theory's authors, and the first link, the need, is the weakest. That is real evidence on both sides, which is the rule for contested. No preregistered replication of the loss-to-extremism step was found (searched: Replication and critique of [[kruglanski-2014-significance-quest]], [[kruglanski-2022-significance-quest-theory]], [[da-silva-2023-significance-quest-meta]], [[pfundmair-2022-exclusion-radicalism]] and [[wolfowicz-2021-radicalization-risk-factors]]; library grep on 2026-12-19 for preregist in notes that mention significance, radicalization or extremism, which finds only the kruglanski-2022 note's own statement that none was found and notes on other topics). No ledger claim covers significance quest (searched: ledger/claims grep for significance quest and quest for significance, 2026-12-19).

## Best counter-evidence
- A Campbell review of 127 studies pooled more than 100 factors and found no single factor that marks the person who radicalizes; many factors each add a little ([[wolfowicz-2021-radicalization-risk-factors]], Thesis; Method, section 6.1.2). Of the three largest estimates for radical behaviour only the first is crime-linked: prior incarcerations r = .63, from only 2 effect sizes. Male gender (.39) and recent job loss (.37, also 2 effect sizes) rank above criminal history (.35, interval .10 to .56). Deviant or radical peers and radical attitudes are .30 each (Key findings, section 6.3.3, Table 7; What it changes in the map). The top of that ranking is biography and circumstance, not a measured motive, which cuts against a motive-first reading; the peers estimate fits the network leg. The review's authors themselves tie recent job loss, and unemployment more broadly, to a loss of significance, citing Jasko and colleagues 2016 (Key findings, section 7.1.1). That is a remark in their discussion, not a pooled estimate, and the job-loss figure rests on 2 effect sizes. The motive itself is absent from that ranking: the behaviour table has no row for significance quest (searched: the note's record of Table 7, 33 rows). Where the review does pool the factor by name, the estimates are small: r = .14 for radical attitudes (interval .08 to .21, k = 10, N = 2,165; Table 5) and .11 for radical intentions (.06 to .17, k = 4, N = 1,603; Table 6). Trim-and-fill lowers the attitudes figure to .09 and puts intentions at .12, about where it was (section 6.3.6, Table 13). These estimates are well below the r = .34 of the supportive meta-analysis, which belongs to intentions. In the same tables a neighbouring factor does better on intentions: collective relative deprivation is .36 (interval .26 to .44, k = 17; Table 6) against the quest's .11, and the two intervals do not overlap. For attitudes the three sit close together: .16 for collective and .11 for individual relative deprivation, against .14 for the quest (Table 5). Relative deprivation is a different factor, shown for comparison, not a stand-in for the quest. Commitment to a cause is in the moderate tier for intentions (section 6.3.2). The authors' own reading softens the small figures: by their account the quest need not be one of the strongest direct correlates of radicalization, because it works as a link through which other important factors act (section 7.1.1, passage around Figure 9). That is their interpretation, backed by citations. The review runs no mediation test, and Figure 9 is a concept diagram, not an estimate. The authors add that the data do not show that changing a factor would change the outcome (Replication and critique, sections 6.2.7 and 7.4.1). All of these are differences between groups in mostly cross-sectional samples, not forecasts (same section).
- Inside the supportive meta-analysis, the need for significance had a low association, r = .15, and publication bias was detected for that link. The theory's motive carries the least weight; narrative and network carry more. [[da-silva-2023-significance-quest-meta]]
- Field data favour networks over damaged selves. Freedom Summer volunteers who went had more ties than those who withdrew. [[mcadam-1986-high-risk-activism]] The author's later paper on the same files models a tie as support for or opposition to the decision, not mere contact; same applicant pool, one source. [[mcadam-1993-social-ties-activism]] Nazi Party entry was faster in towns with denser associations, a finding that is itself disputed. [[satyanath-2017-bowling-for-fascism]]
- A need that explains heroism and atrocity alike is hard to falsify. This is the librarian's reading, not a published critique.

## Rival explanations
- Selection, not influence. Networks recruit people already disposed to act. The narrative did not convert them; it found them.
- Independent people responding to the same signal. A real grievance, such as a war or a policy, moves many people separately. They do not need a quest for worth to react.
- Ordinary incentives. Pay, protection, adventure or criminal opportunity explain some joining. The risk-factor review points this way for behaviour: criminal history .35, and thrill-seeking .19 ([[wolfowicz-2021-radicalization-risk-factors]], Key findings, section 6.3.3, Table 7). It has no measure of pay or protection.
- Neighbouring needs. Belonging, status or certainty may do the work. Significance overlaps with status but is tied to shared values, not rank. See [[need-to-belong]], [[status-seeking]], [[uncertainty-identity]].
- Reverse cause. People who have joined describe their past as empty, because the group's story teaches them to.

## Real example
Interwar Germany. A study of 229 towns and cities related the density of clubs and associations to the speed of entry into the Nazi Party. One standard deviation more association density went with at least 15 percent faster entry. In states with more stable governments the link was absent. [[satyanath-2017-bowling-for-fascism]] The study measures the network leg only. It has no measure of felt significance, and the wider claim that social capital fuelled the Nazi rise is under methodological dispute. It shows why the motive cannot be read alone: the party spread along existing ties.

## How to use it
- Analysis: for any committed crowd, fill three boxes. What loss or opening raised the wish to matter? What story names the worthy act? Who applauds it? An empty box means a weaker forecast.
- Prevention: offering another route to worth inside the same values follows from the model. The risk-factor review does not test this: its authors say their correlations do not show that changing a factor would change the outcome ([[wolfowicz-2021-radicalization-risk-factors]], Replication and critique, sections 6.2.7 and 7.4.1).
- Marketing and sales: people support causes and products that let them matter to a group they value. Use true stories of real contributors and real results. Do not stage humiliation to sell the remedy.
- Trading: holders in some retail campaigns describe holding as a stand for a cause. That is a narrative plus a network. See [[meme-stocks]]. Untested here; mechanism only.

## How it fails or backfires
- Screening individuals for a "need to matter" would flag almost everyone.
- Public humiliation of a group can activate the quest it was meant to suppress.
- Countering the narrative without touching the network leaves the applause in place.
- The label explains any outcome after the fact. Use it only with a prediction stated in advance.

## Diagnostic questions
1. Was there a datable loss or opening before commitment rose?
2. What act does the group's story name as the way to count?
3. Who rewards that act, and how visibly?
4. Did the person have ties to members before the loss?
5. Would ordinary incentives explain the same behaviour?
6. Is the account of past emptiness given before joining or only after?
