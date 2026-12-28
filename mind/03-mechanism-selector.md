---
id: 03-mechanism-selector
type: note
title: "Mechanism selector"
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-28
r6t_p8: {date: 2026-12-28, changed: "Lookup table, high-cost row: the trace now asks whether the adopting contacts come from separate clusters, with the two held structural-diversity results that branch 4 names. Branch 4, low-cost bullet: the held randomised result for reinforcement in a cheap act is added with its note. No grade label changed. Status verified to draft, reviewer_agent cleared."}
skeptic_r6t_p8: {date: 2026-12-28, checked: "git diff HEAD read: two places. Lookup table, high-cost row against the notes ugander-2012-structural-diversity (as corrected in this batch) and aral-2017-exercise-contagion, and both abstracts re-opened at OpenAlex today: the number of connected components predicts joining and neighbourhood size is generally negative once that is controlled; embeddedness and structural diversity explain the influence found and complex contagion does not. The row points to branch 4, which holds both links. Branch 4, low-cost bullet against the note lee-2025-complex-contagion-field-experiment and its abstract (OpenAlex, DOI 10.15195/v12.a28): direction and the free coupon match; no number added. Both table leads cured; the branch 4 lead was already done; branch 7 already names the two 2025 squeeze counts without weight. Neighbours: complex-contagion is contested today; the low-cost row of the table is not contradicted. wording_check offline cross - 0 prose hits; 7-word run test - 0 hits.", verdict: pass, advisory: "The table cell gives the two results without their design limit (neither study randomised the number of sources: one is observational, one uses a weather instrument), which 02 question 20 carries. One clause would match it at the next edit."}
skeptic_mind_final_p8: {date: 2026-12-26, checked: "git diff 6cdd6ba: branch 7 first bullet, the lookup-table row for low ambiguity with a unanimous group, and one Limits pointer. Ally row against the mori-2010-asch-without-confederates note (verified: true, status verified, a replication; Key findings: with sincere majorities unanimity made almost no difference), the card normative-conformity (Best counter-evidence), the claim conformity-under-ambiguity-and-unanimity (no independent confirming test in the library) and unified-model link 3 as fixed in a2c3bc2; library grep for unanimity, dissenter and ally found no second test. The row is right. Pointer to unified-model sections 1 to 3: right. Branch 7 against the cards forced-selling and short-squeezes, the notes wardlaw-2020-flow-pressure, coval-2007-asset-fire-sales, allen-2021-volkswagen-short-squeeze, schultz-2024-short-squeezes, sec-2021-gamestop-staff-report, brown-2022-crowded-trades and cai-2019-bond-herding, and the case gamestop-2021: the count of measured cases does not hold. validate.py: no label warning. wording_check: 0 prose hits.", verdict: fail, reasons: ["Branch 7, first bullet: the price effect of forced flows is said to be very small in the one measured case, fund outflows. The bullet names short-squeezes as one of its leaves, and that card holds two data studies of forced buying: allen-2021-volkswagen-short-squeeze (one squeeze, hand-collected data, market efficiency significantly worse) and schultz-2024-short-squeezes (recalls and forced closures in the lending market, with their cost). The case gamestop-2021 records a third measurement: short covering as a small part of buy volume that likely added to the price in discrete periods (sec-2021-gamestop-staff-report, pp. 25-26). So fund outflows are not the one measured case of a forced flow. Class W48.", "Same sentence: untested in this library for leveraged holders drops the scope the forced-selling card gives (leveraged holders facing margin calls, forced to sell). Short sellers in a squeeze are leveraged holders, and the notes above measure them. The line says more than the card.", "The exact correction is in work/recheck-mind-A-fails.md. The ally row and the pointer pass and need no change."]}
mind_final_p8:
  date: '2026-12-26'
  agent: theorist
  brief: work/brief-mind-final.md
  opened:
  - 'Card forced-selling; synthesis/unified-model.md sections 1 to 3 and 6.'
  - 'work/synthesis-signoff-fails.md (F2); note mori-2010-asch-without-confederates (Method, Key findings, Replication and critique; verified: true, status verified, a replication); card normative-conformity (Best counter-evidence); claim conformity-under-ambiguity-and-unanimity (Why this grade, What would change the grade). grep of mind/ for ally, dissent and unanimity: this row was the only copy.'
  changes:
  - 'synthesis: branch 7, first bullet now says the forced-flow leaves are thinly measured, as the forced-selling card and synthesis section 6 do. No number added.'
  - 'synthesis: Limits of this version, one pointer line to unified-model added.'
  - 'absence (sign-off F2, W55): Lookup table, row for low ambiguity with a unanimous group: the ally prediction now carries its limit. The library holds no independent confirmation, and the one independent test, with sincere majorities, went against it; the note is linked. The private-ballot test and the last sentence of the cell are unchanged.'
  run_check: 'python3 tools/wording_check.py --offline --cross --paths mind after the edits: 23 files scanned, 0 prose hits, 0 long quotes.'
  status_change: 'verified to draft, reviewer_agent cleared; needs the skeptic recheck.'
