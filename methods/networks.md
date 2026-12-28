---
id: networks
type: note
title: "Networks: the concepts, the measures and the usual errors"
status: verified
author_agent: modeler
reviewer_agent: skeptic
last_checked: 2026-12-28
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "the sentence 'most large events grow by broadcast' stated a contested card as a general fact; it now names the dataset and the grade"
    - "all stated grades and numbers traced to the linked claim, card or source note; no other change"
r6_p8: {date: 2026-12-27, changed: "Degree and hubs: the village trial is described as registered after treatment, with the held seeding trial that points the other way. Small worlds and sampling bias: the e-mail repeat of the chain experiment is carried, and the attrition point is worded as an inference. Weak ties: the causal test is scoped to job moves with its two strength measures, the randomized link-sharing experiment and the long-range-tie study are linked. Contagion: reinforcement is scoped to cheap one-off acts, the runners study, the carrier experiment, the farm-technique field experiment, the second model and the cluster-count finding are carried. Sampling bias: the false-news line now gives the authors' own check on stories no fact-checker had covered. Homophily against influence: the four held assigned-roommate studies of the worked case are stated. Reach against influence: the average result for large accounts and the superspreader study are added. Shape from counts: reworded to the source note's finding. No grade label changed."}
skeptic_r6_p8: {date: 2026-12-27, checked: "git diff e38ced7: every changed or added sentence compared with its note (kim-2015, beaman-2021, dodds-2003, park-2018, bakshy-2012, rajkumar-2022, ugander-2012, aral-2017, centola-2010, monsted-2017, lee-2025, eckles-2024, wan-2025, vosoughi-2018, drolsbach-2023, travers-1969, goel-2016, bakshy-2011, deverna-2024 and the four roommate notes) and with the five ledger claims it links, read in full, and the evidence and counter-evidence lines of six of the eight linked cards; threshold-models and agent-based-models were checked for grade only. Twelve abstracts re-fetched at OpenAlex, none flagged retracted; the 10% sample, the two-month ranking and the 73 to 78% figure read in the open full text of deverna-2024 (Europe PMC, PMC11111090). Unchanged lines read against their notes as well. All 12 grade labels equal the grade fields. Leads L31, L94 and L107 cured, not over-corrected. Absence and thinness lines tried by grep over library: no second randomized indegree-seeding trial, no second causal test of job moves, no human repeat of clustered against random networks, four roommate notes, one of them on happiness, no outside repeat of the unchecked-cascades check. carryback.py at score 3 and the critique sections of the cited notes read: no held study contradicts a sentence. wording_check offline cross: 0 prose hits. Fixed in place, wording only: the sentence on the second model now states its finding, from the wan-2025 note.", verdict: minor}
r6t_p8: {date: 2026-12-28, changed: "contagion: the three experiments are described by the act each tested and by what each assigned (only the coupon experiment assigned the number of sources per person), from the 2010 submitted manuscript, the PLOS ONE full text and the 2025 abstract (all opened 2026-12-28), and the Data line no longer names the bot experiment as one that set the number of sources; structural virality: the size-matching warning carries both results of the reanalysis; sampling bias: the two held source-level comparisons without fact-checker selection added, one weak lean and one null; no grade label changed"}
skeptic_r6t_p8: {date: 2026-12-28, checked: "git diff HEAD read (contagion Data and evidence lines, structural virality warning, sampling bullet). Centola 2010 submitted manuscript opened (Penn repository bitstream, 200, 31 pages): the act is registering for a health forum website (pp. 6, 15), entry is recorded once and cannot be repeated (p. 20), it is free of charge (p. 31), and the number of signals a person got was set by who adopted (p. 16). Monsted and colleagues 2017 full text opened at PLOS ONE (200): 39 bots spread new hashtags; users followed one or several bots, so the number of bots per user was not assigned. Lee 2025 note: one or two encouraged friends, assigned at random, about 4 million focal people, a free data coupon. Juul 2021 note and abstract: news gap almost wholly explained by size, differences among videos, pictures, news and petitions remain. Mosleh 2025 note (about 7%, within user, engagement, January 2024, seven platforms) and Cinelli 2020 note (five platforms, same spreading pattern, one topic, short period) match. Leads: the act of the 2010 experiment is now on an opened page; controlled exposure replaced and the twin in the Data line cured; both advisories applied. The claim complex-contagion carries the same three acts and the same statement on what was assigned. No grade label changed. wording_check --offline --cross --paths: 0 prose hits.", fixed_in_place: ["contagion, Data line: the only-experiment statement narrowed from all held experiments to the three reinforcement experiments named in the next bullet, since the library also holds milgram-1969-drawing-power-crowds, a street experiment in which the size of the stimulus crowd was set"], verdict: minor}
---
# Networks: the concepts, the measures and the usual errors

