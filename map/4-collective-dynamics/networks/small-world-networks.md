---
id: small-world-networks
type: model-card
title: Small-world networks
branch: 4
grade: solid
sources: [travers-1969-small-world-experiment, watts-1998-small-world-networks, dodds-2003-global-social-search, backstrom-2011-four-degrees, easley-2010-networks-crowds-markets, centola-2007-complex-contagions, centola-2010-online-network-experiment, lee-2025-complex-contagion-field-experiment, eckles-2024-long-ties, wan-2025-reach-reinforcement, ugander-2012-structural-diversity, aral-2017-exercise-contagion]
related: [clustering-and-weak-ties, network-degree-and-hubs, simple-versus-complex-contagion, homophily, informational-cascades, structural-virality, agent-based-models, liquidity-cascades]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-27
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7: the added text on ugander-2012 and aral-2017, the follow-up recorded in the backstrom-2011 note and the reworded Kleinfeld line, each compared with its note. Units counted for solid, short paths only: travers-1969; watts-1998 with dodds-2003 (shared author, the second typed replication); backstrom-2011. Three units, one replication, so the rule is met. No ledger claim on six degrees exists. Remaining candidates concern reinforced behaviour, not path length. Sources verified and cited; wording_check 0 prose hits.", verdict: pass}
carryback_p8: {date: 2026-12-26, added: [ugander-2012-structural-diversity, aral-2017-exercise-contagion], thin_lines_changed: 1}
skeptic_recheck_p8: {date: 2026-12-26, checked: "git diff ebc3b01: one bullet changed (How it fails, costly behaviour) and four sources added. Each new sentence compared with its note, all verified: centola-2010-online-network-experiment (Key findings: the behaviour reached more people, sooner, in clustered networks than in matched random ones); lee-2025-complex-contagion-field-experiment (two encouraged friends add more than two single exposures; no test of network type); eckles-2024-long-ties and wan-2025-reach-reinforcement (both models, no human data; a chance element in adoption restores or favours long and random ties). Lee and Wan abstracts re-fetched at OpenAlex today (200). The old absence line is gone and nothing in the library contradicts the new text. Grade rule with the longer source list: solid still rests on the 1969 field experiment and the 2003 replication by another team (dodds-2003, typed replication), plus the 2011 full-graph measurement; the four added notes concern costly behaviour and are not counted toward the short-path grade. Grade labels: no mislabelled link. wording_check --offline --cross --paths: 0 prose hits in this file.", verdict: pass}
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "grade solid confirmed for the short-path claim only: three independent teams (Travers and Milgram; the Watts group, counted once for the 1998 and 2003 papers; Backstrom and colleagues), one of them a large-scale conceptual replication, plus a full-graph measurement"
    - "re-fetched abstracts of travers-1969, dodds-2003 (OpenAlex), backstrom-2011 (arXiv) and watts-1998 (PubMed); all numbers match"
    - "fix: grade line now says the two Watts-group papers count as one team"
    - "fix: 'they judged closer to the target' removed from the real example; the opened abstract does not describe the forwarding rule"
    - "fix: 'funding and counterparty networks are also short-path' softened; no source in the library measures financial networks"
    - "caution: tight clustering in human networks rests here on one human network (film actors) in watts-1998; the solid grade does not cover clustering, navigability or reachability"
    - "red-team 2026-12-13 (minor, fixed in place): abstracts of travers-1969 and dodds-2003 (OpenAlex), watts-1998 (PubMed) and backstrom-2011 (arXiv) reopened and every number matches. Fixes: the attrition-bias inference was cited to travers-1969, whose abstract does not make it, now marked as an inference backed by the dodds-2003 correction; the grade line now says clustering in human networks is not covered by solid; the sales line no longer says a path exists to almost any buyer, which the card itself grades as not solid"
    - "red-team 2 2026-12-13 (minor, fixed in place): all six notes opened; abstracts of travers-1969, dodds-2003 and centola-2007 (OpenAlex), watts-1998 (PubMed) and backstrom-2011 (arXiv) re-fetched and every number matches; no retraction flags. Fixes: the Claim stated tight clustering and paths between almost any two people as fact, which the card's own grade line says are not solid, so it now states typical short paths only; two unsourced lines in How it fails (one distant contact is seldom enough; poorly connected people sit far from the core) are now tied to the model or reduced to what an average can show"
    - "caution: the Kleinfeld 2002 critique has a confirmed record (doi 10.1007/bf02717530) but no abstract and no note; no ledger claim on six degrees exists"
