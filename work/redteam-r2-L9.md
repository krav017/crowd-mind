# Red-team round 2, part L9

Round: 2. Date: 2026-12-28. Auditor: skeptic. All 20 units are source notes in `library/frontier-2020s/`. No repo file was edited.

## Counts

- Units: 20
- Pass: 12
- Minor: 4
- Fail: 4 (firm 1, JC 3)
- Fail rate: 20% (4 of 20)
- Could not audit: 0

Tool checks on all 20: `wording_check.py --offline --notes` 0 prose hits and 0 quote-rule hits; `--cross --paths` 1 hit, a 7-token statistical phrase in carrillo line 40 shared with two other notes, not a copied run; `dependents.py --check -v` 0 stale, generated line present in all 20; `carryback.py --unit <slug> --min-score 3` run for each, leads followed below.

## Table

| # | unit | verdict | class | finding |
|---|---|---|---|---|
| 1 | library/frontier-2020s/burdea-2025-communication-voting-truth.md | minor | W52 | Body confirmed against the 18-page PDF. A frontmatter review line says no earlier working-paper version was found; one exists (CRC TRR 190 Discussion Paper 443, EconStor 10419/282134). |
| 2 | library/frontier-2020s/bursztyn-2022-misperceptions-about-others.md | pass | | Crossref and OpenAlex record and abstract support every sentence. |
| 3 | library/frontier-2020s/caffier-2026-llm-donation-appeals.md | pass | | arXiv v2 PDF: every number at its stated page. Citing count now 4 (note: 3 on 2026-12-19, dated). |
| 4 | library/frontier-2020s/capewell-2024-decay-without-posttest.md | pass | | Record and abstract match; 39 citing titles screened, no independent repeat; no held note contradicts. |
| 5 | library/frontier-2020s/carrillo-2026-talk2ai-llm-persuasion.md | fail | W48 (JC) | Line 59 calls it the only multi-week chatbot study found that tracks the same people; the library holds velez-2026, kirk-2025 and fang-2025, all multi-week panels of the same users. |
| 6 | library/frontier-2020s/castro-2022-deterrence-or-defiance.md | pass | | Record and abstract match. Page-level numbers not re-opened (OSF PDF 403). |
| 7 | library/frontier-2020s/cftc-2021-tether-bitfinex-order.md | pass | | Release 8450-21 opened at cftc.gov; every sentence confirmed. |
| 8 | library/frontier-2020s/chellappoo-2020-rethinking-prestige.md | pass | | Crossref: Synthese 198(9), 8191-8212; abstract supports the note; 32 citing titles, no reply. |
| 9 | library/frontier-2020s/chen-2026-persuasion-risks-framework.md | pass | | Publisher PDF: every number and page confirmed. A same-team follow-up with a different result has no note (outside find). |
| 10 | library/frontier-2020s/cheng-2022-total-mobilization-from-below.md | pass | | Cambridge PDF: every figure at its printed page (630, 636, 639, 642, 644, 646, 652). |
| 11 | library/frontier-2020s/chiossi-2023-short-form-videos-prospective-memory.md | fail | W53 (JC) | Written from the abstract. The open full text (arXiv 2302.03714, p. 3) says each person was randomized only between their own most-used app and rest, so the platform contrast is not randomized; the note calls it a causal test. |
| 12 | library/frontier-2020s/coppock-2020-political-advertising.md | minor | wording | "Single forced exposure": in the weeks 14 March to 6 June one arm saw two ads (PMC7467695). |
| 13 | library/frontier-2020s/corcoran-2020-goal-contagion-null.md | fail | W53 (JC) | Note types it primary-study because the abstract is silent on preregistration; the open full text (PMC7909217) says all three studies were preregistered and the paper is a Registered Report, framed as a conceptual replication of Aarts 2004. |
| 14 | library/frontier-2020s/cornelli-2023-crypto-shocks-retail-losses.md | minor | wording | Bulletin PDF confirms every figure. The Working Paper 1049 page does not call its loss figure a rough estimate; the paper's 2025 journal version is not recorded. |
| 15 | library/frontier-2020s/costello-2026-llm-bunking-conspiracies.md | minor | record | arXiv v4 (21 Dec 2026) changed the title and added a tenth author; the note carries the v3 title and 9 authors. Findings unchanged. |
| 16 | library/frontier-2020s/dang-2021-ego-depletion-multilab.md | pass | | Abstract and PMC full text confirm d values, intervals, the unregistered exclusion, g = 0.48 and the author overlaps (4, 2, 8). |
| 17 | library/frontier-2020s/desmet-2022-psychology-totalitarianism.md | pass | | Open Library and VRT page confirm; three OpenAlex searches found no test of mass formation. |
| 18 | library/frontier-2020s/deverna-2024-superspreaders-low-credibility.md | pass | | PLOS full text: 738, 2,397,388, 448,103, 34%, 0.003%, 0.25%, 73 to 78%, 52% all confirmed. |
| 19 | library/frontier-2020s/dezeeuw-2020-tracing-normiefication.md | pass | | First Monday full text: Table 1 counts, dates, 47% and every section locator confirmed. |
| 20 | library/frontier-2020s/dutta-2021-ira-contact-behavior.md | fail | W48 (firm) | Every number matches the full text, but line 52 calls it the library's only individual-level study of on-platform behaviour after troll contact; the held bail-2020 measured two on-platform behaviours and found no change. |

