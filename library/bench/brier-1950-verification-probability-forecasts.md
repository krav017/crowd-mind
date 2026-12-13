---
id: brier-1950-verification-probability-forecasts
type: source-note
title: "Verification of Forecasts Expressed in Terms of Probability"
authors: ["Brier, Glenn W."]
year: 1950
venue: "Monthly Weather Review, 78(1), 1-3"
doi_or_url: "10.1175/1520-0493(1950)078<0001:VOFEIT>2.0.CO;2"
verified: true
verified_via: "https://api.openalex.org/works/doi:10.1175/1520-0493(1950)078%3C0001:VOFEIT%3E2.0.CO;2"
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: bench
evidence_type: theory
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-13
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched on OpenAlex and Crossref: title, author, year, volume, issue and pages match; no abstract exists in either record"
    - "thesis and key finding relabelled as second-hand, because the paper's text was not opened by librarian or skeptic"
    - "added a use limit to Replication and critique"
---
## Thesis
A forecast stated as a probability can be scored against what happened. On the standard account, not read in the paper itself, the score is meant to reward a forecaster for stating true beliefs, not for hedging or bluffing. This three-page paper is the origin of the measure now called the Brier score.

## Method
A short methods paper from weather forecasting. It proposes a verification formula. It is not an experiment and has no sample. Only the bibliographic record was opened (Crossref and OpenAlex). Neither record carries an abstract, and the publisher page was blocked. The description here is the standard textbook account of the score, not text read from the paper.

## Key findings
- As the score is used today for yes-or-no events: the average squared gap between the stated probability and the outcome, coded as happened or did not happen. Lower is better. Whether the 1950 formula has exactly this form was not verified, because the paper's text was not opened.
- Because the penalty is squared, confident misses cost much more than cautious ones.
- No numbers from the paper are recorded here. None were read on an opened page.

## Replication and critique
- No retraction or correction appears in the Crossref record.
- The score is a formula, so there is nothing to replicate. Its limits are well known in forecasting practice: a mean score depends on how hard the questions were, so scores from different question sets cannot be compared directly. It also treats rare and common events alike.
- Added by the skeptic: every statement about the paper's content in this note is second-hand. Cite this note for the existence and origin of the score, not for any detail of the 1950 text, until the full text is opened.
- The forecasting tournaments in [[mellers-2014-forecasting-tournament]] and [[chang-2016-forecasting-training]] report accuracy in Brier scores, so their claims inherit these limits.

## What it changes in the map
It supplies the yardstick. Without a scoring rule, "good forecaster" has no measurable meaning. Any card on calibration should define accuracy with this score and state the question set it was computed on.

## Cards that depend on it
Forecasting and calibration; wisdom of crowds; forecast log and calibration methods.
