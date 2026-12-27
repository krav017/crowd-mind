---
id: political-opportunity
type: model-card
title: Political opportunity
branch: 8
grade: contested
sources: [eisinger-1973-conditions-protest, chenoweth-2017-structural-conditions, meyer-2004-protest-opportunities, chenoweth-2011-why-civil-resistance-works, kuran-1991-now-out-of-never, anisin-2020-debunking-nonviolent-myths, lehoucq-2016-does-nonviolence-work, opp-1993-dissident-groups-networks, cheng-2022-total-mobilization-from-below, castro-2022-deterrence-or-defiance, steinert-threlkeld-2021-state-protester-violence, onursal-2026-arrests-delay-protest, kadivar-2018-unarmed-collective-violence, onken-2021-criticisms-civil-resistance, dworschak-2023-civil-resistance-streetlight]
related: [resource-mobilization, collective-action-framing, networked-protest, preference-falsification, threshold-models, informational-cascades, policing-legitimacy, riot-escalation, forecasting-and-calibration]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-27
o3_p8: {date: 2026-12-27, added: [dworschak-2023-civil-resistance-streetlight], changed: "Evidence: a bullet for the peer-reviewed re-analysis of the 2011 book's regressions, written from its note and the accepted manuscript (coefficients reproduce, nonviolent lead not statistically robust, estimate moves with the participation covariate, logged participation the firm predictor, no test of defection, verdict and limits); the book bullet now says that the book's numbers were re-run and points to that bullet; the grade paragraph narrows the no-replication line to the opportunity model, names the one replication among the sources and what it concerns, and points to the ledger claim on the book's success result. Grade unchanged"}
skeptic_o3_p8: {date: 2026-12-27, checked: "git diff HEAD read. Every added sentence compared with the dworschak-2023 note and with the accepted manuscript downloaded afresh (White Rose eprint 196441, 34 PDF pages; OpenAlex record opened, not retracted, 19 citing works): 323 campaigns 1900 to 2006, eight models, 134 in Models 7 and 8, coefficients reproduce, Model 8 not significant and Model 7 at the 10% level (Table 1), one added simulated failure and p above 0.1 (Figures 2 and 3), 0.963 against 1.620 (Table A.3), 0.387 (0.123) and 0.520 (0.166) at three stars (Table A.1), size as path and common cause (appendix A.5), the confounder test (Tables A.4 and A.5), the verdict with both hedges (p. 11). Text search of the hyphen-joined manuscript for defect, loyal, security force, soldier, army and elite repeated: no hit. Impact file bullets L7, L56 and L58: all cured, none over-corrected; the two 2026 preprints are named only through the sibling claim. Absence lines tried by grep over library/ (six notes name political opportunity, none typed replication, meta-analysis or large-preregistered) and ledger/claims/ (no claim on this model). Grade rule: one note typed replication joins the sources, on campaign success and not on this model, so contested stands. Sibling claim nonviolent-campaigns-succeed-more-often read as it stands (contested; agrees). Grade labels correct. wording_check --offline --cross: 0 prose hits; own 7-word run check against the manuscript: 0.", verdict: minor, fixes: ["Evidence, re-analysis bullet: 'the firm predictor' now reads 'a firm predictor' with the 1% level stated; Table A.1 also shows violent regime repression at three stars in both models, so participation is not the only firm covariate."]}
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7: every changed or added sentence compared with its note, the nine added sources included; the recount of 48%, 61% and 30% (anisin-2020), 149 countries (onursal-2026), five countries (steinert-threlkeld-2021) and 103 non-democracies (kadivar-2018) match, and each is marked observational. The absence line on a replication or meta-analysis tried by grep over library/ (six notes name political opportunity, none a replication or a meta-analysis) and the line on no ledger claim by grep over ledger/claims/; both hold. carryback.py at score 3 and the critique sections of all cited notes read for missing items. wording_check --offline --cross: 0 prose hits.", verdict: pass}
carryback_p8: {date: 2026-12-27, added: [anisin-2020-debunking-nonviolent-myths, lehoucq-2016-does-nonviolence-work, opp-1993-dissident-groups-networks, cheng-2022-total-mobilization-from-below, castro-2022-deterrence-or-defiance, steinert-threlkeld-2021-state-protester-violence, onursal-2026-arrests-delay-protest, kadivar-2018-unarmed-collective-violence, onken-2021-criticisms-civil-resistance], thin_lines_changed: 0}
glossary:
  political opportunity structure: The features of a political system that make protest more or less likely to be tolerated and to succeed.
  inverted-U relation: A pattern in which protest is highest at middle levels of openness and lower at both extremes.
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Opened the cited source notes; each is verified: true and status verified. Re-fetched the abstracts of Eisinger 1973, Chenoweth and Ulfelder 2017 and Meyer 2004. Numbers match: 43 cities, 120 incidents, six months in 1968, campaigns from 1900 to 2006."
    - "Grade contested stands. One 1973 city comparison and one forecasting study, neither replicated; the insider review reports mixed tests. No ledger claim covers the model."
    - "No retraction flags. Counter-evidence is stated fairly, including the mixed 2011-2012 forecasts and concept stretching. Five rival explanations, ten sections, usable diagnostic questions. No text close to source wording. No price view."
    - "Open item for the librarian: Goodwin and Jasper 1999 (Sociological Forum 14(1), 27-54), the main outside critique, still has no note; the card makes the stretching point without it."
  fixes:
    - "Removed mccarthy-1977-resource-mobilization from sources: the body never cites it."
    - "How it fails: 'concessions end mobilization faster than repression' was a comparative claim with no source; softened."
