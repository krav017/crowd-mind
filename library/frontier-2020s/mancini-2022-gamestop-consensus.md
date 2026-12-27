---
id: mancini-2022-gamestop-consensus
type: source-note
title: "Self-induced consensus of Reddit users to characterise the GameStop short squeeze"
authors: ["Mancini, Anna", "Desiderio, Antonio", "Di Clemente, Riccardo", "Cimini, Giulio"]
year: 2022
venue: "Scientific Reports, 12(1), 13780"
doi_or_url: 10.1038/s41598-022-17925-2
verified: true
verified_via: https://api.openalex.org/works?per-page=4&search=The%20role%20of%20Reddit%20in%20the%20GameStop%20short%20squeeze
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: reddit-gamestop-shared-authors
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
librarian_change: "2026-12-13: independence wording corrected; lucchini-2022 is independent of this paper only, not of desiderio-2025; status lowered from verified to reviewed until the skeptic re-checks the change."
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Re-check of the independence wording. Crossref record re-opened: authors Mancini, Desiderio, Di Clemente, Cimini; Sci Rep 12, 13780. verified_via OpenAlex search re-run and returns this record. Abstract re-read at OpenAlex: all findings and the no-validation caveat match. Shares Desiderio and Cimini with desiderio-2025 and no author with lucchini-2022; the shared independence group is the cautious choice and is explained."
librarian_wording_r6:
  date: 2026-12-19
  agent: librarian
  changed:
    - before: "(old wording removed 2026-12-20; see git history)"
      after: "The authors state that available data cannot validate the model."
review_wording_r6:
  date: 2026-12-19
  agent: skeptic
  verdict: pass
  checked: "Rewording only; meaning, numbers and links unchanged against the diff."
  run_check: "OpenAlex abstract re-fetched by DOI; no run of 7 or more tokens in the body is shared with it."
librarian_twin_r2: {date: 2026-12-27, changed: "Replication and critique: the author overlap is spelled out from the three Crossref author lists opened today, with the two authors the 2025 paper shares with this one and the two it shares with lucchini-2022; deps line lists citing files"}
skeptic_twin_r2: {date: 2026-12-27, checked: "git diff HEAD read. Crossref author lists of the three papers opened today: Desiderio 2025 has four authors, Desiderio and Cimini also here, Aiello and Alessandretti also on Lucchini 2022; Mancini 2022 and Lucchini 2022 share no name. All three notes carry reddit-gamestop-shared-authors, and the desiderio-2025 and lucchini-2022 notes say the same. Group unchanged, so no unit count and no grade moves. Deps line matches a grep.", verdict: pass}
---
## Thesis
Talk about GameStop on the r/wallstreetbets forum grew in volume and positive tone well before the price jump of mid-January 2021. The authors propose that rising engagement can push a forum from mixed opinions to consensus.

## Method
The authors describe the structure and time course of Reddit conversation data. They then build an opinion dynamics model in which engagement reinforces itself, solve it analytically, and simulate it on interaction networks of Reddit users. Only the abstract was read, at OpenAlex. Metadata were checked at Crossref.

## Key findings
- The count and sentiment of GME comments rose significantly long before the squeeze.
- The model shows a phase transition from mixed to uniform opinion as engagement grows.
- The authors compare that transition with the sudden price rise only qualitatively.
- The abstract gives no sample sizes or effect sizes, so none are given here.

## Replication and critique
No retraction flag at OpenAlex. The authors state that available data cannot validate the model. The paper assumes Reddit users orchestrated a short squeeze. [[sec-2021-gamestop-staff-report]] found that short covering was a small share of buy volume, so the label is contested. A later paper, [[desiderio-2025-gamestop-collective-action]], adds timing tests. Two of its four authors, Desiderio and Cimini, are authors here. The other two, Aiello and Alessandretti, are authors of [[lucchini-2022-reddit-committed-minorities]]. The Lucchini paper shares no author with this one. The later paper links the two, so all three notes carry one independence group (Crossref author lists of the three papers, opened on 2026-12-27).

## What it changes in the map
It supplies an early-warning candidate: engagement and sentiment in a forum rise before the market move. It is a description plus an unvalidated model, so it supports a hypothesis, not a solid claim.

## Cards that depend on it
As of 2026-12-27 these files cite the note: card [[meme-stocks]]; case [[gamestop-2021]]; frontier files [[frontier-retail-investors-and-social-finance]], [[review]].
