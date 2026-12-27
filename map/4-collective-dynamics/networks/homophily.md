---
id: homophily
type: model-card
title: Homophily
branch: 4
grade: contested
sources: [mcpherson-2001-birds-of-a-feather, kossinets-2009-origins-homophily, wimmer-2010-beyond-racial-homophily, shalizi-2011-homophily-contagion, aral-2009-influence-homophily, gonzalez-bailon-2023-ideological-segregation, bakshy-2015-ideologically-diverse-news, nyhan-2023-like-minded-sources, freiling-2025-industry-control-reply, lyons-2011-evidence-poor-medicine, cohen-cole-2008-obesity-contagious, christakis-2013-social-contagion-theory, christakis-2007-spread-obesity, cohen-cole-2008-implausible-network-effects, vanderweele-2011-sensitivity-contagion, bagchi-2024-algorithms-curb-misinformation, van-woerden-2020-roommate-bmi, yakusheva-2011-freshman-15-peer-effects, frijters-2019-roommate-health-outcomes, eisenberg-2013-roommate-mental-health-contagion]
related: [clustering-and-weak-ties, echo-chambers, schelling-tipping, group-polarization, affective-polarization, ingroup-and-outgroup, social-identity-theory, simple-versus-complex-contagion, network-degree-and-hubs, cumulative-advantage, social-proof]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-27
o3_p8: {date: 2026-12-27, added: [van-woerden-2020-roommate-bmi, yakusheva-2011-freshman-15-peer-effects, frijters-2019-roommate-health-outcomes, eisenberg-2013-roommate-mental-health-contagion], changed: "Real example: the three held roommate studies of weight added with design, sample, sign and what was read, and the ledger sentence now gives both reasons for the grade; Evidence: closeness among assigned roommates added as a measured case of selection inside an assigned tie; Rival explanations: pointers to the assignment tests; Diagnostic question 4: ask how peers were assigned and who grew close; grade untouched"}
skeptic_o3_p8: {date: 2026-12-27, checked: "git diff HEAD read whole. Every added sentence against the four notes and against the sources: Eisenberg author manuscript (PMC4381550: 1,641, housing offices, similar baseline mental health and closeness worded somewhat more likely, weak contagion overall), van Woerden full text (PMC7685435: 104 in 52 rooms, staff-measured, 0.06 with 95% CI 0.02 to 0.10 from T2 to T4, habits survey, P = 0.048), Frijters accepted manuscript at LSE (Table 3 with controls: -0.113, SE 0.049, 214) and its abstract at PubMed, Yakusheva abstract at PubMed (women, one private Midwestern university, negative, no sample size). The five impact bullets: cured; grade paragraph untouched as ruled. Sibling claim read as it stands: same count (one held roommate study of weight for, two against), same figures and caveats. Library grep: three held roommate notes on weight, none typed replication, meta-analysis or large-preregistered; no note of that type tests homophily. Grade rule: contested stands. Labels, sources and links by script. wording_check --offline --cross: 0 prose hits; own 7-word run test against both full texts: 0 hits.", verdict: pass}
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 and 0345544 against the notes: christakis-2007, both cohen-cole-2008 notes, vanderweele-2011 (obesity fairly robust to hidden confounding; height, acne and headache easily explained away), lyons-2011, shalizi-2011, christakis-2013, bagchi-2024, freiling-2025, nyhan-2023, gonzalez-bailon-2023. The obesity example now carries the independent analysis on the other side and says it is not proof of spread. Replication and critique sections, carryback at score 3 and the two linked ledger claims (both contested today) read. wording_check --offline --cross: 0 prose hits.", verdict: pass}
carryback_p8: {date: 2026-12-26, added: [nyhan-2023-like-minded-sources, freiling-2025-industry-control-reply, lyons-2011-evidence-poor-medicine, cohen-cole-2008-obesity-contagious, christakis-2013-social-contagion-theory], thin_lines_changed: 1, twins_14: {date: 2026-12-27, added: [], thin_lines_changed: 1, changed: "the URL dataset was released to researchers, not public"}, r2_sign34: {date: 2026-12-27, added: [christakis-2007-spread-obesity, cohen-cole-2008-implausible-network-effects, vanderweele-2011-sensitivity-contagion, bagchi-2024-algorithms-curb-misinformation], thin_lines_changed: 0, changed: "obesity example: the independent analysis on the other side added, so the example is no longer one-sided"}, r7_twins: {date: 2026-12-27, added: [], thin_lines_changed: 0, changed: "Platform-studies bullet: the silence on emergency changes limited to the 2023 papers; Real example: Add Health named and the original authors' 2008 reply added; grade untouched"}}
skeptic_twin_r7: {date: 2026-12-27, checked: "Platform bullet against the 2026 project paper (PMC13418747) and the freiling-2025 note; obesity bullet against the reply of the original authors (PMC2597062): three of five models, 0.033, p = 0.02. Contested stands. Sources, links and grade labels by script; wording_check offline: 0 prose hits", verdict: pass}
skeptic_recheck_p8: {date: 2026-12-26, checked: "git diff ebc3b01: one body sentence changed and split in two (Evidence, Gonzalez-Bailon bullet). Compared with the Method and Key findings of the gonzalez-bailon-2023-ideological-segregation note (verified true; status draft only because its g-k signature is not yet written): aggregated data on 208 million United States Facebook users in 2020, unchanged; segregation is high and rises at each of three layers, what a user could have seen, what the feed showed, and what the user engaged with. Order of the three steps, the figure and the link are kept. Grade labels: no mislabelled link. wording_check --offline --cross --paths: 0 prose hits in this file.", verdict: pass}
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "grade contested confirmed: no replication, meta-analysis or large preregistered study of homophily is in the library, so the rule for solid is not met; no ledger claim on homophily exists"
    - "re-fetched abstracts of mcpherson-2001, kossinets-2009 and wimmer-2010 on OpenAlex; statements match; numbers for aral-2009, bakshy-2015 and gonzalez-bailon-2023 match their verified notes"
    - "fix: boundary line on shared residence restated; the Wimmer abstract says co-residence shaped ties more than racial homophily, not that homophily is weaker where settings force mixing"
    - "caution: the claim sentence generalises the 'modest preference amplified by structure' reading from one university (Kossinets) and one college cohort (Wimmer); the card says the split is contested, which is fair"
