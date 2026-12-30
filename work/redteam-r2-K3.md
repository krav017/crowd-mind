# Red-team round 2, part K3

Date: 2026-12-28. Auditor: skeptic. Round: 2. Seed and sample: as set in `work/redteam-r2-parts.md`, heading "K3 (5)". No repo file was edited.

## Counts

- Units: 5
- Pass: 4
- Minor: 0
- Fail: 1 (0 firm, 1 JC)
- Fail rate: 1 of 5 = 20.0%
- Could not audit: 0

## Table

| # | unit | verdict | class | firmness | finding |
|---|---|---|---|---|---|
| 1 | `ledger/claims/outrage-is-socially-reinforced-online.md` | fail | W49 | JC | Line 46 gives the browser-tool result (own posts 25% to 30% less toxic) as the whole evidence for the exposure rival. The library holds two Nextdoor trials of 100,000 users each that hid offensive content and found no change in offensive posts or comments created. Two frontier files set the two side by side; the claim does not. The same line calls the browser-tool paper "a working paper"; it is now forthcoming in the American Economic Review. |
| 2 | `ledger/claims/prebunking-durability.md` | pass | | na | All 12 notes opened; every number matches the note; 14 abstracts and one open full text re-opened and match; five absence lines hold; grade contested is right in units (3 for, 5 against). |
| 3 | `ledger/claims/time-ordered-feed-leaves-affective-polarization-unchanged.md` | pass | | na | All notes opened; numbers match the notes, the abstracts and the open full text of the X trial; both grade rows are in `ledger/changelog.md` lines 43-44; absence lines hold. Both erratum texts returned 403 and were not re-opened. |
| 4 | `ledger/claims/untrustworthy-source-volume-is-concentrated.md` | pass | | na | All 11 notes opened; the Meta, DeVerna, Guess 2020, Guess 2019 and Chen figures re-read in open full texts and match; grade solid holds on the strict count (2 units, one large preregistered); five absence lines hold. One held neighbour is not cited (see the note under "Observations"). |
| 5 | `ledger/claims/war-of-the-worlds-mass-panic.md` | pass | | na | All 9 notes opened; the Slate essay, the National Archives article, the journal abstract, the reprint of the 2008 essay and the Open Library record re-opened and match every figure; grade dead rests on archival records, with the single-author-pair limit stated. |

## Method used on every unit

1. Claim read in full. Every note in `supporting`, `opposing` and the body opened; `verified: true` confirmed on each.
2. Every sentence compared with its note. Abstracts re-opened at OpenAlex (Crossref, Europe PMC or the arXiv API where OpenAlex holds none). Open full texts opened for load-bearing numbers.
3. `python3 tools/carryback.py --unit <slug> --min-score 3` run; each candidate read against the claim.
4. "Replication and critique" of every cited note read. Sibling files (card, frontier file, case, parent claim) checked for the grade label and for evidence the claim lacks.
5. Every absence, "only one" and "no independent" line tried by grep over `library/` and by an OpenAlex search.
6. Grade re-applied in independent units. `grade_history` compared with `ledger/changelog.md`.
7. Crossref `updated-by` opened for the key DOIs; OpenAlex retraction flags read.
8. `python3 tools/wording_check.py --offline --cross --paths <file>`: 0 prose hits on all five.

## Unit 1: `ledger/claims/outrage-is-socially-reinforced-online.md` (fail, W49, JC)

**Evidence.**

