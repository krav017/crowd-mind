---
id: jahani-2023-long-ties-prosperity
type: source-note
title: "Long ties, disruptive life events, and economic prosperity"
authors: ["Jahani, Eaman", "Fraiberger, Samuel P.", "Bailey, Michael", "Eckles, Dean"]
year: 2023
venue: "Proceedings of the National Academy of Sciences, 120(28), e2211062120"
doi_or_url: 10.1073/pnas.2211062120
verified: true
verified_via: https://api.openalex.org/works/doi:10.1073/pnas.2211062120
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-26
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched at Crossref and OpenAlex; metadata, numbers and wording compared with the opened abstract; abstract-only note, no change needed"
librarian_wording_p8: {date: 2026-12-20, runs: 2, change: "reworded runs shared with the source text; no fact changed"}
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'wording-flags-3 (W44)'
  opened:
  - 'https://api.openalex.org/works/doi:10.1073/pnas.2211062120 (200): abstract read; such areas tend to have higher income and mobility.'
  changed:
  - 'Key findings: the hedge in the abstract ("tend to") is restored.'
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read by the skeptic; OpenAlex abstract: \"tend to\" restored; second bullet matches.", verdict: pass, signature: "signature written 2026-12-27 by the orchestrator on the owner's approval, from the skeptic's verdict recorded in commit 4dd8e51; note unchanged since"}
---
## Thesis
People with more long ties, meaning contacts with whom they share no mutual friends, are better off. The advantage comes from the structural diversity of those ties, not from their being weak.

## Method
Observational study of a network built from interactions on Facebook in the United States. The authors relate the share of long ties to income and mobility of places and to individual proxies of prosperity. They then compare people who did and did not go through events such as moving between states, changing high school or attending college out of state. Record and abstract opened on OpenAlex. The full text was not read; the abstract gives no sample size and no effect sizes.

## Key findings
- Areas where a larger fraction of ties were long ties tended to have higher income and higher economic mobility.
- People who had more long ties lived in richer places and scored higher on prosperity proxies such as the number of internet devices used and donations made.
- Stronger long ties, with more interaction, went with better outcomes than weaker long ties.
- People who had migrated between states, switched high schools or studied out of state had more long ties many years later.

## Replication and critique
No retraction (OpenAlex). The evidence is correlational. Prosperity may produce long ties as easily as the reverse, and the life-event analysis addresses how long ties form, not what they cause. Outcomes are proxies, not measured income. The network is one platform. The finding that strength helps is in line with [[park-2018-long-range-ties]] and with the per-tie results in [[gee-2017-strong-ties-job-finding]]. It sits uneasily with a simple reading of [[rajkumar-2022-weak-ties-causal]], where moderately weak ties did most for job moves; the two studies measure different outcomes.

## What it changes in the map
It is a second large dataset in which the useful property of a tie is that it bridges, and in which strength adds value instead of removing it. It weakens the per-tie version of the weak-ties claim further.

## Cards that depend on it
Weak ties and bridges. Structural diversity and economic outcomes.
