---
id: unified-model
type: note
title: "The unified model: how crowds form, move and end"
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-26
attack_fix_p8: {date: 2026-12-26, attack_files: 2, defects: 70, must_fix: 19, must_fix_fixed: 19, should_fix: 51, should_fix_fixed: 51, declined: 0, case_verdicts_changed: 6, case_tests_qualified: 4, case_tests_cut: 4, regime_table_cases_changed: 1, signoff_defects: 4, signoff_defects_fixed: 4, other_absence_lines_tried: 38, other_absence_lines_narrowed: 10}
skeptic_signoff_p8: {date: 2026-12-26, checked: "git diff 0e77b38 and all 70 attack defect ids against the cards, claims, cases, hypothesis files and source notes they rest on; every changed sentence; bins against frontier/review.md; absence lines by grep; 18 abstracts re-fetched at OpenAlex; one full read for contradictions between sections. 68 fixes right; 7 overrides decided for the file. Two absence lines are answered by library notes (line 258, cookson-2026-social-media-bank-run; line 59, mori-2010-asch-without-confederates) and two tensions between sections are should-fix. Corrections in work/synthesis-signoff-fails.md", verdict: fail}
skeptic_signoff_2_p8: {date: 2026-12-26, checked: "git diff 9eea0bf, every changed sentence. F1 against cookson-2026-social-media-bank-run and frontier/review.md section 4; F2 against mori-2010-asch-without-confederates and the normative-conformity card; F3 against gauthier-2026-x-feed-algorithm and the engagement-ranking card; F4 against sections 1, 3 and 9. The 10 narrowed absence lines against threshold-models, critical-mass, engagement-ranking, alexander-2022-seeding-urban-india, beaman-2021-network-targeting, silicon-valley-bank-run-2023, crypto-cycle-2021, crowd-safety-engineering, policing-legitimacy, go-2026-coordinated-llm-comments and kross-2019-counting-emotion-words, each also tried by grep; none became too narrow or added an unsupported claim. Sections 1, 6 and 9 re-read. One fix in place, section 9: the count of cited notes awaiting sign-off was three and is five after this pass added two citations. validate.py and wording_check.py clean", verdict: minor}
forced_flow_fix_p8: {date: 2026-12-26, changed: "Section 6, Not forecastable, last bullet: the count of one measured case of forced flows is gone. Rewritten from the cards forced-selling and short-squeezes, the notes coval-2007-asset-fire-sales, wardlaw-2020-flow-pressure, allen-2021-volkswagen-short-squeeze and schultz-2024-short-squeezes, and the case gamestop-2021: forced selling and forced buying are stated apart, with what each study measured and what none measured. Conclusion narrowed to the size of the price effect. No number added. Status verified to draft, reviewer_agent cleared."}
skeptic_forced_flow_p8: {date: 2026-12-26, checked: "git diff f7afa23: one bullet changed (section 6, Not forecastable, last bullet); every sentence of it checked. Sources opened: cards forced-selling and short-squeezes; notes coval-2007-asset-fire-sales, wardlaw-2020-flow-pressure, allen-2021-volkswagen-short-squeeze, schultz-2024-short-squeezes, sec-2021-gamestop-staff-report, welch-2022-robinhood-crowd, house-financial-services-2022-game-stopped, brown-2022-crowded-trades, cai-2019-bond-herding, richardson-2013-stock-market-crash-1929 and kirilenko-2017-flash-crash; case gamestop-2021. Abstracts re-fetched today: Wardlaw and Schultz at OpenAlex, the Coval and Allen working papers at Crossref; none retracted. SEC staff report PDF re-opened at sec.gov and read at printed pp. 25-26: covering likely contributed in discrete periods; buying by short holders was a minor share of all buying. Forced selling and forced buying sentences match Coval, Wardlaw, Allen (26 October 2008) and Schultz in direction, scope and hedge; the GameStop sentence matches the case and SEC pp. 25-26, hedge included. Absence lines run by grep of library, map and cases for margin call, fire sale, liquidation, deleveraging, forced sale, forced closure, short covering, squeeze, price pressure, price impact and leverage: no note, card or case holds a data study of margin calls forcing sales by leveraged holders, and none gives a size for the price rise from covering. Agreement: section 1 item 8, link 7, the section 3 regime table and section 9 re-read against the new bullet. Three fixes in place, wording only. (1) Section 6: The one data study on the card became The one data study of forced sales on the card (the card also cites welch-2022-robinhood-crowd, a negative case that is not a study of forced sales). (2) Section 6: no case dates a margin call ahead of sales by holders became no case dates a margin call on holders ahead of their sales. As written the line was wider than section 9 and than gamestop-2021, whose Timeline dates clearing margin calls on brokers on 27 and 28 January ahead of the fall; narrowed, it says what section 9 says. (3) Link 7, case test: Short covering added to the price became Short covering likely added to the price, the hedge the case, SEC p. 25 and section 6 carry. No fact, number, grade or link changed. Sections outside those named were not re-read. validate.py: 0 errors, no label warning. wording_check --offline --cross: 0 prose hits.", verdict: minor}
---
# The unified model

This file joins the verified cards, the graded ledger, the source notes and the 40 case autopsies into one chain. A grade in parentheses is the linked file's grade on 2026-12-26; if the two differ, the file is right.

Of 136 cards, 5 are `solid`. Of 83 ledger claims, 7 are `solid`, 56 `contested`, 14 `dead` and 6 `hypothesis`. `solid` means replicated, not large. `contested` means usable only with a confirmed trace in the case at hand.

## 1. The model in one page

