---
id: dahlke-2026-ai-untrustworthy-websites-2024
type: source-note
title: "Exposure to (AI-Generated) Untrustworthy Websites in the 2024 U.S. Presidential Election"
authors: ["Dahlke, Ross", "Moore, Ryan Christopher", "Hancock, Jeffrey"]
year: 2026
venue: "PsyArXiv preprint (Center for Open Science), version 1, posted 2026-02-11"
doi_or_url: 10.31234/osf.io/qtdmg_v1
verified: true
verified_via: https://api.crossref.org/works/10.31234/osf.io/qtdmg_v1
verified_on: 2026-12-14
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: moore-dahlke-hancock-yougov-pulse
status: draft
author_agent: librarian
reviewer_agent:
last_checked: 2026-12-14
---
## Thesis
Fewer Americans landed on untrustworthy news sites during the 2024 election than in 2020 or 2016, but those who did went back more often. Sites written mostly by AI reached more people than in 2020, yet they made up a tiny share of untrustworthy traffic and showed no clear age or party skew.

## Method
Preregistered study (OSF registration 10.17605/OSF.IO/CS3Z6, p. 5) by the team that ran the 2020 wave, [[moore-2023-untrustworthy-websites-2020]].

- Sample: 1,069 US adults recruited by YouGov (p. 25), with about 6 million logged visits (abstract, p. 2; p. 5). YouGov Pulse software on phones, computers and tablets logged visited URLs from 8 October to 12 November 2024, a window running from a month ahead of the 5 November vote to a week past it. A two-wave survey added demographics and politics. Survey weights were used for national estimates (p. 25).
- General untrustworthy list: 2,573 domains. It starts from the Grinberg and Allcott-Gentzkow lists used for 2016 in [[guess-2020-untrustworthy-websites]], adds the NewsGuard domains used in 2020, then 777 domains NewsGuard rated after 2020 (p. 26). The 2020 figures use the 2020 list and the 2024 figures the larger 2024 list (p. 27).
- **How a site counts as AI-generated.** A separate list of 810 domains from NewsGuard's database of unreliable AI-generated news sites (pp. 6 and 26). NewsGuard lists a site there only if all four hold: much of its content is produced by AI; it shows signs of publication without real human checking, such as chatbot error messages left in articles; a typical reader could take it for human journalism; and it does not disclose the AI origin. The authors did not judge individual articles. Any visit to a listed domain counts as exposure (p. 27).
- Referrers: a platform counts as the referrer if it was visited within the three visits and 30 seconds before the untrustworthy visit (p. 15).
- Comparisons with 2016 and 2020 reuse those waves' YouGov Pulse data and design (pp. 6, 25).

Record checks: Crossref (title, three authors with ORCIDs, posted 2026-02-11, CC0 licence, abstract), OSF preprint API https://api.osf.io/v2/preprints/qtdmg_v1/ (version 1, latest version, preregistration and data links), OpenAlex W7128615445 (not retracted, 3 citing works). Full text read in the 131-page PDF (main text plus supplement) at https://osf.io/download/jnakm/. Page numbers below are the PDF's own printed numbers.

