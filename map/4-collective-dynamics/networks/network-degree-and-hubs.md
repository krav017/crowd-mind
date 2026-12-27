---
id: network-degree-and-hubs
type: model-card
title: Degree and hubs
branch: 4
grade: contested
sources: [barabasi-1999-emergence-scaling, broido-2019-scale-free-rare, kim-2015-network-targeting-trial, watts-2007-influentials, aral-2012-influential-susceptible, bakshy-2011-everyones-influencer, banerjee-2013-diffusion-microfinance, cha-2010-million-follower-fallacy, beaman-2021-network-targeting, goel-2016-structural-virality, alexander-2022-seeding-urban-india, deverna-2024-superspreaders-low-credibility]
related: [cumulative-advantage, small-world-networks, clustering-and-weak-ties, simple-versus-complex-contagion, threshold-models, critical-mass, diffusion-of-innovations, structural-virality, finfluencers, social-proof]
status: verified
author_agent: theorist
reviewer_agent: skeptic
skeptic_twin_r6: {date: 2026-12-27, checked: "git diff HEAD: the added bullet against the deverna-2024 note and the abstract opened at OpenAlex: 10% sample of 2020 tweets, ranking on January and February, 1,000 accounts or 0.25%, 73 to 78% over the next eight months, retweets and not cascades, one class of content: match. In step with the ledger claim influencers-start-cascades. Grade contested unchanged. All 12 sources verified and cited, 9 units. carryback.py at score 3 read. wording_check offline cross: 0 prose hits.", verdict: pass}
last_checked: 2026-12-27
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 and 0345544 against the notes: kim-2015, alexander-2022 (four arms, none by indegree), beaman-2021, banerjee-2013, broido-2019, goel-2016, watts-2007 for the 2011 marketing field tests, whose abstract was opened on OpenAlex (10.1509/jm.10.0088): three settings, over 200,000 customers, more activity and reach, no greater influence on peers. The seeding-trial line is cured. Replication and critique sections, carryback at score 3 and the ledger claim influencers-start-cascades (contested today) read. Fixed in place: friend nomination was called tested in villages only; the Mumbai trial that the card cites is now named there. wording_check --offline --cross: 0 prose hits.", verdict: minor}
carryback_p8: {date: 2026-12-26, added: [goel-2016-structural-virality, alexander-2022-seeding-urban-india], thin_lines_changed: 0, r2_sign34: {date: 2026-12-27, added: [], thin_lines_changed: 1, changed: "the one randomised trial of indegree seeding limited to cluster trials held here; the 2011 marketing field tests recorded in the watts-2007 note carried beside it"}, r3_twins: {date: 2026-12-27, added: [deverna-2024-superspreaders-low-credibility], thin_lines_changed: 0, changed: "Evidence: the held study closest to a few accounts starting most of the spread added, with its limits"}}
skeptic_recheck_p8: {date: 2026-12-26, checked: "git diff ebc3b01: Evidence, Aral bullet (sample phrase reworded); Best counter-evidence, last bullet (the Malawi seeding experiment added); a dated remark added to the old review caution; one source added. Aral phrase compared with the Method of the aral-2012-influential-susceptible note (verified): the authors' abstract gives 1.3 million users. Beaman sentences compared with the Method, Key findings and Replication and critique of the beaman-2021-network-targeting note (verified; primary-study) and with the abstract re-fetched at OpenAlex (doi 10.1257/aer.20200295, 200, not retracted): 200 Malawian villages, a field experiment; targeting network-central farmers mattered for getting diffusion started; no effect sizes in the abstract. The card says abstract only, calls it support for the weak form and says it does not test hubs on a platform. The remark on Hinz 2011 checked by grep today: no library note carries that name or DOI 10.1509/jm.10.0088 except the mention inside watts-2007-influentials, and the body does not cite it. Grade contested unchanged; the solid rule is not in play. Grade labels: no mislabelled link. wording_check --offline --cross --paths: 0 prose hits in this file.", verdict: pass}
theorist_fix_p8:
  date: '2026-12-26'
  agent: theorist
  triage:
  - 'work/fix-librarian-B-handoffs.md, For the theorist: the dated caution that Beaman 2021 has no source note is stale'
  - 'work/wording-cross-report.md: line 46, 7-token run shared with the Aral abstract'
  opened:
  - 'Note beaman-2021-network-targeting read (verified true, status verified; primary-study; abstract only, no effect sizes; Method, Key findings, Replication and critique). Note aral-2012-influential-susceptible read (Method: 1.3 million users per the authors'' abstract). No page outside the repository opened.'
  - 'python3 tools/twins.py --slug beaman-2021-network-targeting: the ledger claim influencers-start-cascades states the same finding. Library grep for Hinz and 10.1509/jm.10.0088: no note; only the watts-2007 note names it.'
  changes:
  - 'Best counter-evidence, last bullet: the Malawi seeding experiment added as a second piece of field support for the weak form, with its limits (abstract only, no effect sizes, a costly farm technique). Source added.'
  - 'review notes, caution line: a dated remark added that the Beaman note now exists and is cited; Hinz 2011 still has no note and is not cited.'
  - 'Evidence, Aral bullet: the sample phrase reworded (same 1.3 million).'
  sources_added:
  - beaman-2021-network-targeting
  status_change: 'verified to draft, reviewer_agent cleared; needs the skeptic recheck.'
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "grade contested confirmed: equals the ledger claim influencers-start-cascades; degree inequality is supported, the causal role of hubs is mixed"
    - "re-fetched abstracts of kim-2015 (PubMed), broido-2019, barabasi-1999 and aral-2012 (OpenAlex); all numbers match"
    - "fix: 'influence differs between people in a stable way' removed; the Aral and Walker abstract does not say it; replaced with the traits it reports"
    - "fix: 'hubs are often less susceptible' narrowed to what the experiment measured (influential people, not high-degree people)"
    - "fix: friend-nomination seeding labelled as tested in health trials only"
    - "caution: Hinz 2011 and Beaman 2021, field tests that favour seeding central people, are described in watts-2007-influentials but have no source notes; the card cannot cite them until the librarian adds notes. [2026-12-26, theorist: beaman-2021-network-targeting now exists and the body cites it. Hinz 2011 still has no note and is not cited (searched: library grep for Hinz and 10.1509/jm.10.0088).]"