This guide lists the network concepts the expert needs. For each one it gives a definition, a measure, the data required and the grade of the linked card. Treat the concepts as measuring tools, not as laws.

## 1. Vocabulary

A **node** is a person or account. A **tie** (or edge) is a link between two nodes. Ties can be directed (A follows B) or undirected (A and B are friends). Decide what counts as a tie before you measure anything. Every number below depends on that choice.

## 2. The concepts

### Degree and hubs

- **Definition.** Degree is the number of ties a node has. A hub has far more than the typical node. Indegree counts ties pointing at a node, such as followers.
- **Measure.** Count ties per node. Plot the whole distribution, not only the mean.
- **Data.** A full edge list, or a sample of nodes with all their ties.
- **What the evidence says.** Degree is very unequal in most large networks studied. Strict power laws are uncommon ([[broido-2019-scale-free-rare]]). Reach is not influence, and the seeding trials are mixed. In one cluster randomised trial in 32 Honduran villages, seeding the highest-indegree villagers did no better than random seeding ([[kim-2015-network-targeting-trial]]). The trial was registered six days after the last village was treated, so it does not count as preregistered. The library holds no repeat of that null by another team (searched: library grep for indegree and seeding, 2026-12-27). The nearest outside trial in the library points the other way for a different rule. In 200 Malawian villages, choosing network-central farmers as the first to be told about a new farming technique mattered for getting its spread started ([[beaman-2021-network-targeting]]; abstract only, no effect size, and no comparison with random seeds is stated). Card: [[network-degree-and-hubs]], contested. Claim: [[influencers-start-cascades]], contested.
- **Useful trick.** The friendship paradox: a random person's named friend tends to be better connected than the person.

### Clustering

- **Definition.** How often two contacts of one person are also tied to each other.
- **Measure.** Clustering coefficient. For each node, divide the number of ties among its contacts by the number possible. Average over nodes.
- **Data.** Ties among a person's contacts, not only the person's own ties.
- **What the evidence says.** Tie formation is heavily shaped by shared friends ([[kossinets-2009-origins-homophily]]). Card: [[clustering-and-weak-ties]], contested.

### Path length

- **Definition.** The smallest number of ties that links two nodes.
- **Measure.** Shortest path between pairs, averaged, or the median over sampled pairs.
- **Data.** The whole graph. Missing ties make paths look longer.
- **What the evidence says.** On the full Facebook graph the average distance was 4.74 links ([[backstrom-2011-four-degrees]]). That measures paths that exist, not paths people can find.

### Small worlds

- **Definition.** A network with high clustering and short paths at once.
- **Measure.** Compare clustering and average path length with a random graph of the same size and degree.
- **What the evidence says.** A few long-range ties cut path length sharply while clustering barely changes ([[watts-1998-small-world-networks]]). Card: [[small-world-networks]], solid for the short-path claim only. Finding a short path is a separate matter. In the 1969 chain experiment 64 chains arrived from 296 starters ([[travers-1969-small-world-experiment]]). An e-mail repeat with more than 60,000 participants and 18 targets in 13 countries found that small changes in willingness to forward made large changes in whether a target was reached ([[dodds-2003-global-social-search]]).

### Weak ties and bridges

- **Definition.** A weak tie has little contact, intimacy or overlap of friends. A bridge links groups that otherwise share few ties. The two are not the same thing. In 11 phone and Twitter networks, ties that spanned large network distances were nearly as strong as ties among mutual friends ([[park-2018-long-range-ties]]; abstract only).
- **Measure.** Tie strength: contact frequency, or the share of friends two people have in common. Bridging: how much path lengths would grow if the tie were removed.
- **Data.** Interaction logs or survey reports of closeness, plus the surrounding ties.
- **What the evidence says.** As a group weak ties carry most novel information, because there are far more of them. Tie for tie, strong ties win. Both halves showed up in one randomized experiment on link sharing with 253 million Facebook subjects ([[bakshy-2012-social-networks-diffusion]]). The one causal test of job moves found an inverted U: weaker ties raised job moves up to a point, then returns fell. Which ties did best depended on the measure. By shared contacts it was the moderately weak. By how often people interact it was the weakest ([[rajkumar-2022-weak-ties-causal]]). Each experiment ran on one platform, and the library holds no outside repeat of either (searched: library grep for weak tie and tie strength, 2026-12-27). Claim: [[weak-ties-carry-novel-opportunities]], contested.

### Homophily

- **Definition.** Ties form between similar people more often than chance would produce.
- **Measure.** Share of ties that link same-group nodes, compared with the share expected under random mixing. An assortativity coefficient does the same in one number.
- **Data.** A trait for each node, plus the ties. To separate preference from opportunity you also need to know who could have met whom.
- **What the evidence says.** The pattern is widely reported ([[mcpherson-2001-birds-of-a-feather]]). In one college cohort, shared residence shaped ties more than racial preference did ([[wimmer-2010-beyond-racial-homophily]]). Card: [[homophily]], contested.