forced_flow_fix_p8: {date: 2026-12-26, changed: "Branch 7, first bullet (recheck fail F1): the count of one measured case of forced flows is gone. Rewritten from the cards forced-selling and short-squeezes, their four source notes and the case gamestop-2021: forced selling and forced buying are stated apart, and the absence is scoped to leveraged holders forced to sell by margin calls. No number added. reviewer_agent stays empty; status draft."}
skeptic_forced_flow_p8: {date: 2026-12-26, checked: "git diff f7afa23: one bullet changed (branch 7, first bullet); every sentence of it checked. Sources opened: cards forced-selling and short-squeezes; notes coval-2007-asset-fire-sales, wardlaw-2020-flow-pressure, allen-2021-volkswagen-short-squeeze, schultz-2024-short-squeezes, sec-2021-gamestop-staff-report, welch-2022-robinhood-crowd, house-financial-services-2022-game-stopped, brown-2022-crowded-trades, cai-2019-bond-herding, richardson-2013-stock-market-crash-1929 and kirilenko-2017-flash-crash; case gamestop-2021. Abstracts re-fetched today: Wardlaw and Schultz at OpenAlex, the Coval and Allen working papers at Crossref; none retracted. SEC staff report PDF re-opened at sec.gov and read at printed pp. 25-26: covering likely contributed in discrete periods; buying by short holders was a minor share of all buying. Forced selling: fund outflows, a very small fall and no reversal with the measure corrected, match Coval and Wardlaw in direction, scope and hedge. Forced buying: prices less efficient during one squeeze matches Allen; recall-driven squeezes rare in most stocks and costly to short sellers in the hardest to borrow matches Schultz. GameStop: covering a small part of buy volume matches the case and SEC p. 26. Absence lines run by grep of library, map and cases for margin call, fire sale, liquidation, deleveraging, forced sale, forced closure, short covering, squeeze, price pressure, price impact and leverage: no note, card or case holds a data study of margin calls forcing sales by leveraged holders, and none gives a size for the price rise from covering. One fix in place, wording only: the one data study on the forced-selling card became the one data study of forced sales on the forced-selling card, because the card also cites welch-2022-robinhood-crowd, a holdings study used as a negative case and not a study of forced sales. The count now equals the card (one empirical study and one critique of its method). No fact, number, grade or link changed. Rest of the file unchanged since the fail record and not re-read. validate.py: 0 errors, no label warning. wording_check --offline --cross: 0 prose hits.", verdict: minor}
r6_p8: {date: 2026-12-27, changed: "Branch 4: the two outside structural-diversity studies are named beside the contested complex-contagion claim, as in unified-model section 1. Branch 5: the peer-contagion claim is contested first for homophily, and the held roommate assignment studies are named as the second reason, with a pointer to rival 2. Branch 7, forced buying: the squeeze card base is given as theory and three sources, the SEC staff finding on short covering carries its hedge and its note link, and the two 2025 counts recorded in the Schultz note are named without weight. Branch 8: the one attitude shift shown for a deployed ranker is stated, issue views only, with its note, beside the small shift in feeling from reranking hostile posts. Lookup table, unanimous-group row: the held test is scoped to line-judgment tasks by a lab other than Asch's, and the payoff-task result on agreement among demonstrators is added, as in unified-model link 3. Lookup table, hidden-views row: a survey-sponsor trace added with the null recorded in the same note. No grade label changed. Status verified to draft, reviewer_agent cleared."}
skeptic_r6_p8: {date: 2026-12-27, checked: "git diff e38ced7 read in full: six changed places, every changed or added sentence compared with what it rests on. Branch 4 against the notes ugander-2012-structural-diversity and aral-2017-exercise-contagion, the card simple-versus-complex-contagion, the claim complex-contagion and unified-model section 1 item 6. Branch 5 against the claim network-contagion-of-obesity-and-happiness and the four roommate notes. Branch 7 against the cards short-squeezes and forced-selling, the notes allen-2021-volkswagen-short-squeeze, schultz-2024-short-squeezes (Replication and critique: the two 2025 counts) and sec-2021-gamestop-staff-report, and the case gamestop-2021 (pp. 25-26 as located there). Branch 8 against the notes gauthier-2026-x-feed-algorithm and piccardi-2025-feed-reranking, the card engagement-ranking, the claim algorithms-drive-polarization and unified-model section 1 item 8. Unanimous-group row against the notes mori-2010-asch-without-confederates and morgan-2012-social-learning, the claim conformity-under-ambiguity-and-unanimity and unified-model link 3. Hidden-views row against the note tannenberg-2021-autocratic-bias and the card preference-falsification. Abstracts re-fetched today at OpenAlex for Ugander, Aral, Morgan and Tannenberg: none retracted, direction and scope as written. Numbers 37, eight and 7 days read in their notes. Whole file: every link resolves; the grade of each of the linked cards and claims equals its label or the file default, by script and by reading; every absence and thinness line tried by grep over library, map, ledger, cases and frontier (margin calls and forced sales, a size for the price rise from covering, a second deployed-ranker attitude shift, a second test of unanimity or of a dissenter): all hold today. tools/carryback.py at score 3 and tools/absence_check.py read: no held study contradicts a line. Leads in work/r6-o3-leads.md for lines 87, 115, 124 and 131: applied or rightly declined; work/r6-leads.md has no entry for this file. No contradiction with unified-model as signed today. validate.py: 0 errors, no label warning. wording_check --offline --cross: 0 prose hits.", verdict: pass}
---
# Mechanism selector

