---
id: nagy-2025-online-media-fuel-panic-buying
type: source-note
title: "Online media and fuel panic buying: unraveling causality under fixed prices in Hungary"
authors: ["Nagy, Ákos András", "Csóka, László", "Gyimesi, András", "Kehl, Dániel", "Németh, Péter", "Szűcs, Krisztián"]
year: 2025
venue: "Journal of Marketing Theory and Practice, 34(3), 439-460"
doi_or_url: 10.1080/10696679.2025.2449923
verified: true
verified_via: https://api.crossref.org/works/10.1080/10696679.2025.2449923
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Record re-opened 2026-12-13 at Crossref (Journal of Marketing Theory and Practice 34(3), 439-460, six authors, online 6 Jan 2025) and OpenAlex abstract: hourly VAR, Granger tests and impulse responses; forums and Twitter/X over news portals at onset; keyword volume predicts buying; fixed prices; company transaction data. All match. The note states that Granger lead is not cause."
librarian_wording_r6:
  date: 2026-12-19
  agent: librarian
  changed:
    - before: "... a larger influence on the start of panic buying than online news"
      after: "... a larger influence than online news portals on the start of panic"
review_wording_r6:
  date: 2026-12-19
  agent: skeptic
  verdict: pass
  checked: "Rewording only; meaning, numbers and links unchanged against the diff."
  run_check: "OpenAlex abstract re-fetched by DOI; no run of 7 or more tokens in the body is shared with it."
redteam_fix_r1: {date: 2026-12-26, changed: "A word that appears on no opened page is replaced by the abstract's own description of the setting, in the Thesis and in Replication and critique; dependents line regenerated."}
skeptic_redteam_fix_r1: {date: 2026-12-27, checked: "git diff 81371a7 read. Abstract re-opened at https://api.openalex.org/works/doi:10.1080/10696679.2025.2449923 (200; not retracted): panic buying during a period of fixed prices, company transaction data, forums and Twitter/X ahead of news portals at the onset; the title gives Hungary and fuel. Neither says shortage, so 'a period of fixed fuel prices in Hungary' and 'one episode' are right and the auditor's finding is cured. Grep of the note for shortage: no hit in the body. Dependents line matches a grep run today. 7-word scan: no run.", verdict: pass}
---
## Thesis
During a period of fixed fuel prices in Hungary, chatter on social media did more than online news to set off panic buying. The volume of certain keywords could forecast the buying.

## Method
Time-series study at hourly resolution. Social-listening counts of fuel-related online media impressions, split by platform type, are joined with transaction data from a company. A vector autoregression with Granger causality tests and impulse responses estimates which series leads which. Published online 6 January 2025 (Crossref). The abstract was read in OpenAlex (https://api.openalex.org/works/doi:10.1080/10696679.2025.2449923); Crossref carries none. Full text not read; the study period and sample counts are not given here.

## Key findings
All from the abstract.
- Social media (forums and Twitter/X) had a larger influence than online news portals on the start of panic buying.
- The volume of content with specific keywords helped predict panic buying.
- The abstract gives no effect sizes.

## Replication and critique
No retraction or correction in Crossref or OpenAlex (checked 2026-12-13). Granger causality shows that one series leads another, not that it causes it; a common shock could drive both. One country, one episode, one company's transactions. The fixed price removes price as a signal, which makes the setting clean but unusual. Fits the announcement-driven bursts in [[keane-2021-consumer-panic-covid]].

## What it changes in the map
It gives a channel ranking for one panic: peer platforms first, news second. It also supports early warning from keyword volume.

## Cards that depend on it
Cited by, as of 2026-12-26 (grep of `map`, `cases`, `ledger`, `frontier`, `mind`): frontier files [[frontier-pandemic-collective-behaviour]], [[hypothesis-stockpiling-follows-announcements]], [[review]].
