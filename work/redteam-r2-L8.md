# Red-team round 2, part L8: 20 library source notes

Date: 2026-12-28. Agent: skeptic. Round: 2. No repo file edited except this one. Scratch files are in the auditor's own scratch folder (`rt2-L8/`).

Counts: units 20, pass 13, minor 4, fail 3, fail rate 15% (3 of 20). Fails by firmness: 2 firm, 1 JC. Fails by class: W50 2 (one with W49 twin drift), W53 1.

Partial audit: unit 19 (brady-2026) passed on its record, abstract, dates, Stage 1 protocol, later items, absence lines, wording and dependents. Its Supplementary Information and Peer Review File could not be re-opened today (HTTP 503 from the publisher), so the numbers located there are listed under "Not re-opened" and are not covered by the pass. No unit was wholly unaudited.

Each note was audited from scratch against pages fetched today. Earlier review records were not used as evidence. For every unit: record re-fetched at Crossref or OpenAlex (Crossref answered 429 on several calls; OpenAlex was used then and the gap is listed under "Not re-opened"); abstract, and the open full text where one exists, compared sentence by sentence with Thesis, Method and Key findings; Crossref `update-to`, `updated-by`, `relation` and OpenAlex `is_retracted` read; OpenAlex citing works searched for comments, replies and replications; `tools/carryback.py --unit <slug> --min-score 3`; the Replication and critique section of every linked note; sibling cards, claims and frontier files; absence lines tried by grep over `library/`; `tools/wording_check.py --offline --notes` and `--cross --paths` (0 prose hits and 0 quote-rule hits on all 20, apart from one common seven-word phrase in ballot-2026 line 80, not a copied run); `tools/dependents.py --check` (1200 source notes, 0 stale, so the generated "Cited by" line is present and current on all 20).

Rule used for held items: the brief's "a later item that the library already holds in another note, or that the record itself flags, and that this note does not mention, is a fail". Firm: the note's own sentence is contradicted by an opened page, or a held re-analysis of the note's own data is missing while the note still states what that re-analysis undid. JC: a held critique whose reference list cites the paper is recorded on a sibling note and not on this one. A later item named in the note but left unread, or a sentence with no opened page behind it, is minor. A study found only outside the library is an outside find, never a fail.

