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
independence_group: penn-css-nielsen-panel
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
critscan_fix:
  date: 2026-12-14
  found: "Same-group companion study: Hosseinmardi, Ghasemian, Rivera-Lanas, Horta Ribeiro, West and Watts 2024, 'Causally estimating the effect of YouTube's recommender system using counterfactual bots', PNAS 121(8), e2313377121, doi 10.1073/pnas.2313377121 (abstract at OpenAlex, metadata at Crossref). Bots that followed only recommendations consumed less partisan content than bots replaying real users, and the sidebar dropped a partisan history within about 30 videos. Covers the recommender after the 2019 changes, which this note said the 2016-2019 panel could not address. Also checked and dismissed: Zhou and Mengoni 2022 (doi 10.1109/wi-iat55865.2022.00068), a comment-network study of vaccine videos that does not re-examine this paper."
  changed: "Replication and critique records the companion study and narrows the limit about post-2019 data. Findings unchanged. Status lowered to draft for skeptic re-check."
  resolved: "2026-12-14, skeptic, verdict minor. Companion study abstract re-opened at OpenAlex (W4391773993, PNAS 121(8), e2313377121, 13 February 2024, six authors including Hosseinmardi, Ghasemian and Watts): counterfactual bots, less partisan consumption when following only the recommender, strongest for heavy partisan consumers, sidebar forgets within roughly 30 videos, homepage slower, claim limited to the period since the 2019 changes. All match. Zhou and Mengoni abstract re-opened (WI-IAT 2022, pp. 415-422): comment networks on 1,646 COVID-19 vaccine videos; it does not test this paper. Fixed in place: two runs shared with the 2021 abstract (panel sentence) reworded; retraction line given a searched list."
redteam_round4:
  date: 2026-12-14
  verdict: pass
  auditor: skeptic
  checks:
    - "Re-audited from scratch. OpenAlex W3189072387 (not retracted) and Crossref (PNAS 118(32) e2101967118, six authors) re-fetched; abstract matches every finding; no 7-word run shared with it."
    - "Comparison notes checked: Ribeiro 2020 (349 channels) and Haroon 2023 (100,000 sock puppets, 2.5%, 36.1%) abstracts; Hosseinmardi 2024 companion confirmed."
    - "Citing works screened by title (about 290): no reply, reanalysis or failed replication. Closest, abstracts opened: Brown and colleagues 2026 Political Communication (audit, no radicalization pathway, a push toward moderately conservative content) and Liu and colleagues 2025 PNAS (limited polarization); both agree in direction and are not critiques."
redteam_r6:
  date: 2026-12-19
  auditor: skeptic
  part: gate 5 red-team round 6, part B
  verdict: minor
  opened:
  - 'Crossref https://api.crossref.org/works/10.1073/pnas.2101967118 and OpenAlex W3189072387: title, six authors, PNAS 118(32) e2101967118, 2 August 2021, is_retracted false, no update-to. Abstract matches every Key findings bullet.'
  - 'arXiv preprint 2011.12843 (10 pages), p. 9 limits: desktop only, labels a proxy, recommended-but-not-chosen videos unseen. Match.'
  - 'Ribeiro 2020, Haroon 2023 and the 2024 companion abstracts re-fetched at OpenAlex: 349 channels; 2.5% and 36.1%; about 30 videos. Match.'
  - '298 citing works screened by title: no reply, reanalysis or failed replication.'
  - 'Citing files read: frontier-feeds-and-polarization, frontier/review.md, chen-2023 note, horta-ribeiro-2023 note, ledger and card mentions. No false citing sentence about this note.'
  fixes:
  - 'Key findings, fifth bullet reworded: it shared a six-word run with the preprint text (p. 8).'
  - independence_group set to penn-css-nielsen-panel. The horta-ribeiro-2023-parler-deplatforming note carries that group and says (Replication and critique) that this note shares the lab and the Nielsen panel and counts as the same group; the field here was empty.
  advisory:
  - The Yesilada and Lewandowsky 2022 review (Internet Policy Review 11(1), PDF p. 9) counts the 2020 preprint of this paper as one of its two studies that did not implicate the recommender, and (p. 16) as one of only two studies that followed real users. Worth a line in Replication and critique.
  - allen-2020-fake-news-ecosystem has an empty independence_group although the horta-ribeiro note names it as the same group.
