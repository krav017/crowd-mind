---
id: guess-2019-fake-news-facebook
type: source-note
title: "Less than you think: Prevalence and predictors of fake news dissemination on Facebook"
authors: ["Guess, Andrew M.", "Nagler, Jonathan", "Tucker, Joshua A."]
year: 2019
venue: "Science Advances, 5(1), eaau4586"
doi_or_url: 10.1126/sciadv.aau4586
verified: true
verified_via: https://api.openalex.org/works?search=Less%20than%20you%20think%3A%20Prevalence%20and%20predictors%20of%20fake%20news%20dissemination%20on%20Facebook&per-page=1
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: primary-study
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-26
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched; metadata, numbers and wording compared with the opened abstract"
librarian_wording_r6:
  date: 2026-12-19
  agent: librarian
  changed:
    - before: "(old wording removed 2026-12-20; see git history)"
      after: "- Among users over 65, sharing of fake news articles was nearly"
review_wording_r6:
  date: 2026-12-19
  agent: skeptic
  verdict: pass
  checked: "Rewording only; meaning, numbers and links unchanged against the diff."
  run_check: "OpenAlex abstract re-fetched by DOI; no run of 7 or more tokens in the body is shared with it."
librarian_wording_p8: {date: 2026-12-20, runs: 2, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read by the skeptic; rewording only: every changed sentence and record line compared with the old one; numbers, units, names, dates, direction, comparison group and hedges unchanged; numbers also compared by script", verdict: pass, signature: "signature written 2026-12-27 by the orchestrator on the owner's approval, from the skeptic's verdict recorded in commit 4dd8e51; note unchanged since"}
---
## Thesis
Sharing fake news on Facebook during the 2016 campaign was uncommon. Age predicted it more strongly than anything else measured.

## Method
An original survey linked to respondents' Facebook profile data, which recorded what they shared during the 2016 United States presidential campaign. Fake news was defined by a list of domains. Record and abstract opened on OpenAlex. The sample size is not in the abstract.

## Key findings
- It was relatively rare for a user to share any article that came from a fake news domain.
- Conservatives shared more such articles than liberals or moderates; in 2016 these domains were mostly pro-Trump.
- Among users over 65, sharing of fake news articles was nearly seven times that of the youngest age group, after controls for partisanship and ideology.
- The abstract gives no overall share of users who shared.

## Replication and critique
No retraction (OpenAlex). This is independent of the Twitter panel in [[grinberg-2019-fake-news-twitter]]: different team, platform and method, same conclusion. The age pattern reappears among Twitter supersharers in [[baribi-bartov-2024-supersharers]]. Limits: a survey sample, one election, sharing only and not exposure, and a domain list that fixes what counts as fake.

## What it changes in the map
It confirms that sharing, not only exposure, is rare and skewed, and it names age as the main risk factor.

## Cards that depend on it
Exposure concentration. Who shares misinformation, see also [[brady-2017-moral-contagion]].