- Claim line 46: "Exposure is a rival to reward. When a browser tool hid toxic posts for six weeks, users' own posts and comments became 25% to 30% less toxic on two platforms (`beknazar-yuzbashev-2025-toxic-content-engagement`, a working paper)." No other study is given for this rival.
- `library/frontier-2020s/gruning-2026-nextdoor-filtering.md` (verified true, status verified), Key findings, lines 76-80: two randomized trials inside Nextdoor with 100,000 users each. Views of offensive comments fell 12% in Study 1 and views of offensive posts fell 95% in Study 2. No production measure moved: Study 1 p from .160 to .935; Study 2 p from .243 to .985 for six production measures, "including offensive posts and comments created". Line 87: no preregistration.
- arXiv record opened today (`https://export.arxiv.org/api/query?id_list=2607.21853`): the abstract says filtering changed neither platform visits nor content consumption nor content production.
- Siblings that carry both: `frontier/frontier-feeds-and-polarization.md` line 229 and `frontier/hypothesis-hostility-edge-from-ranking.md` line 263. The ledger claim cites neither the note nor the null. `tools/carryback.py` does not surface the note for this unit, which is why the sweep missed it.
- Effect: the exposure rival reads as supported by its only test. In the library it has one result for and one larger null. The grade does not move.
- Second point, same line. The label "a working paper" is stale. Opened today: the DataCite record `https://api.datacite.org/dois/10.82444/warw.35249689` (Warwick deposit of 2026-12-09, IsPublishedIn ISSN 0002-8282, version link to aeaweb id 10.1257/aer.20250068) and the AEA page `https://www.aeaweb.org/articles?id=10.1257/aer.20250068` (200), which lists the paper as forthcoming in the American Economic Review. Crossref and OpenAlex return 404 for that DOI, so it is not yet registered.

**Everything else in the unit passes.** 13 notes opened; all numbers match (7,331 users, 12.7 million tweets, 240 people; more than 1 million posts, more than 4,000 people, n = 176; 2,000 Bluesky users). Turner 2026 and Ryu and Lee 2025 abstracts re-opened at OpenAlex and match line 49; neither has a note, as the claim says. Works citing the 2021 paper searched at OpenAlex for a replication of the outrage design: none found, so the "no independent replication" lines hold. Grade contested is right: one lab, no replication.

**Exact correction.** Line 46, after the browser-tool sentence, add: "Two trials inside Nextdoor, each with 100,000 users, hid offensive content (views down 12% and 95%) and found no change in the offensive posts or comments users created (`gruning-2026-nextdoor-filtering`, Key findings 4.2 and 5.2; a preprint with no preregistration). So the exposure rival has one result for it and one larger null." Change "a working paper" to "accepted at the American Economic Review, forthcoming; the AEA forthcoming page was opened on 2026-12-28". Grade stays contested. The note's own line "Working paper, not peer reviewed as of 2026-12-13" needs the same update by the librarian.

## Observations on passed units (no verdict change)

- **Unit 4.** Line 49 says the Twitter exposure figure rests on one study. That holds for listed untrustworthy sources. A held note measures the same skew on the same platform and year for a neighbouring content class: `library/frontier-2020s/eady-2023-ira-exposure-2016.md` line 72, 70% of exposures to Russian troll accounts fell on 1% of users (1,496 respondents). The Meta paper itself sets the two figures side by side (full text, Europe PMC PMC13418747, opened today). The claim could name it as a neighbour outside the sentence. It is not an independent unit on the strict author count: Tucker is among the 30 authors of the Meta paper (OpenAlex author list opened today). Not a fail: the line is true as worded and the omission understates the support.
- **Unit 4.** Solid on the strict count means the general sentence. Each sub-figure (Twitter exposure; Facebook and Instagram) rests on one study, and the claim says so in Limits.
- **Unit 5.** The ratings and hospital figures rest on one essay by one author pair, not peer reviewed. The claim says so. Dead is a seed grade with no changelog row, which is consistent: the changelog logs changes only.

## Not re-opened

