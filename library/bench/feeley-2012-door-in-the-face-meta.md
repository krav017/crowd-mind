---
id: feeley-2012-door-in-the-face-meta
type: source-note
title: "The Door-in-the-Face Persuasive Message Strategy: A Meta-Analysis of the First 35 Years"
authors: ["Feeley, Thomas Hugh", "Anker, Ashley E.", "Aloe, Ariel M."]
year: 2012
venue: "Communication Monographs, 79(3), 316-343"
doi_or_url: 10.1080/03637751.2012.697631
verified: true
verified_via: https://api.openalex.org/works/doi:10.1080/03637751.2012.697631
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: bench
evidence_type: meta-analysis
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
skeptic_twin_r3: {date: 2026-12-27, checked: "git diff 0345544 read. Abstracts opened on OpenAlex: 10.1080/03637751.2012.697631 and the 2025 follow-up 10.1080/03637751.2025.2594987; the two moderators and both hedges match the text opened; no retraction. wording_check --notes: 0 prose hits.", verdict: pass}
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Record re-fetched at Crossref and OpenAlex on 2026-12-13: title, authors, year, volume, issue and pages match; no retraction flag."
    - "Abstract opened via OpenAlex: k = 78, r = .126 verbal; k = 39, r = .052 behavioural, not significant; moderators and social responsibility account match."
    - "Follow-up doi 10.1080/03637751.2025.2594987 resolves at Crossref to Feeley, 50-year review of the door-in-the-face strategy, dated 2025-12-16."
  redteam:
    - "red-team 2026-12-13: record and abstract re-fetched at OpenAlex, numbers match; the 2025 follow-up abstract was opened and its behavioural result (r = .08, 53 comparisons, significant) added as a caveat the note lacked"
librarian_twin_r2: {date: 2026-12-27, changed: "two moderators in the 2025 follow-up abstract (baseline compliance; money against volunteering) are recorded with their outcomes and with the ambiguity in the 2012 wording; map line and deps line follow"}
---
## Thesis
Across 35 years of studies, asking for something large before the real request raises the number of people who say yes, but not reliably the number who then act.

## Method
A random-effects meta-analysis of door-in-the-face studies. Verbal compliance and behavioural compliance were pooled separately, and moderators were tested. Record and abstract were read via OpenAlex.

## Key findings
- Verbal compliance: k = 78, r = .126, significant.
- Behavioural compliance: k = 39, r = .052, not significant.
- For verbal compliance the technique beat controls across samples, communication media and prosocial causes.
- It worked better for volunteering and research participation than for other targets such as money donations.
- The tougher the setting of the request, the smaller the effect, for both outcomes. The abstract says that toughness was measured by baseline compliance. It does not say which end counts as tough. This note reads it as few people saying yes without the technique.
- The authors argue that social responsibility theory fits the moderators best, not reciprocal concessions.

## Replication and critique
No retraction is flagged. The later direct replication [[genschow-2021-door-in-the-face-replication]] reproduced the classic verbal effect and read its control condition as support for reciprocity, so the mechanism is still disputed. A 2025 follow-up meta-analysis by Feeley in the same journal (doi 10.1080/03637751.2025.2594987; abstract opened at https://api.openalex.org/works/doi:10.1080/03637751.2025.2594987, no note yet) updates the picture: 89 verbal comparisons give r = .14 and 53 behavioural comparisons give r = .08, and it reports the behavioural effect as significant and growing over time. So the 2012 null for behaviour should not be read as final. On two moderators the 2025 abstract seems to point the other way, though neither contrast is clean (re-read on 2026-12-27):
- **Baseline compliance.** In 2025 the effect on verbal compliance was larger where fewer people in the control group agreed. As this note reads the 2012 abstract, it was smaller there. The 2012 wording allows the opposite reading, and then the two agree. The full texts, which could settle it, are paywalled and were not read.
- **Target of the request.** In 2025 the effect on behaviour was larger for requests for money than for requests to volunteer. In 2012 volunteering and research did better than money. The 2012 abstract seems to say this of verbal compliance, so the two results concern different outcomes.

The 2025 abstract also reports larger verbal effects when students were asked. The follow-up is by the first author of this paper, writing alone, and is not independent. Whether this meta-analysis corrected for publication bias was not verified.

## What it changes in the map
It is the strongest check on a signature Cialdini technique. The effect is real but small, is larger in what people say than in what they do, and may not run on reciprocity. A card should not state flatly that it shrinks when the ask is hard, or that it works best for volunteering: the 2025 abstract does not bear out either as a general rule. Cards should state the verbal versus behavioural gap in numbers, with the year of each figure.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[cialdini-principles]]`; other notes: `[[genschow-2021-door-in-the-face-replication]]`.

As of 2026-12-27 this file cites the note: card [[cialdini-principles]] (reciprocation).
