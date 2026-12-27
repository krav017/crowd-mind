---
id: clustering-and-weak-ties
type: model-card
title: Clustering and weak ties
branch: 4
grade: contested
sources: [granovetter-1973-weak-ties, watts-1998-small-world-networks, rajkumar-2022-weak-ties-causal, gee-2017-paradox-weak-ties, kim-2023-weak-ties-review, aral-2011-diversity-bandwidth, kossinets-2009-origins-homophily, park-2018-long-range-ties, dodds-2003-global-social-search, gee-2017-strong-ties-job-finding, bakshy-2012-social-networks-diffusion, greenberg-2016-weak-ties-mba-job-search, jahani-2023-long-ties-prosperity]
related: [small-world-networks, homophily, network-degree-and-hubs, simple-versus-complex-contagion, diffusion-of-innovations, informational-cascades, echo-chambers, networked-protest, social-proof]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-27
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 and 0345544 against the notes: rajkumar-2022 (moderately weak ties best by mutual connections, the weakest best by interaction; stated the same way in Mechanism, Evidence, Real example and How it fails), greenberg-2016 (17% and 16% less, weak-tie offers accepted more often), jahani-2023 (correlational; stronger long ties do better), both Gee notes, bakshy-2012, park-2018, kim-2023, dodds-2003. Replication and critique sections, carryback at score 3 and the ledger claim weak-ties-carry-novel-opportunities (contested today) read. wording_check --offline --cross: 0 prose hits.", verdict: pass}
carryback_p8: {date: 2026-12-26, added: [gee-2017-strong-ties-job-finding, bakshy-2012-social-networks-diffusion], thin_lines_changed: 0, r2_sign34: {date: 2026-12-27, added: [greenberg-2016-weak-ties-mba-job-search, jahani-2023-long-ties-prosperity], thin_lines_changed: 0, changed: "the best tie strength now depends on the measure, by shared contacts or by interaction; the flat line that the weakest ties do not matter is limited"}}
skeptic_recheck_p8: {date: 2026-12-26, checked: "git diff ebc3b01: the grade bullet in Evidence changed (absence scoped to the weak-tie job result; the Dodds replication named) and one source added. Compared with the Method and Key findings of the dodds-2003-global-social-search note (verified; evidence_type replication) and with the abstract re-fetched at OpenAlex (doi 10.1126/science.1081058, 200, not retracted): an e-mail experiment, more than 60,000 participants, 18 targets, 13 countries; successful chains ran mainly through ties of intermediate to weak strength. The card says abstract only and counts it as support for weak ties in search, not for job moves. Search rerun for the absence line: library grep for weak tie gives 23 notes; the only one typed replication, meta-analysis or large-preregistered is the Dodds note. Ledger label contested matches today; card grade contested. wording_check --offline --cross --paths: two hits, both number strings the triage classed generic or fact-string (the theorist's opened record and the Real example), neither on the changed sentence.", fix: "The absence line did not end with its search; the search bracket was added in the body from my own rerun. No claim changed.", verdict: minor}
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "grade contested confirmed: equals the ledger claim weak-ties-carry-novel-opportunities"
    - "re-fetched abstracts of rajkumar-2022, gee-2017-paradox, kim-2023 and aral-2011 on OpenAlex; all numbers match"
    - "fix: 'new ties form mostly through shared friends and shared settings' softened; the Kossinets abstract says tie formation is heavily biased by closure and gives no share"
    - "fix: the Kim and Fernandez review 'raises two challenges'; the abstract does not say the links are 'assumed, not shown'"
    - "caution: the claim that weak ties as a group carry most new information rests in the ledger on bakshy-2012-social-networks-diffusion, which this card does not cite; the theorist should add it"