## Failed and minor units

### 1. burdea-2025-communication-voting-truth: minor (W52)

- Evidence. The frontmatter record `redteam_round5.checked` says no earlier working-paper version was found. `https://www.econstor.eu/handle/10419/282134` (opened) is CRC TRR 190 Discussion Paper No. 443 (2023), same title and authors; OpenAlex lists it among the locations of the article. The body makes no such claim and every body figure matches the published PDF (pp. 5 to 16).
- Correction. Record: "Earlier version: CRC TRR 190 Discussion Paper No. 443, 2023, EconStor hdl 10419/282134."

### 5. carrillo-2026-talk2ai-llm-persuasion: fail (W48, JC)

- Evidence. Line 59: "It is the only multi-week chatbot study found that tracks the same people across weeks with a person-level model". Held notes: `velez-2026-stealth-ai-persuasion` (3,160 people, eight weeks, seven weekly surveys of the same users), `kirk-2025-relationship-seeking-ai` (2,028 adults, four weeks), `fang-2025-chatbot-psychosocial-rct` (981 people, four weeks). `frontier/hypothesis-ai-persuasion-edge-fades.md` line 234 itself lists "the multi-week studies ... (Velez, Talk2AI)". Only the qualifier "with a person-level model" keeps the line from being plainly false; that is why it is JC.
- Correction. "One of four multi-week chatbot panels held (with velez-2026, eight weeks and seven weekly surveys; kirk-2025, four weeks; fang-2025, four weeks). It is the one that models weekly self-rated persuasion with a per-person intercept and has no comparison arm."
- All numbers in the note match arXiv v1 (opened).

### 11. chiossi-2023-short-form-videos-prospective-memory: fail (W53, JC)

- Evidence. The note says "Record opened at Crossref; abstract read at OpenAlex" and calls the study "one of few causal tests" and "an experimental foothold"; its Thesis says other media breaks do not have the effect. The open full text (`https://arxiv.org/pdf/2302.03714`, p. 3, section 3.1) states that participants were assigned to a condition containing a platform they use often: each was randomized between the app with their highest screen time in the previous week and Rest. So who got TikTok, Twitter or YouTube depended on the participant's own habits. The contrast between platforms is not randomized, and the Rest group mixes users of all three. The YouTube arm also let people pick one of ten videos. The note's critique lists low power only. The full text also gives the test the note says it lacks (F(3,56) for the four groups, p. 8), so cell sizes are recoverable.
- Correction. Add to Method and to Replication and critique: "Assignment was not fully random. Each participant was randomized between a break on the app they used most in the previous week and a rest break (full text, p. 3). The TikTok, Twitter and YouTube groups are therefore different kinds of users, and the difference between platforms is not a randomized contrast." Change "one of few causal tests" to "one of few experiments, with a platform contrast that is confounded with the user's own habits."
- The same limit bears on the sentence in `barton-2025-context-switching-prospective-memory` that two small experiments agree (not in my list; reported for the owner).

### 12. coppock-2020-political-advertising: minor (wording)

