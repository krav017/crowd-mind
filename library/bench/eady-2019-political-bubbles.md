---
id: eady-2019-political-bubbles
type: source-note
title: "How Many People Live in Political Bubbles on Social Media? Evidence From Linked Survey and Twitter Data"
authors: ["Eady, Gregory", "Nagler, Jonathan", "Guess, Andrew M.", "Zilinsky, Jan", "Tucker, Joshua A."]
year: 2019
venue: "SAGE Open, 9(1)"
doi_or_url: 10.1177/2158244019832705
verified: true
verified_via: https://api.openalex.org/works?search=How%20Many%20People%20Live%20in%20Political%20Bubbles%20on%20Social%20Media%3F%20Evidence%20From%20Linked%20Survey%20and%20Twitter%20Data&per-page=1
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: primary-study
independence_group: 
shares_authors_with: [guess-2019-fake-news-facebook, guess-2023-feed-algorithms, eady-2023-ira-exposure-2016]
status: verified
author_agent: librarian
reviewer_agent: skeptic
skeptic_twin_r6: {date: 2026-12-27, checked: "git diff HEAD read. Author lists opened at OpenAlex: three names shared with guess-2019, Guess and Tucker shared with guess-2023; both links fit the last row of DECISIONS. Units of the citing cards and claims recomputed with the validator's functions, HEAD against now: as the librarian reports, no solid grade falls below the rule. Other notes that share two or more authors with this one are not linked yet; that is the librarian's to set, and no solid grade depends on it. Deps line equals a fresh grep. wording_check offline: 0 prose hits.", verdict: pass}
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched; metadata, numbers and wording compared with the opened abstract"
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. Wording-only change.", verdict: pass}
librarian_twin_r6: {date: 2026-12-27, changed: "shares_authors_with set to guess-2019 (three shared authors) and guess-2023-feed-algorithms (Guess and Tucker), from author lists opened at OpenAlex; the overlap was stated in the text but not in a field; deps line lists the citing files"}
librarian_twin_r7: {date: 2026-12-27, changed: "linked to eady-2023 (same first author); the other papers that share Nagler, Tucker or Guess are named and not linked, since they ask other questions; author lists re-read; deps line regenerated"}
skeptic_twin_r7: {date: 2026-12-27, checked: "Author lists of eady-2019 and eady-2023 opened at OpenAlex: same first author, so the link is right. The authors of the named papers read in their notes: one or two shared names on other questions, stated and not linked. echo-chambers units unchanged. wording_check offline: 0 prose hits", verdict: pass}
---
## Thesis
On Twitter, liberals and conservatives follow overlapping sets of media accounts, and many users follow no media at all. Bubbles are partial, and they are not symmetric.

## Method
A representative survey of Americans linked to respondents' public Twitter accounts. The abstract reports 1,496 respondents, 642,345 followed accounts and about 1.2 billion tweets. The authors estimated the ideology of followed accounts and of the tweets received. Record and abstract opened on OpenAlex.

## Key findings
- More than a third of respondents followed no media sources.
- Among those who did, users at opposite ends followed accounts whose ideological distributions overlapped by 51%.
- Conservatives were more likely to follow left-leaning media and political accounts than liberals were to follow right-leaning ones.
- The authors suggest these choices are tempered by habits of watching news online.

## Replication and critique
No retraction (OpenAlex). The team overlaps with other notes. Nagler, Guess and Tucker also wrote [[guess-2019-fake-news-facebook]], and Guess alone wrote [[guess-2021-online-media-diets]]. Guess and Tucker are also among the authors of the Meta 2020 papers, for example [[guess-2023-feed-algorithms]]. The data differ, but the notes are linked and count as one source. Eady is also first author of [[eady-2023-ira-exposure-2016]], so that note is linked too. Nagler and Tucker are among the authors of [[barbera-2019-who-leads-who-follows]], [[larson-2019-networks-protest]], [[asimovic-2021-facebook-deactivation-bosnia]], [[aslett-2023-online-search-misinformation]] and [[godel-2021-crowdsourced-fact-checking]], and Guess and Tucker of [[stray-2026-prosocial-ranking-challenge]]. Those ask other questions, so under the author rule of 2026-12-27 (`DECISIONS.md`) they are named here and not linked. Following an account is not the same as reading it. Twitter users are not typical of the public. The result contrasts with the interaction-network clustering in [[cinelli-2021-echo-chamber-effect]], which studied active posters on contested topics.

## What it changes in the map
It puts a number on overlap for Twitter: about half. That contradicts the claim that most users are sealed off, while leaving room for real sorting.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[echo-chambers]]`; claims: `[[echo-chambers-enclose-most-users]]`; frontier: `[[frontier-feeds-and-polarization]]`; other notes: `[[cinelli-2021-echo-chamber-effect]]`, `[[guess-2021-online-media-diets]]`, `[[stray-2026-prosocial-ranking-challenge]]`.