glossary: {clustering: "how often two contacts of the same person are also tied to each other", triadic closure: "the tendency for two people with a shared contact to become tied", weak tie: "a tie with little contact, intimacy or overlap of friends", bridge: "a tie that links groups which otherwise share few or no ties", bandwidth: "the volume of information that flows over one tie", tie strength: "how close a tie is, measured by contact or by shared contacts"}
theorist_fix_p8:
  date: '2026-12-20'
  agent: theorist
  triage:
  - 'absence-triage-T3: T3-8 (A3447)'
  opened:
  - 'https://api.openalex.org/works/doi:10.1126/science.1081058 (200): Dodds abstract (over 60,000 people using e-mail, 18 targets, 13 countries; successful chains used intermediate to weak ties). Note dodds-2003-global-social-search read in full (typed replication of the 1969 small-world experiment).'
  changes:
  - 'Evidence, grade bullet: the absence scoped to the weak-tie job result; the one replication in the library, of the small-world search, is named with what it found about tie strength. It is support for weak ties in search, not for jobs. Grade unchanged.'
  sources_added:
  - 'dodds-2003-global-social-search'
  run_check: 'Copied-run check, new sentences, 7 words, against the Dodds abstract: no shared run.'
  status_change: 'verified to draft, reviewer_agent cleared; needs the skeptic recheck.'
---
## Claim
Social networks are made of tight clusters joined by sparser ties, and as a group the weaker ties carry most of the new information between clusters, although one strong tie is usually worth more than one weak tie.

## Mechanism
1. Friends of friends tend to meet and become friends. This is triadic closure ([[kossinets-2009-origins-homophily]]).
2. Closure builds clusters: groups where most contacts know each other. The clustering measure counts this ([[watts-1998-small-world-networks]]).
3. Inside a cluster, people hear the same things from several sources. Information is redundant.
4. The stronger a tie, the more the two friendship circles overlap. Weaker ties overlap less ([[granovetter-1973-weak-ties]]).
5. So ties that leave the cluster are more often weak. They reach people who know different things.
6. New information, such as a job lead, is more likely to arrive over such a tie.
7. But little flows over a weak tie. Novelty received is reach multiplied by flow ([[aral-2011-diversity-bandwidth]]).
8. Net result: weak ties win on count, strong ties win per tie, and, when strength is measured by shared contacts, moderately weak ties may be the best trade.

## Boundary conditions
- Holds for cheap information that one contact can pass on. See [[simple-versus-complex-contagion]].
- Weak ties help more in more digital industries. Strong ties help more in less digital ones ([[rajkumar-2022-weak-ties-causal]]).
- Strong ties matter more where income inequality is higher ([[gee-2017-paradox-weak-ties]]).
- Bridging pays when contacts' knowledge overlaps little and changes slowly ([[aral-2011-diversity-bandwidth]]).
- The premise that bridges are weak does not always hold ([[park-2018-long-range-ties]]).

## Evidence
- [[granovetter-1973-weak-ties]]: theory. It is the origin of the claim, not proof of it.
- [[watts-1998-small-world-networks]]: model plus three real networks. High clustering and short paths can coexist.
- [[kossinets-2009-origins-homophily]]: longitudinal data from one university. New ties were heavily shaped by shared friends and shared settings. The abstract gives no share.
- [[rajkumar-2022-weak-ties-causal]]: randomized experiments on LinkedIn's recommendation algorithm, more than 20 million people over 5 years. Weaker ties raised job moves up to a point, then returns fell: an inverted U. Which ties did best depends on the measure: by mutual connections, the moderately weak; by how often people interact, the very weakest. The abstract gives no effect sizes. One platform; no replication.
- [[gee-2017-paradox-weak-ties]]: observational Facebook data, almost 17 million ties in 55 countries. More people ended up at a weak tie's employer, because weak ties are numerous.
- [[gee-2017-strong-ties-job-finding]]: the earlier study by an overlapping team, about 6 million Facebook users. Most job matches ran through weak ties, and a single stronger tie was worth more at the margin than a single weak one. The two Gee studies count as one source.
- [[bakshy-2012-social-networks-diffusion]]: a randomized experiment on link sharing with 253 million Facebook subjects, run by the platform's own researchers. Individual strong ties had more influence; weak ties, being far more numerous, carried most of the novel information. It concerns links, not jobs.
- [[greenberg-2016-weak-ties-mba-job-search]]: observational, one business-school programme, comparing offers held by the same student. Offers found through contacts paid 16% to 17% less than offers from formal search, but offers through weak ties were accepted more often. The authors read this as support for the information account, not for a pay advantage.
- The ledger claim [[weak-ties-carry-novel-opportunities]] is graded contested. No replication, meta-analysis or large preregistered study of the weak-tie job result is in the library (searched: skeptic, 2026-12-26, library grep for weak tie, 23 notes, one typed replication, none typed meta-analysis or large-preregistered). The one replication held is of the small-world search, not of job moves: in an e-mail experiment with more than 60,000 participants and 18 targets in 13 countries, successful chains ran mainly through ties of intermediate to weak strength ([[dodds-2003-global-social-search]], Method and Key findings; abstract only). This card is contested too.