librarian_fix_r6:
  date: 2026-12-19
  answers: redteam_r6 advisory (verdict minor)
  opened:
    - "https://policyreview.info/pdf/policyreview-2022-1-1652.pdf (HTTP 200, 22 pages): pp. 9, 13 to 14, 15, 16 and 20 read for this note."
    - "https://arxiv.org/pdf/2011.12843v1 (HTTP 200, 29 pages) and https://export.arxiv.org/api/query?id_list=2011.12843 (HTTP 200): first-version title matches the review's reference; limits paragraph on p. 8."
    - "https://api.openalex.org/works/doi:10.1073/pnas.2101967118 (HTTP 200): record and abstract."
  changes:
    - "One bullet added to Replication and critique: the review counts the 2020 preprint among its 2 studies that did not implicate the recommender (p. 9), names this panel as one of only two real-user studies (p. 16), and misstates one of the paper's limits (p. 16 against preprint version 1, p. 8)."
  not_confirmed:
    - "The review's Supplementary Materials S1 to S4 not opened."
  wording_check: "No run of 7 or more tokens shared with the review PDF, the preprint text or the abstract in the added text (script check, body and this block)."
review_r6_fix:
  date: 2026-12-19
  reviewer: skeptic
  verdict: minor
  answers: "librarian_fix_r6"
  opened:
    - "https://policyreview.info/pdf/policyreview-2022-1-1652.pdf (HTTP 200, 22 pages): pp. 9, 13 to 17 and 20 read."
    - "https://arxiv.org/pdf/2011.12843v1 (HTTP 200, 29 pages by pdfinfo, created 26 November 2020; page 10 holds only three references, read): pp. 1, 2, 8, 9 and 12. https://arxiv.org/pdf/2011.12843v2 (HTTP 200, 10 pages): limits paragraph."
    - "https://api.crossref.org/works/10.1073/pnas.2101967118 and https://api.openalex.org/works/doi:10.1073/pnas.2101967118 (both HTTP 200): six authors, PNAS 118(32), e2101967118, no update-to, not retracted; abstract."
    - "OpenAlex records for 10.1145/3351095.3372879, 10.1073/pnas.2213020120, 10.1073/pnas.2313377121 and 10.1109/wi-iat55865.2022.00068 (all HTTP 200): abstracts."
    - "OpenAlex cites filter for W3189072387 (HTTP 200): 298 works, titles screened."
  checked:
    - "Added bullet. Review p. 9: Hosseinmardi and colleagues 2020 is one of the two studies that did not implicate the recommender; 14 did and 7 were mixed. Review p. 20: the reference title is the first-version title of arXiv 2011.12843. Review p. 16: this panel and Chen and colleagues 2021 are named as the only two studies that followed real users. All match."
    - "Recorded review error confirmed. Review p. 16 says the panel-based technique lets researchers see recommended videos that viewers did not pick, and attributes this to Hosseinmardi and colleagues 2020. Preprint version 1, p. 8, limits paragraph, says the method does not allow that. Version 2 says the same."
    - "Rest of the body against the abstracts: over 300,000 panelists, January 2016 to December 2019; the five Key findings; 349 channels; 100,000 sock puppets, 2.5% and 36.1%; counterfactual bots, roughly 30 videos, since the 2019 changes; 1,646 vaccine videos. Limits against preprint version 2: channel labels an imperfect proxy, recommended-but-not-chosen videos unseen, desktop only. All match."
    - "Wording: no run of 7 tokens shared with the review PDF, either preprint version or the five abstracts. Quoted terms are two source terms of one or two words."
    - "Critique check: Crossref update-to empty; OpenAlex not retracted; 298 citing titles screened; the only re-examination title is the Zhou and Mengoni paper already recorded."
  fixes:
    - "librarian_fix_r6, opened: the first-version PDF was recorded as 19 pages; pdfinfo gives 29 (10 of main text and references, then the supplement). Corrected."
  not_checked:
    - "The published PNAS full text; the review Supplementary Materials S1 to S4."
librarian_twin_r7: {date: 2026-12-27, changed: "Replication: the Ribeiro and Haroon audits are described in full from their abstracts and no longer called evidence on the other side, since neither shows that recommendations cause extremist viewing; deps line lists the citing files"}
skeptic_twin_r7: {date: 2026-12-27, checked: "Abstracts of Ribeiro 2020 and Haroon 2023 opened at OpenAlex; all figures match. Fixed in place: the Haroon abstract also finds a growing share of problem channels along the trail, most for very right-leaning accounts; the note had left that half out. wording_check offline: 0 prose hits", verdict: minor}
---
## Thesis
The claim that YouTube's recommender pulls users toward the far right does not fit browsing data. Viewing of political video mostly follows tastes that users show across the whole web.

## Method
An observational panel study. The authors used browsing records from a representative US panel of over 300,000 people, covering viewing both on YouTube and elsewhere on the web between January 2016 and December 2019. Political news channels were labeled by type. Abstract read on OpenAlex. The study is large but not preregistered and not an experiment.

