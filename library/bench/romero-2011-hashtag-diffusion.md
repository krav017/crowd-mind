---
id: romero-2011-hashtag-diffusion
type: source-note
title: "Differences in the mechanics of information diffusion across topics: idioms, political hashtags, and complex contagion on Twitter"
authors: ["Romero, Daniel M.", "Meeder, Brendan", "Kleinberg, Jon"]
year: 2011
venue: "Proceedings of the 20th International Conference on World Wide Web (WWW 2011), 695-704"
doi_or_url: 10.1145/1963405.1963503
verified: true
verified_via: https://api.openalex.org/works/doi:10.1145/1963405.1963503
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: bench
evidence_type: primary-study
independence_group:
shares_authors_with: [ugander-2012-structural-diversity]
status: verified
author_agent: librarian
reviewer_agent: skeptic
skeptic_twin_r6: {date: 2026-12-27, checked: "git diff HEAD read. Author lists of this paper and ugander-2012 opened at OpenAlex: Kleinberg is last author of both, on how contacts drive adoption, so the link fits the last row of DECISIONS. Units of the citing cards and claims recomputed with the validator's functions, HEAD against now: as the librarian reports, no solid grade falls below the rule. Deps line equals a fresh grep. wording_check offline: 0 prose hits.", verdict: pass}
last_checked: 2026-12-27
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'absence-triage-T1 X0195 (L-B)'
  opened:
  - 'https://api.openalex.org/works/doi:10.1073/pnas.2312202121 (200): St-Onge, Hebert-Dufresne and Allard, abstract read.'
  changed:
  - 'Replication and critique: method caution added from the model study of varied transmission rates.'
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. New St-Onge sentences checked against the abstract re-fetched at OpenAlex (doi 10.1073/pnas.2312202121): ignored variation in transmission makes a simple contagion look superlinear; a model and inference study with no reanalysis of these data; the caution for observational exposure curves matches that note's own reading.", verdict: pass}
librarian_twin_r6: {date: 2026-12-27, changed: "shares_authors_with set to ugander-2012 (Kleinberg is last author of both, on the same question; author lists opened at OpenAlex); deps line lists the citing files"}
---
## Thesis
Different kinds of content spread by different mechanics. For politically controversial hashtags, each repeated exposure keeps adding to the chance of adoption. For idioms and neologisms, exposures after the first add little.

## Method
Observational study of hashtag adoption on Twitter. The authors built a network from interactions among users and measured, for widely used hashtags grouped by topic, how the probability of first use changes with the number of exposures. They separate two quantities: stickiness, the overall chance of adoption, and persistence, how much later exposures still matter. They also examined the subgraphs of early adopters and built simulation models. Record and abstract opened via OpenAlex. Sample sizes are not in the abstract.

## Key findings
- Topics differ in persistence, not only in stickiness.
- Political hashtags were especially persistent.
- Twitter idioms and neologisms were especially non-persistent.
- The authors call this the first time the complex contagion principle was validated at large scale.
- Early-adopter network structure also differed by topic.

## Replication and critique
No retraction (OpenAlex). Independent of the lab behind [[centola-2010-online-network-experiment]]. Not independent of [[ugander-2012-structural-diversity]]: Kleinberg is last author of both, and both ask how the pattern of adopters around a person drives adoption. The two notes are linked and count as one source, although one uses Twitter hashtags and the other the growth of Facebook. The design is observational, so exposure counts are confounded with homophily and with outside news; [[monsted-2017-twitter-bots]] later addressed this with an experiment. The finding cuts both ways for the claim: reinforcement matters for contentious content, and does not for casual content. [[weng-2013-virality-community]] reaches a compatible split between memes. [[st-onge-2023-nonlinear-bias]] adds a method caution: when transmission rates differ between settings and the analysis ignores this, a simple contagion can look complex. Observational exposure curves like the one here are open to that bias. That paper is a model study and did not reanalyse these data.

## What it changes in the map
Sets the boundary condition by content type. Controversial or identity-laden items behave as complex contagions; low-stakes items behave close to simple ones.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[simple-versus-complex-contagion]]`, `[[threshold-models]]`; claims: `[[complex-contagion]]`; other notes: `[[centola-2010-online-network-experiment]]`, `[[st-onge-2023-nonlinear-bias]]`, `[[weng-2013-virality-community]]`.
