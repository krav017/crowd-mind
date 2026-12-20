---
id: tay-2026-short-format-claims
type: source-note
title: "Addressing the methodological limits of the short-format claims paradigm in psychological research on misinformation"
authors: ["Tay, Li Qian", "Platow, Michael J.", "Newman, Eryn J.", "Reynolds, Katherine J.", "Spears, Russell"]
year: 2026
venue: "Methods in Psychology, 100286"
doi_or_url: 10.1016/j.metip.2026.100286
verified: true
verified_via: https://api.openalex.org/works/doi:10.1016/j.metip.2026.100286
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: critique
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-20
review:
  verdict: pass
  date: 2026-12-13
  signoff:
    - verdict: pass
      date: 2026-12-13
      scope: "library sign-off, phase 5"
      checks:
        - "OpenAlex abstract re-fetched (typed editorial, gold open access) and Crossref (journal article, Methods in Psychology, article 100286, December 2026, five authors, no abstract). The paradigm critique, the high-stakes health example, the stage-specific versus system efficacy distinction and the outline of methods all match the abstract. The note says plainly that the full text was not opened."
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'wording-flags-4 (W44)'
  opened:
  - 'https://api.openalex.org/works/doi:10.1016/j.metip.2026.100286 (200): Tay and colleagues, abstract read.'
  changed:
  - 'Method: the definition of system efficacy now follows the abstract (a specified outcome, the relevant processes); "real" and "all stages" were a reading added in this note and were cut.'
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. Changed definition checked against the abstract re-fetched at OpenAlex (doi 10.1016/j.metip.2026.100286): the outcome is a specified one, and the processes are the relevant ones acting together in the setting and time allowed; the abstract has neither real nor all stages.", verdict: pass}
---
## Thesis
Most misinformation research shows people short claims or headlines chosen by researchers and asks whether they are true. That design supports strong conclusions about one stage, judging a short claim, but says little about whether people are protected in real, high-stakes decisions.

## Method
Conceptual and methodological argument, no new data. The authors set out a multi-stage model of how misinformation is processed and separate two kinds of success: stage-specific efficacy (an intervention improves the outcome measured at one sampled stage) and system efficacy (the named outcome improves where the setting and the time allowed let the relevant processes work together). Abstract read on OpenAlex; Crossref record (https://api.crossref.org/works/10.1016/j.metip.2026.100286) confirms title, authors and venue and has no abstract. OpenAlex types it as an editorial; Crossref as a journal article. Issue date December 2026.

## Key findings
From the abstract.
- The headline-rating paradigm rests on assumptions that justify inferences about claim evaluation only.
- It is weak evidence about behaviour when stakes are high, health decisions being the example given.
- The stage-specific versus system efficacy distinction marks the limits of common experimental designs.
- The authors outline methods for studying processing across stages.

## Replication and critique
- An argument, not a test, so it cannot be replicated as such. No reply found on OpenAlex (2026-12-13).
- Applies to the evidence base of [[pfander-2025-news-judgements-meta]], which pools headline-rating studies, and to inoculation studies such as [[roozenbeek-2022-inoculation-videos]]. It does not show those results are wrong; it limits how far they generalise.
- The full text was not opened, so whether the authors re-analyse any specific study is not known.

## What it changes in the map
Misinformation cards should label findings from headline ratings as claim-judgement effects and not as evidence of changed behaviour, unless a study measured behaviour.

## Cards that depend on it
Misinformation susceptibility. Inoculation and prebunking. Truth discernment.