glossary: {homophily: "the tendency for ties to form between similar people", choice homophily: "similarity among ties that comes from preferring similar others", induced homophily: "similarity among ties that comes from whom a person can meet", homogeneity: "the observed sameness of a network, whatever caused it", focal closure: "ties formed through a shared setting such as a class, team or residence"}
theorist_fix_p8:
  date: '2026-12-26'
  agent: theorist
  triage:
  - 'work/cross-triage-rest.md (item R5, copied wording): homophily, 1 row (reword)'
  opened:
  - 'Note gonzalez-bailon-2023-ideological-segregation read (Method; Key findings; verified true, note status draft): three layers, segregation rises at each.'
  changes:
  - 'Evidence, Gonzalez-Bailon bullet: the result sentence reworded in my own words. Meaning, numbers, names, hedges and links unchanged.'
  run_check: 'python3 tools/wording_check.py --offline --cross on this file after the edit: no prose hit on a changed line.'
  status_change: 'verified to draft, reviewer_agent cleared; needs the skeptic recheck.'
---
## Claim
People are tied to similar others far more often than chance would produce, and this sameness comes from a modest preference amplified by who meets whom, not from preference alone.

## Mechanism
1. Opportunity comes first. Neighbourhoods, schools, workplaces and groups put similar people in the same place ([[mcpherson-2001-birds-of-a-feather]]).
2. Within the people one can meet, a small preference for similar others tilts which ties form.
3. Friends of friends meet. Shared settings produce more ties. Both kinds of closure copy the existing tilt ([[kossinets-2009-origins-homophily]]).
4. Ties between dissimilar people end sooner, so the pattern hardens ([[mcpherson-2001-birds-of-a-feather]]).
5. Over many rounds, a modest bias compounds into strong sorting. The logic matches [[cumulative-advantage]] and [[schelling-tipping]].
6. Sorted networks narrow what each person hears.
7. Sorting also makes behaviour cluster with no influence at all. Similar people do similar things. This is the main trap in reading network data ([[shalizi-2011-homophily-contagion]]).