glossary: {degree: "the number of ties a node has", hub: "a node with far more ties than the typical node", preferential attachment: "new ties go more often to nodes that already have many ties", scale-free network: "a network whose degree distribution follows a power law", friendship paradox: "on average, a person's friends have more friends than the person does", indegree: "the number of ties pointing at a node, such as followers or nominations"}
---
## Claim
Ties are spread very unequally, so a few hubs hold a large share of all links and reach, but a high tie count alone does not make a node a reliable starter of cascades.

## Mechanism
1. Each person has a degree: the number of ties they hold.
2. Networks grow. Newcomers link more often to nodes that are already well linked. This is preferential attachment ([[barabasi-1999-emergence-scaling]]). It is one form of [[cumulative-advantage]].
3. Repeated over time, this produces a heavy-tailed degree distribution. Most nodes have few ties. A few have very many.
4. A hub sits at the end of many paths. A message it sends reaches many people in one step. That is broadcast reach.
5. Reach is not influence. Whether receivers act depends on their own thresholds, on how many sources they need, and on whether they are linked to each other ([[watts-2007-influentials]], [[threshold-models]]).
6. So hubs raise the average size of what they start. They do not guarantee a cascade.
7. Because hubs appear in many people's contact lists, a random person's named friend tends to be better connected than the person. This is the friendship paradox ([[kim-2015-network-targeting-trial]]).

## Boundary conditions
- Holds as a description: degree inequality is found in most large networks studied.
- Fails as a law of form. Strict power laws are uncommon. Social networks are only weakly scale-free ([[broido-2019-scale-free-rare]]).
- Hubs matter most for cheap, one-contact spread: awareness, links, news. They matter less for behaviour that needs several sources. See [[simple-versus-complex-contagion]].

## Evidence
- [[barabasi-1999-emergence-scaling]]: theory. Growth plus preferential linking generates stable hubs with no planner.
- [[bakshy-2011-everyones-influencer]]: observational, 1.6 million Twitter users and 74 million diffusion events. The largest cascades came, on average, from users with many followers. Predicting which user would produce one was unreliable.
- [[banerjee-2013-diffusion-microfinance]]: field study in 43 villages in India. The network position of the first informed people predicted later take-up. Non-participants still carried about one-third of the spread.
- [[aral-2012-influential-susceptible]]: randomized experiment on Facebook; the authors' abstract gives the sample as 1.3 million users. Influence and susceptibility differed with age, sex and marital status. Influential people were less susceptible than others and clustered together in the network.
- [[goel-2016-structural-virality]]: observational, a billion diffusion events on Twitter. Spread through many generations was typically slight whatever the size of the event, so popularity was driven mostly by the size of the largest single broadcast. Same research group as the simulation and the Twitter study above; count the three as one line. It supports reach and undercuts the picture of a hub setting off a long chain.
- [[deverna-2024-superspreaders-low-credibility]]: an outside team's observational study of a 10% sample of 2020 tweets, and the result here closest to a few accounts starting most of the spread: 1,000 accounts picked on two months of past behaviour, 0.25% of those who posted, were the source of 73 to 78% of the low-credibility content retweeted over the next eight months, though it counts retweets, not cascades, and covers one class of content.
- [[kim-2015-network-targeting-trial]]: cluster randomised trial, 32 villages and 5773 people in Honduras. It was registered, but not in advance: the registry record was first submitted six days after the last village was treated. Seeding the highest-indegree villagers did no better than random seeding for either product. Seeding friends named by random villagers beat random seeding by 12.2% for multivitamins (95% CI 6.9 to 17.9).
- The ledger claim [[influencers-start-cascades]] is graded contested. This card takes the same grade. Degree inequality is well supported. The causal role of hubs in spread is not settled.