## Key findings
- News viewing on YouTube is dominated by mainstream, largely centrist sources.
- Far-right viewers are a small and stable share of news viewers. They are more engaged than average.
- "Anti-woke" content grew steadily. Its viewers also consume far-right content off the platform.
- The authors found no evidence that recommendations systematically cause far-right viewing.
- Nor did they find clear evidence that "anti-woke" viewing leads people on to the far right.
- Exact shares are not in the abstract. Not verified.

## Replication and critique
- No retraction (searched: OpenAlex `is_retracted` field and Crossref update relations for the DOI, 2026-12-14).
- A second team with survey-linked browsing data reached a compatible result: extremist viewing concentrates among already resentful users and arrives mostly by subscriptions and outside links: [[chen-2023-youtube-subscriptions]].
- Where a 2022 systematic review puts this paper. Yesilada and Lewandowsky (Internet Policy Review 11(1), doi 10.14763/2022.1.1652; 22-page PDF read 2026-12-19) class the 2020 arXiv preprint of this paper as one of only 2 of their 23 studies that did not implicate the recommender; 14 did and 7 were mixed (p. 9; reference list, p. 20, whose title matches arXiv 2011.12843 version 1). They name this panel and the 2021 report behind [[chen-2023-youtube-subscriptions]] as the only two studies that followed real users (p. 16). The review is therefore not evidence separate from these two panels, and its 14-7-2 count should not be set against them. One sentence in the review reverses a limit of this paper: it says the panel method lets researchers see videos that were recommended and not chosen (p. 16), where the preprint says it cannot (version 1, p. 8).
- Two audits that are often set against this paper (both abstracts re-read at OpenAlex, 2026-12-27; no source note for either, so neither may be cited by a card).
  - Ribeiro and colleagues 2020 (DOI 10.1145/3351095.3372879) followed commenters on 349 channels, through more than 72 million comments, and found that people move over time from milder to more extreme channels. They also examined over 2 million recommendations from May to July 2019. Alt-lite videos were easy to reach from channels of the Intellectual Dark Web; alt-right videos could be reached only through recommended channels, not recommended videos.
  - Haroon and colleagues 2023 (DOI 10.1073/pnas.2213020120) used 100,000 automated accounts. Recommendations matched the account's politics, more so further along the trail for right-leaning accounts, but did not grow meaningfully more extreme. Problematic channels were at most 2.5% of recommendations, yet over 36.1% of the accounts met them; their share grew further along the trail, most of all for very right-leaning accounts.
  - What this means. The first shows movement among people who comment, the second what is on offer to bots. Neither shows that recommendations cause people to watch extremist videos, so neither contradicts this paper directly.
- Limits, read by the skeptic in the preprint text (https://arxiv.org/pdf/2011.12843): the panel records what people watched, not what was recommended and ignored. It covers desktop browsing only, in one country. Channel labels are a rough proxy for the content of single videos. The data stop in December 2019, so they say little about the recommender after that date. Absence of a systematic effect does not rule out effects on a few users.
- Companion study by the same first and last authors, so not independent: Hosseinmardi and colleagues 2024, PNAS 121(8), e2313377121, doi 10.1073/pnas.2313377121 (abstract read at OpenAlex, record at Crossref). It addresses the missing counterfactual with "counterfactual bots". Bots that replayed real users' viewing were compared with bots that then followed only the recommender. On average, following only the recommender led to less partisan viewing, most clearly for heavy partisan consumers. When a bot switched to moderate content, the sidebar dropped its partisan history within roughly 30 videos; homepage recommendations shifted more slowly. The authors limit the claim to the period after YouTube's 2019 algorithm changes. This answers part of the limit above: it is evidence about the recommender after 2019. It is a bot design, not a panel of people, and it shares authors with this paper. No note exists for it yet.
- No direct reply to or reanalysis of this paper was found (searched: OpenAlex citing-work titles with comment, reply, critique or re-examining; OpenAlex search "Hosseinmardi YouTube" with comment, reply, critique or reanalysis, 2026-12-14). A 2022 paper titled as a re-examination of the YouTube echo chamber (Zhou and Mengoni, doi 10.1109/wi-iat55865.2022.00068, abstract read at OpenAlex) studies comment networks on vaccine videos and does not test this paper's claims.

## What it changes in the map
It is the strongest counter-evidence to the "rabbit hole" version of engagement ranking. Demand, not only the algorithm, explains what people watch. It matches the null attitude results in [[guess-2023-feed-algorithms]].

## Cards that depend on it
As of 2026-12-27 these files cite the note (grep of `map`, `ledger`, `cases`, `frontier`, `mind`, `synthesis`, `exams`, `methods`, `applications`): card [[engagement-ranking]]; claims [[algorithms-drive-polarization]], [[echo-chambers-enclose-most-users]], [[identity-first-sorting-by-feeds]]; frontier files [[frontier-feeds-and-polarization]], [[frontier-misinformation-and-correction]], [[frontier-movements-and-mobilization]], [[review]].