Version 2. This file turns eight observable features into candidate model cards. It serves step 3 of [[01-reasoning-protocol]]. Every candidate is a link. Grades were read from the cards and ledger claims on the date above.

**Grade rule for this file.** Every card named below is `contested` unless a different grade follows it in backticks. A candidate from this tree is a lead to test, never a finding.

Every candidate must pass the step 4 check and face the rivals in [[04-rival-explanations]].

## How to use it

1. Score each of the eight features as high, low or unknown, using [[02-diagnostic-questions]].
2. Walk the tree below. Collect every candidate you reach.
3. Use the lookup table to see what else must be true for each one.
4. Keep three to five candidates. Always carry common signal as a standing rival.
5. Open each kept card before using it.

## Decision tree

**1. Ambiguity**

- If ambiguity is high:
  - and others' choices are visible in sequence, consider [[informational-cascades]]. The lab core is `solid` ([[lab-cascades-form-but-subjects-under-follow]]); the field claim is not.
  - and others' choices are visible but not ordered, consider [[informational-conformity]], [[social-proof]] and [[conformist-transmission]].
  - and skill is hard to see, consider [[prestige-bias]] and [[source-credibility]].
  - and no one acts while each waits for a cue, consider [[pluralistic-ignorance]] and [[bystander-intervention]].
  - and others' choices are not visible, favour common signal.