---
## Claim

Protest rises when the political system looks partly open to challenge, and it is lower where the system is fully closed or fully responsive.

## Mechanism

1. People weigh the expected cost of protest against the chance that it works.
2. In a closed system, repression is likely and success is unlikely. Few act.
3. In a fully open system, routine channels work. Protest is unnecessary.
4. In a mixed system, protest is tolerated and may pay. Activity peaks. This is the inverted-U.
5. Signals of an opening shift the estimate: a split among elites, a new ally, an election, a visible retreat by the police.
6. Early protest that goes unpunished is itself a signal. It lowers the perceived cost for the next group. See [[threshold-models]].
7. The opening can close. Repression or concession then ends the cycle.

## Boundary conditions

- The founding evidence is on protest, not riots. The founding paper notes that riot studies found no link to the political environment.
- The same opening can raise turnout and lower policy gains, or the reverse. Outcome and actor must be named in advance.
- People act on perceived openings. Perception can be wrong in both directions.
- The modern test covers major national nonviolent uprisings only, not local protest.
- Step 7 is not a rule. What repression does to the next protest differs by study: more protest after police violence in Chile in 2019 [[castro-2022-deterrence-or-defiance]]; more after mild force and less after severe force in five countries [[steinert-threlkeld-2021-state-protester-violence]]; a longer wait after arrests across 149 countries [[onursal-2026-arrests-delay-protest]]. All are observational. See [[policing-legitimacy]].

## Evidence

- [[eisinger-1973-conditions-protest]]: 43 U.S. cities, 120 protest incidents coded from newspapers over six months in 1968. Number and intensity of protests fit a curvilinear model better than a linear one. One country, one period, a thin count.
- [[chenoweth-2017-structural-conditions]]: four structural theories compared on the onset of major nonviolent uprisings, scored in and out of sample. The political opportunity model did best. Scores were not on the opened page.
- [[chenoweth-2011-why-civil-resistance-works]]: campaigns from 1900 to 2006. The book argues that broad participation pulls officials and security forces away from a regime. This fits step 5 as a process inside a campaign. It is observational, its coding is disputed, and its regressions have been re-run by an outsider (next bullet). One recount that adds older and left-out cases gives 48% success to nonviolent campaigns, 61% to those with unarmed violence and 30% to fully violent ones [[anisin-2020-debunking-nonviolent-myths]]. A reply grants that the dataset may fairly be questioned and adds no new count [[onken-2021-criticisms-civil-resistance]]. A review essay adds that a regime's own choices push an opposition toward or away from arms, so the method is partly an effect of the setting [[lehoucq-2016-does-nonviolence-work]].
- [[dworschak-2023-civil-resistance-streetlight]]: a peer-reviewed re-analysis by one author outside the book's team; the accepted manuscript was read in full. It re-runs the eight regression models of the book from the authors' own files, 323 campaigns from 1900 to 2006, with 134 in the two fullest models. The coefficients come out the same. The nonviolent lead is not statistically robust. Model 8, the fullest, shows no significant nonviolence effect. Model 7 is significant at the 10% level only, and one simulated failed nonviolent campaign added to it pushes most p-values above 0.1. His verdict is no robust statistical evidence that nonviolent campaigns won more often, and at most no difference. He does not say that violence works better. What matters for this card is participation. The nonviolence estimate depends on whether participation is held constant: 0.963 with that covariate and 1.620 without it, in Model 7 (Table A.3). The larger estimate is significant, and the author shows it is open to an unmeasured confounder. Logged peak participation is itself a firm predictor in the two fullest models, at 0.387 (standard error 0.123) and 0.520 (0.166), significant at the 1% level in both (Table A.1). So in those two models the data tie size to success more firmly than they tie method to success. They do not show the path. The author holds that size may be the route by which nonviolence works and also a common cause of method and success, so the estimate is biased with the covariate and without it (appendix A.5). The manuscript tests no defection by officials or security forces (text search on 2026-12-27 for defect, loyal, security force, soldier, army and elite: no hit). Limits: the same data as the book, no new sample, simulated cases.

