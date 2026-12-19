---
id: yu-2024-partisanship-social-media
type: source-note
title: "Partisanship on Social Media: In-Party Love Among American Politicians, Greater Engagement with Out-Party Hate Among Ordinary Users"
authors: ["Yu, Xudong", "Wojcieszak, Magdalena", "Casas, Andreu"]
year: 2024
venue: "Political Behavior, 46(2), 799-824"
doi_or_url: 10.1007/s11109-022-09850-x
verified: true
verified_via: https://api.openalex.org/works/doi:10.1007/s11109-022-09850-x
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: large-preregistered
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-13
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "wording moved further from the abstract: third key finding"
    - "2026-12-13 second pass: evidence_type changed from primary-study to large-preregistered. The abstract, re-fetched at OpenAlex, calls the project pre-registered and gives 1,195,844 tweets from 564 politicians"
    - "stale sentence fixed: the Scientific Reports paper now has a note and is linked"
    - "red-team 2026-12-13 (third pass): FAIL on wording, fixed in place. The Method list of offices repeated an 18-word run from the abstract and two Key findings bullets were near-verbatim. All three rewritten. Metadata, both numbers and the pre-registered label re-confirmed at OpenAlex and Crossref."
  redteam:
    - "2026-12-13 Phase 5 red-team, from scratch: pass. Crossref and OpenAlex re-fetched; title, three authors, Political Behavior 46(2) 799-824, online 8 January 2023, print June 2024, DOI match; is_retracted false; no Crossref update-to; CC BY confirms access open. 1,195,844 tweets, 564 elites, the office list, pre-registration, the Democrats as the opposition and the like-and-share result are all in the abstract. No 7-word run shared with the abstract. OpenAlex citing works (77) searched for comment, reply, replication, reanalysis, correction, retraction: none on this paper. frontier/review.md line 72 matches. No change."
---
## Thesis
Politicians post more praise of their own party than attacks on the other. Their audiences do the opposite of rewarding that balance: attacks on the out-party get more likes and shares.

## Method
Preregistered observational study. The authors collected 1,195,844 tweets from 564 US political elites. The set covers Congress (both chambers), people who ran for president or vice-president on a major ticket between 2000 and 2020, and Trump's Cabinet. Machine learning classified each tweet's tone toward the in-party and the out-party. Engagement was measured through likes and shares. Record and abstract opened via OpenAlex; Crossref gives online publication in January 2023 and print in June 2024.

## Key findings
- Praise of the politician's own side outnumbered attacks on the other side in what politicians posted.
- Attacks were more common from politicians far from the centre and from the party out of power, which the abstract identifies as the Democrats.
- Audiences liked and shared attacks on the other party more than praise of the politician's own party.
- The abstract gives no effect sizes.

## Replication and critique
No retraction (OpenAlex). This is an independent confirmation of the engagement result in [[rathje-2021-outgroup-animosity]], by a different team with a different classification method, in a preregistered project. Scope of the preregistration (full text and OSF registration read 2026-12-19): the engagement test was registered as an open research question with no predicted direction (RQ1, pp. 806-807; OSF registration hn2f5, dated 28 October 2020). The registered hypothesis on supply, H1, predicted that politicians would post more attacks on the other party than praise of their own (p. 805); the data showed the opposite and the paper rejects H1 (p. 813). The authors say departures from the registration are listed in Online Appendix A (p. 807, footnote 2), which was not opened. So the engagement result is a preregistered analysis, not a confirmed preregistered prediction. It also corrects the supply side: hostile content draws more engagement per post but is not most of what politicians post. The study is observational and limited to US elites on Twitter, so it shows association with engagement, not a causal effect of tone. A Spanish Twitter study with a community-level measure points the other way: [[martin-gutierrez-2024-in-party-love]].

## What it changes in the map
Gives the out-group half of the claim a second, independent leg. Adds the distinction between what is posted and what is rewarded.

## Cards that depend on it
Out-group animosity and engagement. Negative partisanship. Supply versus demand for hostile content.
