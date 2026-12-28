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
librarian_twin_r2: {date: 2026-12-27, changed: "Replication and critique and map line: the outcome is described as a count of articles per person, and the skew in Table 1 of the open full text (PMC6326755, opened today) is given with this note's own arithmetic, marked as such, and its small base"}
skeptic_twin_r2: {date: 2026-12-27, checked: "git diff against 90ee892 and HEAD~1, each changed sentence against the full text of PMC6326755 opened today through NCBI efetch (Europe PMC returned a server error). Table 1 counts 1,090, 63, 12, 8, 5, 9 and 4 add to 1,191; arithmetic redone, 89 of 220 and 290 of 421, so 40% to 69%; 13 of 1,191 is 1.1%; 8.5% and most robust are in the text; the listed search terms return no concentration figure. Twitter 0.1% and nearly 80% against the OpenAlex abstract of the 2019 Twitter paper. Deps line matches a grep. One fix in place: highly skewed is the paper's phrase for the counts of all linked people, not of the 101 who shared, so the sentence was split.", verdict: minor}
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
No retraction (OpenAlex). This is independent of the Twitter panel in [[grinberg-2019-fake-news-twitter]]: different team, platform and method. The two fit together. This paper counts how many such articles each linked person shared, and most shared none: 1,090 of 1,191 (Table 1, PMC6326755, opened on 2026-12-27). The paper itself calls the spread of these counts highly skewed. Among the other 101, 63 people shared one, 25 shared two to four, nine shared 5 to 10 and four shared 11 to 50. By this note's own arithmetic on those bins, the last 13 people, 1.1% of the sample, made between about 40% and 69% of the shares, unweighted. The main text states no such figure (searched: concentrat, top, skew, tail, distribut, account for, percent, share of, majority; the supplement was not opened), and 13 people is a small base. The Twitter panel does state one: 0.1% of its people made nearly 80% of the shares. So this paper supports rarity and shows a skew in the same direction, but it has no stated figure to set beside the Twitter one. The age pattern reappears among Twitter supersharers in [[baribi-bartov-2024-supersharers]]. Limits: a survey sample, one election, sharing only and not exposure, and a domain list that fixes what counts as fake.

## What it changes in the map
On Facebook in 2016 few people passed on articles from fake news domains. Older and more conservative users did so more. Age is the predictor its authors call most robust. Its table of counts shows that a handful of people did much of the sharing; the paper states no concentration figure.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): claims: `[[fake-news-exposure-is-concentrated]]`, `[[untrustworthy-source-volume-is-concentrated]]`; cases: `[[covid-infodemic-2020]]`; frontier: `[[frontier-misinformation-and-correction]]`; other notes: `[[baribi-bartov-2024-supersharers]]`, `[[eady-2019-political-bubbles]]`, `[[grinberg-2019-fake-news-twitter]]`, `[[stray-2026-prosocial-ranking-challenge]]`.

Related library note: [[brady-2017-moral-contagion]].