No replication, meta-analysis or preregistered study of the opportunity model is in the library (grep of `library/` on 2026-12-27: six notes name political opportunity, none of those types). One note among this card's sources is typed as a replication, [[dworschak-2023-civil-resistance-streetlight]]. It re-runs the book's regressions of campaign success, not this model, and it cuts against their firmness. No ledger claim covers this model. The book's success result has its own claim, [[nonviolent-campaigns-succeed-more-often]] (contested), which also weighs two 2026 preprints on that result. Contested is the ceiling.

## Best counter-evidence

- [[meyer-2004-protest-opportunities]]: a review from inside the tradition. Definitions of opportunity vary from study to study. Few studies tested the idea against rivals. Those tests gave mixed results.
- [[chenoweth-2017-structural-conditions]]: forecasts for 2011 and 2012 were mixed for every model, including the best one. The authors conclude that agency deserves more weight than structure.
- [[kuran-1991-now-out-of-never]]: the 1989 revolutions surprised everyone, dissidents included. If openings were visible in advance, they should not have.
- [[opp-1993-dissident-groups-networks]]: in a survey of Leipzig residents about 1989, expected repression made no difference to who marched. Discontent weighted by a person's sense of political influence did. That goes against the cost half of step 1. The survey came a year later, after the regime had fallen.
- [[cheng-2022-total-mobilization-from-below]]: Hong Kong, 2019. Turnout was massive although the authors saw no visible opening and few organizational resources. They analyse threat and emotion as the drivers. A threat can do the work the model gives to an opening. One case, studied through people who turned up.
- The concept stretches. Almost any event can be called an opening after a protest succeeds. A claim that cannot fail explains little.

## Rival explanations

1. **Independent people responding to the same signal.** A stolen election or a price rise angers many people at once. They protest for that reason, not because the system opened.
2. **Selection, not influence.** Cities and countries with partly open systems differ in other ways: wealth, education, free press. Those traits may produce protest. Eisinger's design cannot separate them.
3. **Resources.** Organizations and money grew at the same time as the opening. See [[resource-mobilization]].
4. **Hidden preferences.** Opposition was already wide but concealed. A small event revealed it. Nothing in the structure changed. Direct measures of such hiding are mixed. See [[preference-falsification]].
5. **Reverse causation.** Protest forces the opening. Eisinger himself reads protest as a sign that a system is becoming more responsive. In 103 non-democracies from 1990 to 2004, riots went with political liberalisation [[kadivar-2018-unarmed-collective-violence]]. The design is observational, so the order of cause stays open there too.

## Real example

Eastern Europe, 1989. Regimes that had looked invincible faced open mass opposition that almost no one foresaw. An opportunity account points to signs that repression would not come. Kuran's account points to private dislike that became public once fear dropped. Both fit the record afterward. Neither was used to predict it. The case shows the model's main weakness: it explains well in hindsight.

## How to use it

- Forecasting: treat opportunity as one input that raises or lowers a base rate. Write down the signals before the event: elite splits, defections, unpunished early protest. Expect mixed accuracy.
- Marketing: a challenger brand gains ground when the incumbent shows a visible weakness and customers believe switching will work. Show real proof that others switched and were not worse off.
- Sales: inside a client firm, a reorganization or a new executive is an opening. Proposals that stalled can move. Ask what changed in who decides.
- Markets: shareholder campaigns and policy protests cluster around votes, leadership changes and regulatory reviews. This describes timing of pressure. It gives no view on prices.

## How it fails or backfires

- Hindsight labelling: calling any pre-protest condition an opening.
- Misread signals: organizers see an opening that is not there and meet repression.
- Country-year proxies hide local conditions.
- Concessions can end mobilization as surely as repression can.

## Diagnostic questions

1. What changed in the system before the first protest, and was it visible to participants then?
2. Did authorities tolerate early protest, and did turnout rise after that?
3. Are elites or security forces visibly divided?
4. Would a shared grievance shock explain the timing without any opening?
5. Was the opening named before the event or only after?
6. Which outcome is predicted: turnout, or policy gain?
