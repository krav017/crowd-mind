---
id: martin-2016-limits-prediction
type: source-note
title: "Exploring Limits to Prediction in Complex Social Systems"
authors: ["Martin, Travis", "Hofman, Jake M.", "Sharma, Amit", "Anderson, Ashton", "Watts, Duncan J."]
year: 2016
venue: "Proceedings of the 25th International Conference on World Wide Web (WWW 2016), 683-694"
doi_or_url: 10.1145/2872427.2883001
verified: true
verified_via: https://api.openalex.org/works?search=Exploring%20limits%20to%20prediction%20in%20complex%20social%20systems&per-page=2
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: primary-study
independence_group: watts-diffusion-group
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched on OpenAlex and Crossref; metadata, numbers and wording compared with the opened abstract; no retraction or update notice"
    - "one finding reworded away from the abstract's phrasing"
    - "added that the paper shares authors with the Goel and Watts line"
    - "red-team 2026-12-13: author corrected to 'Sharma, Amit' and venue to the proceedings title, both as printed in the Crossref record (https://api.crossref.org/works/10.1145/2872427.2883001)"
librarian_wording_p8: {date: 2026-12-20, runs: 2, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits", verdict: pass}
redteam_fix_r1: {date: 2026-12-26, changed: "independence_group set to the value goel-2016, watts-2007 and bakshy-2011 carry, as the note's own text says it is not independent of them; deps line lists citing files"}
skeptic_redteam_fix_r1: {date: 2026-12-27, checked: "git diff 81371a7 read. Author lists opened on OpenAlex: this paper (Martin, Hofman, Sharma, Anderson, Watts) and Goel 2016 (Goel, Anderson, Hofman, Watts) share three authors, so one group is right; goel-2016, watts-2007 and bakshy-2011 carry the same value watts-diffusion-group. Unit counts run with the validate.py functions: card structural-virality (contested) goes from 7 to 6 units, virality-drivers (contested) stays at 8, no solid card or claim uses the note. Deps line compared with a grep of the repo.", verdict: pass}
---
## Thesis
Prediction error for success has two sources: too little data or weak models, and randomness built into social spreading. The second source puts a ceiling on how well cascade size can be forecast before it starts.

## Method
A stylized model that separates the two sources of error. Then an empirical test: predicting the size of Twitter cascades from data on users, on content and on past performance. Then simulations of diffusion on a random scale-free network built to resemble Twitter, used to explore the theoretical ceiling. Record and abstract opened on OpenAlex. The abstract gives no sample size.

## Key findings
- Even the strongest models accounted for under half of the variance in cascade size.
- The authors infer that unlimited data would still leave accuracy well below certainty.
- In simulation, higher accuracy is possible only if items are alike and their quality is known exactly in advance.
- The ceiling drops substantially if quality is estimated with a small error, or if items differ slightly in quality.
- The authors judge the realistic ceiling close to what they found in the data.

## Replication and critique
No retraction flag on OpenAlex. No independent replication of the variance figure was found in this search. The paper shares authors (Watts, Hofman, Anderson) with [[goel-2016-structural-virality]] and is not independent of that line; it carries the same independence group. The ceiling depends on the simulated diffusion model, which is a simplification. The test predicts from conditions before posting. [[cheng-2014-cascades-predicted]] shows much better performance once early reshares are observed, so the limit applies to ex-ante forecasts, not to tracking a live cascade. The finding matches the experiments in [[salganik-2006-music-lab]], where identical songs ended at different ranks in parallel worlds.

## What it changes in the map
It is the strongest counter to any recipe for virality. Content and author features leave most of the outcome unexplained. Forecasts of cascade size should carry wide intervals.

## Cards that depend on it
As of 2026-12-26 these files cite the note: cards [[structural-virality]], [[virality-drivers]]; methods guide [[forecasting]].