- Unit 1: Brady 2023 overperception abstract (OpenAlex holds none); the Carriere 2026 replication report text (the Zenodo record's abstract field holds only the citation).
- Unit 2: Pennycook 2024 abstract (OpenAlex holds none), so the 7,286 figure rests on the notes.
- Unit 3: both erratum texts, 10.1126/science.adu8261 and 10.1126/science.aeh2575 (science.org answered 403; OpenAlex and Europe PMC hold the records with no text). Brady 2026 abstract (OpenAlex none; nature.com answered 503). Gauthier Supplementary Table 2.16. Guess 2023 full text.
- Unit 4: the Altay 2026 PDF (OSF download answered 403). The Crossref abstract was opened and confirms 443 studies and the 70% median; "5 of 19", "37% to 80%" and "13 of 19" rest on the note. Abstracts of Guess 2020 and Moore 2023 are absent at OpenAlex; Guess 2020 was read in full text at Europe PMC and Moore 2023 in the Europe PMC abstract. Dahlke 2026 page numbers come from the note; the published abstract was opened and matches the main figures.
- Unit 5: Cantril 1940, Campbell 2010 chapter 2, Schwartz 2015 and the Hayes and Battles full text were not read (the claim says the same). The Chronicle page of the 2008 essay was not requested; the reprint excerpt was opened.

## Outside finds (no library note; never a fail)

Unit 1:
- The browser-tool paper is forthcoming in the American Economic Review (DataCite 10.82444/warw.35249689; AEA id 10.1257/aer.20250068, page opened). The library note still calls it a working paper.
- Jiang, Luceri, Walther and Ferrara 2023, "Social Approval and Network Homophily as Motivators of Online Toxicity", SSRN 10.2139/ssrn.4614257. Title only; no abstract at OpenAlex.
- McLoughlin and colleagues 2024, Science, 10.1126/science.adl2829. Same lab as the 2021 paper. Record only.
- Zoizner and Levy 2025, Journal of Computer-Mediated Communication, 10.1093/jcmc/zmaf018. Record only.
- Sawaoka and Monin: the abstract is now readable at OpenAlex (seven studies, N = 3,406), while the `sawaoka-2018-paradox-viral-outrage` note says the abstract was not read.

Unit 2:
- Wang, Phillips, Carley, Lin and Pennycook 2025, PNAS Nexus, 10.1093/pnasnexus/pgaf172. Abstract opened: five preregistered studies; the inoculation effect on engagement vanished once real or other-technique tweets were mixed into a simulated feed.
- Loughnan and colleagues 2026, Communication Research, 10.1177/00936502251411467. Abstract opened: a systematic review, k = 72.
- Titles only: "Video inoculation against election misinformation across 12 EU nations" (10.1038/s44271-025-00379-3); a 2026 Peru classroom experiment with the Bad News game in the HKS Misinformation Review (10.37016/mr-2020-222).

Unit 3 (titles only, not opened):
- "Ranking for engagement: How social media algorithms fuel misinformation and polarization", Journal of Public Economics 2026, 10.1016/j.jpubeco.2026.105589.
- Neubrander and colleagues 2026, arXiv 2601.16040, "Can Platform Design Encourage Curiosity?".
- "Lower Quantity, Higher Quality", an audit of algorithmic against chronological timelines on Twitter/X, 10.1145/3687046.

Unit 4:
- Berriche and colleagues 2026, "Faker Island: Profiling misinformation sharers on the French Twittersphere", Journal of Quantitative Description: Digital Media, 10.51685/jqd.2026.016. Abstract opened: 1,907 sharers against 958 matched controls in France; no user-share figure in the abstract.
- Kokavka and Grinberg 2026, HKS Misinformation Review, 10.37016/mr-2020-217. Abstract opened: 664,744 registered US voters on Twitter, 2017 to 2021; 3.8% followed a foreign influence account; no concentration figure in the abstract.

Unit 5 (titles only, not opened):
- Goodman 2011, "Radio and the Intelligent Listener", chapter in an Oxford University Press book, 10.1093/acprof:oso/9780195394085.003.0006.
- Hazelgrove 2024, "Dead Air: The Night That Orson Welles Terrified America", Rowman and Littlefield, 10.5040/9798881869175. The title points the other way from the claim; it should be read before the claim is next reviewed.

## Other notes for the orchestrator

- `python3 tools/validate.py` printed 1 error on 2026-12-28, in another part's file: `work/redteam-r2-L3.md`, broken link to `weizsacker-2010-do-we-follow-others`. This file uses no wikilinks.
- `ls ledger/claims` shows 85 entries against the brief's 84 claims. Not investigated; outside this part.
- Memory: the memory list was empty. Nothing in this file comes from memory.
