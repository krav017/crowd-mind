---
id: networks
type: note
title: "Networks: the concepts, the measures and the usual errors"
status: verified
author_agent: modeler
reviewer_agent: skeptic
last_checked: 2026-12-13
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "the sentence 'most large events grow by broadcast' stated a contested card as a general fact; it now names the dataset and the grade"
    - "all stated grades and numbers traced to the linked claim, card or source note; no other change"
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
- **What the evidence says.** Degree is very unequal in most large networks studied. Strict power laws are uncommon ([[broido-2019-scale-free-rare]]). Reach is not influence. In one registered trial in 32 villages, seeding the highest-indegree villagers did no better than random seeding ([[kim-2015-network-targeting-trial]]). Card: [[network-degree-and-hubs]], contested. Claim: [[influencers-start-cascades]], contested.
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
- **What the evidence says.** A few long-range ties cut path length sharply while clustering barely changes ([[watts-1998-small-world-networks]]). Card: [[small-world-networks]], solid for the short-path claim only. Finding a short path is a separate matter. In the 1969 chain experiment 64 chains arrived from 296 starters ([[travers-1969-small-world-experiment]]).

### Weak ties and bridges

- **Definition.** A weak tie has little contact, intimacy or overlap of friends. A bridge links groups that otherwise share few ties. The two are not the same thing.
- **Measure.** Tie strength: contact frequency, or the share of friends two people have in common. Bridging: how much path lengths would grow if the tie were removed.
- **Data.** Interaction logs or survey reports of closeness, plus the surrounding ties.
- **What the evidence says.** As a group weak ties carry most novel information, because there are far more of them. Tie for tie, strong ties win. The one causal test found an inverted U ([[rajkumar-2022-weak-ties-causal]]). Claim: [[weak-ties-carry-novel-opportunities]], contested.

### Homophily

- **Definition.** Ties form between similar people more often than chance would produce.
- **Measure.** Share of ties that link same-group nodes, compared with the share expected under random mixing. An assortativity coefficient does the same in one number.
- **Data.** A trait for each node, plus the ties. To separate preference from opportunity you also need to know who could have met whom.
- **What the evidence says.** The pattern is widely reported ([[mcpherson-2001-birds-of-a-feather]]). In one college cohort, shared residence shaped ties more than racial preference did ([[wimmer-2010-beyond-racial-homophily]]). Card: [[homophily]], contested.

### Simple versus complex contagion

- **Definition.** Simple: one exposure from one source can be enough. Complex: a person adopts only after exposure to several sources.
- **Measure.** The exposure-response curve. Plot the chance of adoption against the number of distinct adopting contacts. A jump at two or more sources suggests reinforcement.
- **Data.** Time-stamped adoptions and time-stamped exposures. Best: an experiment that sets how many sources reach each person, as in [[monsted-2017-twitter-bots]].
- **What the evidence says.** Reinforcement has support from several teams. The network half, that clustered networks spread such behaviour better, rests on one experiment ([[centola-2010-online-network-experiment]]). A model shows that a small chance of adopting below threshold lets long ties win again ([[eckles-2024-long-ties]]). Card: [[simple-versus-complex-contagion]], contested. Claim: [[complex-contagion]], contested. The underlying rule is in [[threshold-models]], contested.
- **Warning.** Observational exposure curves can make a simple contagion look complex ([[st-onge-2023-nonlinear-bias]]).

### Structural virality

- **Definition.** A measure of cascade shape. It runs from one large broadcast at one end to many generations of person-to-person spread at the other.
- **Measure.** Rebuild the tree of who got the item from whom. Score its shape: low for one broadcast, high for many generations. The source note does not record the formula. Read the paper before you compute it. Depth, the number of generations of resharing, is a cruder stand-in.
- **Data.** Full cascade trees with parent links. Share counts alone cannot give shape.
- **What the evidence says.** Across a billion Twitter events structural virality was typically low at every size ([[goel-2016-structural-virality]]). Popularity came mostly from the largest broadcast. Card: [[structural-virality]], contested.
- **Warning.** Shape is confounded with size. Compare cascades of equal size ([[juul-2021-cascade-size-matching]]). A platform may also credit a reshare to the original poster, which flattens real chains.

## 3. Grades at a glance

Only [[small-world-networks]] is solid, and only for short paths. The cards [[network-degree-and-hubs]], [[clustering-and-weak-ties]], [[homophily]], [[simple-versus-complex-contagion]] and [[structural-virality]] are contested.

## 4. Typical errors

### Sampling bias

- A sample of nodes loses most ties between sampled and unsampled people. Clustering and path length cannot be read from it.
- Sampling by following ties over-selects hubs. That is the friendship paradox working against you.
- Samples of items are biased too. The false-news result used only stories that fact-checkers chose to check. A different sample on the same platform gave the opposite sign ([[drolsbach-2023-community-fact-checked]]). See [[false-news-spreads-faster-than-true]], contested.
- Completed chains understate true distance, because long chains break more often ([[travers-1969-small-world-experiment]]).

### The boundary problem

A network has no natural edge. A study must draw one: a school, a village, a platform. Ties that cross the line vanish from the data.

- A person with few ties inside the boundary may be a hub outside it.
- An adoption that looks spontaneous may come from an unseen contact. Private messaging and offline talk are unseen in public resharing data ([[structural-virality]]).
- A platform friendship is a low bar for a tie ([[backstrom-2011-four-degrees]]). State the tie definition with every number.

### Confusing homophily with influence

Similar people cluster. Similar people also act alike. So behaviour clusters in a network even when no one influences anyone. Observational data cannot in general separate the two ([[shalizi-2011-homophily-contagion]]). In one large network naive methods overstated peer influence by 300% to 700% ([[aral-2009-influence-homophily]]). The worked case is [[network-contagion-of-obesity-and-happiness]], graded contested: the clustering is real, the causal step is not established. The fix is assignment: randomize exposure or peers, or use an outside shock. See [[evidence-literacy]], section 5.

### Confusing reach with influence

A hub reaches many people in one step. Whether they act is a separate question. On Twitter, follower count said little about who got retweeted ([[cha-2010-million-follower-fallacy]]). Predicting which user would produce a large cascade was unreliable ([[bakshy-2011-everyones-influencer]]).

### Reading shape from counts

A large share count does not show person-to-person spread. In the Twitter data behind [[structural-virality]], a contested card, most large events grew by broadcast. Call an event viral only after you have the tree.

### Treating a model network as the real one

The basic small-world model has no hubs ([[small-world-networks]]). A result that holds on one idealized graph is a conjecture about real ones. See [[simulation]] and [[agent-based-models]].

## 5. Questions to ask of any network claim

1. What counts as a tie, and who chose the boundary?
2. Is this the whole graph or a sample? How was it sampled?
3. Is the outcome a count, a shape or a causal effect?
4. Was exposure assigned, or only observed?
5. Would homophily or a shared event produce the same picture?