glossary: {small-world network: "a network with tight local clusters and short paths between almost any two nodes", path length: "the smallest number of ties that links two nodes", long-range tie: "a tie between nodes that would otherwise be many steps apart", navigability: "whether people can find a short path using only local knowledge", attrition: "chains that stop because someone does not pass the message on"}
theorist_fix_p8:
  date: '2026-12-20'
  agent: theorist
  triage:
  - 'absence-triage-T1: X0088, X0089 (downstream)'
  opened:
  - 'https://api.openalex.org/works/doi:10.1073/pnas.2422892122 (200): Wan abstract.'
  - 'https://api.openalex.org/works/doi:10.15195/v12.a28 (200): Lee abstract.'
  - 'https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&rettype=abstract&retmode=text&id=38649461 (200): Eckles abstract. It is a model with simulations, not field data.'
  - Notes centola-2010-online-network-experiment, lee-2025-complex-contagion-field-experiment and wan-2025-reach-reinforcement read.
  changes:
  - 'How it fails, costly-behaviour bullet: "no field data here test it" replaced by what the library holds: one online experiment in built networks, one field experiment on reinforcement that does not compare tie types, and two later models that reverse the prediction. The triage listed eckles-2024 as field data; its abstract shows a model, and the sentence says so.'
  run_check: 'Copied-run check, new sentences, lower-case letter-and-digit tokens, 7 words, against every abstract or text listed under opened: no shared run.'
  status_change: verified to draft, reviewer_agent cleared; needs the skeptic recheck.
  sources_added:
  - centola-2010-online-network-experiment
  - lee-2025-complex-contagion-field-experiment
  - eckles-2024-long-ties
  - wan-2025-reach-reinforcement
---
## Claim
In the large human networks measured so far, the typical path between two people is only a few steps long; the model explains this by a few long-range ties added to tight local clusters, and finding those short paths is a separate and much less reliable matter.

## Mechanism
1. Start with a network where everyone is tied only to near neighbours. Clustering is high. Paths between distant people are long.
2. Replace a few local ties with ties to random distant nodes.
3. Each long-range tie is a shortcut. It shortens paths for the two endpoints and for everyone near them.
4. A small number of shortcuts cuts the typical path length sharply. Clustering barely changes ([[watts-1998-small-world-networks]]).
5. The result is a small world: local life in clusters, yet few steps to anyone.
6. Anything that spreads on one contact can then go from local to global fast.
7. A short path existing does not mean people can find it. Search uses local knowledge and depends on each person being willing to forward ([[dodds-2003-global-social-search]]).

## Boundary conditions
- The short-path claim holds for acquaintance and friendship graphs measured so far.
- The speed-up is shown for one-contact spread. For behaviour that needs several sources, shortcuts may not help. See [[simple-versus-complex-contagion]] and [[centola-2007-complex-contagions]].
- The basic model gives every node a similar degree. It has no hubs. See [[network-degree-and-hubs]].
- Path length depends on what counts as a tie. A platform friendship is a low bar ([[backstrom-2011-four-degrees]]).

