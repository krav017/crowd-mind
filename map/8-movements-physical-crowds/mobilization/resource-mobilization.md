---
id: resource-mobilization
type: model-card
title: Resource mobilization
branch: 8
grade: contested
sources: [mccarthy-1977-resource-mobilization, cress-1996-mobilization-margins, piven-1991-collective-protest, chenoweth-2017-structural-conditions, vanzomeren-2008-simca, agostini-2021-collective-action-meta, mcadam-1986-high-risk-activism, oliver-1985-critical-mass, mcadam-1993-social-ties-activism, mateo-2022-belarus-pre-existing-networks, opp-1993-dissident-groups-networks, cheng-2022-total-mobilization-from-below, us-doj-2016-neshoba-murders-report]
related: [political-opportunity, collective-action-framing, networked-protest, critical-mass, threshold-models, social-identity-theory, hoffer-true-believer, arendt-mass-atomization, riot-escalation, moral-outrage]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-27
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7: every changed or added sentence compared with its note (mcadam-1986, mcadam-1993, mateo-2022, opp-1993, cheng-2022, agostini-2021, us-doj-2016, and Robbins 2020 as recorded in the oliver-1985 note). The two known lines on Freedom Summer are cured: the purpose rests on the federal report and the 241 are applicants who withdrew. Both absence lines tried by grep over library/ and ledger/claims/ and hold. carryback.py at score 3, the critique sections of all cited notes and the sibling claim lists read for missing items; andrews-1997 and williamson-2011, held and not cited, opened and left as advisories. wording_check --offline --cross: 0 prose hits.", verdict: pass}
carryback_p8: {date: 2026-12-27, added: [mcadam-1993-social-ties-activism, mateo-2022-belarus-pre-existing-networks, opp-1993-dissident-groups-networks, cheng-2022-total-mobilization-from-below], thin_lines_changed: 0, r2_handon: {date: 2026-12-27, added: [us-doj-2016-neshoba-murders-report], thin_lines_changed: 0, changed: "Freedom Summer: the purpose now rests on the federal report; accepted applicants is now applicants who withdrew, as the 1986 note supports"}}
glossary:
  social movement organization: A formal group that collects and spends money, labour and contacts in pursuit of a movement's goal.
  social movement industry: All the organizations that pursue the same broad goal and compete for the same supporters.
  benefactor: An outside organization that gives a movement group money, space or staff.
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Opened all eight source notes; each is verified: true and status verified after this batch. Re-fetched the abstracts of McCarthy and Zald 1977, Cress and Snow 1996, McAdam 1986 and Chenoweth and Ulfelder 2017. Numbers match: 15 organizations in 8 cities, 720 and 241 applicants, 182 and 1,235 effects."
    - "Grade contested stands. The founding source is theory, the field test is one small-N study, and the two meta-analyses share an author and measure efficacy beliefs, not organizational resources. No ledger claim covers the model. The 1977 essay is framed as a founding essay with no data."
    - "No retraction flags on OpenAlex or Crossref. Counter-evidence (Chenoweth and Ulfelder, the injustice effect, Piven and Cloward) is stated fairly. Four rival explanations, ten sections, usable diagnostic questions. No text close to source wording. The markets line gives no price view."
  fixes:
    - "Real example: 'did not separate' overstated McAdam's abstract, which says participants were distinguished primarily by structural factors; softened."
---
## Claim

Movements rise and fall with the supply of money, labour, skills and organization, not with the level of grievance, which is fairly constant.

## Mechanism

1. Grievances exist in most populations most of the time. They are a poor guide to timing.
2. Resources vary: money, free time, meeting space, skilled organizers, media access, allies.
3. Organizations collect these resources and spend them on recruitment, events and pressure.
4. Organizations in one cause compete and cooperate like firms in an industry.
5. A few resource-rich people or groups pay the start-up cost. Others join once the action looks viable. This is the logic of [[critical-mass]].
6. Recruitment runs through existing memberships and friendships, not through isolated individuals.
7. When resources dry up, organizations die and activity falls, whatever the grievance.

## Boundary conditions

- The theory fits sustained, organized campaigns. It fits short, disruptive outbursts poorly. See [[riot-escalation]].
- It fits protest that scales online without formal organizations poorly. See [[networked-protest]].
- The kind and mix of resources matter, not only the amount.
- It says little about why people care. [[collective-action-framing]] and [[social-identity-theory]] cover that gap.
- It says little about the state. [[political-opportunity]] covers that gap.

## Evidence

