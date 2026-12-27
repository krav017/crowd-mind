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
- Goetzmann, Manninen and Tyler (2026, NBER working paper, DOI 10.3386/w34903; abstract opened at https://api.openalex.org/works/doi:10.3386/w34903 and on the NBER page on 2026-12-27) carry this industry analysis on to 2024 and test it on older industry data, 1871 to 1938. Their abstract says two things. The findings of this paper were repeated out of sample. And booms are not a reliable sign of a coming crash: what they predict is higher volatility, so big gains and big losses both become more likely. It does not say which findings were repeated or how the two statements fit together. The full text was not read (the PDF returned 403). So this note counts the paper neither as a confirmation of the crash-probability finding nor as a refutation. It shares no author with this paper, and it has no note here.

## What it changes in the map
It replaces a yes-or-no question with a probability. After a large run-up, crash risk rises while the average return stays ordinary. Timing remains uncertain. This note describes evidence and gives no instruction to buy or sell.

## Cards that depend on it
As of 2026-12-27 these files cite the note: cards [[collective-euphoria]], [[minsky-kindleberger-anatomy]], [[market-reflexivity]], [[crypto-cycles]]; case [[dot-com-bubble-2000]]; claim [[bubbles-are-identifiable-in-advance]]; reasoning file [[07-failure-modes]]; playbook [[detect-a-late-stage-mania]]; synthesis file [[unified-model]].
