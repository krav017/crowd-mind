---
id: choi-2009-industry-herding
type: source-note
title: "Institutional industry herding"
authors: ["Choi, Nicole", "Sias, Richard W."]
year: 2009
venue: "Journal of Financial Economics, 94(3), 469-491"
doi_or_url: 10.1016/j.jfineco.2008.12.009
verified: true
verified_via: https://econpapers.repec.org/article/eeejfinec/v_3a94_3ay_3a2009_3ai_3a3_3ap_3a469-491.htm
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: bench
evidence_type: primary-study
independence_group: sias-institutional-demand
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Record and abstract re-fetched by the skeptic on 2026-12-13; title, authors, venue, volume and pages match. No retraction flag in OpenAlex; no update notice in Crossref. Abstract read on EconPapers; the 40% average cross-quarter correlation matches. Shared author with Sias 2004 is declared in independence_group."
redteam_fix_r1: {date: 2026-12-26, changed: "Thesis and Key findings bullet 1 reworded in own words from the EconPapers abstract (re-opened today); no fact changed; deps line lists citing files"}
skeptic_redteam_fix_r1: {date: 2026-12-27, checked: "EconPapers abstract in verified_via re-opened: 40% average correlation, net-buyer share, evidence called strong, correlated signals as main cause, style investing all match; reworded Thesis and bullet 1 share no run of 6 or more words with it. Deps line matches a grep. Fixed in place: the sentence giving the term spurious herding to bikhchandani-2000 cut, because that note does not record the term and the full text returned 403.", verdict: minor}
---
## Thesis
Institutions tend to buy and sell whole industries in each other's wake, not only single stocks. The main driver looks like shared signals, not blind copying.

## Method
The authors compute, for each industry and quarter, the share of institutional traders that are net buyers. They correlate this share across industries with the same share one quarter earlier. Further tests try to separate causes of the pattern. Only the abstract was read; sample size and years were not read on an opened page.

## Key findings
- Across industries, the share of institutional traders who are net buyers in one quarter correlates with the same share one quarter before. The average correlation is 40%.
- The authors call the evidence for industry herding strong.
- Their extra tests point to correlated signals as the main cause.
- The pattern supports models of style investing, in which money moves between categories of assets.

## Replication and critique
- No retraction (Crossref and OpenAlex records).
- It carries the cross-quarter method of [[sias-2004-institutional-herding]] to the industry level. The two papers share an author, so this is not independent confirmation.
- A cross-quarter correlation mixes institutions following others with institutions continuing their own trades. The abstract does not give the split.
- If correlated signals drive the result, it is weaker evidence of social influence than the word herding suggests.
- The bias argument in [[frey-2014-measuring-fund-herding]] concerns the same-quarter measure and does not apply directly here.

## What it changes in the map
Herding by professionals shows more clearly at the level of sectors and styles than in single stocks. It also warns that much of what is measured is common information.

## Cards that depend on it
As of 2026-12-26 these files cite the note: card [[institutional-herding]]; claim [[institutional-herding-is-modest]].