## Boundary conditions
- Reported across marriage, friendship, work, advice and support ties ([[mcpherson-2001-birds-of-a-feather]]).
- Strength differs by dimension. The review ranks race and ethnicity first, then age, religion, education, occupation and gender. This is a ranking of outcomes, not of preferences.
- Shared settings can outweigh it. In one college cohort, living in the same residence shaped ties more than racial homophily did ([[wimmer-2010-beyond-racial-homophily]]).
- Crude categories mislead. People may sort at a finer level inside a broad category.
- Online, sorted friend networks still pass some opposing content ([[bakshy-2015-ideologically-diverse-news]]).

## Evidence
- [[mcpherson-2001-birds-of-a-feather]]: narrative review of the sociological literature. No pooled effect sizes.
- [[kossinets-2009-origins-homophily]]: longitudinal data from one university community. Very similar pairs were more likely to form a tie. Tie formation was strongly shaped by friends of friends and by shared classes or groups.
- [[wimmer-2010-beyond-racial-homophily]]: one college cohort on Facebook, modelled with several mechanisms at once. Shared residence, reciprocity, closure and non-racial similarity each shaped ties more than racial preference did.
- [[bakshy-2015-ideologically-diverse-news]]: 10.1 million United States Facebook users. Friend networks were ideologically sorted.
- [[gonzalez-bailon-2023-ideological-segregation]]: aggregated data on 208 million United States Facebook users in 2020. Ideological segregation in political news was high. It grew at each step: from what users could have seen, to what their feeds showed them, to what they engaged with.
- [[nyhan-2023-like-minded-sources]]: the same collaboration, so not a separate source. Like-minded sources supplied the majority of what United States Facebook users saw in 2020. In a preregistered field experiment with 23,377 users, cutting that content by about one third had no measurable effect on eight attitude outcomes.
- [[eisenberg-2013-roommate-mental-health-contagion]]: 1,641 first-year students at two United States universities, with roommates assigned by the housing offices. The study was built to test whether mood spreads, and found little. A side analysis bears on this card: roommates who started with similar mental health were somewhat more likely to grow close. That is step 2 of the mechanism measured inside a tie that began by assignment. Mental health is self-reported, and no size was read for the closeness result.
- Grade. The pattern is reported by independent teams with different data, and no source in the library disputes that it exists. But the library holds no replication or meta-analysis of it. The one held study typed large-preregistered is the like-minded-sources experiment, which describes exposure on one platform and tests what reducing it does; it does not test how ties come to be alike. By the grading rule the card is contested. The split between preference and opportunity is contested on the evidence as well.

## Best counter-evidence
- Sameness is not preference. In the best decomposition available here, racial preference was one mechanism among several and not the largest ([[wimmer-2010-beyond-racial-homophily]]).
- Sorted networks do not seal people in. Friends still supplied cross-cutting news, and individual choice of what to click limited exposure more than feed ranking did ([[bakshy-2015-ideologically-diverse-news]]). The ledger claim [[echo-chambers-enclose-most-users]] is graded contested and leans toward dead.
- The platform studies rest on internal classifiers that outsiders cannot audit ([[gonzalez-bailon-2023-ideological-segregation]]). A published letter adds that the platform ran emergency ranking changes during the study window that the project's 2023 papers did not mention ([[freiling-2025-industry-control-reply]]); a 2026 paper from the project does mention them (same note), and the authors' own letter in that exchange was not read. The point was first made by another team about a companion feed experiment ([[bagchi-2024-algorithms-curb-misinformation]]). The source note records an analysis by a separate team, using URL data that Facebook released to researchers for 2017 to 2020, that also finds an ideological gap in news engagement; it has no source note.
- Homophily and influence cannot be separated in ordinary observational data, in either direction ([[shalizi-2011-homophily-contagion]]).

