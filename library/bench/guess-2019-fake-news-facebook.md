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
status: draft
author_agent: librarian
reviewer_agent:
last_checked: 2026-12-27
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
librarian_twin_r1: {date: 2026-12-27, changed: "Replication and critique and map line: the comparison with the 2016 Twitter panel now says what each paper measures (few people shared at all, against how much the heaviest sharers produced); 8.5% of linked respondents added from the open full text; deps line lists citing files"}
---
## Thesis
Sharing fake news on Facebook during the 2016 campaign was uncommon. Age predicted it more strongly than anything else measured.

## Method
An original survey linked to respondents' Facebook profile data, which recorded what they shared during the 2016 United States presidential campaign. Fake news was defined by a list of domains. Record and abstract opened on OpenAlex. The sample size is not in the abstract.

## Key findings
- It was relatively rare for a user to share any article that came from a fake news domain.
- Conservatives shared more such articles than liberals or moderates; in 2016 these domains were mostly pro-Trump.
- Among users over 65, sharing of fake news articles was nearly seven times that of the youngest age group, after controls for partisanship and ideology.
- The abstract gives no overall share of users who shared. The full text does (PMC6326755, opened on 2026-12-27): of the 1,191 respondents whose profiles could be linked, 8.5% had shared one or more.

## Replication and critique
No retraction (OpenAlex). This is independent of the Twitter panel in [[grinberg-2019-fake-news-twitter]]: different team, platform and method. The two fit together and measure different things. This paper counts who shared at all, and few did. It gives no figure for what part of all such shares came from the heaviest sharers (searched: full text for concentrat, top, account for, percent of all). The Twitter panel gives that figure: 0.1% of its people made nearly 80% of the shares. So this paper supports rarity, not concentration. The age pattern reappears among Twitter supersharers in [[baribi-bartov-2024-supersharers]]. Limits: a survey sample, one election, sharing only and not exposure, and a domain list that fixes what counts as fake.

## What it changes in the map
On Facebook in 2016 few people passed on articles from fake news domains. Older and more conservative users did so more. Age is the predictor its authors call most robust. It does not measure how concentrated the sharing was.

## Cards that depend on it
As of 2026-12-27 these files cite the note: case [[covid-infodemic-2020]]; claims [[fake-news-exposure-is-concentrated]], [[untrustworthy-source-volume-is-concentrated]]; frontier file [[frontier-misinformation-and-correction]]. Related library note: [[brady-2017-moral-contagion]].
