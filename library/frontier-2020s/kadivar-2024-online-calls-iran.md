---
id: kadivar-2024-online-calls-iran
type: source-note
title: "Online calls for protest and offline mobilization in autocracies: evidence from the 2017 Dey Protests in Iran"
authors: ["Kadivar, Mohammad Ali", "Ketchley, Neil", "Sotoudeh-Sherbaf, Abolfazl", "Barrie, Christopher"]
year: 2024
venue: "European Sociological Review, 41(1), 84-96 (online 16 April 2024)"
doi_or_url: 10.1093/esr/jcae017
verified: true
verified_via: https://api.openalex.org/works/doi:10.1093/esr/jcae017
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-14
review:
  verdict: pass
  date: 2026-12-14
  notes:
    - "Record re-opened at OpenAlex (four authors, European Sociological Review 41(1), 84-96, online 16 April 2024, not retracted). Full text re-opened (ORA manuscript): 41,183 posts (p. 15); 216 protest days, 96 districts (p. 16); r = .95 (p. 16); Table 1 (pp. 20-21) with the call term p < 0.001 in models 1 to 3 and the nearby-video term starred only in model 2; footnote 18 (31 protesters, 71%, p. 21); protests repressed (p. 18); confounder over 3 times all controls (p. 22). All match."
    - "Fixed in place: the Instagram-only locator p. 13 corrected to pp. 12-14 (p. 13 is a figure; the sentence runs from p. 12 to p. 14)."
    - "Critique search: OpenAlex citing works searched for replication, critique, comment and reanalysis; none found."
---
## Thesis
During Iran's December 2017 to January 2018 protests, an online post naming a place and date for protest worked like a paper flyer. Districts named in such calls saw larger protests on the named day, more so when the call drew more engagement.

Record: OpenAlex (verified_via) and Crossref (https://api.crossref.org/works/10.1093/esr/jcae017) agree on title, four authors, journal, volume 41, issue 1, pages 84-96; online date 16 April 2024. OpenAlex: not retracted, open access. Crossref: no update notice. Full text read in the authors' manuscript dated 9 April 2024 on the Oxford University Research Archive (https://ora.ox.ac.uk/objects/uuid:6a1f7c8e-fb4e-4fd6-8410-bcbcbae4e28b/files/srx913r81z). Page numbers below are that manuscript's pages, not the journal's.

## Method
- Calls: Instagram posts found through hashtags used by the opposition channel Amadnews, seeded from Twitter; 41,183 unique posts (Section 4, pp. 12-15). Telegram, the other main channel, was blocked mid-wave, so only Instagram is used (pp. 12-14).
- Protest: an original catalogue from 318 unique protest videos, checked against news; 216 protest days in 96 districts, 25 December 2017 to 6 January 2018 (p. 16). Crowd size coded from the videos; a third coder's counts correlate at r = 0.95 (p. 16).
- Model: OLS on the transformed crowd size per district-day, with a district intercept, prior-day local protest, spatially weighted prior-day protest, protest videos and call engagement in nearby districts, and an internet-block dummy; a date-intercept version too; 4,290 district-days (Section 4.4, pp. 18-19; Table 1, pp. 20-21).

## Key findings
- A call for a district-day goes with larger protest there that day (p < 0.001) in each of the three models that include it (Table 1, models 1 to 3, p. 20). Back-transformed, about 31 extra protesters, which the authors say equals the modal protest, or roughly a 71% increase on a started-log scale (footnote 18, p. 21).
- More likes on calls go with larger protests (Table 1, models 4 to 6, p. 20).
- Results hold for a yes-or-no protest outcome, spatial autoregressive models, matching and entropy balancing; an omitted confounder would need over 3 times the explanatory weight of all controls combined to erase the result (Section 5.1, pp. 21-22).
- Report-channel control: videos of protest in nearby districts the day before have a positive coefficient significant at p < 0.05 in one model and are not significant in the other three (Table 1, p. 21). The authors treat these as controls, not as a test of news against calls.

## Replication and critique
No replication or direct critique found (OpenAlex citing works, 2026-12-13). Limits:
- Calls are not random. Organizers may name places already likely to protest; the district intercept and prior-day controls help, and the sensitivity test bounds this, but it cannot be ruled out.
- Only Instagram after Telegram was blocked; calls on other channels are missed.
- The authors note all protests in the period were repressed, so the outcome mixes mobilization and repression (p. 18).
- Crowd sizes from videos are rough; the authors read the outcome as relative change (p. 16).

## What it changes in the map
It is direct evidence that calls carrying a time and place predict where and when people turn out. That is the coordination channel the news-not-calls hypothesis sets against reports of protest. Its nearby-video term is a weak, incidental look at the report channel.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[networked-protest]]`; claims: `[[social-media-lowers-protest-coordination-costs]]`; frontier: `[[frontier-movements-and-mobilization]]`, `[[hypothesis-protest-news-not-calls]]`.

Supports a coordination reading of [[networked-protest]] and the ledger claim [[social-media-lowers-protest-coordination-costs]]. Cited as a related test in frontier/hypothesis-protest-news-not-calls.