- [[mccarthy-1977-resource-mobilization]]: the founding essay. A vocabulary and a set of propositions. No data.
- [[cress-1996-mobilization-margins]]: fieldwork on 15 homeless movement organizations in 8 U.S. cities. Three resource configurations marked the survivors. Support from benefactors secured survival. Small-N, one team, not replicated. The outcome is survival, not turnout.
- [[mcadam-1986-high-risk-activism]]: applications of 720 Freedom Summer volunteers and 241 applicants who withdrew. Those who went had more organizational memberships and more ties to other volunteers. This supports step 6. One campaign. A second paper, written with a colleague on the same applicants, argues that ties work by backing or opposing a person's decision, not by contact alone [[mcadam-1993-social-ties-activism]]; it shares the data and counts with the first.
- [[mateo-2022-belarus-pre-existing-networks]]: Belarus, August 2020. Per the abstract, networks that already existed in a town help explain which towns rose in the first week. A different author, country and decade, and the same direction as step 6. Early towns may differ in other ways too.
- [[oliver-1985-critical-mass]]: formal model and simulations. It shows why a few high-resource contributors can start action. No field data. A survey experiment put a made-up student protest to 880 undergraduates. On average, each extra participant was seen as adding less than the last, which is the case where the model expects free-riding and no take-off (Robbins, Matsueda and Pfaff 2020, recorded in the Oliver note; no source note). These were stated intentions.
- [[vanzomeren-2008-simca]] and [[agostini-2021-collective-action-meta]]: meta-analyses of 182 effects and of 1,235 effects. Belief that the group can succeed has a medium-sized effect on collective action. This is a psychological proxy for resources. It is not a test of organizational resources. The two share an author and count as one source.

No replication, meta-analysis or preregistered test of the organizational claim is in the library. No ledger claim covers it. The grade is contested.

## Best counter-evidence

- [[chenoweth-2017-structural-conditions]]: resource variables gave only some power to predict the onset of major nonviolent uprisings. The political opportunity model did better. Forecasts for 2011 and 2012 were mixed for every model.
- [[vanzomeren-2008-simca]]: felt injustice has a medium-sized effect on participation. The founding essay set grievance aside. Grievance, as felt, is not a constant.
- [[opp-1993-dissident-groups-networks]]: Leipzig, 1989, by a later survey of residents. Opposition groups could not shape what moved the population, and their own members had weak incentives to march. Friends, not organizations, were the main setting. This supports the friendship half of step 6 and goes against step 3.
- [[cheng-2022-total-mobilization-from-below]]: Hong Kong, 2019. Turnout was massive although the movement lacked organizational resources. The same paper finds civil society networks that had gone quiet after the 2014 protests and were woken by a threat. So the case counts against money and formal groups, and for ties built earlier.
- [[piven-1991-collective-protest]]: the theory, in the authors' word, "normalizes" protest. It plays down rule-breaking, which is what makes protest different from routine politics. Only the opening argument of this essay was verified.
- The Cress and Snow result cuts both ways: resources mattered, but outside money did not tame tactics, against one prediction in the debate.

## Rival explanations

1. **Independent people responding to the same signal.** A price shock, a court ruling or a police killing reaches everyone at once. Turnout rises without any organization doing the work.
2. **Selection, not influence.** People already committed join organizations. Membership then marks commitment and does not cause turnout. McAdam's sample all applied first, so it cannot rule this out.
3. **Reverse causation.** Success attracts donors. Resources follow mobilization instead of producing it.
4. **Political opening.** The state weakens or divides, and every group mobilizes more, rich or poor. See [[political-opportunity]].

## Real example

Freedom Summer, 1964. A Mississippi civil rights organization, COFO, planned that summer's drive to register Black voters ([[us-doj-2016-neshoba-murders-report]]). People applied to take part, and some withdrew. McAdam argues that agreement with the cause made a person readier to go, but it was not what mainly separated those who went from those who withdrew. Those who went had more memberships, more past activism and more ties to other volunteers ([[mcadam-1986-high-risk-activism]]). Networks and organizations turned sympathy into bodies on the ground.

## How to use it

- Forecasting: rate a movement by its organizations, funding sources and trained people, not by the anger in the news. Hold the estimate loosely; structural forecasts of onset have been mixed.
- Marketing and community building: a customer community lasts when it has hosts, a budget and a meeting place. Enthusiasm alone decays. Recruit through existing groups.
- Sales: ask who inside the buying group has the time and standing to organize support. A sympathetic buyer without those resources rarely carries a decision.
- Markets: a campaign of retail investors or activist shareholders persists when someone pays coordination costs. This describes durability. It says nothing about price direction.

## How it fails or backfires

- It misses sudden events with no organization behind them.
- It treats large turnout as proof of capacity. Online tools can produce turnout without capacity.
- Formal organization can slow a movement and make it cautious. The evidence on this is disputed.
- Counting resources after a success explains nothing. Specify them before.

## Diagnostic questions

1. Who pays for this, and who does the unpaid work?
2. Which organizations existed before the first event?
3. Did participants know each other through earlier memberships?
4. Did activity change when funding or staff changed, with grievance constant?
5. Did resources arrive before the growth or after it?
6. Would a shared external signal explain the timing as well?
