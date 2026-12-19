---
id: drolsbach-2023-community-fact-checked
type: source-note
title: "Diffusion of Community Fact-Checked Misinformation on Twitter"
authors: ["Drolsbach, Chiara", "Pröllochs, Nicolas"]
year: 2023
venue: "Proceedings of the ACM on Human-Computer Interaction, 7(CSCW2), 1-22"
doi_or_url: 10.1145/3610058
verified: true
verified_via: https://api.openalex.org/works?search=Diffusion%20of%20Community%20Fact-Checked%20Misinformation%20on%20Twitter&per-page=1
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-19
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched; metadata, numbers and wording compared with the opened abstract"
librarian_wording_r6:
  date: 2026-12-19
  agent: librarian
  changed:
    - before: "The authors took community fact-checks from Twitter's Birdwatch pilot, matched them to"
      after: "The authors took community fact-checks written in the Birdwatch pilot on Twitter,"
    - before: "- Misleading posts were estimated to receive 36.62% fewer retweets than not-misleading"
      after: "- The estimate is that misleading posts received 36.62% fewer retweets than"
review_wording_r6:
  date: 2026-12-19
  agent: skeptic
  verdict: pass
  checked: "Rewording only; meaning, numbers and links unchanged against the diff."
  run_check: "OpenAlex abstract re-fetched by DOI; no run of 7 or more tokens in the body is shared with it."
---
## Thesis
Whether false posts out-spread accurate ones depends on which posts get fact-checked. Among posts checked by Twitter's community fact-checkers, the misleading ones spread less.

## Method
Observational study. The authors took community fact-checks written in the Birdwatch pilot on Twitter, matched them to resharing cascades, and compared posts rated misleading with posts rated not misleading. A separate user study assessed how reliable people found the community fact-checks. Record and abstract opened on OpenAlex. The number of posts is not in the abstract.

## Key findings
- The estimate is that misleading posts received 36.62% fewer retweets than posts rated not misleading.
- Community fact-checkers tended to check posts from accounts with many followers; expert fact-checkers tend to check posts from less influential accounts.
- Virality differed across kinds of misinformation, such as factual errors, missing context and manipulated media.
- Users largely agreed with the community fact-checks.

## Replication and critique
No retraction (OpenAlex). This is the clearest direct counter-result to [[vosoughi-2018-true-false-news]]: same platform, same kind of cascade measure, opposite sign. The authors attribute the difference partly to sample selection. Limits: a pilot programme with self-selected raters, and labels from a crowd, not professionals. No replication was found in this search.

## What it changes in the map
It shows the false-news speed claim is conditional on how the sample of stories is chosen. That is a boundary condition for any card on rumor spread.

## Cards that depend on it
Rumor and misinformation cascades. Selection effects in fact-checked samples, see also [[juul-2021-cascade-size-matching]].
