---
id: hosseinmardi-2021-radical-content-youtube
type: source-note
title: "Examining the consumption of radical content on YouTube"
authors: ["Hosseinmardi, Homa", "Ghasemian, Amir", "Clauset, Aaron J.", "Mobius, Markus", "Rothschild, David M.", "Watts, Duncan J."]
year: 2021
venue: "Proceedings of the National Academy of Sciences, 118(32), e2101967118"
doi_or_url: 10.1073/pnas.2101967118
verified: true
verified_via: https://api.openalex.org/works/doi:10.1073/pnas.2101967118
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group:
status: draft
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-14
critscan_fix:
  date: 2026-12-14
  found: "Same-group companion study: Hosseinmardi, Ghasemian, Rivera-Lanas, Horta Ribeiro, West and Watts 2024, 'Causally estimating the effect of YouTube's recommender system using counterfactual bots', PNAS 121(8), e2313377121, doi 10.1073/pnas.2313377121 (abstract at OpenAlex, metadata at Crossref). Bots that followed only recommendations consumed less partisan content than bots replaying real users, and the sidebar dropped a partisan history within about 30 videos. Covers the recommender after the 2019 changes, which this note said the 2016-2019 panel could not address. Also checked and dismissed: Zhou and Mengoni 2022 (doi 10.1109/wi-iat55865.2022.00068), a comment-network study of vaccine videos that does not re-examine this paper."
  changed: "Replication and critique records the companion study and narrows the limit about post-2019 data. Findings unchanged. Status lowered to draft for skeptic re-check."
---
## Thesis
The claim that YouTube's recommender pulls users toward the far right does not fit browsing data. Viewing of political video mostly follows tastes that users show across the whole web.

## Method
An observational panel study. The authors used a representative panel of more than 300,000 Americans with individual browsing records, on and off YouTube, from January 2016 to December 2019. Political news channels were labeled by type. Abstract read on OpenAlex. The study is large but not preregistered and not an experiment.

## Key findings
- News viewing on YouTube is dominated by mainstream, largely centrist sources.
- Far-right viewers are a small and stable share of news viewers. They are more engaged than average.
- "Anti-woke" content grew steadily. Its viewers also consume far-right content off the platform.
- The authors found no evidence that recommendations systematically cause far-right viewing.
- They found no clear evidence that anti-woke channels act as a gateway.
- Exact shares are not in the abstract. Not verified.

## Replication and critique
- No retraction on the OpenAlex record.
- A second team with survey-linked browsing data reached a compatible result: extremist viewing concentrates among already resentful users and arrives mostly by subscriptions and outside links: [[chen-2023-youtube-subscriptions]].
- Evidence on the other side. A comment-based audit of 349 channels reported that users move over time from milder to more extreme channels (Ribeiro and colleagues 2020, DOI 10.1145/3351095.3372879). An audit with 100,000 automated accounts found that problematic channels were at most 2.5% of recommendations but reached over 36.1% of the accounts (Haroon and colleagues 2023, DOI 10.1073/pnas.2213020120). Both abstracts were read on OpenAlex by the skeptic. Neither has a source note yet, so neither may be cited by a card.
- Limits, read by the skeptic in the preprint text (https://arxiv.org/pdf/2011.12843): the panel records what people watched, not what was recommended and ignored. It covers desktop browsing only, in one country. Channel labels are a rough proxy for the content of single videos. The data stop in December 2019, so they say little about the recommender after that date. Absence of a systematic effect does not rule out effects on a few users.
- Companion study by the same first and last authors, so not independent: Hosseinmardi and colleagues 2024, PNAS 121(8), e2313377121, doi 10.1073/pnas.2313377121 (abstract read at OpenAlex, record at Crossref). It addresses the missing counterfactual with "counterfactual bots". Bots that replayed real users' viewing were compared with bots that then followed only the recommender. On average, following only the recommender led to less partisan viewing, most clearly for heavy partisan consumers. When a bot switched to moderate content, the sidebar dropped its partisan history within roughly 30 videos; homepage recommendations shifted more slowly. The authors limit the claim to the period after YouTube's 2019 algorithm changes. This answers part of the limit above: it is evidence about the recommender after 2019. It is a bot design, not a panel of people, and it shares authors with this paper. No note exists for it yet.
- No direct reply to or reanalysis of this paper was found (searched: OpenAlex citing-work titles with comment, reply, critique or re-examining; OpenAlex search "Hosseinmardi YouTube" with comment, reply, critique or reanalysis, 2026-12-14). A 2022 paper titled as a re-examination of the YouTube echo chamber (Zhou and Mengoni, doi 10.1109/wi-iat55865.2022.00068, abstract read at OpenAlex) studies comment networks on vaccine videos and does not test this paper's claims.

## What it changes in the map
It is the strongest counter-evidence to the "rabbit hole" version of engagement ranking. Demand, not only the algorithm, explains what people watch. It matches the null attitude results in [[guess-2023-feed-algorithms]].

## Cards that depend on it
Engagement ranking; algorithmic amplification.
