---
id: alsharawy-2025-tiktok-influencers
type: source-note
title: "What Is the Effect of Political Influencers on TikTok? Early Results From a Field Experiment With Young Adults"
authors: ["Alsharawy, Abdelaziz", "Anstett, Robert", "Landgrave, Michelangelo"]
year: 2025
venue: "Political Studies Review, 24(1), 113-125, SAGE (online first 15 March 2025)"
doi_or_url: 10.1177/14789299251323741
verified: true
verified_via: https://api.crossref.org/works/10.1177/14789299251323741
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: frontier
evidence_type: primary-study
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-26
review:
  verdict: minor
  date: 2026-12-13
  checks:
    - "Record re-fetched at Crossref (3 authors, Political Studies Review 24(1) 113-125, online 15 March 2025, print February 2026, no update notice) and OpenAlex (W4408479419, is_retracted false, closed access). Full text not opened; the note limits findings to the abstract and lists what is not verified."
    - "Every finding checked against the abstract: a field experiment run at one large public university in the US; more negative emotional affect; seemingly no effect on political attitudes; early results; call for further studies."
    - "Retraction and comment search: 15 citing works in OpenAlex screened by title; no comment, reply or replication."
    - "Close wording: no 7-word run shared with the abstract."
  fixes:
    - "Thesis said 'students'; the abstract says young adults at a university. Changed to match."
redteam_r7:
  date: 2026-12-20
  verdict: minor
  auditor: skeptic
  opened:
    - "https://api.crossref.org/works/10.1177/14789299251323741 (three authors; Political Studies Review 24(1), 113-125; online 15 March 2025; no update-to or relation records)."
    - "https://api.openalex.org/works/doi:10.1177/14789299251323741 (not retracted; closed access; 17 citing works, titles screened, no reply, comment or critique found)."
    - "Abstract text read on the OpenAlex record; 7-word shingle check of the body against it: no shared run."
  checked:
    - "evidence_type primary-study, access paywalled and no independence_group fit the record. Citing sentences at frontier/review.md:554 and frontier/frontier-feeds-and-polarization.md:209 say 'seemingly no attitude change' and 'abstract only', which match."
  fixes:
    - "Thesis and What it changes said flatly that viewing did not move attitudes; the abstract hedges ('seemingly no effect'). Both sentences now carry the hedge."
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. The one reworded line sits in an old review record; body unchanged.", verdict: pass}
---
## Thesis
In a field experiment with young adults at one large US public university, watching political influencers on TikTok made participants feel worse; the authors report seemingly no effect on their political attitudes.

## Method
Record opened at Crossref (https://api.crossref.org/works/10.1177/14789299251323741): three authors, Political Studies Review 24(1), pages 113-125, published online 15 March 2025, no update or retraction notice. Year set to 2025, the online date, which OpenAlex also uses. OpenAlex (https://api.openalex.org/works/doi:10.1177/14789299251323741, W4408479419) lists the same authors, is_retracted false, closed access. The abstract was read on both. Full text not opened (paywalled).

Design, from the abstract. Young adults at a large American public university were assigned to watch political influencer content on TikTok. The authors combined surveys with content analysis of the videos and measured emotional response and political attitudes.

## Key findings
All from the abstract.
- Watching political content on TikTok raised negative emotional affect.
- It had, in the authors' words, seemingly no effect on political attitudes.
- The authors call these early results and ask for further studies to confirm the emotional effect and to test ways to reduce it.
- Sample size, treatment length, the attitude measures and effect sizes: not verified (full text not opened).

## Replication and critique
OpenAlex is_retracted false. No replication or critique found (OpenAlex search of citing works, queries "TikTok" and "experiment", 2026-12-13). A larger 2025 SSRN field experiment on social media creators during the 2024 US election (doi 10.2139/ssrn.5932534) cites it; not opened, not cited as support.

Limits visible from the abstract. One campus sample of young adults; the title flags the results as early. A null on attitudes in a short study with an unstated sample size may reflect low power; this cannot be checked without the full text. The emotion result is a self-report.

## What it changes in the map
It adds a small TikTok data point to the pattern seen on Facebook and Instagram: feed content can change how people feel in the moment while, in this early report, seemingly leaving political attitudes flat over the study window. Weight it lightly until sample size and design are checked.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): claims: `[[emotional-contagion-through-feeds]]`; frontier: `[[frontier-feeds-and-polarization]]`, `[[review]]`; methods: `[[computational-social-science]]`.

Earlier plan: Candidate card: [[affective-polarization]]. Related ledger claim: [[emotional-contagion-through-feeds]].