## Evidence
- [[travers-1969-small-world-experiment]]: field experiment. 296 starters tried to pass a document to one target through personal acquaintances. 64 chains arrived. Completed chains used a mean of 5.2 intermediaries.
- [[watts-1998-small-world-networks]]: model plus three real networks (a worm's nervous system, a power grid, film actors). All three had high clustering and short paths.
- [[dodds-2003-global-social-search]]: conceptual replication by e-mail. More than 60,000 participants, 18 targets, 13 countries. After correcting for attrition, the median chain was five to seven steps.
- [[backstrom-2011-four-degrees]]: full Facebook graph, about 721 million users and 69 billion friendship links. Average distance was 4.74 links. This measures paths that exist, not paths people found. The note records a follow-up by two of the authors that answers public criticism of the method and of what average distance means; only its abstract was read and it has no source note.
- [[easley-2010-networks-crowds-markets]]: textbook. Used here only to state the model, not as evidence.
- Grade. Three independent teams, three methods, one of them a replication at large scale. The 1998 and 2003 papers share an author and count as one team. Short paths meet the rule for solid. The grade covers the short-path claim only. Tight clustering in human networks rests here on one human network, film actors, and is not solid. Navigability and "everyone is reachable" are not solid.

## Best counter-evidence
- Most chains fail. In 1969 about one in five arrived ([[travers-1969-small-world-experiment]]). If long chains break more often, completed chains understate true distance. That is an inference, not a statement in the 1969 abstract; the 2003 study corrected for attrition for this reason ([[dodds-2003-global-social-search]]).
- The e-mail study found that small changes in willingness to forward produced large changes in whether a target was reached. Success depended on incentives ([[dodds-2003-global-social-search]]).
- The two chain studies disagree on hubs. In 1969, 48 per cent of completed chains passed through three people. In 2003, success did not depend on highly connected people.
- An archival critique of the original experiment exists (Kleinfeld 2002). Its bibliographic record was confirmed, but the record has no abstract and the text was not read. So its argument is not summarised here, it has no source note and it is not cited as support. No ledger claim on "six degrees" exists yet.
- For reinforced behaviour, a model predicts that long ties slow spread ([[centola-2007-complex-contagions]]).

## Rival explanations
- Selection, not structure. Chains that arrived were started and carried by unusually motivated or well-placed people. Their paths are not typical paths.
- Hubs, not shortcuts. Short paths may come from a few very connected nodes, not from scattered random ties. The 2003 result argues against this for search. The degree data in [[network-degree-and-hubs]] keep it open for distance.
- Independent people responding to the same signal. When news appears everywhere within hours, a broadcast may have reached everyone directly. No person-to-person path was needed. See [[structural-virality]].

## Real example
In the e-mail experiment, volunteers around the world were each given one of 18 target people in 13 countries. They forwarded a message to an acquaintance. Successful chains ran mainly through ties of intermediate to weak strength and leaned on professional contacts ([[dodds-2003-global-social-search]]).

## How to use it
- Forecasting spread: for anything that passes on one contact, assume a local outbreak can reach distant groups in a few steps. Geographic or social distance gives little protection.
- Marketing: reach is rarely limited by path length. It is limited by whether each person passes the item on. Work on the reason to forward, and make the reason real.
- Sales: a short chain of introductions to a given buyer probably exists, but it is not guaranteed and most attempted chains break. Each step needs a motive. Professional ties carried successful chains.
- Trading: funding and counterparty networks may also be short-path; no source in the library measures this. If they are, a shock at one node can reach distant ones in few steps. This describes exposure, not timing. See [[liquidity-cascades]].

## How it fails or backfires
- Planning on "six degrees" as if every chain completes. Most do not.
- Assuming shortcuts speed up costly behaviour. A model predicts that one distant contact is not enough ([[centola-2007-complex-contagions]]). The evidence with people is thin and split. One online experiment in built networks found that a health behaviour reached more people, sooner, in clustered networks than in matched random ones ([[centola-2010-online-network-experiment]]). One large field experiment found that two encouraged friends add more than two separate single exposures would; it did not compare long ties with clustered ones ([[lee-2025-complex-contagion-field-experiment]]). Two large studies without randomized exposure counts cut against the model's reinforcement step: on Facebook and among runners, the number of separate clusters among a person's contacts predicted joining or influence, and the plain count of contacts did not once that was held fixed ([[ugander-2012-structural-diversity]], [[aral-2017-exercise-contagion]]). Two later models reverse the prediction once adoption has a chance element ([[eckles-2024-long-ties]], [[wan-2025-reach-reinforcement]]). See [[simple-versus-complex-contagion]].
- Treating average distance as each person's distance. An average says nothing about the people farthest from the core.

## Diagnostic questions
1. Does this item spread on one contact, or does it need several?
2. Is the claim that a short path exists, or that people used one?
3. What share of chains completed, and who dropped out?
4. What counts as a tie in this data, and does anything flow over it?
5. Did the item travel person to person, or did a broadcast reach everyone at once?