## Best counter-evidence
- [[broido-2019-scale-free-rare]] tested nearly 1000 networks. Strong scale-free structure was rare. A log-normal fit as well or better for most. This attacks the functional form. It does not deny hubs: a log-normal network still has very unequal degrees. The note records a commentary, with no source note, which holds that much of the quarrel is about what the term means.
- [[watts-2007-influentials]]: in simulation, large cascades usually came from a critical mass of easily influenced people, not from hubs. It is a model, not field data.
- [[cha-2010-million-follower-fallacy]]: on Twitter, follower count said little about who was retweeted or mentioned.
- [[kim-2015-network-targeting-trial]]: the one cluster randomised trial of indegree seeding in the library found no gain from targeting the best connected. No independent replication of that null was found. Two later trials from the same group again favour friend nomination and are not independent: one in 176 Honduran villages, which has no source note, and one with 2,491 women in 50 Mumbai buildings ([[alexander-2022-seeding-urban-india]]).
- Marketing field tests point the other way. The [[watts-2007-influentials]] note records a 2011 paper by Hinz and colleagues, with no source note: in two small field experiments and one real campaign with more than 200,000 customers, seeding well-connected people worked best. The authors credit activity and reach, not greater power to persuade.
- The record is mixed: the weak form, that seed position matters, has field support ([[banerjee-2013-diffusion-microfinance]]). A second field experiment points the same way for a costly farm technique: across 200 villages in Malawi, choosing network-central farmers as the first to be trained mattered for getting diffusion started ([[beaman-2021-network-targeting]], Method and Key findings; abstract only, no effect sizes). It compares seeding rules. It does not test hubs on a platform.

## Rival explanations
- Independent people responding to the same signal. A hub's followers may all see the same outside news. They act together. The hub gets the credit.
- Selection, not influence. People with certain interests choose to follow a hub. Their later behaviour reflects why they followed, not what the hub did.
- Content, not position. Hubs may post better material. [[bakshy-2011-everyones-influencer]] found that content rated interesting spread more.

## Real example
In the Honduras trial, 5% of villagers in each village were given a health product and tickets to pass on. In villages where the seeds were the most-nominated people, 61.0% of multivitamin tickets were redeemed. In random-seed villages the figure was 66.2%. In villages seeded through friend nomination it was 74.3% ([[kim-2015-network-targeting-trial]]).

## How to use it
- Marketing: treat large accounts as broadcast media. Price them by measured response, not by follower count. Many ordinary seeds were the more cost-effective option under a wide range of cost assumptions in [[bakshy-2011-everyones-influencer]]. One set of marketing field tests favoured well-connected seeds, because they passed on more and reached more, not because they persuaded better ([[watts-2007-influentials]], Replication and critique).
- Seeding without a network map: ask random customers to name a friend, and seed the friend. This has been tested for health products in Honduran villages and in Mumbai residential buildings, not in commercial marketing.
- Sales: a referral from a named friend is real proof. Use real customers only. See [[social-proof]].
- Trading: a post by a large account is an attention shock with wide reach. Whether it moves a crowd depends on the receivers' state. Treat any single post as a low-probability trigger. See [[finfluencers]].

## How it fails or backfires
- Hubs are costly. In one experiment, influential people were themselves less susceptible to influence ([[aral-2012-influential-susceptible]]); that study measured influence, not tie count.
- A hub's audience may be broad and weakly tied, so each receiver gets one exposure and no reinforcement.
- Purchased or fake followers inflate degree. Buying or faking reach is out of scope. Detect it by comparing follower count with response.

## Diagnostic questions
1. What is the measured degree distribution here, and who made the measurement?
2. Is the claimed hub effect reach (people saw it) or influence (people acted)?
3. Did the cascade pass through the hub, or did it start in many places at once?
4. Would random seeds of the same total cost have done as well?
5. Are the hub's followers linked to each other, or isolated receivers?
