---
id: luo-2018-agenda-setting-meta
type: source-note
title: "A Meta-Analysis of News Media's Public Agenda-Setting Effects, 1972-2015"
authors: ["Luo, Yunjuan", "Burley, Hansel", "Moe, Alexander", "Sui, Mingxiao"]
year: 2018
venue: "Journalism & Mass Communication Quarterly, 96(1), 150-172 (online 2018, issue dated 2019)"
doi_or_url: 10.1177/1077699018804500
verified: true
verified_via: https://api.openalex.org/works/doi:10.1177/1077699018804500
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
skeptic_redteam_fix_r1: {date: 2026-12-27, checked: "git diff 81371a7. OpenAlex abstracts opened: this paper (no word on cross-sectional designs, so the background label is right), barbera-2019 (legislators more likely to follow than to lead, holds after controlling for media agenda setting) and king-2017 (dates assigned at random, about 62.7% of a day's volume). Both held notes read; both match. Neuman 2014 abstract re-opened; still no note. Deps line matches a grep of the repo. wording_check offline 0 hits.", verdict: pass}
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Re-fetched https://api.openalex.org/works/doi:10.1177/1077699018804500 on 2026-12-13: title, authors, year, venue, volume and pages match; not retracted. 67 studies, grand mean 0.487 and subgroup mean 0.51 are in the abstract."
    - "Evidence type meta-analysis is honest. Wording is not close to the abstract."
  fixes:
    - "Added the Neuman 2014 two-way-attention finding as a critique of the one-way reading (abstract opened)."
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits", verdict: pass}
redteam_fix_r1: {date: 2026-12-26, changed: "Replication and critique: the cross-sectional line is marked as background not in the abstract; the two held notes on direction of influence added; deps line lists citing files"}
---
## Thesis
Across four decades of studies, the issues that news media stress and the issues the public calls important are linked, and the link is of moderate to large size.

## Method
A meta-analysis of empirical studies of agenda setting that appeared from 1972 to 2015. Sixty-seven studies met the inclusion criteria. The authors pooled correlations and used multiple regression to look for moderators. Only the abstract was read; the full text is paywalled.

## Key findings
- Grand mean effect size across the 67 studies: 0.487, which the authors call moderate.
- The most notable moderator was the unit behind each correlation: content categories or survey participants.
- Studies based on content categories were homogeneous, with a mean effect size of 0.51.
- The authors read this as consistent evidence of strong public agenda-setting effects.

## Replication and critique
- No retraction; OpenAlex marks the record as not retracted.
- Correlations computed over a handful of issue categories are aggregate. They can be much higher than the effect on any single person. The split by unit of analysis in the abstract points at this problem.
- Background, not from the abstract: agenda-setting studies are often cross-sectional, and where they are, the direction of influence between media and public stays open. The abstract does not say what share of the pooled studies are.
- The window ends in 2015. It says little about feed-driven news. For field experiments on feeds see [[guess-2023-feed-algorithms]].
- Direction of influence is disputed in the wider literature. Neuman and colleagues (2014, Journal of Communication, DOI 10.1111/jcom.12088, abstract read on OpenAlex, no library note yet) tracked 29 political issues in 2012 and report that attention does not run one way from traditional media to the audience; traditional and social media interact.
- Two held notes bear on direction. [[barbera-2019-who-leads-who-follows]] found that legislators were more likely to follow public discussion of issues than to lead it, after controlling for the media's agenda-setting effect. [[king-2017-news-media-public-expression]] is a randomized test in which coverage raised public discussion of a policy area by about 62.7% of one day's volume. So the media effect has causal support, and influence can also run upward from the public.
- No direct critique of this meta-analysis was found in the Crossref searches run for this note.

## What it changes in the map
It is the strongest quantitative support for the testable core of [[lippmann-1922-public-opinion]] and [[mccombs-1972-agenda-setting]]: media shape what people attend to. It does not show that media dictate opinions.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[agenda-setting]]`, `[[lippmann-pseudo-environment]]`; other notes: `[[barbera-2019-who-leads-who-follows]]`, `[[king-2017-news-media-public-expression]]`, `[[mccombs-1972-agenda-setting]]`.
