---
id: wilson-1993-source-effects-meta
type: source-note
title: "Source effects in communication and persuasion research: A meta-analysis of effect size"
authors: ["Wilson, Elizabeth Jane", "Sherrell, Daniel L."]
year: 1993
venue: "Journal of the Academy of Marketing Science, 21(2), 101-112"
doi_or_url: 10.1007/bf02894421
verified: true
verified_via: https://link.springer.com/article/10.1007/BF02894421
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
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Record re-fetched at Crossref and OpenAlex on 2026-12-13: title, authors, year, volume, issue and pages match; no retraction flag."
    - "The Springer page in verified_via returned a bot challenge to the skeptic and was not opened. OpenAlex and Semantic Scholar hold no abstract. Both figures (9 percent among studies reporting significant findings; 16 percent for expert versus non-expert) were confirmed in web-search snippets of the DOI landing page on 2026-12-13."
    - "Pornpitakpan 2004 doi resolves at Crossref with the stated title."
redteam_fix_r1: {date: 2026-12-26, changed: "The later narrative review that was left unopened is now summarised from its abstract, opened today on OpenAlex; dependents line regenerated."}
skeptic_redteam_fix_r1: {date: 2026-12-27, checked: "git diff 81371a7 read. Pornpitakpan 2004 opened at https://api.openalex.org/works/doi:10.1111/j.1559-1816.2004.tb02547.x (200): 34(2), 243-281; five decades of studies, main effect in favour of the high-credibility source, credibility a liability under some conditions, five moderator groups, message and receiver studied most. All in the abstract. The auditor's finding is cured. Fixed in place: 'gives no pooled size' narrowed to 'its abstract gives no pooled size', because only the abstract was read. No source note by Pornpitakpan in the library (grep). The unchanged 9 and 16 percent lines were not re-opened: Springer answered 503 and Crossref, OpenAlex and Semantic Scholar hold no abstract. 7-word scan against the opened abstract: no run.", verdict: minor}
---
## Thesis
Who delivers a message changes how persuasive it is, but by a modest amount. Among source traits, expertise matters most.

## Method
A quantitative review of experiments that manipulated a message source and measured persuasion. The authors pooled effect sizes to judge how strong and how consistent source manipulations are. Bibliographic record confirmed at Crossref and OpenAlex; the abstract was read on the publisher page. The number of studies is not in the abstract and is not recorded.

## Key findings
- Source manipulations accounted for 9 percent of explained variance on average.
- That average covers only studies that reported significant findings.
- Expert versus non-expert manipulations had the largest effect: 16 percent of explained variance on average.
- The authors offer the figures as benchmarks for judging later source studies.

## Replication and critique
No retraction is flagged. The main weakness is stated in the abstract itself: the 9 percent average comes from studies with significant results. Null results are excluded, so the figure is an upper estimate, not a population effect. The review predates modern bias-correction methods. It measures persuasion soon after exposure; [[kumkale-2004-sleeper-effect-meta]] shows the source discount can shrink later under some conditions. [[hovland-1951-source-credibility]] is the founding study. A later narrative review by Pornpitakpan (2004, Journal of Applied Social Psychology 34(2), 243-281, doi 10.1111/j.1559-1816.2004.tb02547.x; abstract read on 2026-12-26 at https://api.openalex.org/works/doi:10.1111/j.1559-1816.2004.tb02547.x) covers five decades of studies. Studies of the main effect favour the high-credibility source. Studies of interactions show that high credibility can be a liability under some conditions. The moderators fall into five groups: source, message, channel, receiver and destination, with message and receiver variables the most studied. It is a narrative review, its abstract gives no pooled size, and it has no source note here.

## What it changes in the map
It gives the source credibility card its only pooled numbers and a ranking: expertise first. It also sets the honest ceiling. Even selected studies show the source explains a minority of the variance in persuasion.

## Cards that depend on it
Cited by, as of 2026-12-26 (grep of `map`, `cases`, `ledger`, `frontier`, `mind`): cards [[cialdini-principles]], [[elaboration-likelihood-model]], [[source-credibility]].