- Evidence. Line 15: "these are survey experiments with a single forced exposure". Full text (Europe PMC, PMC7467695, Materials and Methods): from 14 March to 6 June respondents were assigned to one of two ads, both, or neither (placebo), so one arm saw two ads. The authors' own limit is that they measure the marginal effect of one additional ad, not a whole campaign; the note's meaning stands.
- Correction. "survey experiments with one forced viewing session (one ad, or two ads in one arm of the early weeks) and immediate measurement."
- Also available on the opened full text, where the note says no point estimates were read: 0.049 scale points on a 1 to 5 favourability scale; 0.7 percentage points on vote choice, not significant. The full text has no statement of preregistration, as the note says.

### 13. corcoran-2020-goal-contagion-null: fail (W53, JC)

- Evidence. Method: "The abstract does not state whether the studies were preregistered, so the note is typed as a primary study, not a replication." The article is open (Europe PMC `PMC7909217/fullTextXML`, opened). It says: "We preregistered this and the following two studies in the Open Science Framework" (osf.io/ef59b), it calls itself a Registered Report, and its OSF project is titled as a conceptual replication and extension of Aarts et al. (2004). The sentence about the abstract is true, which is why this is JC; the typing that rests on it is contradicted by the text.
- Correction. Method: "All three studies were preregistered at OSF (osf.io/ef59b); the paper is a Registered Report and a conceptual replication and extension of Aarts et al. (2004), Study 1 (full text, PMC7909217)." Set `evidence_type: replication`. Everything else in the note matches the abstract; Brohmer 2019 (3 studies, near-zero effect) confirmed at OpenAlex.

### 14. cornelli-2023-crypto-shocks-retail-losses: minor (wording, later item)

- Evidence. BIS Bulletin 69 PDF opened at the note's `verified_via` URL: every figure and page confirmed ($250 to $69,000, 100,000 to over 30 million, about 100 million and 500 million, two months, three quarters above $20,000, $431 of $900, over four fifths, 8 May and 7 November 2022, Graph 3 seven-day changes). Line 31 says the working-paper page "calls its loss figure a rough estimate". The page (`https://www.bis.org/publ/work1049.htm`, opened) says "an estimated 73-81% of retail investors have likely lost money"; the word rough is not on it.
- Correction. "The working-paper page words its loss figure as an estimate ('an estimated 73-81% ... have likely lost money')."
- Later item to record: Working Paper 1049 was published as Auer, Cornelli, Doerr, Frost and Gambacorta, IMF Economic Review 74(2), 425-460, online 23 April 2025, DOI 10.1057/s41308-025-00275-0 (Crossref opened; no abstract in the record, so its figures were not compared).

### 15. costello-2026-llm-bunking-conspiracies: minor (record)

- Evidence. arXiv API and abs pages for v1, v3 and v4 opened. v4 was posted on 21 December 2026, after the note's last check. Its title is "AI can effectively promote belief in conspiracies unless truth constrained" and it lists 10 authors (Mohsen Mosleh added). The note's title and 9-author list are those of v3. OpenAlex, the note's `verified_via`, now shows the new title and 10 authors. The v4 abstract and full text still support every finding in the note (four experiments, N = 3,996; debunking -12.1 points, bunking +13.6 points, difference not significant, p. 4).
- Correction. Title: "AI can effectively promote belief in conspiracies unless truth constrained" (v4, 21 December 2026; earlier title kept as former title). Authors: add "Mosleh, Mohsen" after Timm.
- The line "No independent replication found on 2026-12-13" is now answered by an outside find (Erceg and colleagues, below).

### 20. dutta-2021-ira-contact-behavior: fail (W48, firm)

- Evidence. Line 52: "It is the library's only individual-level study of on-platform behaviour after troll contact". The held note `bail-2020-ira-twitter-attitudes` says the panel's "attitudes and online behaviour" were merged with Twitter data and that none of 6 measures of attitudes and behaviour changed. The paper's full text (Europe PMC, PMC6955293, opened) says two of the six are "behavioral outcomes observed from respondents' Twitter accounts": the number of political accounts followed, and the share of followed political accounts from the respondent's own party. So the library holds a second individual-level study of on-platform behaviour after IRA interaction, with a null. The Dutta note's own line 46 grants Bail "6 measures of attitudes and behaviour", so the note contradicts itself. The "safe statement" on line 52 also leaves out that null.
- Correction. "It is the library's only individual-level study of posting behaviour after troll contact. Bail and colleagues also measured two on-platform behaviours, the number of political accounts followed and the share of them from the user's own party, and found no change over one month." Add the following null to the safe statement: "no measured shift in attitudes, vote or follow behaviour; a before-and-after rise in posting and candidate mentions ...".
- Everything else holds. All counts, means, percentages and P values were found at the stated pages of arXiv 2008.01273v2, which carries the ACM page numbers (pp. 90:5 to 90:21). The arithmetic notes (1,839 reconciles; 3,056 does not; 35% against the printed 26.02%) are right. OpenAlex lists 27 citing works, as the note says.