## Key findings
- Share of US adults who visited at least one untrustworthy site: 16.5% in 2024 (95% CI 13.7% to 19.4%), against 26.1% in 2020 and 44.3% in 2016 (p. 7). The fall holds at exposure thresholds from 1 visit to over 50 (p. 8).
- Among the exposed, mean visits roughly doubled, from 22.8 in 2020 to 46.0 in 2024 (95% CI 23.4 to 68.6; one-tailed P = 0.029). Mean visit length stayed near 53 to 55 seconds (p. 8). The authors read this as exposure concentrating in fewer, heavier users.
- Visits to mainstream hard-news sites did not fall over the same period (p. 8), so the drop is not just less news reading.
- Age and party: 24.8% of those aged 65 and over were exposed against 13.8% of those aged 18 to 29 (p. 9). With controls the age gap was no longer significant, unlike 2016 and 2020 (p. 10). Republicans 27.2% against Democrats 8.3% (p. 11).
- Referrers: Twitter/X's share of referrals to untrustworthy sites rose from 0.8% to 2.3%. Facebook fell from 2.7% to 2.1%; Google rose from 4.4% to 6.0%; YouTube from 0.8% to 4.5% (p. 15).
- **AI-generated sites.** 6.5% of Americans visited at least one in 2024 (95% CI 4.6% to 8.5%), against 2.6% in 2020 (95% CI 1.3% to 4.0%; one-tailed P < 0.001) (p. 16; also pp. 7, 22 and Supplement S1, p. S-4). Both figures are in the paper itself.
- AI-generated sites made up 1.6% of untrustworthy visits in 2024 against 2.1% in 2020 (p. 16). The preregistered prediction of a rise failed; an exploratory two-sided test found a significant fall (Supplement S1, pp. S-4 to S-5).
- Visits to AI-generated sites were not longer than visits to other untrustworthy sites: 44 against 53 seconds, not significant (p. 17). The predicted age and party gaps for AI-generated sites were not supported (pp. 17-18).
- Exploratory: partisans' guesses of their own untrustworthy share tracked their logs; nonpartisans' did not. Higher digital literacy went with more exposure (p. 20).

## Replication and critique
No retraction (OpenAlex). Only version 1 exists on OSF, and no journal version was found on Crossref or OpenAlex as of 2026-12-14. OpenAlex lists 3 citing works; none is a reply or critique. An OpenAlex search for comments on AI-generated untrustworthy websites since 2025 found none.

Not independent of [[moore-2023-untrustworthy-websites-2020]]. Same three authors, same panel provider and design, and the 2020 comparison data are that paper's. Note a small mismatch: this paper gives 26.1% exposed in 2020 (p. 7), while the 2023 abstract gives 26.2%.

Limits stated by the authors (p. 24):
- Domain-level coding. Reliable outlets that host some false articles are missed, and so is AI-generated material on mainstream sites.
- Browser logs miss app feeds, in-app video and messaging. Content seen without clicking out is invisible.
- New or short-lived AI sites may vanish before NewsGuard lists them.
- No outcome data: exposure is not shown to change belief or behaviour.

Further limits noted here:
- The AI category is only as good as one commercial rater's list. The four criteria rest on visible traces such as leftover chatbot text, so carefully edited AI sites would be missed.
- The pages read do not say how the 2020 AI-generated baseline was built. If the 2024 list was matched against 2020 logs, it would count domains whose content changed after 2020. The paper itself dates the surge of synthetic articles on such sites to after ChatGPT's late-2022 release (p. 5, citing Hanley and Durumeric). Treat the 2.6% baseline, and so the rise to 6.5%, with caution until the authors explain it.
- The general list grew from 1,796 to 2,573 domains between waves (p. 26). A larger list should raise measured exposure, so the decline is if anything understated.
- The rise in visits among the exposed has a wide interval (23.4 to 68.6) and a one-tailed test (p. 8).
- The results agree with [[simon-2023-misinformation-reloaded]], which the paper cites (reference 2) and which argued that fears about generative AI and misinformation were overblown.

## What it changes in the map
It adds a third point to the 2016-2020-2024 browsing series: the exposed share keeps falling while the exposed few visit more. That supports the concentration pattern in [[grinberg-2019-fake-news-twitter]] and [[altay-2026-misinformation-prevalence-review]]. It is the first behavioural estimate in the library of reach for AI-written news sites. In 2024 that reach was real but small, and AI sites did not displace older untrustworthy sources. It says nothing about AI content inside platforms or private apps, which is where the authors think the activity may have moved.

## Cards that depend on it
None yet. Candidate users: the misinformation-spread card in branch 7 and the frontier note on generative AI and misinformation, both owned by the theorist.
