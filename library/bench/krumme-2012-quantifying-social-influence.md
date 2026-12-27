---
id: krumme-2012-quantifying-social-influence
type: source-note
title: "Quantifying Social Influence in an Online Cultural Market"
authors: ["Krumme, Coco", "Cebrián, Manuel", "Pickard, Galen", "Pentland, Alex"]
year: 2012
venue: "PLoS ONE, 7(5), e33785"
doi_or_url: 10.1371/journal.pone.0033785
verified: true
verified_via: https://api.openalex.org/works/doi:10.1371/journal.pone.0033785
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: primary-study
independence_group: music-lab
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched by the skeptic at https://api.openalex.org/works/doi:10.1371/journal.pone.0033785; title, authors, year, venue, pages and every number compared with the opened abstract; no retraction flag; wording is not close to the abstract"
redteam_fix_r1: {date: 2026-12-26, changed: "Replication and critique: the link to epstein-2021 is now stated as one shared author; deps line lists citing files"}
skeptic_redteam_fix_r1: {date: 2026-12-27, checked: "Full fresh review; git diff ebc3b01 read line by line. OpenAlex and Crossref records opened today (four authors, 7(5) e33785, no retraction flag or update notice), plus the open PLOS full text: about 14,000 participants, a two-step listen-then-download model, social signal acting on sampling only, position effects, influence read as informational. Every body sentence compared. Author lists opened: Pentland is the only name shared with epstein-2021 (doi 10.1145/3479553); none is shared with the Music Lab team as listed in the held note. Reuse of the Music Lab data confirms the group music-lab and the type primary-study. Deps line checked by grep: one claim, no card. No run of 6 or more words shared with the abstract.", verdict: pass}
---
## Thesis
In the Music Lab data, popularity changed what people sampled, not whether they liked it once heard.

## Method
A reanalysis of the Music Lab experimental data, about 14,000 users, with a simple two-step model: first the decision to sample a song, then the decision to download it. Record and abstract opened on OpenAlex.

## Key findings
- Social influence mattered for the sampling step only.
- Position on the page mediated the social signal.
- The authors read the influence as informational, not normative, given anonymous feedback.

## Replication and critique
The OpenAlex record opened on 2026-12-13 carries no retraction flag. It uses the same data as [[salganik-2006-music-lab]], so it shares the music-lab independence group and adds no new sample. It is a mechanism reanalysis by a different team, not a replication. One author of this paper, Pentland, is also an author of [[epstein-2021-local-trends]]; the other authors differ.

## What it changes in the map
It narrows the mechanism: visible popularity steers attention. That makes ranking and placement the lever, and fits the finding that quality reasserts itself once items are tried.

## Cards that depend on it
As of 2026-12-26 these files cite the note: claim [[social-influence-makes-hits-unpredictable]]. No card cites it.