- If ambiguity is low and people still follow a unanimous group, consider [[normative-conformity]]. The narrow lab claim is `solid` ([[asch-minority-yields-to-wrong-majority]]): a minority of answers yield and most stay independent.

**2. Visibility of others' choices**

- If popularity counts are shown, consider [[cumulative-advantage]] and [[social-proof]].
- If public acts are visible but private views are hidden, consider [[preference-falsification]], [[pluralistic-ignorance]] and [[spiral-of-silence-model]].
- If a small group is visibly and consistently committed to a new convention, consider [[committed-minorities]] and [[minority-influence-and-conversion]]. No fixed share holds.
- If people are told what others do or that a behaviour is growing, consider [[descriptive-and-injunctive-norms]] and [[dynamic-norms]].

**3. Identity salience**

- If a shared identity is active:
  - consider [[social-identity-model-of-crowds]] and [[self-categorization-theory]]. Favouring the in-group is `solid` ([[ingroup-and-outgroup]], `solid`).
  - and an outgroup treats the whole crowd as dangerous, consider [[elaborated-social-identity-model]], [[riot-escalation]] and [[policing-legitimacy]].
  - and a threat falls on everyone present, consider [[shared-fate]] and [[collective-resilience]] before any panic story. See [[panic-myth]].
  - and members are anonymous, consider [[deindividuation-and-side]]: closer conformity to the local norm, good or bad.
  - and a leader is followed, consider [[identity-leadership-model]] and [[engaged-followership]] before [[charisma]] or [[demagoguery]].
  - and members accept high personal cost, consider [[identity-fusion]] and [[significance-quest]].
  - and the event is a ritual gathering, consider [[collective-effervescence]], [[festival-crowds]], [[pilgrimage-crowds]] and [[sport-crowds]].
- If no shared identity is active, drop the identity cards and look at information and incentives.

**4. Cost of the behaviour**

- If cost is low, consider simple spread under [[simple-versus-complex-contagion]], and [[structural-virality]]. Low cost does not rule reinforcement out: in one country-scale field experiment a second encouraged friend raised uptake of a free coupon by more than a second separate exposure would predict ([[lee-2025-complex-contagion-field-experiment]]).
- If cost is high:
  - consider reinforcement under [[simple-versus-complex-contagion]]. The ledger claim [[complex-contagion]] is `contested`. In two outside studies the variety of a person's contacts mattered more than their number ([[ugander-2012-structural-diversity]], [[aral-2017-exercise-contagion]]), so several adopting contacts are not the only trace to look for.
  - and people join at different levels of prior participation, consider [[threshold-models]] and [[critical-mass]].
  - and the act is protest, consider [[collective-action-framing]], [[resource-mobilization]], [[political-opportunity]] and [[networked-protest]].
  - and adoption came without reinforcement, suspect incentives or selection.

**5. Network clustering**

- If clustering is high and the behaviour is costly, reinforcement is plausible: [[clustering-and-weak-ties]].
- If clustering is high and views grow more uniform, consider [[group-polarization]], [[echo-chambers]] and [[bounded-confidence-models]]. That most users are enclosed is `contested` ([[echo-chambers-enclose-most-users]]).
- If clustering is low and spread is wide, consider simple spread, or broadcast through hubs: [[network-degree-and-hubs]], [[small-world-networks]] (`solid`).
- If similar people are linked, raise [[homophily]] before any contagion claim. [[network-contagion-of-obesity-and-happiness]] is `contested` first for this reason. The held studies that assigned college roommates add a second: for weight they disagree in sign, and the one on happiness found no spread (rival 2 in [[04-rival-explanations]]).

**6. Speed**

- If the change took minutes to hours:
  - and it happened in a market, consider [[forced-selling]], [[liquidity-cascades]] and [[short-squeezes]].
  - and it happened online, consider broadcast ([[structural-virality]]) or [[engagement-ranking]].
  - and it happened in a dense physical space, consider [[crowd-crush]] and [[crowd-density-and-flow]]. Collective motion at extreme density is `solid` ([[dense-crowds-move-collectively-without-intent]]).
  - and everyone moved at once, favour common signal. Imitation needs time to pass between people.
