---
id: greenwood-2019-bubbles-for-fama
type: source-note
title: "Bubbles for Fama"
authors: ["Greenwood, Robin", "Shleifer, Andrei", "You, Yang"]
year: 2019
venue: "Journal of Financial Economics, 131(1), 20-43"
doi_or_url: 10.1016/j.jfineco.2018.09.002
verified: true
verified_via: https://econpapers.repec.org/article/eeejfinec/v_3a131_3ay_3a2019_3ai_3a1_3ap_3a20-43.htm
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: bench
evidence_type: primary-study
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched at OpenAlex (and EconPapers or the author copy where OpenAlex has no abstract); metadata, numbers and wording compared with the opened abstract"
    - "reworded phrases that ran close to the abstract; meaning unchanged"
    - "sample periods confirmed in the EconPapers abstract"
    - "added to Replication and critique: Goetzmann, Manninen and Tyler 2026 out-of-sample extension (abstract opened)"
librarian_twin_r2: {date: 2026-12-27, changed: "Replication and critique: the 2026 working paper now gets both halves of its abstract, opened today at OpenAlex and NBER (these findings repeated out of sample; booms not a reliable sign of a crash), with no verdict drawn from the abstract alone; deps line lists citing files"}
skeptic_twin_r2: {date: 2026-12-27, checked: "git diff HEAD read, each changed sentence against the OpenAlex abstract of 10.3386/w34903 opened today: analysis carried through 2024, findings replicated out of sample on 1871 to 1938 industry data, booms not a reliable predictor of crashes, higher volatility with large gains and large losses both likelier. Both halves are given and the refusal to call it a confirmation or a refutation is right on an abstract that does not say which findings. Crossref author lists: no shared author, so outside team holds. The NBER page returned 403 to this check; nothing rests on it alone. Deps line matches a grep.", verdict: pass}
o3_p8: {date: 2026-12-27, added: [goetzmann-2026-bubbles-booms-crashes], changed: "Replication and critique: the 2026 working paper is now a link to its own note, which names the pages that opened; the inline record and address are gone; both halves of the abstract and the neither-confirmation-nor-refutation line kept; added from the note that it is not peer reviewed, that no number was read, and that only the 1871 to 1938 data are a new sample"}
skeptic_o3_p8: {date: 2026-12-27, checked: "git diff HEAD read; each sentence of the changed bullet against the goetzmann-2026 note and the abstract of 10.3386/w34903 opened today at api.openalex.org/works/doi:10.3386/w34903 (report, 2026, three authors, is_retracted false, 0 citing works) and the record at api.crossref.org/works/10.3386/w34903 (report, NBER, issued 2026-02, relation empty; title search gives only the NBER report and the SSRN copy): carried on to 2024, tested on 1871 to 1938 industry data, findings repeated out of sample, booms no reliable sign of a crash, higher volatility with gains and losses both likelier, which findings not stated, no number in the abstract. Working paper and not peer reviewed match the Crossref type. No shared author (author lists of the two notes). Impact bullets L50 cured, L49 kept. The line on one outside team tried by library grep for the slug, Greenwood, run-up and crash probability: delong-1990 restates the result and does not test it. No inline record, address or NBER-page wording left in the body. Shared word runs with the abstract: none of 7 or more. wording_check --offline --cross: 0 hits. Not checked: the Cards that depend on it list, which lacks wall-street-crash-1929 and crowd-patterns-in-markets (both cited it at HEAD); navigation, reported to the orchestrator.", verdict: pass}
---
## Thesis
The paper tests Fama's statement that stock prices show no bubbles. A sharp price run-up does not predict low average returns. It does predict a much higher chance of a crash, and features of the run-up say which booms are most at risk.

## Method
The authors study industry portfolios in the United States from 1926 to 2014 and sector portfolios in other countries from 1985 to 2014. They pick out sharp price increases and track later returns and crashes. Only the abstract was read.

## Key findings
- Fama is right on one point: after a sharp rise in an industry's price, average returns are not unusually low.
- A sharp rise does predict a substantially higher probability of a crash, and not of a further boom.
- Volatility, turnover, share issuance and the shape of the price path help forecast an eventual crash and future returns.
- Results are similar in the United States and international samples.
- The run-up threshold and crash probabilities were not read on an opened page. Not verified.

## Replication and critique
- No retraction (OpenAlex record).
- It answers [[fama-2014-two-pillars]] directly and concedes part of his case.
- [[goetzmann-2015-bubble-investing]] uses national markets and finds a crash after a boom only slightly more likely than at any other time. The two differ in unit and definitions.
- The number of sharp run-ups in any such sample is small. The authors' working paper says some traits help time the bubble (NBER, DOI 10.3386/w23191). One outside team has tested the industry analysis on new data; see the next line.
- [[goetzmann-2026-bubbles-booms-crashes]] is that test. It is a working paper, not peer reviewed, and its note was written from the abstract only. The authors carry this industry analysis on to 2024 and test it on older industry data, 1871 to 1938. Their abstract says two things. The findings of this paper were repeated out of sample. And booms are not a reliable sign of a coming crash: what they predict is higher volatility, so big gains and big losses both become more likely. It does not say which findings were repeated or how the two statements fit together, and no number was read. So this note counts the paper neither as a confirmation of the crash-probability finding nor as a refutation. It shares no author with this paper. The years up to 2024 lengthen this paper's own window; only the 1871 to 1938 data are presented as a new sample.

## What it changes in the map
It replaces a yes-or-no question with a probability. After a large run-up, crash risk rises while the average return stays ordinary. Timing remains uncertain. This note describes evidence and gives no instruction to buy or sell.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[collective-euphoria]]`, `[[crypto-cycles]]`, `[[market-reflexivity]]`, `[[minsky-kindleberger-anatomy]]`; claims: `[[bubbles-are-identifiable-in-advance]]`; cases: `[[dot-com-bubble-2000]]`, `[[wall-street-crash-1929]]`; mind: `[[07-failure-modes]]`, `[[detect-a-late-stage-mania]]`; applications: `[[crowd-patterns-in-markets]]`; synthesis: `[[unified-model]]`; other notes: `[[delong-1990-positive-feedback-trading]]`, `[[fama-2014-two-pillars]]`, `[[goetzmann-2015-bubble-investing]]`, `[[goetzmann-2026-bubbles-booms-crashes]]`, `[[greenwood-2022-predictable-financial-crises]]`.
