---
id: hypothesis-fresh-falsehood-discernment-gap
type: note
title: "Hypothesis: readers discriminate much worse on claims not yet fact-checked"
status: draft
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-13
review:
  verdict: minor
  date: 2026-12-13
  notes:
    - "Cited notes opened: pfander-2025, costello-2026-unfolding-conspiracies, dechene-2010. Abstract of pfander-2025 re-fetched on OpenAlex: 194,438 participants, d = 1.12, fact-checked false items only. All match."
    - "The 'what would count against it' threshold (50%) disagreed with the refutation rule (75%). Aligned to the refutation rule and the gap named as inconclusive."
    - "The reasons why fact-checked items may be easier are the author's; now labelled as untested."
    - "The hypothesis is falsifiable and the within-subject test can refute it. Card and claim grades stated correctly. No close wording. Debrief covers the ethics of showing unresolved claims."
redteam:
  date: 2026-12-13
  verdict: fail
  auditor: skeptic
  scope: "phase 5 reopen re-audit, from scratch"
  defects:
    - "Untested status: the fresh-item protocol has already been run, and the file does not know it. Godel and colleagues 2021, Journal of Online Trust and Safety (doi 10.54501/jots.v1i1.15; abstract read at OpenAlex): 135 popular stories rated by ordinary people and by professional fact-checkers within 72 hours of publication, 12,883 ratings; crowd-based methods did not reach professional accuracy at spotting false stories. Aslett and colleagues 2024, Nature (doi 10.1038/s41586-023-06883-y; abstract at OpenAlex, full text at nature.com): five experiments, preregistered article pipeline, popular articles shown within 48 or 72 hours of publication, truth set by six professional fact-checkers at the same time. Neither compares fresh with old fact-checked items in the same readers, so the ratio is still untested, but fresh-item discernment has been measured, and the design must build on and be compared with these studies."
    - "Decision rule: Confirms (below 50% with upper bound under 65%, and discrimination falls) and Refutes (75% or more) are not complements. Unclassified: 50% to 75%; a point estimate below 50% with an upper bound of 65% or more; a fall in bias only. Refutes carries no interval condition."
    - "No precondition for 'test not run': for example a minimum number of resolved fresh false claims, and old-item discernment clearly above zero so the ratio is defined."
    - "Power not addressed: the number of distinct fresh claims per wave is not stated. With 8 fresh items per person, item variance, not the 4,000 readers, sets precision."
  reasons:
    - "Theorist: add a 'What is already tested' section with Godel 2021 and Aslett 2024; re-state the test so Refutes is every result that does not confirm; add a not-run precondition and a power statement based on the number of distinct claims."
    - "Librarian: source notes for doi 10.54501/jots.v1i1.15 and doi 10.1038/s41586-023-06883-y (same NYU group; count as one), including the control-group accuracy ratings of fresh true and false articles if the full text reports them."
  notes:
    - "All 8 wikilinks opened; grade labels match (debunking solid; epistemic-vigilance and misinformation-spread contested; mass-persuasion-is-easy dead). pfander-2025: 194,438 participants and d = 1.12, all false items fact-checked; the card's limit line on survey ratings of checked items is present. OpenAlex is_retracted false for the three sources."
    - "Fixed in place: the file said costello-2026 recruited people 'in that window', the first days after a shock. The note gives no timing, only that the experiments ran after each event. Sentence narrowed to what the note says."
    - "Searched (OpenAlex, from 2020 or 2021): 'online searches evaluate misinformation increase perceived veracity'; 'real-time crowdsourced fact-checking fresh news articles 48 hours'; 'belief in false news immediately after publication before fact-check'; 'truth discernment breaking news unverified claims experiment'; 'news discernment recently published articles versus fact-checked headlines'; 'measuring receptivity to misinformation at scale'; 'discernment of novel news articles low-credibility sources representative sample evaluation'; 'fact-checked headlines overestimate discernment item selection'. arXiv API: abstracts with discernment, misinformation and fact-checked, newest first."
    - "No 7-word run shared with the cited abstracts; no trading advice; no manipulation recipe."
---
Part of [[frontier-misinformation-and-correction]].

## Hypothesis

For false claims shown within 72 hours of first appearing, before any published fact-check, the gap between accuracy ratings of true and false items is less than half the gap that the same readers show on older, fact-checked items.

## Why it is plausible

The reassuring result is [[pfander-2025-news-judgements-meta]]: across 194,438 participants, true news was rated well above false news (d = 1.12). Its note names the limit. Every false item had been flagged by fact-checkers. Such items may be easier. Possible reasons, not tested in the note: they are older, and the correction may have reached the reader.

[[epistemic-vigilance]] (contested) says people judge a claim by its source and by its fit with what they already know. In the first days after a shock event, reliable background knowledge does not exist yet. [[costello-2026-unfolding-conspiracies]] recruited people with conspiratorial views after two crisis events; its note does not say how many days after.

[[dechene-2010-truth-effect-meta]] finds that repeated statements are rated truer, and a fresh claim can be repeated many times before [[debunking]] (solid) can start.

If discernment is weak only in the early window, the sceptical-majority picture in [[misinformation-spread]] (contested) holds on average and fails in the hours that matter for rumours and runs.

## What would count against it

- Discernment on fresh items is 75% or more of discernment on fact-checked items for the same readers. Between 50% and 75% the result is inconclusive.
- Fresh and old items give the same discernment once item plausibility, rated by a separate sample, is held equal.

## Proposed test

Design: preregistered rolling survey experiment, within-subject.

Sample: about 4,000 adults, in weekly waves over six months.

Items: each wave, the team collects news claims that first appeared in the previous 72 hours and have no published fact-check. Participants rate the accuracy of eight fresh claims and eight older claims, half true and half false, that fact-checkers rated more than a month earlier. Two independent coders fix the truth of fresh claims at 60 days; unresolved claims are dropped and counted.

Measure: discernment, the standardized difference between ratings of true and false items, computed for fresh and for old items. Also a signal detection split into discrimination and response bias.

Confirms: fresh-item discernment is below 50% of old-item discernment, with the upper confidence bound under 65%, and discrimination falls, not just bias.

Refutes: fresh-item discernment is 75% or more of old-item discernment.

Ethics: every participant gets a debrief with the best available evidence.

## Rival explanations

- Independent response to the same signal: fresh items come from breaking events that are uncertain for everyone, experts included. Low discernment may be correct calibration.
- Selection, not influence: only claims that get resolved enter the analysis, and those may be the clearer ones. Report the dropped share.
- Topic: fresh items skew to crises and politics. Match old items on topic.

## Current grade

hypothesis. No ledger claim grades it. The nearest is [[mass-persuasion-is-easy]] (dead), which concerns persuasion in general, not the early window.