- If the change took days to weeks, consider [[informational-cascades]], [[threshold-models]], [[attention-economy]] and [[virality-drivers]].
- If the change took months to years, consider [[diffusion-of-innovations]], [[bass-diffusion-model]], [[dynamic-norms]] or, in markets, [[minsky-kindleberger-anatomy]] and [[narrative-economics]].

**7. Presence of forced actors**

- If some actors were compelled by margin, redemptions or mandates, consider [[forced-selling]], [[short-squeezes]], [[liquidity-cascades]] and [[positioning-and-crowding]] before any sentiment story. These leaves are thinly measured. Forced selling: the one data study of forced sales on the [[forced-selling]] card is of mutual funds facing outflows ([[coval-2007-asset-fire-sales]]); with the flow measure corrected, the fall after outflows is very small and no reversal follows ([[wardlaw-2020-flow-pressure]]). The library has no data study of leveraged holders forced to sell by margin calls. Forced buying: on squeezes themselves the [[short-squeezes]] card rests on theory and three sources. A case study found prices less efficient during one squeeze ([[allen-2021-volkswagen-short-squeeze]]). A lending-market study found recall-driven squeezes rare in most stocks and costly to short sellers in the hardest to borrow ([[schultz-2024-short-squeezes]]); its note records two 2025 studies, with no notes of their own and no weight here, on which squeezes are less rare: one also counts squeezes started by a price jump and takes the quarter as its unit, and one counts squeezes that follow public short-selling attacks. An official report covers a second event: in [[gamestop-2021]], SEC staff found that short covering likely added to the price in short periods and was a small part of buy volume ([[sec-2021-gamestop-staff-report]], pp. 25-26, as located in the case). None of the three sources and no case here gives a size for the price rise from covering. So a named constraint is a lead and not yet a cause.
- If one actor's exit pushes others to exit, consider [[feedback-loops]] and [[reflexivity]].
- If actors are judged against peers, consider [[reputational-herding]], [[analyst-herding]] and [[institutional-herding]].
- If an authority gave instructions, consider [[obedience-to-authority]] and [[engaged-followership]]. [[automatic-obedience]] is `contested`.
- If no one was forced, sentiment and attention stay open: [[attention-driven-trading]], [[retail-herding]], [[noise-traders]], [[market-reflexivity]], [[meme-stocks]], [[crypto-cycles]]. Ask why the move was not corrected: [[limits-to-arbitrage]].

**8. Algorithmic mediation**

- If a ranking system chose exposure:
  - consider [[engagement-ranking]] and [[attention-economy]].
  - and the content is moral or hostile, consider [[moral-outrage]], [[virality-drivers]] and [[pile-ons]].
  - and the agreeing accounts may not be independent people, consider [[synthetic-consensus]] (`hypothesis`). Use [[detect-synthetic-consensus]].
  - and false content is involved, consider [[misinformation-spread]]; for responses, [[debunking]] (`solid`) and [[prebunking]].
  - and the app points users at the same items, consider [[trading-apps]] and [[finfluencers]].
- Shaped exposure is not changed belief. For a deployed ranker the library shows an attitude shift once, for issue views only: switching X's ranked feed on moved them a little, and feeling toward the other party did not move ([[gauthier-2026-x-feed-algorithm]]). In a separate experiment a browser extension moved hostile political posts down the X feed for 7 days, and feeling toward the other party warmed a little, with an interval that comes close to zero ([[piccardi-2025-feed-reranking]]). [[algorithms-drive-polarization]] is `contested`.

## Lookup table

