---
id: hypothesis-superspreader-supply-substitution
type: note
title: "Hypothesis: heavy consumers replace removed superspreader supply"
status: draft
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-13
review:
  verdict: minor
  date: 2026-12-13
  notes:
    - "Cited notes opened: deverna-2024, guess-2020-untrustworthy-websites, bergeron-boutin-2026, mccabe-2024. Abstracts re-fetched for deverna-2024 and bergeron-boutin-2026 (OpenAlex) and mccabe-2024 (PubMed). The 73 to 78% figure is in the note from the full text, not the abstract."
    - "Falsifiability fix: the outcome was total exposure as a share of baseline. If the hidden accounts supply less than half of a person's baseline, that measure passes 50% with no substitution at all, so the test could not refute. The outcome is now the share of the hidden exposure that is replaced. Thresholds unchanged. The theorist should confirm the definition."
    - "Added the inconclusive zone and one measurement limit (app logs do not record items)."
    - "McCabe sentence tightened to what the abstract says; the cross-platform point comes from the note."
    - "Card and claim grades stated correctly. No close wording. The treatment only hides posts on a consenting participant's own screen."
redteam:
  date: 2026-12-13
  verdict: fail
  auditor: skeptic
  scope: "phase 5 reopen re-audit, from scratch"
  defects:
    - "Untested status: a cited source already holds a near-direct test, and the file does not use it. In bergeron-boutin-2026-untrustworthy-sources-meta the experiment cut feed exposure to strike-listed untrustworthy sources by about 70% for three months, with an oversample of heavy consumers; in the top pretreatment quintile the cut was larger (-0.64 s.d. on the Facebook feed, -0.82 s.d. on Instagram). Among 1,154 Facebook and 928 Instagram participants with web tracking, it found no effect on visits to untrustworthy domains (PMC13418747, Results, tables S86 and S87; full text re-read 2026-12-13). On-platform exposure is measured net of any seeking out. Both point against replacing at least half. It differs from this design (platform demotion of all listed sources, not hiding top accounts by extension; 2020; web only, not apps), so the hypothesis must be re-scoped against it."
    - "Decision rule: Confirms (at least 50%, lower bound above 35%, rise from follows, searches or other sites) and Refutes (under 50% with upper bound below 50%, substitution measures match control) are not complements. Mixed results, such as 50% or more replaced but through ranking refill, or under 50% with an upper bound of 50% or more, are called inconclusive."
    - "No precondition for 'test not run': for example a minimum baseline exposure from the listed accounts per person (the outcome is a ratio with that baseline as its denominator), extension compliance, and log coverage."
    - "Power not addressed: about 1,500 heavy consumers split across three arms, with a ratio outcome that is unstable where hidden exposure is small."
    - "The second 'count against' bullet (recovery only through ranking) has no counterpart in the rules."
  reasons:
    - "Theorist: add a 'What is already tested' section built on the bergeron-boutin-2026 experiment; re-scope (for example to hiding top originators only, to apps, or to horizons past three months); make Refutes every result that does not confirm; add a not-run precondition and a power statement."
    - "Librarian: add the web-browsing substitution result (N = 1,154 and 928; no effect on untrustworthy domain visits; tables S86 and S87) and the top-quintile exposure cuts to the bergeron-boutin-2026 note's Key findings."
  notes:
    - "All 9 wikilinks opened; grade labels match (untrustworthy-source-volume-is-concentrated solid; fake-news-exposure-is-concentrated contested; cards contested). Statements trace: 73 to 78% for the top 1,000 accounts from a recorded network (deverna-2024); congenial-taste concentration (guess-2020); exposure mostly from followed sources (bergeron-boutin-2026, full text); heavy sharers left Twitter and the Gab rise recorded in the mccabe-2024 note. OpenAlex is_retracted false for all four."
    - "Searched (OpenAlex, from 2023): 'deplatforming followers substitution alternative sources misinformation consumption'; 'reducing exposure untrustworthy sources field experiment heavy consumers substitution'; 'removing superspreaders effect on followers exposure low-credibility'; 'browser extension hide misinformation sources field experiment'. Full text of bergeron-boutin-2026 searched for substitution, off-platform, browsing and oversample."
    - "No 7-word run shared with the cited abstracts; no trading advice; no manipulation recipe; the treatment only hides posts on a consenting participant's own screen."
---
Part of [[frontier-misinformation-and-correction]].

## Hypothesis

When posts from the top-ranked low-credibility accounts are hidden from a heavy consumer, that person replaces at least half of the hidden exposure within eight weeks. Exposure is counted across all measured sites and apps. Replaced exposure is the treated person's exposure in weeks seven and eight, minus that person's baseline exposure with the hidden accounts taken out, as a share of the baseline exposure that came from the hidden accounts.

## Why it is plausible

Supply is top-heavy. In [[deverna-2024-superspreaders-low-credibility]] the top 1,000 accounts originated 73 to 78% of retweeted low-credibility content. But that figure comes from deleting nodes in a recorded network. Nobody in the data could react.

Demand is also top-heavy and looks chosen. [[guess-2020-untrustworthy-websites]] ties heavy use to a strong taste for congenial content. [[bergeron-boutin-2026-untrustworthy-sources-meta]] finds most exposure came from sources the user followed. After the January 2021 removals, [[mccabe-2024-deplatforming-january-6]] saw many heavy sharers who were not removed leave Twitter. Its note records a rise in engagement on another platform after the same removals. Neither result follows the same person across platforms.

Cards: [[misinformation-spread]] (contested) describes a motivated minority. [[engagement-ranking]] (contested) is the rival lever: ranking, not taste.

## What would count against it

- Treated heavy consumers replace less than half of the hidden exposure by weeks seven and eight.
- Recovery occurs only through the ranking system surfacing new accounts, with no rise in searches, follows or direct visits.

## Proposed test

Design: preregistered field experiment with a consented browser extension and mobile usage log. The extension only hides posts on the participant's own screen.

Sample: about 3,000 adults in one country, screened from a larger panel so that half fall in the top fifth of baseline low-credibility exposure. Baseline: four weeks.

Treatment: for eight weeks the extension hides posts originated by a fixed list of top-ranked accounts. Control: the extension runs and hides nothing. A second arm hides an equal number of posts from random accounts, to control for a thinner feed.

Measure: weekly share of all viewed items, across web and apps, that come from listed low-credibility sources. Secondary: new follows, searches and direct visits to listed sources.

Confirms: in the heavy-consumer stratum, replaced exposure at weeks seven and eight is at least 50% of the hidden exposure, with a lower confidence bound above 35%, and the rise comes from follows, searches or other sites.

Refutes: replaced exposure is under 50% with an upper confidence bound below 50%, and substitution measures match control. A result between the two is inconclusive. Fieldwork takes three months.

Limit: a usage log records time in an app, not the items seen there. Exposure inside closed apps is then missed, and the test would understate replacement.

## Rival explanations

- Independent response to the same signal: treated and control users both shift after a news event. The control arm handles this.
- Selection, not influence: people who accept a tracking extension differ from heavy consumers at large. Report the panel's skew.
- Supply-side substitution: other accounts repost the hidden material. The follow and search measures tell this apart from demand.
- Ranking refill: the feed promotes similar accounts by design.

## Current grade

hypothesis. No ledger claim grades it. Nearest claims: [[untrustworthy-source-volume-is-concentrated]] (solid) and [[fake-news-exposure-is-concentrated]] (contested); neither covers what happens after removal.