## Not re-opened

- bursztyn-2022: which of the included studies is the Saudi one; NBER w29168 returned 403.
- castro-2022: every page-level number (Table 2 counts, 346 municipalities, 74 days, 25,604, 0.03 to 0.05, 18.8%, pp. 13 to 33). The OSF PDF returned 403. The journal article is closed.
- capewell-2024 and chellappoo-2020: full texts not opened; checked against abstracts only.
- costello-2026: the 107-page supplement.
- dang-2021: the Dang 2025 figures (Table 1 to 3, pp. 2 to 9) were compared with the held note `dang-2025-revisiting-ego-depletion`, not with the paper. The "issue dated January 2021" line. Europe PMC full-text XML returned 500; the PMC HTML page was read instead.
- desmet-2022: the book (the note says it was not read); the Associated Press text behind `fichera-2022` (held note read only); the Schippers 2022 abstract.
- dezeeuw-2020: the list of six aggregation sites in arXiv 2101.08750v3 (held note read only).
- dutta-2021: the ACM version of record (arXiv v2 with ACM pagination read instead); which row of Table 2 carries p = 0.29 was read from flattened text.
- cornelli-2023: the text of the 2025 IMF Economic Review version.

## Outside finds (no note; not fails)

- Chen, Kalla and Le, "Benchmarking Political Persuasion Risks Across Frontier Large Language Models", arXiv 2603.09884 (10 March 2026; abstract opened). Same team as chen-2026. Two survey experiments, N = 19,145, seven frontier models; reports that models outperform standard campaign advertisements. It bears on the chen-2026 Thesis that a chat moves attitudes about as much as a video or ad.
- Erceg, Kunst, Kostanic and Galic, "Persuadable Regardless", SSRN, DOI 10.2139/ssrn.7661495 (2026; abstract opened at Crossref). Different team from Costello. Two representative US samples (N = 401 preregistered, N = 492 close replication); belief moved in whichever direction the model argued, similar in size, mostly lasting one month. Bears on the "no independent replication" line in costello-2026.
- Kogan, Makarov, Niessner and Schoar, "Are cryptos different? Evidence from retail trading", Journal of Financial Economics 2024, DOI 10.1016/j.jfineco.2024.103897 (record only). Independent retail crypto trading data; bears on cornelli-2023, which says no replication was searched for.
- Kokavka and Grinberg, "Who is falling for foreign influence?", HKS Misinformation Review, DOI 10.37016/mr-2020-217 (8 December 2026; abstract opened). Panel of 664,744 registered US voters on Twitter, 2017 to 2021; 3.8% followed a foreign influence account. Bears on dutta-2021 and the selection reading.
- Kramer, Greve, von Zahn and Rao, "Unmasking Superspreaders", arXiv 2026 (title only). Cites deverna-2024 and compares ways to identify superspreaders.
- Dery, Dufresne and Ouellet 2026 (Canadian Journal of Political Science) and Meng 2026 are named inline in coppock-2020 and chiossi-2023 as having no note; that is still true, and neither is one of the 14 new notes.

## Other observations (no verdict change)

- castro-2022: HiCN Working Paper 417 (October 2024), an earlier version and not the note's source, prints crowd control 106 and five categories where the note has 103; not counted, since the cited version could not be opened.
- cftc-2021: the concurring statement of Commissioner Stump (jurisdiction concern only) is not mentioned.
- dezeeuw-2020: the paper prints the 4chan count as 74,015 in Table 1 and 73,989 in the text, and Reddit as 177,449 and 177,463; the note uses Table 1 and says so.
- costello-2026: Study 1 used a jailbreak-tuned GPT-4o with safeguards removed (full text, p. 4); the note follows the abstract's "standard guardrails".