| # | unit | verdict | class | firmness | finding |
|---|---|---|---|---|---|
| 1 | `library/core-50/van-bavel-2020-covid-response.md` | fail | W50 | JC | Record and PubMed abstract match. Line 41 calls IJzerman 2020 "the main critique" and omits the held 2026 critique `graso-2026-behavioural-science-pandemic-response`, whose Crossref reference list cites this paper as reference 1; the sibling note ruggeri-2024 line 52 records Graso. |
| 2 | `library/frontier-2020s/allcott-2020-welfare-effects-social-media.md` | pass | | na | Record matches. Authors' copy (121 pages) re-opened: every figure checked matches (2,743; $102; 61%; 1,661 = 580 + 1,081; Tables A8 to A12). Twins in six linked notes match. |
| 3 | `library/frontier-2020s/alsharawy-2025-tiktok-influencers.md` | minor | W44 | na | Record and abstract match. Line 64 "The emotion result is a self-report" and line 62 "larger" have no opened page behind them. |
| 4 | `library/frontier-2020s/amsalem-2020-framing-meta-analysis.md` | minor | W47 | na | Record and abstract match (138 experiments). Line 78 "first shown by" Chong and Druckman: no opened page states priority; the note's own review record flags it. |
| 5 | `library/frontier-2020s/andrzejewski-2024-flynn-effect-attention.md` | minor | W44 | na | Record and abstract match (287 samples, 21,291 people, 32 countries). Two descriptors of the d2 test (lines 31 and 41) are not in the abstract; full text returned 403. |
| 6 | `library/frontier-2020s/atwood-2022-expectancy-synchrony.md` | pass | | na | Record and abstract match every line. Outside find: a published reply (Tunçgenç and colleagues 2023, Open Mind 7) has no note anywhere and is not flagged on the Crossref record. |
| 7 | `library/frontier-2020s/bai-2025-llm-messages-policy.md` | fail | W53, W44 | firm | Line 47 gives every participant one of three texts. The open full text (PMC12215518) has four arms in Studies 1 and 2 and only two (model, control) in Study 3, so the human comparison rests on two studies. |
| 8 | `library/frontier-2020s/ballot-2026-chatbots-conspiracy-ai-label.md` | pass | | na | Record, abstract and full text (PMC13482579) match: 876, 754, 554, 546; 5.88 points; 12% against under 1%. |
| 9 | `library/frontier-2020s/bandy-2023-marginally-abusive-exposure.md` | pass | | na | Record and the 10-page AAAI PDF match every figure (0.55% against 0.59%; 19 against 15; Gini 0.88 and 0.94). |
| 10 | `library/frontier-2020s/barrie-2025-llm-data-leakage.md` | pass | | na | arXiv record (v1 only) and the 8-page PDF match. Absence lines hold today: still a preprint; no reply by the criticised authors among 35 citing works. |
| 11 | `library/frontier-2020s/barton-2025-context-switching-prospective-memory.md` | pass | | na | Record and abstract match (N = 45). The Meng 2026 lines match that record. The "untested by experiment in the library" line holds. |
| 12 | `library/frontier-2020s/benedetti-2021-digital-tulips.md` | pass | | na | Record confirmed; SSRN abstract matches all figures. The journal abstract at IDEAS is the same, so the note's open question about revised figures can be closed at abstract level. |
| 13 | `library/frontier-2020s/boehmer-2021-tracking-retail.md` | pass | | na | Record and abstract match. The Barber 2024 figures (85,000 trades; 35%, 28%, 30%) match that abstract; "no note yet" is true. |
| 14 | `library/frontier-2020s/boissin-2025-ai-perceived-human.md` | pass | | na | Record, abstract and full text (PMC12578366) match: 8,274, 1,997, 506, 449; b = 5.11; 45%, 21%, 34%. |
| 15 | `library/frontier-2020s/boxell-2024-cross-country-affective-polarization.md` | pass | | na | Record and abstract match. Authors' August 2021 version (60 pages) re-opened: the section 4 lines on internet penetration, online news, elite polarization and non-white share all hold. |
| 16 | `library/frontier-2020s/brady-2022-declining-confidence-institutions.md` | pass | | na | Record and abstract match every Key findings line. Full text refused (403) at both publisher locations; the note claims nothing beyond the abstract. |
| 17 | `library/frontier-2020s/brady-2023-overperception-outrage.md` | minor | W50 (stale "not read" line) | na | Record and PubMed abstract match. Line 42 names the Carriere 2026 replication report and says its verdict was not read; the report and the authors' response are open at Zenodo and were read today. |
| 18 | `library/frontier-2020s/brady-2025-moral-contagion-replication.md` | pass | | na | Record, abstract and full text (PMC12578369) match (849,266; 27 studies, 5 labs, 4,821,006; 1.13, 1.06 to 1.20; 1.17; 1.20). Full-text detail the note does not carry is listed below. |
| 19 | `library/frontier-2020s/brady-2026-redesigning-algorithms-norms.md` | pass | | na | Record, dates, PubMed abstract and the Stage 1 protocol match. The Supplementary Information and Peer Review File could not be re-opened (HTTP 503 from the publisher's servers), so the numbers that rest on them are not re-opened. |
| 20 | `library/frontier-2020s/brown-2024-loss-aversion-meta-analysis.md` | fail | W50, W49 | firm | Abstract matches. The note omits the 2025 re-analysis of its own dataset (Yechiam and Zeif), which five other repo files record and which moved the ledger claim to contested; line 53 still calls the paper the leg "for a solid grade". |

## Failed units

### 1. `library/core-50/van-bavel-2020-covid-response.md` (fail, W50, JC)

Evidence.
- Record: Crossref and OpenAlex, 10.1038/s41562-020-0884-z: 42 authors, Nature Human Behaviour 4(5), 460-471, 30 April 2020, not retracted. PubMed abstract (PMID 32355299) matches Thesis, Method and Key findings. IJzerman 2020 has 11 authors (OpenAlex), as the note says.
- The library holds `library/frontier-2020s/graso-2026-behavioural-science-pandemic-response.md` (evidence type critique; Nature Human Behaviour 10(10), 1884-1897; doi 10.1038/s41562-026-02506-4).
- Opened today: `https://api.crossref.org/works/10.1038/s41562-026-02506-4`. Its reference list cites this paper as reference 1 (key `2506_CR1`) and IJzerman 2020 as reference 134.
- `library/core-50/ruggeri-2024-covid-synthesis.md` line 52 records Graso as a field-level critique. This note's line 41 calls IJzerman "the main critique" and does not mention Graso.

JC because the Graso note itself does not name this paper in its text and only its abstract was read; the omission misleads on a strict reading of "the main critique".

Correction. Add to line 41: "A 2026 Perspective, [[graso-2026-behavioural-science-pandemic-response]], cites this paper (reference 1 in its Crossref list) and argues that pandemic behavioural science treated concern and compliance as the rational default. Only its abstract was read, so treat it as a field-level critique, not a point-by-point one." Change "The main critique is" to "The main early critique is".

### 7. `library/frontier-2020s/bai-2025-llm-messages-policy.md` (fail, W53 and W44, firm)

Evidence.
- Record and abstract match (Nature Communications 16, 6037; three preregistered experiments; N = 4,829).
- Line 47: "Each participant read one of three texts: a persuasive message from a model, a persuasive message that a lay human wrote, or a neutral control message." The abstract does not say this.
- Open full text, Europe PMC PMC12215518, Introduction and Methods: Studies 1 and 2 had four arms (LLM, Human, Human-in-the-Loop, Control). Study 3 "included only an LLM condition and a Control condition". N = 1,203, 2,016 and 1,610. Topics: a public smoking ban (Study 1), an assault weapons ban (Study 2), four policies in Study 3 (carbon tax, child tax credit, paid parental leave, automatic voter registration). Models: GPT-3 and GPT-3.5.
- So the note's design sentence is wrong, and the model-against-human comparison rests on Studies 1 and 2 only. The note is `access: open` and was written from the abstract.

Correction. Replace the sentence with: "Studies 1 and 2 (N = 1,203 and 2,016) had four arms: a message from a model, a message a lay human wrote, a model message picked by a human (Human-in-the-Loop) and a neutral control. Study 3 (N = 1,610) had only the model and control arms. The model-against-human comparison therefore rests on Studies 1 and 2 (public smoking ban, assault weapons ban). Full text read at Europe PMC, PMC12215518." Twin for the owner: `ai-persuasion` card line 211 ("matched messages by lay writers") is not wrong but does not carry the two-study scope.

### 20. `library/frontier-2020s/brown-2024-loss-aversion-meta-analysis.md` (fail, W50 and W49, firm)

Evidence.
- Record: Crossref and OpenAlex, 10.1257/jel.20221698: Journal of Economic Literature 62(2), 485-516, June 2024, four authors, not retracted. Abstract matches Thesis, Method and Key findings (607 estimates, 150 articles, 1992 to 2017, 1.955, interval 1.820 to 2.102, few design features correlated).
- Later item: Yechiam and Zeif 2025, "Loss aversion is not robust: A re-meta-analysis", Journal of Economic Psychology 107, 102801, doi 10.1016/j.joep.2025.102801. Record opened today at Crossref and OpenAlex; abstract opened today at `https://ideas.repec.org/a/eee/joepsy/v107y2025ics0167487025000133.html`. It re-analyses the Brown dataset: the split was possible for 84 papers (163 estimates, n = 149,218); strong loss aversion where losses are smaller than gains or items are ordered by size; about 1.07, not significantly above 1.0, for symmetric and unordered items.
- The repo already records this item by name in `library/frontier-2020s/walasek-2024-loss-aversion-meta.md` line 51, `library/bench/gal-2018-loss-of-loss-aversion.md` line 43, `library/core-50/kahneman-1979-prospect-theory.md` line 48, `map/5-judgment-uncertainty/heuristics-prospect/loss-aversion-model.md` line 78 and `ledger/claims/loss-aversion.md` line 64. The claim was downgraded from solid to contested on 2026-12-20 because of it (`grade_history`, and `ledger/changelog.md` line 40).
- This note, the one whose data were re-analysed, does not mention it (grep for "Yechiam and Zeif" and "102801": no hit in the file). Line 53 still says: "It is the meta-analytic leg needed for a solid grade."

Firm because a held re-analysis of this note's own data is missing while the note's map sentence states the grade role that the re-analysis ended.

Correction. Add to Replication and critique: "Yechiam and Zeif (2025, Journal of Economic Psychology 107, 102801, doi 10.1016/j.joep.2025.102801; abstract read at IDEAS; no note of its own) re-analysed this paper's dataset. The split was possible for 84 papers, 163 estimates, n = 149,218. Strong loss aversion appeared where losses were smaller than gains or items were ordered by size. Where gains and losses were equal in size and unordered, the coefficient was about 1.07, not significantly above 1. Same lab as [[yechiam-2019-acceptable-losses]] and [[zeif-2022-loss-aversion-small-losses]]; the estimates come from many labs." Replace line 53's last two sentences with: "It was the meta-analytic leg for the claim's first grade. The claim [[loss-aversion]] has been contested since 2026-12-20, after the re-analysis above. Keep the boundary condition attached: stake size, symmetry and item order move the coefficient." Request to the librarian: give Yechiam and Zeif 2025 its own note.

## Minor units

### 3. `library/frontier-2020s/alsharawy-2025-tiktok-influencers.md` (minor, W44)

Record (Crossref: Political Studies Review 24(1), 113-125, online 15 March 2025) and abstract match. Line 64 lists "The emotion result is a self-report" among limits "visible from the abstract"; the abstract names only survey data and video content analysis and does not say which one measured emotion. Line 62 calls the SSRN study (doi 10.2139/ssrn.5932534) "larger" and "not opened"; no size was read. Correction: "The abstract names survey data and video content analysis; which one measured emotion is not stated." Drop "larger". The SSRN study is open as arXiv 2512.15401 (see outside finds).

### 4. `library/frontier-2020s/amsalem-2020-framing-meta-analysis.md` (minor, W47)

Record (OpenAlex: British Journal of Political Science 52(1), 221-237, online 27 August 2020, not retracted) and abstract match. Line 78: "the limit first shown by [[chong-2007-framing-competitive-democracies]]". The Chong and Druckman abstract (Crossref and OpenAlex) says only that competition alters framing effects; no opened page states priority. The note's own review record (line 56) and HANDOFF W47 flag it. Correction: "It confirms at scale the limit reported by [[chong-2007-framing-competitive-democracies]]."

### 5. `library/frontier-2020s/andrzejewski-2024-flynn-effect-attention.md` (minor, W44)

Record (Personality and Individual Differences 216, 112417, January 2024) and abstract match. "A standard paper-and-pencil concentration test" (line 31) and "selective, sustained concentration over minutes under instruction" (line 41) are not in the abstract; the ScienceDirect page returned 403. Correction: mark both as background not read on an opened page, or cut them.

### 17. `library/frontier-2020s/brady-2023-overperception-outrage.md` (minor, W50, stale line)

Record (Crossref and OpenAlex: Nature Human Behaviour 7(6), 917-927, 10 April 2023, six authors, not retracted) and PubMed abstract (PMID 37037990) match Thesis, Method and Key findings. Line 42 names the Carriere 2026 report and says "the report's verdict was not read". It is open: `https://zenodo.org/records/24894155` (report PDF, 39 pages, and the authors' response, 1 page), both read today.

What the report says: all reported effects were reproduced computationally. It found a data-processing error that duplicated each author's self-rating once per perceiver in Studies 1 to 3, raising the observations from roughly 4,800 to over 9,000; after the correction the outrage estimates moved by about 0.01 (Study 2, b = 0.58 to 0.59; Study 3, 0.62 to 0.63) and conditional R-squared fell from .753-.851 to .519-.579. It also found one mislabelled stimulus in the Study 4 file and four Study 5 participants who identified as Republican but saw the Democratic feed; excluding them changed no result. The authors answered that they had no substantive comments. It is a reproduction from the authors' data, not a new sample.

Correction. Replace "Only the record was seen; the report's verdict was not read, so it is not summarized here." with a two-sentence summary of the above, citing the Zenodo record. The same "not read" clause sits in `map/7-media-digital-crowds/polarization/affective-polarization.md` line 133 and `ledger/claims/outrage-is-socially-reinforced-online.md` line 43. Also worth one sentence: the lab's own 2026 field test, [[brady-2026-redesigning-algorithms-norms]], cites this paper (reference 16 in its Crossref list); by that note's account it found higher perceived partisan animosity under engagement ranking, but toxic posting was rated less acceptable, not more. The note links only brady-2021 as same-lab work.

## Notes on passes

- Unit 2, allcott-2020. The OpenAlex record of 10.1257/pol.20240806 matches the note's line on it, and "no note of its own" is true.
- Unit 16, brady-2022. Held Pew notes (`kennedy-2023-trust-scientists-decline` and its two later waves) show confidence in scientists falling after 2020. The note reports science as a "stated exception" as of the 2022 review. A dated sentence pointing to those notes would help; the frontier file `hypothesis-science-trust-fall-is-partisan` already carries the link. Not a fail: a different series, and the note attributes the statement.
- Unit 18, brady-2025. Full text (PMC12578369) details not in the note: the replication mean of 1.17 is the mean of five datasets (1.05, 1.07, 1.66, 1.12 and 0.97), and the George Floyd dataset showed a negative association; one sentence of the results gives the replication as 1.15, against 1.17 in the abstract and the replication section; Table 2 shows 18 of the 27 pooled studies and 4,399,846 of the 4,821,006 observations come from papers by the authors' own groups (Brady 2017, a second Brady paper, this replication, and Rathje 2021, which is held as `rathje-2021-outgroup-animosity`), and the Burton datasets were fitted without covariates. This weakens the note's "though the meta-analysis draws on five labs". Nothing in the note is contradicted.
- Unit 19, brady-2026. Checked today: Crossref (11 authors, Nature 655(8124), 942-956, first online 27 May 2026, received 30 November 2023, accepted 13 April 2026, no update or relation); PubMed abstract (PMID 42203878; 2,000 participants, 8 weeks, the exposure, norm, animosity, engagement and enjoyment results, in-principle acceptance on 17 September 2024, osf.io/c9a3m; no comment links); the Stage 1 protocol at figshare (55 pages: three arms; super poster defined as more than 5 posts in 24 hours, the top 1%; 50:50 in-network split; US citizens who use Bluesky weekly; 75% registered threshold; engagement registered as a share of posts engaged with, PDF p. 11; the -50 to +50 scale); 32 citing works at OpenAlex, none a comment, reply or replication. The "core contrast stays untested" line holds by grep. The Replication section lists the held studies that fit and not `bandy-2023-marginally-abusive-exposure` (lower share of abusive content under Twitter's ranker) or `gauthier-2026-x-feed-algorithm` (ranked against time-ordered feed on X); both are in the hypothesis file. A suggestion, not a fail: neither is a later critique or replication of this paper.

## Not re-opened

- Unit 19, brady-2026: `www.nature.com/articles/s41586-026-10536-1` and the three files at `static-content.springer.com` answered HTTP 503 ("Backend is unhealthy") on every one of more than ten tries spread over the last part of the session. Not re-opened today: every number located at "SI p. N" or "PRF p. N" (1,834; 1,475 and 80.4%; attrition 19.7%, 17.2%, 21.8%, chi-square 4.122, p = .127; 359 and 166; the 63% threshold; classifier 62%, 82%, 76%, 80%, ICC 0.88; about 6 million posts; 15.8% against 10.0%; the RQ2 estimates 5.19, 4.78, 4.15, 4.05, 3.75, 1.28, 3.42, 3.93; the RQ3 conditional models 0.51, 4.39, 1.56; the 50-70% and 100-175% bounds; b = -0.76, SE 1.29, p = .555; the reviewer statements). The unit's pass covers the record, abstract, dates, protocol, later items, absence lines, wording and dependents only.
- Unit 16, brady-2022: full text refused (403) at direct.mit.edu and amacad.org. The note gives no data set and no percentages.
- Unit 5, andrzejewski-2024: full text (ScienceDirect 403).
- Unit 1, van-bavel-2020: body of Graso 2026 (paywalled; reference list read at Crossref).
- Unit 2, allcott-2020: the AER version of record (the authors' copy was read); the page 15 "too noisy" wording was not located by text search.
- Units 3 and 4: full texts of Alsharawy 2025 and Amsalem 2020 (paywalled).
- Unit 12, benedetti-2021: journal full text.
- Unit 15, boxell-2024: the journal version of record (the authors' August 2021 version was read).
- Unit 17, brady-2023: the journal full text (abstract only; the note gives no sample sizes).
- Unit 20, brown-2024: full text of Brown 2024 and of Yechiam and Zeif 2025 (abstracts only).
- Crossref answered 429 for the Amsalem, Bandy, Boissin and IJzerman records and for 10.1257/pol.20240806; OpenAlex was used.

## Outside finds (no note; never a fail)

- Unit 6: Tunçgenç, Bamford, Fawcett and Cohen 2023, "The Synchrony-Prosociality Link Cannot Be Explained Away as Expectancy Effect: Response to Atwood et al.", Open Mind 7, 711-714, doi 10.1162/opmi_a_00103 (abstract at Crossref and OpenAlex; open at PMC10575548). A direct published rebuttal of atwood-2022, which the note calls the main counter-evidence to mogan-2017 and rennung-2016. Wants a note and a carry to the collective-effervescence card and claim.
- Unit 3: Chmel, Kim, Marshall, Fisher-Love and Lubin 2025, arXiv 2512.15401 (SSRN 10.2139/ssrn.5932534), abstract opened: preregistered field experiment, Americans aged 18 to 45 encouraged to follow five progressive creators, August to December 2024; reports shifts in policy positions, partisan evaluations and vote choice. Bears on the note's null on attitudes.
- Unit 5: Lesigang, Vetter, Voracek and Pietschnig 2026, doi 10.65550/001c.171910 (same lab; Austrian adults 2000 to 2025; selective attention d = 0.12, sustained attention d = -0.27); Andrzejewski, Fries and Pietschnig 2026, doi 10.65550/001c.157760.
- Unit 11: doi 10.3390/bs16060904 (short-video use and prospective memory, 2026) and doi 10.1145/3772318.3791959 (CHI 2026), both citing Barton 2025; titles only.
- Unit 15: two cross-country studies that cite Boxell 2024, titles only: doi 10.1017/s0003055423000485 (2023) and doi 10.1017/s1755773923000383 (2024).
- Unit 17: Carriere 2026, Zenodo 10.5281/zenodo.24894154 (named in the note, now read; see the minor block). Title only: doi 10.1037/pspa0000458 (2026), on overestimating emotional intensity in aggregated social media content.
- Unit 20: Yechiam and Zeif 2025 still has no note of its own, though five files describe it.
- Unit 12: the IDEAS listing of the journal article carries the same abstract as the SSRN version (`https://ideas.repec.org/a/eee/corfin/v66y2021ics0929119920302303.html`).
