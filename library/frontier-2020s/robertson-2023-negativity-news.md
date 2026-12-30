---
id: robertson-2023-negativity-news
type: source-note
title: "Negativity drives online news consumption"
authors: ["Robertson, Claire", "Pröllochs, Nicolas", "Schwarzenegger, Kaoru", "Pärnamets, Philip", "Van Bavel, Jay Joseph", "Feuerriegel, Stefan"]
year: 2023
venue: "Nature Human Behaviour, 7(5), 812-822"
doi_or_url: 10.1038/s41562-023-01538-4
verified: true
verified_via: https://api.openalex.org/works/doi:10.1038/s41562-023-01538-4
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: large-preregistered
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-30
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched on OpenAlex and Crossref; metadata, numbers and wording compared with the opened abstract; no retraction or update notice"
    - "added the Banerjee and Urminsky 2025 preprint as the main challenge to generality (skeptic search, abstract opened at https://api.openalex.org/works/doi:10.21203/rs.3.rs-7042600/v1)"
librarian_wording_p8: {date: 2026-12-20, runs: 3, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits.", verdict: pass}
redteam_fix_r2: {date: 2026-12-30, changed: "full text opened (PMC10202797): Method states Registered Report status, date of the Stage 1 acceptance, and the confirmatory and filtered samples; the line that left this open is gone; evidence_type set to large-preregistered"}
skeptic_redteam_r2: {date: 2026-12-30, checked: "full text PMC10202797 opened: Registered Report, Stage 1 accepted in principle on 11 March 2022, confirmatory sample released only after acceptance, 22,743 trials and 12,448 after the preregistered filter, trials run 24 January 2013 to 14 April 2015. evidence_type large-preregistered holds, with the note saying that the analysis and not the trials was registered. Cited by virality-drivers (contested) and, in the body only, by moral-outgroup-content-spreads-further (contested); nothing counts it toward solid, and both keep clicks apart from shares", verdict: pass}
---
## Thesis
Negative words in a headline cause more people to click on a news story. Positive words cause fewer clicks. The claim is causal because the headlines were randomly assigned.

## Method
Analysis of the headline tests that the site Upworthy ran on its own readers. Each test showed different headline versions of one story to random visitors and counted clicks. The abstract reports 22,743 randomized trials, about 105,000 headline variations, more than 370 million impressions and about 5.7 million clicks. Words were scored with emotion dictionaries. Record and abstract opened on OpenAlex; publication date checked on Crossref.

The article is a Registered Report (full text, PMC10202797, opened 2026-12-30). The journal accepted the Stage 1 protocol in principle on 11 March 2022, and the authors received the confirmatory sample only after that. It holds the 22,743 trials, of which 12,448 passed the preregistered filter and were analysed. Hence the evidence type, large-preregistered. Upworthy ran the trials themselves between January 2013 and April 2015, so what was registered is the analysis, not the experiments.

## Key findings
- Positive words were slightly more common than negative words in the headlines.
- Each extra negative word raised the click-through rate of an average-length headline by 2.3%.
- Positive words lowered the click-through rate. The abstract gives no figure for this.

## Replication and critique
No retraction flag on OpenAlex; Crossref lists no update notice. A 2025 preprint by Banerjee and Urminsky (Research Square, DOI 10.21203/rs.3.rs-7042600/v1, not peer reviewed, abstract opened on OpenAlex) reports headline tests across 398 news platforms and five preregistered experiments with N = 8,369. It found no average effect of negative wording on engagement and large differences between platforms. If it holds, the Upworthy result does not generalize to news sites at large. Limits: one publisher, one period, a site built around emotional headlines. The outcome is clicks, not shares, so it measures attention, one step before spreading. Dictionary word counts are a rough measure of emotion; [[burton-2021-reconsidering-moral-contagion]] shows that dictionary results on engagement can be fragile. The direction differs from [[berger-2012-viral-content]], where positive articles were shared more. Clicking and sharing may follow different rules.

## What it changes in the map
It gives randomized evidence that negativity pulls attention to news. It does not show that negativity makes people pass content on. Cards should keep clicks and shares apart.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[virality-drivers]]`; claims: `[[moral-outgroup-content-spreads-further]]`; other notes: `[[berger-2012-viral-content]]`.

Virality drivers. Attention and ranking cards that discuss negativity bias in headlines.