## Best counter-evidence
- Per tie, strong ties win. In every one of the 55 countries, the chance of joining a given friend's employer rose with tie strength ([[gee-2017-paradox-weak-ties]]).
- Bridging ties can deliver less novelty than strong, high-volume ties. Shown at one recruiting firm ([[aral-2011-diversity-bandwidth]]).
- Bridges may not be weak. Across 11 population-scale networks, long-range ties were nearly as strong as ties among close friends ([[park-2018-long-range-ties]]). On Facebook in the United States, people with more ties to contacts who shared no mutual friend were better off, and the stronger of those long ties went with better outcomes than the weaker. That is a correlation and cannot show cause ([[jahani-2023-long-ties-prosperity]]).
- A review inside sociology raises two challenges to the argument: whether weak ties really are bridges, and whether they pass information well enough to be the more useful ties ([[kim-2023-weak-ties-review]]).

## Rival explanations
- Counting, not strength. Weak ties deliver more only because people have far more of them. This fits both Gee studies.
- Selection, not influence. People who collect many weak ties may be more mobile, more ambitious or in faster-moving fields. They would change jobs more anyway. The LinkedIn randomization answers this for that platform only.
- Independent people responding to the same signal. Two acquaintances may both move to a growing employer because both saw the same hiring wave. The Gee outcome, working where a friend works, cannot separate this from help.

## Real example
Over 5 years, LinkedIn ran randomized experiments on its connection-recommendation tool. The experiments varied how many weak ties members were shown. The published analysis covers more than 20 million people. Adding weaker ties raised job moves up to a point. Measured by shared contacts, moderately weak ties did best and the gain faded for the very weakest. Measured by how often people interact, the weakest ties did best ([[rajkumar-2022-weak-ties-causal]]).

## How to use it
- Marketing: to carry news of a product into a new segment, look for people with ties into that segment, not for the most devoted fans. Fans mostly talk to each other.
- Sales: a warm introduction over a strong tie converts better per attempt. Weak ties supply more leads in total. Plan for both: volume from acquaintances, close rates from trusted referrers.
- Trading: a tight cluster of traders tends to share one view and one source set. Agreement inside a cluster is weak evidence. Ask what the bridges into other groups report. See [[informational-cascades]].

## How it fails or backfires
- The weakest ties may carry too little to matter. In the LinkedIn study that depends on how strength is measured, so test it before paying for thousands of near-strangers.
- A weak tie will pass on a link but will not vouch for you.
- Behaviour that needs reinforcement stalls on a single thin bridge. See [[simple-versus-complex-contagion]].
- High clustering feels like consensus. It can hide how unusual a group's view is. See [[echo-chambers]] and [[homophily]].

## Diagnostic questions
1. Do the people repeating this claim know each other? If yes, count them as one source.
2. Which ties leave the cluster, and how much actually flows over them?
3. Is the result stated per tie or in aggregate?
4. Does passing this item cost the sender anything? If yes, expect strong ties to carry it.
5. Was tie strength assigned at random, or did people choose their ties?