## Rival explanations
- Opportunity, not taste. People befriend those nearby. Nearby people are similar because institutions sorted them first.
- Influence, not selection. Friends may become alike after the tie forms. Then similarity is an effect of the tie, not its cause. Assigning the tie is the test. For weight it has been run on roommates, with mixed signs (Real example).
- Selection, not influence. The reverse case, and the usual error: clustered behaviour is read as spread when similar people simply chose each other. One large matched-sample study found that earlier methods overstated peer influence by 300% to 700% ([[aral-2009-influence-homophily]]). Selection also returns inside an assigned tie: roommates with similar mental health at the start were somewhat more likely to grow close ([[eisenberg-2013-roommate-mental-health-contagion]]).
- Independent people responding to the same signal. Friends share a city, an employer and a news diet. They act alike because the same outside event reached each of them.

## Real example
Obesity clusters among friends in a long-running United States cohort. The original authors read this as spread from person to person ([[christakis-2007-spread-obesity]]). Critics showed that the method could not separate spread from friends being alike or sharing surroundings ([[shalizi-2011-homophily-contagion]], [[lyons-2011-evidence-poor-medicine]]). A rerun of the model on Add Health, a national study of adolescents, found an effect that could not be told from zero once shared context was added. The original authors answered in the same issue that three of the rerun's five models come close to their own result, and that their own run on those data stays positive ([[cohen-cole-2008-obesity-contagious]], Replication and critique; one side of the dispute). The authors of the rerun also showed that such a model makes height, acne and headaches look contagious until shared surroundings are controlled ([[cohen-cole-2008-implausible-network-effects]]). An independent sensitivity analysis points the other way for obesity: hidden similarity or shared surroundings would have to be fairly strong to explain that estimate away, while the height, acne and headache results fall easily ([[vanderweele-2011-sensitivity-contagion]]). Robustness is not proof of spread. The test that removes friend choice, assigning the peer, has been run on college roommates, and the three held studies of weight disagree in sign. At one public United States university, 104 first-year students in 52 rooms were weighed by staff. A heavier roommate at the start went with more gain: roommate BMI by time 0.06 (95% CI 0.02 to 0.10) on the student's BMI path from late autumn to late spring ([[van-woerden-2020-roommate-bmi]]; the assignment was partly matched, see diagnostic question 4). Among women at one private United States university, a heavier roommate went with a smaller gain ([[yakusheva-2011-freshman-15-peer-effects]]; abstract only, no sample size or number read). Among 214 men at a college in Kolkata where rooms are allotted at random, each extra kilogram of the roommates' average admission weight went with 0.113 kg less current weight (SE 0.049) ([[frijters-2019-roommate-health-outcomes]]; accepted manuscript, whose abstract words the result as no significant effect on weight gain). So that study shows no positive spread and a weak negative link. Roommates are an assigned tie, not chosen friends, and none of the three is a replication of the cohort result. In a 2013 review the original authors granted that current methods for causal inference on network data have known limits ([[christakis-2013-social-contagion-theory]]). The ledger claim [[network-contagion-of-obesity-and-happiness]] is graded contested on both counts: the cohort method cannot separate spread from selection, and the assignment studies disagree. The clustering is real. Its cause is not settled.

## How to use it
- Marketing: a customer's contacts resemble the customer. Referral programmes work partly because the network pre-selects likely buyers. That is targeting by selection. Do not report it as persuasion.
- Measurement: when adoption clusters among friends, discount any claimed peer effect heavily unless exposure was randomized.
- Sales: similarity between seller and buyer is a real basis of trust only when it is true. Faked similarity is out of scope.
- Trading: an investor forum is a sorted sample. Agreement there measures who joined, not what the wider market thinks. See [[echo-chambers]] and [[group-polarization]].

## How it fails or backfires
- A message tuned to a sorted group travels poorly outside it.
- Seeding inside one sorted cluster saturates it and stops at its border.
- Reading sameness as prejudice, or as contagion, leads to the wrong fix.

## Diagnostic questions
1. Did these people become alike after they met, or were they alike before?
2. Whom could they have met? What sorted them into the same place?
3. Is the similarity measured on a crude category that hides finer sorting?
4. Was exposure to peers assigned at random? Ask how. In one roommate study the authors call the assignment random, yet students who named no roommate were matched, in principle, on a short habits survey, and roommates were more alike in race or ethnicity than floormates (P = 0.048) ([[van-woerden-2020-roommate-bmi]]). Ask also which assigned pairs grew close, since closeness can itself be selected.
5. Could one outside event have reached all of them separately?
6. How much opposing content still crosses the tie?
