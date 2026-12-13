---
id: fama-2014-two-pillars
type: source-note
title: "Two Pillars of Asset Pricing"
authors: ["Fama, Eugene F."]
year: 2014
venue: "American Economic Review, 104(6), 1467-1485"
doi_or_url: 10.1257/aer.104.6.1467
verified: true
verified_via: https://api.openalex.org/works/doi:10.1257/aer.104.6.1467
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: review
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-13
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched at OpenAlex (and EconPapers or the author copy where OpenAlex has no abstract); metadata, numbers and wording compared with the opened abstract"
    - "reworded phrases that ran close to the abstract; meaning unchanged"
    - "index values 1518, 3191, 1739, about 15% and 6.7% confirmed in the Nobel Foundation PDF"
    - "evidence_type changed from theory to review: the text is a lecture that reviews earlier work, not a model"
    - "critique corrected: Fama also reports the price-only index (648 against 618)"
---
## Thesis
Fama's Nobel lecture reviews market efficiency and asset pricing models. Its section on bubbles argues that the word has no reliable content: nobody has shown that large price declines can be predicted.

## Method
A lecture, not a new study. The bubble section uses earlier return-predictability papers, a chart of United States stock market wealth from December 1925 to September 2013, and two checks of famous warnings. The bubble section was read in the Nobel Foundation's free copy (https://www.nobelprize.org/uploads/2018/06/fama-lecture.pdf). OpenAlex gave the journal record.

## Key findings
- Dividend yields and interest rates forecast returns to a degree. Fama finds no reliable sign that the expected market return ever turns negative.
- The five largest declines on the chart all follow strong rises and all sit near recessions. Fama reads prices as forecasting real activity.
- Judging bubble forecasts by those who turned out right is selection after the fact.
- Shiller's December 1996 warning: the market index stood at 1518, peaked at 3191 in September 2000, and at its March 2003 low was 1739, about 15% above the warning level.
- A July 2003 housing warning: the later low in March 2012 was 6.7% below the starting index.

## Replication and critique
- No retraction (OpenAlex record).
- [[greenwood-2019-bubbles-for-fama]] tests the claim. It confirms that run-ups do not predict low average returns and rejects the claim that crashes are unpredictable.
- [[shiller-2015-irrational-exuberance]] is the opposing view the lecture names.
- The two worked checks are single cases chosen by the author. He picks the date of first warning, which favours his reading. On dividends he covers both: the index without dividends was also higher at the March 2003 low than at the warning date (648 against 618).

## What it changes in the map
It is the strongest opposing source for the claim that bubbles can be identified in advance. It sets the standard: a rule that works out of sample, across all forecasters, with dates.

## Cards that depend on it
Bubble identification; efficient markets; hindsight and selection in bubble calls; joint hypothesis problem.