1. **We.** A set of people becomes a crowd when a shared category becomes salient and its norms become their own: [[self-categorization-theory]] (contested: the core process is inferred from outcomes, not measured directly). They then favour their own side, by a small amount: [[ingroup-and-outgroup]] (solid).
2. **What we think others think.** Members act partly on what they believe the others do and approve, by a small measured amount, and that belief is often wrong: [[pluralistic-ignorance]] (contested: the misperception is well supported; that correcting it changes behaviour is not).
3. **One person's update.** Each person moves part of the way toward others, for information when unsure, [[informational-conformity]] (contested: the pooled evidence is private advice-taking), and to avoid standing apart when watched, [[normative-conformity]] (contested: two replications found almost none). In Asch-type line tasks most answers stay independent: [[asch-minority-yields-to-wrong-majority]] (solid, laboratory only). People discount what they are told: [[epistemic-vigilance]] (contested: the checks are not tested directly).
4. **Hidden views.** Where dissent is costly, public words can hide private views, so calm can be false: [[preference-falsification]] (contested: the usual size of the hidden gap is disputed).
5. **Thresholds.** People need different numbers of others before they act. The spread of those thresholds, not the average attitude, decides the outcome: [[threshold-models]] (contested: no study in the library measured individual thresholds in a real crowd beforehand). No fixed share tips a group: [[critical-mass]] (contested: no independent lab has repeated the design behind the roughly 25% threshold; a second lab ran one fixed share).
6. **Networks.** Paths between people are short: [[small-world-networks]] (solid). Cheap items spread on one contact, mostly through a few big broadcasts: [[structural-virality]] (contested: one research group; its largest dataset is one platform). Costly acts are said to need several contacts: [[simple-versus-complex-contagion]] (contested: the network half rests mainly on one lab). Similar people are tied before they act alike: [[homophily]] (contested: the split between preference and opportunity is disputed), which imitates influence.
7. **Emotion.** What passes between people may be a reading of a shared event, not copied faces: [[emotional-contagion-appraisal]] (contested: one small diary study and one review, same lab). Shared fear usually brings protective action, not flight: [[collective-fear]] (contested: case studies and narrative reviews).
8. **Amplifiers.** Feeds change what people see strongly and what they think little: [[engagement-ranking]] (contested: for a deployed ranker, an attitude shift is shown once, for issue views only). Markets can let a wrong price last, [[limits-to-arbitrage]] (contested: weak in large liquid stocks), and in theory force holders to sell below value, [[forced-selling]] (contested: with the flow measure corrected, the measured drop is very small). At extreme density, parts of a crowd move together with nobody intending it: [[dense-crowds-move-collectively-without-intent]] (solid).
9. **Feedback.** Visible outcomes, such as prices, counts and coverage, become inputs. A positive loop enlarges early leads and a negative loop erases them: [[feedback-loops]] (contested: in one experiment run to convergence the better option won), [[reflexivity]] (contested: it gives no turning point), [[informational-cascades]] (contested: in pooled experiments people under-follow).
10. **Organisation.** A surge more often becomes a campaign where organisation and resources exist: [[resource-mobilization]] (contested: resource measures gave only some power to predict uprisings). People who identify more with a group more often intend, and report, taking part: [[identification-predicts-collective-action-participation]] (solid, for intentions and self-reports). Leaders lead by being seen as one of the group: [[identity-leadership-model]] (contested: nearly all tests come from one tradition).
11. **The response.** What authorities do can change who the crowd is. Force applied to everyone can unite a mixed crowd against it: [[elaborated-social-identity-model]] (contested: five case studies from one research network, with no replication in the library). A threat that falls on all present tends to make strangers cooperate: [[collective-resilience]] (contested: mostly retrospective survivor accounts).
12. **The end.** The loop runs until it meets a brake: buyers, attention, resources or shared fate run out, or a pause or organised force intervenes: [[minsky-kindleberger-anatomy]] (contested: stages are labelled after the event), [[attention-economy]] (contested: observational and model studies only). The map has no card on endings. This is the weakest link.

Three facts sit over the whole chain. The claim that mass audiences are easy to move is [[mass-persuasion-is-easy]] (dead). Most measured effects are small. Every influence story has two standing rivals: independent people responding to the same signal, and selection, not influence.

## 2. The chain, link by link

### Link 1. Who "we" are

- **Claim.** An aggregate becomes a crowd when a shared category becomes salient and members take its norms as their own.
- **Mechanism.** Salience moves people from a personal to a group definition of self. They then treat in-group members as the main guide. A threat that falls on everyone present can create the category on the spot.
- **Cards.** [[self-categorization-theory]] (contested: salience is often named after the fact). [[social-identity-theory]] (contested). [[social-identity-model-of-crowds]] (contested: no replication or preregistered test of conduct inside crowds in the library). [[shared-fate]] (contested). [[ingroup-and-outgroup]] (solid), which is small: d = 0.19 where partners do not depend on each other ([[balliet-2014-ingroup-favoritism-meta]]). Claims: [[minimal-group-favouritism]] (solid), [[crowds-follow-shared-identity-and-norms]] (contested).
- **Predicts.** Targets and limits are selective and fit the group's norms. Common signal predicts the same acts from members and non-members; selection, that the people were alike before they met; predisposition, that a violence-prone minority does the damage. A catalogue of 414 British riots concludes that identity explains less than is commonly assumed ([[tiratelli-2021-riot-patterns]]).
- **Case test.** [[st-pauls-riot-1980]]: supported, thinly. The field study reports limits on who took part and what was done; the identity was inferred afterwards. [[london-bombings-2005]]: supported, thinly. Some survivors reported unity that grew from shared danger and went with helping strangers ([[drury-2009-london-bombings]]); the accounts are retrospective, self-selected and from one team, with no counts.
- **Breaks if.** A study that measures identity before an event finds it predicts neither who joins nor what is targeted.

### Link 2. What "we" think others think and do

- **Claim.** People act partly on perceived norms, and the perception is often wrong.
- **Mechanism.** Private views are hidden and public acts are visible. People read visible acts and counts as evidence of what is normal and approved. A norm that most members privately reject can therefore persist.
- **Cards.** [[pluralistic-ignorance]] (contested: correction clearly worked in one study, of a one-off choice). [[descriptive-and-injunctive-norms]] (contested: in a Cochrane review of 70 trials with 44,958 students, drinking-norm feedback moved outcomes at four months or more by standardised mean differences of -0.06 to -0.21 where it moved them at all, which the authors judged too small to matter, [[foxcroft-2015-social-norms-alcohol]]). [[social-proof]] (contested: often no better than a plain request). [[dynamic-norms]] (contested: pooled r = .03 to .10 for pro-environmental behaviour, [[reintgen-kamphuisen-2026-dynamic-norms-meta]]; the best-known result failed direct replication). [[spiral-of-silence-model]] (contested: r = .10 for the silencing step, [[matthes-2018-spiral-silence-meta]]; no source in the library tests the loop). Claims: [[pluralistic-ignorance-is-common-and-correctable]] (contested), [[social-proof-messaging-effects]] (contested).
- **Predicts.** Anonymous answers differ from public behaviour, and revealing the true spread shifts beliefs at once. Common signal predicts no private-public gap.
- **Case test.** [[ira-troll-farm-2016]]: mixed. Manufactured peers drew shares, some rally turnout and compliance with requests. The two Twitter studies that measured attitudes found no meaningful change; no source read there tests whether the fake peers changed a view, and the card's evidence is about real peers. No case names the other four cards of this link (section 9).
- **Breaks if.** Guesses about peers turn out to be a response artefact, or large preregistered corrections keep moving beliefs and never behaviour. The drinking review above already leans toward the second.

### Link 3. How one person updates

