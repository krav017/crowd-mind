---
id: ferrara-2016-rise-social-bots
type: source-note
title: "The rise of social bots"
authors: ["Ferrara, Emilio", "Varol, Onur", "Davis, Clayton", "Menczer, Filippo", "Flammini, Alessandro"]
year: 2016
venue: "Communications of the ACM, 59(7), 96-104"
doi_or_url: 10.1145/2818717
verified: true
verified_via: https://api.crossref.org/works/10.1145/2818717
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: review
independence_group: indiana-osome
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-26
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched at Crossref, OpenAlex, PubMed or arXiv; metadata, numbers and wording compared with the opened abstract"
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. Wording-only change.", verdict: pass}
---
## Thesis
Automated accounts that imitate people are now sophisticated and can damage online ecosystems and society. Detecting them is a research priority.

## Method
A review article for a computing audience by the Indiana University group that built the BotOrNot detection tool. Only the one-line summary in the Crossref and OpenAlex records was read; the full text was not opened. This note therefore reports the article's stated position and no figures. Statements about its detailed content should be checked against the full text before use.

## Key findings
- The summary calls social bots sophisticated and sometimes menacing.
- It asserts that such bots, by being present, can put online ecosystems and society in danger.
- No prevalence figures or effect estimates were read, so none are given.

## Replication and critique
No correction listed at Crossref. The article is a review that raises alarm about capability and presence. It is not evidence that bots change opinions. Later work challenges both steps. On reach: [[gonzalez-bailon-2021-bots-less-central]] found bots less visible than verified accounts in two protest events. On effect: [[eady-2023-ira-exposure-2016]] found no attitude change from a state-run campaign. On measurement: bot detectors of this generation have been criticized for false positives; that literature was not opened here and is not cited. Experimental support for bot-driven spread comes from [[monsted-2017-twitter-bots]], which concerns how information spreads, not opinion change.

## What it changes in the map
It is the origin point of the bot-threat narrative. Use it as history of the concern, graded against later measurement.

## Cards that depend on it
Social bots. Astroturfing detection. Presence versus influence.