### Simple versus complex contagion

- **Definition.** Simple: one exposure from one source can be enough. Complex: a person adopts only after exposure to several sources.
- **Measure.** The exposure-response curve. Plot the chance of adoption against the number of distinct adopting contacts. A jump at two or more sources suggests reinforcement. Count the separate clusters those contacts form as well as the contacts. In two studies the number of clusters predicted joining or influence, and with clusters held fixed a higher count of contacts did not help ([[ugander-2012-structural-diversity]], [[aral-2017-exercise-contagion]]). Neither study randomized the number of exposures.
- **Data.** Time-stamped adoptions and time-stamped exposures. Best: an experiment that assigns at random how many sources reach each person. Among the three reinforcement experiments named in the next bullet, only [[lee-2025-complex-contagion-field-experiment]] did that, with one encouraged friend or two. In [[monsted-2017-twitter-bots]] the team set what its bots posted, and the number of bots that reached a user followed from how many of them that user had chosen to follow (full text at PLOS ONE, Results, opened 2026-12-28).
- **What the evidence says.** Reinforcement has support from several teams for cheap, one-off acts. Three unrelated teams ran experiments and found it. The acts were a free, one-time sign-up for a health forum in built online communities, the passing on of new hashtags pushed by coordinated bots on Twitter, and a free data coupon among about 4 million focal people at a mobile carrier ([[centola-2010-online-network-experiment]], [[monsted-2017-twitter-bots]], [[lee-2025-complex-contagion-field-experiment]]). Only the coupon experiment assigned the number of sources per person. In the 2010 experiment the network was assigned, and the number of signals a person got followed from which neighbours had signed up (note, Method). For a costly, repeated behaviour the one large natural experiment did not bear the count of sources out. Among about 1.1 million runners, the link between the number of running friends and influence vanished and turned negative once structural diversity was controlled ([[aral-2017-exercise-contagion]]). A field experiment on a costly farming technique fits reinforcement, but only indirectly: nobody randomized how many people each farmer heard from ([[beaman-2021-network-targeting]]). The network half, that clustered networks spread such behaviour better, has been tested on people in one experiment, by the lab that wrote the theory ([[centola-2010-online-network-experiment]]). The library holds no repeat of it (searched: library grep for clustered and random networks, 2026-12-27). A model shows that a small chance of adopting below threshold lets long ties win again ([[eckles-2024-long-ties]]). A second model reaches a like verdict: once adoption is a matter of chance, random networks spread a behaviour as far as clustered ones, or farther, in most of the conditions modelled ([[wan-2025-reach-reinforcement]]). Card: [[simple-versus-complex-contagion]], contested. Claim: [[complex-contagion]], contested. The underlying rule is in [[threshold-models]], contested.
- **Warning.** Observational exposure curves can make a simple contagion look complex ([[st-onge-2023-nonlinear-bias]]).

### Structural virality

- **Definition.** A measure of cascade shape. It runs from one large broadcast at one end to many generations of person-to-person spread at the other.
- **Measure.** Rebuild the tree of who got the item from whom. Score its shape: low for one broadcast, high for many generations. The source note does not record the formula. Read the paper before you compute it. Depth, the number of generations of resharing, is a cruder stand-in.
- **Data.** Full cascade trees with parent links. Share counts alone cannot give shape.
- **What the evidence says.** Across a billion Twitter events structural virality was typically low at every size ([[goel-2016-structural-virality]]). Popularity came mostly from the largest broadcast. Card: [[structural-virality]], contested.
- **Warning.** Shape is confounded with size. Compare cascades of equal size. The check can go either way. In one reanalysis the structural gap between false and true news was almost wholly explained by size, while the differences among videos, pictures, news and petitions remained once size was controlled ([[juul-2021-cascade-size-matching]], Key findings). A platform may also credit a reshare to the original poster, which flattens real chains.

## 3. Grades at a glance

Only [[small-world-networks]] is solid, and only for short paths. The cards [[network-degree-and-hubs]], [[clustering-and-weak-ties]], [[homophily]], [[simple-versus-complex-contagion]] and [[structural-virality]] are contested.

## 4. Typical errors

### Sampling bias

