---
id: urman-2021-telegram-hong-kong
type: source-note
title: "Analyzing protest mobilization on Telegram: The case of 2019 Anti-Extradition Bill movement in Hong Kong"
authors: ["Urman, Aleksandra", "Ho, Justin Chun-ting", "Katz, Stefan"]
year: 2021
venue: "PLoS ONE, 16(10), e0256675"
doi_or_url: 10.1371/journal.pone.0256675
verified: true
verified_via: https://api.openalex.org/works/doi:10.1371/journal.pone.0256675
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
librarian_twin_r7: {date: 2026-12-27, changed: "open full text read at the pages cited: sample, message count, the month-by-month leader test and its limits, police reports and link rates; the sentence on Cheng says stated, not tested; deps line lists the citing files"}
skeptic_twin_r7: {date: 2026-12-27, checked: "Full text opened at the journal: 1,806 channels (pp. 6 to 7), 3,558,662 messages, 12 clusters and May to December (p. 8), over half on police in the most cited channels (p. 13), turnover and district hubs (p. 14), 14,990 and 9,229 (p. 15) and both limits (pp. 14, 17) match. wording_check offline: 0 prose hits", verdict: pass}
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Record and abstract re-fetched by the skeptic on OpenAlex and Crossref. Title, three authors, year, PLoS ONE 16(10), e0256675 match. OpenAlex: not retracted, open access. Crossref lists no correction or retraction."
    - "Cohesive network, content on future actions and on-site information, a different dominant actor each month, 2014 leaders less prominent than local communities, and the cooldown after the National Security Law in July 2020 are all in the abstract. The note adds honest limits (public channels only, leaders could act off-platform) and marks them as its own. No numbers. evidence_type primary-study is right. Wording is not close to the abstract."
---
## Thesis
Telegram was a working tool of the 2019 Hong Kong protests. Its channel network spread protest information efficiently and had no fixed centre.

## Method
The authors collected data through Telegram's API on channels tied to the movement. They used network analysis to map how channels connect and computational text analysis of Cantonese posts to classify content. The paper is also offered as a method template for studying protest on Telegram. The open full text was read on 2026-12-27 at the pages cited below. The sample is 1,806 public channels and groups, reached by following mentions outward from one prominent activist channel (pp. 6 to 7). Topics come from 3,558,662 messages in the most central channels, sorted into 12 clusters (p. 8). To look for leaders, the authors ranked channels month by month from May to December 2019 and asked whether any stayed on top (p. 8).

## Key findings
The first five points are from the abstract. The rest are from the full text.
- The network was cohesive, which let protest information travel fast.
- Most content was about planned actions and live on-site reports, such as where police were.
- Different actors dominated the network each month. The authors read this as the absence of one leader.
- Media and civic organizations that led in 2014 were less prominent than local community channels.
- Activity cooled after the National Security Law took effect in July 2020.
- Over half of the messages in the most cited channels reported where police were (p. 13).
- The top positions changed hands often, and district channels were important hubs (p. 14). Many messages said that the channel posting them was no command post (p. 15).
- New links between channels averaged 14,990 a day in the four months before the National Security Law and 9,229 a day in the three months after it (p. 15).

## Replication and critique
OpenAlex shows no retraction. Public channels are visible; private groups and the LIHKG forum are not in this data, so the picture of coordination is partial. Month-to-month turnover in central channels fits a leaderless movement but does not prove it, since leaders could act off-platform. The authors say so themselves: they can test for lasting dominance by a channel, not for a person who ran several channels, and they saw no private groups (pp. 14, 17). [[cheng-2022-total-mobilization-from-below]] also calls the movement leaderless (pp. 630, 646), but it states this and does not test it, so it is not a second test. I found no direct replication.

## What it changes in the map
It gives trace evidence for decentralized, real-time coordination, the pattern that [[bennett-2012-connective-action]] describes in theory. It also dates a drop in online activity to a legal shock.

## Cards that depend on it
As of 2026-12-27 these files cite the note (grep of `map`, `ledger`, `cases`, `frontier`, `mind`, `synthesis`, `exams`, `methods`, `applications`): cards [[networked-protest]]; claims [[social-media-lowers-protest-coordination-costs]]; cases [[hong-kong-protests-2019]]; frontier files [[frontier-movements-and-mobilization]], [[hypothesis-protest-news-not-calls]], [[review]].