- **Claim.** One person moves part of the way toward others, for information and for standing, and discounts both.
- **Mechanism.** When unsure, people treat others' judgments as evidence. Facing a public majority, some answers bend. People check the source and the fit with what they already believe. When odds are stated, they weigh outcomes as gains and losses from a reference point. Where dissent is punished, some say one thing and think another.
- **Cards.** [[informational-conformity]] (contested: in private advice tasks with no group present, people closed 32% to 48% of the gap toward an adviser, by the adviser's stated quality, across 129 datasets, [[bailey-2022-weight-of-advice-meta]]). [[normative-conformity]] (contested). The narrow claim [[asch-minority-yields-to-wrong-majority]] (solid): across 133 studies from 17 countries, yielding varies with era and culture ([[bond-1996-culture-conformity]]). [[epistemic-vigilance]] (contested: repetition raises rated truth with no check at all). [[source-credibility]] (contested). [[prospect-theory]] (solid, for risks described with stated odds only). [[preference-falsification]] (contested: pooled list experiments across survey topics put the typical bias under 10 percentage points, [[blair-2020-sensitivity-bias]]; how many came from repressive states is not verified). Claim: [[conformity-under-ambiguity-and-unanimity]] (contested).
- **Predicts.** People with their own evidence follow less. Agreement drops on a private ballot. The drop with one dissenting ally is the textbook prediction, and the library holds no independent confirmation of it. The one independent test of unanimity, with sincere majorities and no actors, found it made almost no difference to how often the minority conformed ([[mori-2010-asch-without-confederates]]). Common signal predicts neither.
- **Case test.** [[world-trade-center-evacuation-2001]]: supported. Delay went with seeking more information, and survivors sought confirmation from others before acting. [[war-of-the-worlds-1938]]: supports vigilance. The main recorded response was to contact others and check. [[leipzig-monday-demonstrations-1989]]: mixed for hidden views. The cost of dissent was real, but a survey taken after the outcome found expected repression made no difference to taking part.
- **Breaks if.** In field data, people with private evidence follow as much as people without it.

### Link 4. Thresholds and heterogeneity

- **Claim.** The outcome depends on how thresholds are spread across the group, not on its average attitude.
- **Mechanism.** Each person joins after enough others have. A chain needs someone at each step, and one gap stops it. A core that never gives way can tip a convention, but the share needed moves with payoffs, group structure and who the core are.
- **Cards.** [[threshold-models]] (contested: a little random behaviour softens the knife edge). [[critical-mass]] (contested). [[committed-minorities]] (contested: in one lab, the five groups with a committed share of 25% to 31% tipped and the five below 25% did not, [[centola-2018-tipping-points]]; in a second lab a fixed 25% share tipped 37 of 56 groups, or 30 on the preregistered outcome, [[mlakar-2026-consistent-minorities-tipping]]; a review of adopter shares at take-off, a different quantity, finds 10% to 43%, [[everall-2025-pareto-tipping]]). [[schelling-tipping]] (contested). Claims: [[committed-minorities-flip-conventions]] (contested), [[preference-falsification-and-sudden-cascades]] (contested).
- **Simulation.** `simulations/threshold/`: changing one person's threshold flips a crowd of 100 from everyone acting to one person acting.
- **Predicts.** Turnout rises in steps after earlier turnout, and mean support fails to predict the outcome. Common signal predicts one simultaneous jump.
- **Case test.** [[leipzig-monday-demonstrations-1989]], [[tahrir-square-2011]] and [[london-riots-2011]]: compatible, not tested. Growth followed earlier growth, and no threshold was measured beforehand. [[tea-party-2009]]: supported for the narrower point that turnout itself has effects. Rain cut rally size by about 51% to 58%, and rain-free counties gave Republicans about 1.55 percentage points more of the 2010 House vote ([[madestam-2013-tea-party-protests]]). One natural experiment, not re-analysed; no critical size was measured.
- **Breaks if.** Thresholds measured before an event fail to predict the order of joining.

### Link 5. Network structure

- **Claim.** Who is tied to whom shapes how far and how fast a thing spreads, and it is a standing source of false influence stories.
- **Mechanism.** Tight clusters joined by a few long ties give short paths. One-contact items travel by long ties and large broadcasts. Costly acts are said to need several sources, which would favour clusters; if people sometimes adopt after one exposure, long ties win again. Hubs hold reach, not reliable influence.
- **Cards.** [[small-world-networks]] (solid for short paths; finding them is unreliable). [[clustering-and-weak-ties]] (contested). [[simple-versus-complex-contagion]] (contested: among about 4 million focal people, two encouraged friends raised uptake of a free coupon more than two separate exposures would; clustered networks were not tested, [[lee-2025-complex-contagion-field-experiment]]). [[network-degree-and-hubs]] (contested: in a registered trial in 32 villages, seeding the most connected did no better than random seeding, [[kim-2015-network-targeting-trial]]; in 200 villages in Malawi, seeding network-central farmers did help diffusion start, [[beaman-2021-network-targeting]]). [[structural-virality]] (contested: across a billion diffusion events on one platform, structural virality was typically low at every size and the largest broadcast mostly drove popularity; popular events also grew by chains and mixes, [[goel-2016-structural-virality]]). [[homophily]] (contested). Claims: [[complex-contagion]] (contested), [[influencers-start-cascades]] (contested), [[network-contagion-of-obesity-and-happiness]] (contested).
- **Simulation.** `simulations/contagion/`: random long ties speed a one-contact spread and can stop a two-contact one; a small chance of adopting below threshold reverses that.
- **Predicts.** With exposure assigned at random, adoption follows ties. In ordinary observational data, control for prior similarity does not separate influence from selection ([[homophily]] (contested)). Selection predicts the similarity came before the tie.
- **Case test.** [[freedom-summer-1964]]: suggestive only. Those who went had stronger and wider ties to other participants. The 1993 paper that may hold a count of supporting contacts was read by abstract only. [[kony-2012]]: compatible with broadcast; the shape was not measured. By the group's own counts, views stepped up on the day a very large account posted. [[ice-bucket-challenge-2014]]: against follower count as the driver. Among celebrities nominating each other, follower counts did not predict onward spread and net worth did; spread to fans was not counted.
- **Breaks if.** An independent lab randomises clustered against scattered seeding for a costly behaviour and finds no difference. Nearest tests: seeding pairs of friends in 50 buildings raised uptake ([[alexander-2022-seeding-urban-india]]), as did the Malawi seeding. The Malawi trial did not randomise the number of exposures per farmer; in the building trial the number of treated contacts was fully random only in the randomly targeted buildings, in a secondary analysis ([[alexander-2022-seeding-urban-india]]).

### Link 6. Emotion and arousal

- **Claim.** What is observed to spread is the tone of expression, by a small amount. A re-judging of the shared event is the proposed route for feeling, on thin evidence. Transfer of feeling at scale is not shown.
- **Mechanism.** On the appraisal account, people read another's emotion as information about an event and re-judge it. People copy faces, but transfer of feeling is not shown to depend on it. In feeds, emotional posts shift the tone of a user's next posts slightly.
- **Cards.** [[emotional-contagion-appraisal]] (contested: one small correlational diary study and one review, same lab). [[emotional-contagion-mimicry]] (contested: the best-known proof of unnoticed feedback did not replicate). [[digital-emotion-contagion]] (contested: word counts may not measure feeling). [[moral-outrage]] (contested: a re-analysis found the moral contagion model predicted sharing no better than a nonsense model). [[collective-fear]] (contested). [[collective-effervescence]] (contested). Claims: [[emotional-contagion-through-feeds]] (contested), [[moral-outgroup-content-spreads-further]] (contested). A guess: [[parasocial-crowds-synchronize-like-physical-ones]] (hypothesis). Proposed test: give a seated audience and a livestream audience of one event the same felt-synchrony scale, and compare cheer timing with chat bursts. The one near test leans against it: in a preregistered experiment, silent co-viewing with no chat produced no more bonding than watching alone ([[wolf-2025-online-experience-sharing]]).
- **Predicts.** Emotion fails to pass, or reverses, when the observer judges the event differently. Common signal predicts the same emotion in people who cannot see each other.
- **Case test.** [[facebook-emotional-contagion-2014]]: supported and bounded. Tone moved in the predicted direction by a very small amount; feeling was not measured. [[london-bombings-2005]]: supported for fear, from one telephone survey with 10% completion ([[rubin-2005-london-bombings-stress]]). Londoners reported stress and plans to travel less; the survey did not measure flight.
- **Breaks if.** Validated measures of feeling show no shift where post tone shifts.

### Link 7. Amplifiers by setting

**Feeds and ranking.**
- **Claim.** Ranking and scarce attention concentrate exposure on a few items and a few users; effects on attitudes are small or undetected.
- **Cards.** [[engagement-ranking]] (contested). [[attention-economy]] (contested). [[echo-chambers]] (contested). [[affective-polarization]] (contested). [[misinformation-spread]] (contested). Claims: [[algorithms-drive-polarization]] (contested), [[echo-chambers-enclose-most-users]] (contested), [[untrustworthy-source-volume-is-concentrated]] (solid), [[time-ordered-feed-leaves-affective-polarization-unchanged]] (contested: an open check on two unread errata, not a finding against it).
- **Evidence.** Switching X's ranked feed on moved an index of policy and current-event views by 0.12 s.d.; affective polarization did not move in either direction of the switch ([[gauthier-2026-x-feed-algorithm]]). On Twitter, 1% of individuals received 80% of exposures to fake news sources ([[grinberg-2019-fake-news-twitter]]).
- **Case test.** [[meta-election-studies-2020]]: supported. Exposure moved and attitudes did not, in one collaboration with one company in one election.

**Market microstructure, leverage and flows.**
- **Claim.** Markets amplify when those who would correct a price cannot act. That forced selling deepens a fall is expected in theory and barely measured.
- **Cards.** [[limits-to-arbitrage]] (contested: in one large re-test, most anomalies fail once the smallest stocks are down-weighted). [[forced-selling]] (contested: the standard flow-pressure measure contains the return it explains). [[liquidity-cascades]] (contested: no direct evidence in the library that margin increases cause sales). [[short-squeezes]] (contested). [[attention-driven-trading]] (contested: each day's most-bought Robinhood stocks did poorly afterwards, while the pooled Robinhood portfolio did well). [[retail-herding]] (contested). Claims: [[limits-to-arbitrage-let-mispricing-persist]] (contested), [[retail-attention-herds-predict-poor-returns]] (contested).
- **Case test.** [[flash-crash-2010]]: supported for the first half only. Buy-side depth in the futures contract had fallen 55% before one large sell program began, the contract then fell more than 5% in under five minutes, and a five-second pause stopped it ([[cftc-sec-2010-flash-crash-findings]]). No holder is shown to have been forced to sell: the large seller was hedging, and the case found no margin loop in the pages read. [[gamestop-2021]]: mixed. Short covering likely added to the price in short periods but was a small part of the buying. [[wall-street-crash-1929]]: against forced selling as the whole story. Prices kept falling for years.

**Physical density and flow.**
- **Claim.** In a confined space, density does the damage, and fear is at most a late contributor.
- **Cards.** [[crowd-density-and-flow]] (contested: the curve differs between populations). [[crowd-crush]] (contested: the case base is narrow, and one study of Seoul lists panic among the causes). [[crowd-safety-engineering]] (contested: no opened study measures how much any measure lowers deaths). Claims: [[dense-crowds-move-collectively-without-intent]] (solid; measured in a festival crowd of more than 5,000 with no emergency, [[gu-2025-collective-oscillations]]), [[crowd-crushes-come-from-density-not-panic]] (contested).
- **Case test.** [[hillsborough-1989]]: supported. Fenced pens and inflow that nobody stopped are both documented. [[love-parade-2010]]: supported, with a limit. Witnesses named helping most often and rejected the panic label; some tried to reach the stairs and a pole at others' expense ([[sieben-2023-love-parade-eyewitnesses]]).

**Predicts, for all three.** Exposure, forced flows or density change first, belief or fear after. A mood rival predicts the reverse order. For forced flows no case here shows the order in a price fall; in the bank case a sale of securities at a loss was announced first, and depositors then read it as distress ([[silicon-valley-bank-run-2023]]). **Breaks if.** Two independent feed experiments each move an attitude index by at least twice the X result above, 0.12 s.d. on issue views; that result does not meet the condition: it is one experiment, at half the size required. Or prices fail to recover when forcing ends; or injuries come before pressure.

### Link 8. Feedback

- **Claim.** When outcomes are visible, they become inputs to the next round.
- **Mechanism.** An early lead attracts later choices. People who choose in sequence and see actions but not reasons can copy on thin evidence. A belief that a bank is unsafe can cause the withdrawals that make it unsafe. Where quality is clear and choices are many, early errors wash out.
- **Cards.** [[feedback-loops]] (contested: sizes are modest and unstable). [[cumulative-advantage]] (contested: in one experiment run to convergence the better option won every trial, [[van-de-rijt-2019-self-correcting]]). [[informational-cascades]] (contested: a moving price removes the gain from copying; in a pool of 13 experiments players under-followed, [[weizsacker-2010-follow-others]], by a gap that another team's re-estimate shrinks, [[ziegelmeyer-2013-weizsacker-comment]]). [[reflexivity]] (contested). [[market-reflexivity]] (contested: it gives no date for a reversal). [[agenda-setting]] (contested). Claims: [[lab-cascades-form-but-subjects-under-follow]] (solid, laboratory only), [[rational-herding-and-fragile-cascades]] (contested: a better-informed subject ended a cascade in only about one case in three, [[ziegelmeyer-2010-fragility-cascades]]), [[social-influence-makes-hits-unpredictable]] (contested).
- **Predicts.** Early arbitrary leads predict final rank, hiding the counts flattens outcomes, and fundamentals alone do not pick the victims. Common signal predicts the same outcome whether or not counts are shown.
- **Case test.** [[silicon-valley-bank-run-2023]]: supported in part. About 94% of deposits were uninsured ([[federal-reserve-2023-svb-review]]); two days of totals cannot separate a chain from a simultaneous response. [[tulip-mania-1637]]: mixed. The collapse came when a public fact appeared, but bulbs had prices and nobody observed copying. [[flash-crash-2010]]: supported. The sell program sized its orders to recent volume and ignored price.
- **Breaks if.** Outside the founding lab family, hiding counts leaves the inequality of outcomes unchanged.

### Link 9. Organisation and leadership

- **Claim.** Sustained collective action more often follows organisation, a fitting frame and a perceived opening; leaders gain influence by being seen as one of the group.
- **Mechanism.** Resource mobilization holds that grievance is fairly constant and that the supply of money, labour, skills and organisation is not. Felt injustice still has a medium-sized effect on taking part ([[vanzomeren-2008-simca]]). Recruitment runs through memberships and friendships. Digital networks gather people fast without organisations and leave little capacity to decide or negotiate. People follow a leader they see as one of them.
- **Cards.** [[resource-mobilization]] (contested). [[collective-action-framing]] (contested: frames barely move behaviour). [[political-opportunity]] (contested: almost any event can be called an opening afterwards). [[networked-protest]] (contested: the fragility argument rests on cases its author chose; a key instrument for the mobilising half proved fragile). [[identity-leadership-model]] (contested). Claims: [[identification-predicts-collective-action-participation]] (solid; 1,235 effects from 403 samples, mostly intentions and self-reports, [[agostini-2021-collective-action-meta]]), [[identity-leadership]] (contested), [[social-media-lowers-protest-coordination-costs]] (contested).
- **Predicts.** Activity falls when a resource is lost while measured grievance does not change. A grievance rival predicts that action tracks hardship.
- **Case test.** [[freedom-summer-1964]]: supported. Those who went had more memberships and more past activism than accepted applicants who withdrew. [[capitol-january-6-2021]]: mixed. Participants named the leader's call, but, per the House Select Committee, whose findings were not tested at trial, an organised group with its own prior plan led the first breach.
- **Breaks if.** A prospective comparison finds grievance predicts onset better than organisational supply.

### Link 10. How authorities and out-groups respond

- **Claim.** What authorities do can change who the crowd is.
- **Mechanism.** On this account, police treat a mixed crowd as one dangerous mass and apply force to all. Members then see themselves as one group against the police, and each success widens what the crowd will do. People cooperate with police they judge fair. The sign of force on later protest is disputed in the library: protest rose after force in some studies and fell in others, by severity and tool ([[hypothesis-police-force-next-week-turnout]]).
- **Cards.** [[elaborated-social-identity-model]] (contested: organised force often ended riots). [[riot-escalation]] (contested). [[policing-legitimacy]] (contested: the perception link is well supported, the causal effect of police conduct is not). [[panic-myth]] (contested: panic has no agreed definition). [[collective-resilience]] (contested: in shipwreck records, crew survived more often than passengers). Claims: [[indiscriminate-policing-escalates-crowd-conflict]] (contested), [[mass-panic-in-disasters-is-rare]] (contested).
- **Predicts.** Violence follows undifferentiated force in time and place, and people who opposed confrontation come to accept it. A composition rival predicts a violence-prone minority was present from the start.
- **Case test.** [[black-lives-matter-2020]]: the input is supported and the identity step is inferred. A city inquiry found force fell on lawful and unlawful protesters alike. [[hong-kong-protests-2019]]: mixed. Protest widened after dispersal, but the official record puts protester violence first on two key days.
- **Breaks if.** A matched comparison of differentiated and undifferentiated tactics across many events shows no difference in escalation.

### Link 11. How it ends

- **Claim.** A crowd process ends when its loop meets a brake. The map holds pieces of this and no model of it.
- **Mechanism.** In markets, new buyers or credit run out, or a pause or backstop arrives. Online, attention is a fixed budget and each spike fades. In movements, a resource is removed or state force is applied. In emergencies, solidarity fades when the fate stops being shared.
- **Cards.** [[minsky-kindleberger-anatomy]] (contested: after a national market doubled, the chance that it gave back the gain was about 10%, [[goetzmann-2015-bubble-investing]]; for industry portfolios a sharp run-up did go with a substantially higher crash chance, [[greenwood-2019-bubbles-for-fama]]). [[crypto-cycles]] (contested: no date for a top). [[attention-economy]] (contested). [[bass-diffusion-model]] (contested: fits made before the peak are biased). [[shared-fate]] (contested). Claim: [[bubbles-are-identifiable-in-advance]] (contested).
- **Predicts.** The fade is timed by the brake, not by a change of mood.
- **Case test.** [[flash-crash-2010]]: supported. A pause was the brake. [[ice-bucket-challenge-2014]]: supported, with a residue. By September 2014 donations were near earlier levels ([[sohn-2017-ice-bucket-delivers]]); the case records a small lasting rise. [[london-riots-2011]]: not identified. The official report dates the fade and does not say why.
- **Breaks if.** A timing rule for reversals, stated in advance, survives out-of-sample tests.

## 3. Four regimes, one table

| | Physical crowds | Markets | Digital crowds | Movements |
|---|---|---|---|---|
| Dominant links | 1, 7 (density), 10 | 7 (flows), 8, 11 | 2, 5, 6, 7 (feeds), 8 | 1, 4, 9, 10 |
| Usual first mover | Nobody: inflow that no one stops. Then whoever controls the gate | Varies by case. Large depositors ([[silicon-valley-bank-run-2023]]), institutions ([[dot-com-bubble-2000]]), insiders ([[south-sea-bubble-1720]]), lenders ([[us-housing-bubble-2008]]); individual accounts in [[gamestop-2021]]; not established for tulips, the 1929 sellers or bitcoin in 2017. In the 2022 to 2023 runs large holders moved first or drove the outflows (contested, `frontier/review.md` section 4) | One large account or outlet; a small heavy-use minority | An organised core where a case names one ([[freedom-summer-1964]], [[capitol-january-6-2021]]); none named in three of ten cases |
| Observable to watch (none tested prospectively) | Density at the confined point; distress calls before deaths | Funding limits, uninsured or leveraged share, order-book depth | Share of reach one step from a few accounts; concentration of exposure | Organisational supply; turnout after turnout; the authority's tactic |
| Typical failure of prediction | Calling it panic and leaving out the floor plan | Dating the turn; reading simultaneous trades as imitation | Reading volume as opinion and exposure as attitude; picking the single hit | Dating the spark; fixed-share rules |
| Strongest verified case | [[hillsborough-1989]], [[love-parade-2010]] | [[flash-crash-2010]], [[silicon-valley-bank-run-2023]] | [[meta-election-studies-2020]] | [[freedom-summer-1964]] (link 9); [[tea-party-2009]] for the effect of turnout only |

## 4. What is dead

Never use these as mechanisms. Each row is a `dead` ledger claim.

| People say | The evidence shows | Say instead | Claim and card |
|---|---|---|---|
| A crowd has one primitive mind | No evidence was offered. Later observation found purposive, varied, norm-bound conduct | People in crowds act on shared identity and norms (itself contested) | [[the-group-mind]] (dead); [[le-bon-group-mind]] (dead), [[freud-leader-identification]] (dead) |
| Populations fall into mass formation psychosis | A book claim with no test: the group mind renamed | Groups shape belief; no measurement shows hypnosis | [[mass-formation-psychosis]] (dead); [[demagoguery]] (contested) |
| Mass audiences are easily persuaded | In 40 field experiments and nine new ones, campaign contact moved candidate choice in US general elections by zero on average ([[kalla-2018-minimal-persuasive-effects]]) | Persuasion is real, small, and mostly reaches the already inclined | [[mass-persuasion-is-easy]] (dead); [[bernays-engineering-consent]] (dead) |
| Subliminal ads control buyers | The 1957 cinema study was never published; a supervised retest found no change in sales | A flashed cue may tilt an existing want, briefly, in a laboratory | [[subliminal-advertising-controls-buyers]] (dead); [[bernays-engineering-consent]] (dead) |
| Corrections make people believe the falsehood more | Later tests did not find it. Corrections move belief toward the facts | Correct, give the replacement cause, expect the gain to fade | [[backfire-effect]] (dead); [[debunking]] (solid) |
| The 1938 broadcast caused nationwide panic | A ratings service phoned 5,000 households that night; about 2 percent were listening, and none called it news ([[pooley-2013-panic-myth]]) | Some listeners were frightened; the main recorded response was to contact others, with no count | [[war-of-the-worlds-mass-panic]] (dead); [[panic-myth]] (contested) |
| 38 witnesses watched a murder and did nothing | Archive work found no evidence for the 38, the watching or the inaction | More bystanders lower each person's chance of helping in ambiguous, low-danger cases | [[the-38-genovese-witnesses]] (dead); [[bystander-intervention]] (contested) |
| The Stanford Prison Experiment proves roles alone create cruelty | Guards were briefed and urged on; never repeated with the same result | People do harm when they identify with an authority's cause (contested) | [[stanford-prison-experiment-roles-create-cruelty]] (dead); [[engaged-followership]] (contested) |
| A protest by 3.5% of the population always wins | Its author records two failed campaigns above the line, at more than 6% and about 4% ([[chenoweth-2020-three-point-five-rule]]) | Wide participation goes with success; no fixed share holds | [[the-3-5-percent-rule]] (dead); [[critical-mass]] (contested) |
| Tulip mania ruined the Dutch economy | No trade or output data support it; archival history finds limited damage in a small circle | Bulb prices rose and crashed; some buyers lost | [[tulip-mania-as-economic-catastrophe]] (dead); [[minsky-kindleberger-anatomy]] (contested) |
| Attention span has shrunk to 8 seconds | The figure traces to no research | Attention is spread over more items; concentration is not shown to fall | [[the-8-second-attention-span]] (dead); [[attention-economy]] (contested) |
| Subtle primes steer complex behaviour | The flagship demonstrations failed independent reruns | Do not design around incidental primes | [[behavioural-priming]] (dead); [[heuristics-and-biases]] (contested) |
| Willpower is a tank that empties | 23 laboratories, 2,141 participants: d = 0.04, with an interval that includes zero ([[hagger-2016-ego-depletion-rrr]]) | A tiring task may cause a small dip; no resource is shown | [[ego-depletion]] (dead); no card uses it |
| Power poses change hormones and risk taking | One small experiment; it failed replication and its first author withdrew support | Posing may raise felt power; that claim is separate and ungraded here | [[power-posing]] (dead); no card uses it |

Do not over-correct. These are not dead: [[mass-panic-in-disasters-is-rare]] (contested); [[anonymity-makes-crowds-antisocial]] (contested); [[bystander-apathy]] (contested); [[groupthink-causes-fiascos]] (contested); [[false-news-spreads-faster-than-true]] (contested); [[troll-farms-shift-opinion]] (contested).

## 5. How to explain

Five steps, compressed from [[01-reasoning-protocol]] and [[04-rival-explanations]].

1. **Describe.** Split facts (measured, filmed, logged) from reports. Strip words that carry an explanation, such as panic or mob: [[mcphail-critique]] (contested).
2. **Profile and select.** Who are the people, how are they connected, which identity is active, what does each gain or lose? Score the eight features in [[03-mechanism-selector]]; keep three to five cards.
3. **Trace.** For each candidate write what else would be true if it operated, and look. A mechanism that predicts nothing checkable is dropped.
4. **Rivals.** Always write common signal and selection. Add incentives, measurement artefact and chance when the data allow.
5. **Weigh and answer.** Rank by grade and by fit. A contested card with a confirmed trace outranks a solid one with none. State the answer, a probability, the two live rivals and the observation that would change your mind.

What separates each rival from influence:

- Common signal: people who could not see others acted at the same rate and time, in one sharp step, not a chain along ties.
- Selection: the similarity existed before the tie or the exposure, and random assignment of exposure removes the effect.
- Incentives: behaviour stops when the rule, limit or payoff ends, with social exposure unchanged.

## 6. How to predict

**Forecastable, with wide ranges.**
- Base rates that include the quiet cases. Most national-market booms do not crash, per [[minsky-kindleberger-anatomy]] (contested).
- Structure: how concentrated exposure, deposits or reach are; where the bottleneck is; who is leveraged or uninsured.
- Shape, more than the winner: visible popularity makes outcomes more unequal, [[cumulative-advantage]] (contested).

**Not forecastable from this map.**
- Whether a group is near tipping. The forecast needs the spread of thresholds, and no threshold was measured before the event in any of the 40 cases (section 9). If one is measured, say "near" and give a wide range: `simulations/threshold/` shows small errors in the spread flip the outcome.
- Timing. [[market-reflexivity]] (contested) gives no date, and a stage is not a clock. [[bubbles-are-identifiable-in-advance]] is contested.
- The spark. [[preference-falsification]] (contested) explains surprise afterwards and does not say when.
- The single hit: [[social-influence-makes-hits-unpredictable]] (contested).
- The size of the price effect of forced flows. Forced selling, [[forced-selling]] (contested): expected in theory for leveraged holders facing margin calls, and the library has no data study of that case. The one data study of forced sales on the card is of mutual funds facing outflows ([[coval-2007-asset-fire-sales]]); with the flow measure corrected, the fall after outflows is very small and no reversal follows ([[wardlaw-2020-flow-pressure]]). Forced buying by short sellers, [[short-squeezes]] (contested): one case study found prices less efficient during the 2008 Volkswagen squeeze ([[allen-2021-volkswagen-short-squeeze]]), and one lending-market study found recall-driven squeezes rare in most stocks and costly to short sellers in the hardest to borrow ([[schultz-2024-short-squeezes]]). In [[gamestop-2021]], per the SEC staff report, short covering likely added to the price in short periods and was a small part of buy volume. Neither note and no case here gives a size for the price rise from covering, and no case dates a margin call on holders ahead of their sales (section 9). The squeeze card gives a base rate for how often, not a size.

**Procedure**, from [[05-forecasting-protocol]] and [[write-a-forecast]]: a binary statement; one resolution source and date; two reference classes; a counted base rate, or "not verified"; small adjustments, each with a card and grade; the case against; a number from 1% to 99%; update triggers; logged before the outcome.

**What is known about forecasting itself.** Accuracy differences between forecasters persist: [[forecasting-accuracy-differences-persist]] (solid), with first-half and second-half accuracy correlated at 0.29 to 0.66 across two seasons of one tournament ([[himmelstein-2021-forecasting-forecaster-accuracy]]). Whether training causes skill is open: [[forecasting-skill-is-real-and-trainable]] (contested). After private first answers, seeing peers' average and revising lowered the error of the group mean in all 24 networks of one preregistered experiment, which had no arm that exchanged first ([[becker-2019-wisdom-partisan-crowds]]); the wider claim [[exchange-after-first-estimates-helps]] is contested.

**The honest state of this mind.** `forecasts/log.csv` holds 12 forecasts, logged on 2026-12-13. None has resolved; the resolve dates run from 2027-06-30 to 2027-12-31. There is no Brier score or calibration curve, so every probability from this method is unscored. The three simulations show their rules can produce a pattern; none is an estimate for a real crowd.

## 7. How to act

Expect little, measure it, and write the fallback before launch. Use the ten-field sheet in [[06-intervention-design]].

| Link moved | Lever | Card and grade | Expected size | How it backfires |
|---|---|---|---|---|
| 1, 3 | A real in-group messenger; a credible source with a stronger case | [[identity-leadership-model]] (contested); [[source-credibility]] (contested) | Small to modest | Claimed membership reads as pandering; an "us" built against a "them" invites conflict; a visible motive to sell cuts trust |
| 2 | Report the true norm or a real trend; correct a misjudged norm | [[descriptive-and-injunctive-norms]] (contested); [[dynamic-norms]] (contested); [[pluralistic-ignorance]] (contested) | Small; a trend adds very little; beliefs move, behaviour sometimes | People above the norm drift down to it; a true low number advertises rarity |
| 3 | Reframe | [[framing-effects]] (solid) | Stated attitudes move; behaviour barely ([[amsalem-2020-framing-meta-analysis]]) | A counter-frame shrinks it |
| 3 | Correct a false claim; warn in advance | [[debunking]] (solid); [[prebunking]] (contested) | Belief moves toward the facts and a residue stays; a warning fades: d = 0.416 at 48 hours with an immediate practice test, 0.010 without ([[capewell-2024-decay-without-posttest]]) | A bare denial with no replacement cause leaves the old story in use; a warning can teach blanket doubt |
| 4, 5 | Start where thresholds are low and build a real core; seed clusters for a costly act, broadcast a cheap one | [[threshold-models]] (contested); [[committed-minorities]] (contested); [[simple-versus-complex-contagion]] (contested); [[network-degree-and-hubs]] (contested) | Unknown; no fixed share. Mixed for hubs: no gain in one registered trial, seed position mattered in two field studies | Enthusiasts only, then a gap; a displayed low count tells others to stay out; the behaviour stays trapped in one cluster |
| 7 | Change the venue, the gate or the flow, not the crowd | [[crowd-safety-engineering]] (contested) | Not measured in deaths for any single measure | Design values from one population may not transfer; a barrier that orders a queue can become a trap |
| 10 | Differentiated, communicative policing | [[policing-legitimacy]] (contested) | Not measured causally for crowds | Hard to sustain under pressure |

- **Honest persuasion only.** True counts, named senders, real customers. Fabricated social proof, fake reviews, planted supporters, impersonation, false scarcity, pile-ons and targeting of a named private person are out of scope. The map describes them only for detection: [[synthetic-consensus]] (hypothesis), [[pile-ons]] (contested), [[detect-synthetic-consensus]].
- **Run the seven tests** in [[08-ethics-line]]: truth, source, disclosure, reversal, interest, exit, target. One clear failure ends the design.
- **Markets.** Links 7, 8 and 11 describe mechanisms and probabilities. Nothing here is an instruction to buy or sell.

By trade: [[crowd-patterns-in-marketing]], [[crowd-patterns-in-sales]], [[crowd-patterns-in-markets]].

## 8. Frontier

The bins are those of `frontier/review.md` on 2026-12-26. A Shown item can sit under a contested card because it is narrower.

**Shown**

- Moving from a ranked to a time-ordered feed for 7 weeks to 3 months produced no significant change in affective polarization, in two US experiments (contested). Open: the two errata; tests outside the United States and beyond about four months.
- Per conversation, language models move stated attitudes about as much as people do: g = 0.02, not significant, with high heterogeneity, across 7 head-to-head studies with 17,422 participants ([[holbling-2025-llm-persuasion-meta-analysis]]); claim [[llms-persuade-as-well-as-humans]] (contested). Open: behaviour with real stakes.
- A large human-run troll operation produced no measured attitude shift on Twitter: [[troll-farms-shift-opinion]] (contested). Open: per-user exposure off Twitter and outside the United States.

**Suspected**

- Covert persuasion inside ordinary chatbot use was tiny: 0.034 standard deviations over eight weeks against 0.36 for one overt chat, in one preregistered preprint ([[velez-2026-stealth-ai-persuasion]]). Nearby test: [[hypothesis-ai-persuasion-attention-cap]] (a labelled, optional message against forced reading).
- Planted minorities can flip a convention in small paid groups and among machine agents; card [[synthetic-consensus]] (hypothesis). Boundary test: [[hypothesis-identity-tags-block-tipping]] (whether a party label blocks tipping).
- Forceful, undifferentiated policing escalates. Test: [[hypothesis-police-force-next-week-turnout]].

**Unknown**

- Network-level effects of a feed change. Every feed experiment found treats individuals whose contacts stay untreated. Test: [[hypothesis-network-level-feed-effects]].
- Whether fake accounts or AI voices change what people think the majority believes. Human-written comments under ten invented names moved a perceived share by about 16 points in one sitting ([[lewandowsky-2019-science-by-social-media]]); planted AI comments moved private agreement in one sitting, with no perceived-majority result ([[go-2026-coordinated-llm-comments]]); neither study varied the number of accounts. Test: [[hypothesis-synthetic-majority-perception]].
- How much any safety measure lowers crowd deaths. No test of this is proposed. Nearby tests: [[hypothesis-warning-to-stop-interval]] (whether delay to stopped inflow separates fatal from non-fatal incidents) and [[hypothesis-oscillation-onset-warning]] (early detection).
- The path from a post to a withdrawal in a bank run: no study in the library orders posts against withdrawals in time. The Twitter study relates each bank's exposure before the run to its deposit outflows, but those outflows are quarterly and compared across banks, so they cannot say which came first; its hourly result is for stock losses ([[cookson-2026-social-media-bank-run]]). No test is proposed for banks. For on-chain runs only: [[hypothesis-run-chatter-follows-large-exits]].

## 9. Weakest points

**Contested almost everywhere.** The five solid cards are [[ingroup-and-outgroup]], [[small-world-networks]], [[prospect-theory]], [[framing-effects]] and [[debunking]]. Each says its effect is small, bounded or fading. The seven solid ledger claims are narrower still. No link in the chain is solid end to end.

**One lab, one tradition, one country.**
- Links 1 and 10 rest on one research network: [[social-identity-model-of-crowds]], [[elaborated-social-identity-model]], [[riot-escalation]], [[collective-resilience]], [[identity-leadership-model]]. Case evidence is retrospective interviews by proponents.
- Link 4's threshold near one quarter is 10 groups in one lab; a second lab ran one fixed share. Link 5's clustering advantage rests mainly on one lab.
- Link 7 (feeds) is mostly US data, individuals not networks, weeks to months; the Meta studies are one collaboration.
- Link 6's feed evidence counts emotion words in posts, a measure that did not track self-reported feeling in the one direct test in the library ([[kross-2019-counting-emotion-words]]).

**Lab to field.** [[asch-minority-yields-to-wrong-majority]] and [[lab-cascades-form-but-subjects-under-follow]] are solid for the laboratory only. No threshold was measured before the event in any of the 40 cases.

**Missing links.**
- Endings: no card. Link 11 is assembled from boundary conditions.
- Risk compensation: no card (HANDOFF W20).
- The step from attitude to behaviour: no card, although norms, framing, debunking and AI persuasion all stop at it.
- No case names [[pluralistic-ignorance]], [[descriptive-and-injunctive-norms]], [[dynamic-norms]], [[spiral-of-silence-model]], [[cumulative-advantage]], [[self-categorization-theory]], [[social-identity-theory]], [[ingroup-and-outgroup]], [[schelling-tipping]], [[small-world-networks]], [[emotional-contagion-appraisal]], [[emotional-contagion-mimicry]], [[collective-effervescence]], [[bass-diffusion-model]] or [[prospect-theory]]. Four of the five solid cards appear in no case, and 64 of 136 cards are in no case's mechanisms list. Link 2 has the thinnest case support.
- Forced flows: no case shows forced sales deepening a price fall. Two record a holder under pressure selling: a bank that sold 21 billion dollars of securities at a loss ([[silicon-valley-bank-run-2023]]) and a crypto fund that reportedly sold into a thin market ([[crypto-cycle-2021]]). The loop is shown in neither. [[liquidity-cascades]] and [[forced-selling]] have no data study of margin calls forcing sales by leveraged holders. The library documents one margin event, the clearing margin calls to which staff tie the broker buying restrictions of 28 January 2021 ([[sec-2021-gamestop-staff-report]]); it fell on brokers, and [[gamestop-2021]] found no trace of forced sales by holders in the pages read.

**Residual defects on record** (HANDOFF section 4; DECISIONS, 2026-12-20).
- Gate 5 closed by owner decision above its 10% failure bar. Expect about one unaudited file in eight to carry a defect of classes W48 to W55: an absence line that a recorded study answers, drifted copies of one fact, an unrecorded correction, a hypothesis already tested, or a test hidden in an unread full text.
- 18 figures in two cases were not re-opened; this file quotes none of them. 206 figures in cards and cases are cited at their page but are not yet in the source note. Every number here was read in a source note with `verified: true`.
- State on 2026-12-26: all 40 cases are verified. Five notes quoted here are `verified: true` and still await a sign-off record: [[gauthier-2026-x-feed-algorithm]], [[gu-2025-collective-oscillations]], [[goel-2016-structural-virality]], [[go-2026-coordinated-llm-comments]], [[kross-2019-counting-emotion-words]].
- Many source notes rest on abstracts.

## 10. What would falsify the model

Each row would force a rewrite of one link. Check dates are proposals.

| Link | Observation that forces a rewrite | Check by |
|---|---|---|
| 1 | A preregistered field study measures identity before a crowd event and finds it predicts neither participation nor targets | 2029-12-31 |
| 2 | Two independent preregistered corrections of a misperceived norm change beliefs and leave behaviour unchanged at three months | 2028-12-31 |
| 4 | An independent lab repeats the committed-minority design and finds no threshold | 2028-12-31 |
| 5 | Clustered against scattered seeding of a costly behaviour, randomised by an independent lab, shows no difference | 2028-12-31 |
| 7, feeds | The two errata to the Meta feed paper change its polarization result; or a cluster-randomised feed experiment finds a per-person attitude effect at least twice the individual-level one | 2027-12-31; 2029-12-31 |
| 7, physical | [[hypothesis-warning-to-stop-interval]] is run and delay to stopped inflow separates fatal from non-fatal incidents no better than attendance | 2028-12-31 |
| 8 | [[hypothesis-run-chatter-follows-large-exits]] is run and posts lead large outflows in more than half of on-chain runs. Large-holders-first is then wrong for on-chain runs; banks and stocks are untouched | 2028-12-31 |
| 10 | [[hypothesis-police-force-next-week-turnout]] is run on the 2020 event data and force is not followed by more demonstrations than in matched events | 2028-12-31 |
| 11 | A reversal-timing rule published in advance beats the base rate out of sample | 2029-12-31 |
| Method | The 12 logged forecasts resolve with a mean Brier score of 0.25 or worse | 2028-01-31 |

When an observation arrives, rewrite the link and log the grade change in `ledger/changelog.md`.