- A sample of nodes loses most ties between sampled and unsampled people. Clustering and path length cannot be read from it.
- Sampling by following ties over-selects hubs. That is the friendship paradox working against you.
- Samples of items are biased too. The main sample behind the false-news result holds only stories that fact-checkers chose to check. The authors tested that limit themselves. Their own program pulled rumours from 2016 tweets, stories a fact-checker had covered were dropped, and three students rated the rest: 13,240 cascades. True and false stories differed in nearly the same way as in the main data ([[vosoughi-2018-true-false-news]], Key findings; p. 1150 of the paper). That eases the worry and does not end it: same team, same platform, one year. No outside team has repeated the check in the library (searched: library grep for 13,240 and the slug, 2026-12-27). A different way of picking posts on the same platform gave the opposite sign: posts that community fact-checkers rated misleading drew an estimated 36.62% fewer retweets than posts rated not misleading ([[drolsbach-2023-community-fact-checked]]). Two held studies avoid fact-checker selection by rating sources, not stories, and they do not agree. Across seven platforms in January 2024, a user's posts linking to the lowest-quality news sites drew roughly 7% more engagement than the same user's posts linking to the highest-quality ones ([[mosleh-2025-news-quality-seven-platforms]]; engagement, not cascades). On five platforms early in the COVID-19 pandemic, content from questionable sources and from reliable ones spread in the same pattern ([[cinelli-2020-covid-infodemic]]; one topic, a short period). See [[false-news-spreads-faster-than-true]], contested.
- Completed chains can understate true distance. In 1969 about one chain in five arrived ([[travers-1969-small-world-experiment]]). If long chains break more often, the chains that arrive are the short ones. That is an inference. The abstract of the 1969 study does not state it. The e-mail repeat modelled the dropout and estimated a median chain of 5 to 7 steps ([[dodds-2003-global-social-search]]).

### The boundary problem

A network has no natural edge. A study must draw one: a school, a village, a platform. Ties that cross the line vanish from the data.

- A person with few ties inside the boundary may be a hub outside it.
- An adoption that looks spontaneous may come from an unseen contact. Private messaging and offline talk are unseen in public resharing data ([[structural-virality]]).
- A platform friendship is a low bar for a tie ([[backstrom-2011-four-degrees]]). State the tie definition with every number.

### Confusing homophily with influence

Similar people cluster. Similar people also act alike. So behaviour clusters in a network even when no one influences anyone. Observational data cannot in general separate the two ([[shalizi-2011-homophily-contagion]]). In one large network naive methods overstated peer influence by 300% to 700% ([[aral-2009-influence-homophily]]). The worked case is [[network-contagion-of-obesity-and-happiness]], graded contested: the clustering is real, the causal step is not established. The fix is assignment: randomize exposure or peers, or use an outside shock.

The fix has been tried on the worked case. The library holds four studies of roommates assigned by a college.

- Weight, three studies, and the signs disagree. A heavier roommate went with more gain among 104 students at one United States university ([[van-woerden-2020-roommate-bmi]]). It went with less gain among women at another ([[yakusheva-2011-freshman-15-peer-effects]]; abstract only, no number read). A weak negative link appeared among 214 men at a college in Kolkata ([[frijters-2019-roommate-health-outcomes]]; its abstract reports no significant effect on weight gain).
- Happiness, one study. Among 1,641 students, a roommate's happiness score did not predict the student's own score about seven months later ([[eisenberg-2013-roommate-mental-health-contagion]]).

Assigned roommates are not chosen friends, so these studies test a neighbouring tie. The claim stays contested. See [[evidence-literacy]], section 5, for two cautions on assigned ties.

### Confusing reach with influence

A hub reaches many people in one step. Whether they act is a separate question. On Twitter, follower count said little about who got retweeted ([[cha-2010-million-follower-fallacy]]). Large accounts produced the largest cascades on average, but predicting which user would produce one was unreliable ([[bakshy-2011-everyones-influencer]]).

Do not overcorrect. For one class of content the main sources could be named in advance. In a 10% sample of 2020 tweets, 1,000 accounts picked on two months of past behaviour were the source of 73 to 78% of the low-credibility content retweeted over the next eight months ([[deverna-2024-superspreaders-low-credibility]]). The study counts retweets of what those accounts posted, not cascades. The set includes outlets and pundits with large followings, so it fits broadcast reach as well as it fits a spark.

### Reading shape from counts

A large share count does not show person-to-person spread. In the Twitter data behind [[structural-virality]], a contested card, popular events grew by broadcast, by chains and by mixes of the two. Spread through many generations was typically slight at every size, so popularity came mostly from the largest single broadcast ([[goel-2016-structural-virality]]). Call an event viral only after you have the tree.

### Treating a model network as the real one

The basic small-world model has no hubs ([[small-world-networks]]). A result that holds on one idealized graph is a conjecture about real ones. See [[simulation]] and [[agent-based-models]].

## 5. Questions to ask of any network claim

1. What counts as a tie, and who chose the boundary?
2. Is this the whole graph or a sample? How was it sampled?
3. Is the outcome a count, a shape or a causal effect?
4. Was exposure assigned, or only observed?
5. Would homophily or a shared event produce the same picture?