| Feature observed | Candidate cards | What else must be true |
| --- | --- | --- |
| High ambiguity | [[informational-conformity]]; [[informational-cascades]]; [[pluralistic-ignorance]]; [[prestige-bias]] | People who can check the answer alone follow less. The shift persists in private. Behaviour reverses when clear public information arrives. |
| Low ambiguity, unanimous group | [[normative-conformity]] | Agreement drops on a private ballot. A drop when one ally dissents is the textbook prediction, but the library holds no independent confirmation of it. The one held test of unanimity in a line-judgment task by a lab other than Asch's, with sincere majorities, found that unanimity made almost no difference ([[mori-2010-asch-without-confederates]]). In payoff tasks from another lab, people leaned on others' choices more when those others agreed among themselves ([[morgan-2012-social-learning]], abstract only, no sizes); that is use of social information in general, not yielding to a wrong majority. Most responses still stay independent. |
| Others' choices visible, with counts | [[cumulative-advantage]]; [[social-proof]]; [[informational-cascades]] | Early arbitrary leads predict final rank. Hiding the counts flattens outcomes. Clear quality differences weaken the effect. |
| Public acts visible, private views hidden | [[preference-falsification]]; [[pluralistic-ignorance]]; [[spiral-of-silence-model]] | Anonymous answers differ from public behaviour. Dissent is costly. Revealing true views shifts beliefs, and behaviour only sometimes. Where a survey is the evidence, ask who respondents think ordered it. In the more autocratic of 37 African countries, one observational study found a bias in answers on trust, approval and corruption among people who thought the government had ordered the survey; its author reads that as self-censorship. Its note records a study of eight countries on the same survey programme, read in abstract only and with no note of its own, that found no systematic difference by that belief ([[tannenberg-2021-autocratic-bias]]). |
| Identity salient | [[social-identity-model-of-crowds]]; [[collective-resilience]]; [[elaborated-social-identity-model]]; [[identity-leadership-model]] | Behaviour is selective and fits group norms. Targets are not random. Members say "we". Conflict follows treatment of the whole crowd as one. |
| High cost | [[simple-versus-complex-contagion]]; [[threshold-models]]; [[critical-mass]]; [[committed-minorities]] | Adoption follows several adopting contacts, not one; check whether they come from separate clusters, since in two outside studies the clusters predicted joining or influence and the plain count did not once clusters were held fixed (branch 4). Spread is clustered. Early joiners differ from late ones. |
| Low cost | [[simple-versus-complex-contagion]]; [[structural-virality]]; [[network-degree-and-hubs]] | One exposure is enough. Most reach sits one step from a few large accounts. |
| High clustering | [[clustering-and-weak-ties]]; [[group-polarization]]; [[echo-chambers]]; [[homophily]] (rival) | Adoption timing follows ties after controlling for prior similarity. Similarity did not come before the tie. |
| Very high speed | [[forced-selling]]; [[liquidity-cascades]]; [[structural-virality]]; [[crowd-crush]] | A dated trigger precedes the move. There is no person-to-person chain. In a crush, density passed the point where people control their own movement. |
| Forced actors present | [[forced-selling]]; [[short-squeezes]]; [[liquidity-cascades]]; [[reputational-herding]] | Actors hit a named constraint and cannot wait. No news about the asset arrived. The price recovers after the forcing ends. |
| Algorithmic mediation | [[engagement-ranking]]; [[attention-economy]]; [[virality-drivers]]; [[synthetic-consensus]] (`hypothesis`) | Content mix differs from a time-ordered feed for the same user. Users did not arrive by search or subscription. Accounts pass or fail independence checks. |

## Limits of this version

- Features interact and several mechanisms can run at once. Collect from every branch, then rank.
- Almost every leaf is `contested`. The tree narrows the search. Only traces from step 4 raise confidence.
- Classic cards are never candidates: [[le-bon-group-mind]], [[freud-leader-identification]] and [[bernays-engineering-consent]] are `dead`. [[canetti-crowd-types]], [[collective-euphoria]] and [[mimetic-desire]] are `hypothesis` and can be named only with their test.
- Known selection errors are listed in [[07-failure-modes]].
- How the candidates join into one chain, and how the chain differs between physical crowds, markets, digital crowds and movements, is set out in [[unified-model]], sections 1 to 3.
