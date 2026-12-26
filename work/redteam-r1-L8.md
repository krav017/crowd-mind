# Red-team round 1, part L8: library source notes (28 units)

Auditor: skeptic. Date: 2026-12-26. Scope: the 28 notes listed under "## L8" in `work/redteam-r1-parts.md`, all in `library/frontier-2020s/`. No repo file other than this one was changed.

## Counts

| | n |
|---|---|
| units audited | 28 of 28 |
| pass | 16 |
| minor | 10 |
| fail | 2 |
| fail rate | 2 / 28 = 7.1% |
| fail rate without judgement-call fails | 1 / 28 = 3.6% |

Fails by class: W48 + W49 (absence answered by the source's own table and by two held notes; twin drift) 1; W50 (later held item missing from the body; judgement call) 1.

Judgement calls: 1 of the 2 fails (piccardi) and 9 of the 10 minors. They are marked "JC" in the table so the gate can be computed with and without them. The only minor that is not a judgement call is white-2026.

## How the audit was run

- Each note was read whole. Its record was re-fetched at Crossref and OpenAlex (21 DOI notes), the arXiv API (stray-2026), or the publisher or agency page (reports). Title, authors, venue, volume, pages, dates, update and relation fields and the retraction flag were compared with the frontmatter.
- Every sentence of Thesis, Method and Key findings was compared with the fetched abstract. Where an open full text exists it was fetched and the note's figures were searched in it: nyc-doi (nyc.gov PDF, 115 pages), oconnell (PMC8209877), papasavva (arXiv 2101.08750), pew-2020 (Pew page), pfander (PMC12018262), pfundmair (Leiden repository copy), piccardi (arXiv 2411.14652v2), qin (econometricsociety.org PDF), rebechi (IZA DP 17223), rose (PMC10050284), select-committee (govinfo PDF, first 160 of 845 pages), stein (PMC9884269), stray (arXiv HTML v2), tyson (Pew page and the party chart image), un-hrc (UN digital library PDF, 14 pages), valgardsson (Cambridge Core open HTML), white (PsyArXiv v4 PDF, 18 pages), welch (UCLA Anderson Review summary named in the note).
- Later items: Crossref `update-to` and `relation`, OpenAlex `is_retracted`, an OpenAlex citing-works title search for reply, comment, correction, erratum, replication and critique, and a library grep for each slug and first author.
- Duplicate DOI: `grep -rl "<DOI>" library/` for every note. No duplicates.
- `evidence_type`: checked for the four `large-preregistered` notes (piccardi: OSF registration created 2024-07-05 per DataCite, recruitment from 7 July 2024; stein: OSF project created 2021-08-17 per DataCite, data collected from 18 August 2021; stray: AEA RCT Registry 29 August 2024, before interventions, per the full text; vohs: the abstract states the project was preregistered, 36 labs, N = 3,531; its registration date was not opened). The type holds for all four, the last on the abstract's word alone.
- `independence_group` and "independent" wording: compared with the note's own prose, sibling notes' labels and opened author lists.
- Wording: `tools/wording_check.py --offline --notes` on all 28: 0 prose hits, 0 quote-rule hits. `--cross --paths` on the 28 files: 4 hits in 2 files, all stock phrases, not copied runs (stray-2026 line 82, a date phrase of 7 tokens, and line 101, a scale phrase; tyson-2024 lines 116 and 119, the survey's own answer-scale wording). No cached text: `select-committee-2022-january-6-final-report` (PDF over the cache size cap); compared by eye with the pages opened: no run of 7 or more words. Page only, no abstract: pew-2020. Full text only: nyc-doi, sec-2021, tyson-2024, un-hrc-2023.
- Twins for each fail: `python3 tools/twins.py --slug <slug>`.

## Table

| path | verdict | class | finding |
|---|---|---|---|
| `library/frontier-2020s/nguyen-2025-short-form-video.md` | minor (JC) | W25 wording | Calls tang-2026 "an independent meta-analysis"; the Tang note itself says the two reviews likely pool many of the same studies. All numbers match the abstract. |
| `library/frontier-2020s/nyc-doi-2020-nypd-floyd-protests.md` | minor (JC) | dropped balance, W44 | Thesis drops the report's clause that most officers acted appropriately; "a cause of disorder" is stronger than the report, and the BLM case says the opposite. Figures all confirmed. |
| `library/frontier-2020s/oconnell-2021-pandemic-panic-buying-uk.md` | pass | | Every figure and both absence lines confirmed in the PMC full text. |
| `library/frontier-2020s/papasavva-2022-gospel-according-to-q.md` | **fail** | W48, W49 | Says the December 2018 date "was not cross-checked" and awaits a second source. The paper's own Table 5 gives November 2017, and two held notes and the case already say so. |
| `library/frontier-2020s/pew-2020-qanon-five-facts.md` | minor (JC) | dropped source hedge | Body omits the page's caveat that the same adults were asked twice, which may inflate the rise. The case carries it. Dependents line stale. |
| `library/frontier-2020s/pfander-2025-news-judgements-meta.md` | minor (JC) | W25 | Prose says count with altay-2023 as one group, but `independence_group` is empty on both; "outside the founding team" is literally true yet the authors are close to that group. |
| `library/frontier-2020s/pfundmair-2022-exclusion-radicalism.md` | pass | (W31 noted) | Abstract and open full text agree with the note. Abstract-only note though an open copy exists. |
| `library/frontier-2020s/philpot-2020-cctv-intervention.md` | pass | | Record, abstract and group label all hold. |
| `library/frontier-2020s/piccardi-2025-feed-reranking.md` | **fail** (JC) | W50, W53 | Body omits the held stray-2026 follow-up (same group, months long) though the frontmatter knows it; says no exact estimate was read though the open preprint gives them. |
| `library/frontier-2020s/qin-2024-social-media-china.md` | pass | (W31 noted) | Abstract matches. Open full text supports the channel statement. |
| `library/frontier-2020s/radhakrishnan-2022-pediatric-ed-mental-health.md` | pass | | Record and abstract match. CDC page not re-opened (403), as the note already says. |
| `library/frontier-2020s/rebechi-2024-loneliness-five-countries.md` | pass | | All details confirmed in the IZA working paper. |
| `library/frontier-2020s/rose-2023-walmart-lockdown-stringency.md` | pass | | All details confirmed in the PMC full text. Dependents line stale. |
| `library/frontier-2020s/sec-2021-gamestop-staff-report.md` | pass | | All figures confirmed against the cached copy of the PDF; sec.gov not re-opened live (403). |
| `library/frontier-2020s/select-committee-2022-january-6-final-report.md` | pass | | All statements confirmed in the first 160 pages of the govinfo PDF. |
| `library/frontier-2020s/sieben-2023-love-parade-eyewitnesses.md` | pass | | Abstract matches; "independent" holds against opened author lists. |
| `library/frontier-2020s/simchon-2026-inoculation-sdt-meta.md` | pass | | Abstract matches; group label consistent with prose. |
| `library/frontier-2020s/stein-2023-realtime-user-ratings.md` | minor (JC) | W25 label, W42 | Group label `frey-van-de-rijt` is carried by this note alone; the two siblings it names carry `van-de-rijt-lab` and nothing. Six cards named as dependents do not cite it. Figures all confirmed. |
| `library/frontier-2020s/stray-2026-prosocial-ranking-challenge.md` | minor (JC) | W25 | Independence paragraph names three overlaps but not Milli, Bail or Lelkes, whose held notes sit in the same ledger claim. Figures all confirmed. |
| `library/frontier-2020s/thorp-2024-context-matters.md` | pass | | Abstract matches; reply note held and named. |
| `library/frontier-2020s/tiratelli-2021-riot-patterns.md` | minor (JC) | W44 | "Most were short" where the abstract says riots were often short-lived. Rest matches. |
| `library/frontier-2020s/tyson-2024-trust-scientists-policymaking.md` | pass | | Text figures confirmed on the page; all 14 chart values confirmed on the chart image. |
| `library/frontier-2020s/un-hrc-2023-korea-concluding-observations.md` | minor (JC) | dropped hedge | Thesis and map line state as fact what the Committee words as alleged and as "does not appear". Key findings keep the hedges. |
| `library/frontier-2020s/valgardsson-2025-crisis-political-trust.md` | minor (JC) | W31, W53 | "Worldwide" trend: the open full text says the global and regional models use only democracies (2,799 surveys, 89 countries). The note read the abstract only and marks the six institutions "not verified" though the open text lists them. |
| `library/frontier-2020s/vohs-2021-ego-depletion-multisite.md` | pass | | Abstract matches; the three multi-lab estimates match the sibling notes. Dependents line stale. |
| `library/frontier-2020s/walasek-2024-loss-aversion-meta.md` | pass | | Abstract matches; the Yechiam and Zeif 2025 figures confirmed at RePEc. |
| `library/frontier-2020s/welch-2022-robinhood-crowd.md` | pass | | Abstract matches; Anderson Review and Wagner 2026 statements confirmed. |
| `library/frontier-2020s/white-2026-ai-moral-persuasion.md` | minor | labelling slip | "47% vs 27% ... an 18.4-point gap" and "42% vs 33% ... 7.7 points" pair unadjusted means with model estimates without saying so. Names a card that does not cite it. |

## Fails

### 1. `library/frontier-2020s/papasavva-2022-gospel-according-to-q.md` (W48, W49)

What the note says (Key findings, line 39; Replication and critique, line 44): the paper reports a move to 8chan in December 2018; the date "was not cross-checked here"; treat it as doubtful until a second source confirms it.

Evidence:
- arXiv full text, https://arxiv.org/pdf/2101.08750 (opened today). Section 2.2 gives December 2018. Table 5 of the same paper dates Q's start on 8chan to 2017-11. Section 5.3 dates the growth of /qresearch/ from November 2017 to over 10,000 posts a day by January 2018.
- `library/bench/zadrozny-2018-three-conspiracy-theorists-qanon.md`, lines 41, 45, 48: the library's second source; it places the move in November 2017 and says this matches Papasavva's table 5, not its section 2.2.
- `library/frontier-2020s/dezeeuw-2020-tracing-normiefication.md`, lines 43 and 46: archive evidence that fits a November 2017 move.
- `cases/digital/qanon-2017-2021.md`, line 89: already gives the two Papasavva dates and settles on November 2017.

So the "not cross-checked" and "until a second source confirms it" lines are false as the library stands, and the note is the one file that still carries the old reading.

Exact correction:
- Key findings, line 39: "Section 2.2 says Q moved to 8chan in December 2018. The paper's own Table 5 dates Q's first 8chan post to November 2017, and section 5.3 dates the growth of /qresearch/ from November 2017. 8chan went down in August 2019 and returned as 8kun in November 2019."
- Replication and critique: replace the "was not cross-checked" sentence with: "The December 2018 date in section 2.2 is a likely slip: it conflicts with Table 5 and section 5.3 of the same paper. A second source, [[zadrozny-2018-three-conspiracy-theorists-qanon]], places the move in November 2017, and [[dezeeuw-2020-tracing-normiefication]] gives archive evidence that fits it."

Twins (`tools/twins.py`): 5 files. `cases/digital/qanon-2017-2021.md`, the Zadrozny note and the de Zeeuw note already carry the right reading. `HANDOFF.md` has one statement. No card or claim repeats the wrong line.

### 2. `library/frontier-2020s/piccardi-2025-feed-reranking.md` (W50, supported by W53; judgement call)

Why a judgement call: the missing item is a follow-up by an overlapping team, not an independent replication, and the note's sentence "No independent replication was found" is literally true.

What the note says: Replication and critique names only gauthier-2026, says whether the effect lasts is not shown, and Key findings says "No exact estimate or interval was read".

Evidence:
- `library/frontier-2020s/stray-2026-prosocial-ranking-challenge.md` (held; lines 101 and 113): a later preregistered field experiment that shares Bernstein and Saveski, extends this study's extension method to three platforms from September 2024 to February 2025 with 9,386 people, finds a pooled 0.03 s.d. drop (1.5 points on the thermometer gap), and benchmarks itself against 2.1 points for Piccardi. Confirmed today at https://arxiv.org/html/2603.19626v2.
- The Piccardi frontmatter (review record, line 24) records the shared group with stray-2026 and adds "Metadata only; no text changed". The body never names it.
- `library/frontier-2020s/rathje-2025-unfollowing-hyperpartisan-influencers.md`, line 63: a months-long field experiment from another team pointing the same way. Not named either.
- Open preprint, https://arxiv.org/pdf/2411.14652v2 (opened today): reduced exposure +2.11 degrees (95% CI 0.15 to 4.06, P = 0.035); increased exposure -2.48 degrees (95% CI -4.79 to -0.17, P = 0.036); N = 1,256 (727 and 529); of the 10 days, 3 were baseline and 7 were reranking. The last point is the known W57 item.

Exact correction:
- Key findings: replace "No exact estimate or interval was read" with "In the open preprint: reduced exposure +2.11 degrees (95% CI 0.15 to 4.06, P = 0.035); increased exposure -2.48 degrees (95% CI -4.79 to -0.17, P = 0.036). Both intervals come close to zero."
- Method: "10 days: 3 baseline days, then 7 days of reranking."
- Replication and critique: add "A later study from an overlapping team, [[stray-2026-prosocial-ranking-challenge]], ran five rankers on three platforms for months and found a smaller pooled drop, 1.5 points. It shares two authors and the method, so it is not an independent replication. A different team's months-long test of unfollowing hyperpartisan accounts, [[rathje-2025-unfollowing-hyperpartisan-influencers]], points the same way." Change "whether it lasts is not shown in the abstract" to say the study itself did not test persistence.

Twins (`tools/twins.py`): 25 files. Files that repeat "10 days" with no baseline split, or "about 2 points" with no interval: `map/7-media-digital-crowds/polarization/affective-polarization.md` line 120; `map/7-media-digital-crowds/attention-ranking/engagement-ranking.md` line 95; `ledger/claims/algorithms-drive-polarization.md` line 119; `ledger/claims/time-ordered-feed-leaves-affective-polarization-unchanged.md` line 85; `cases/digital/meta-election-studies-2020.md` lines 118 and 164; `frontier/review.md` line 677; `frontier/frontier-feeds-and-polarization.md` line 223; `frontier/hypothesis-hostile-content-dose.md` lines 185 and 221; `frontier/hypothesis-network-level-feed-effects.md` line 147; `methods/computational-social-science.md` line 52; `library/frontier-2020s/gauthier-2026-x-feed-algorithm.md` line 69. The ledger claim `algorithms-drive-polarization` (line 129) already treats stray-2026 and piccardi as one line, so no grade moves.

## Minors

1. **nguyen-2025-short-form-video** (JC). `library/frontier-2020s/tang-2026-short-form-video.md` line 36 says the two reviews likely pool many of the same primary studies and are not fully independent. Correction: "a meta-analysis by a different team, likely pooling many of the same primary studies".

2. **nyc-doi-2020-nypd-floyd-protests** (JC). Report PDF at nyc.gov, executive summary pp. 1 to 4: the sentence the Thesis draws on also says most officers' conduct was appropriate; the report says tactics made confrontations worse and raised tension. `cases/movements/black-lives-matter-2020.md` line 85 says the inquiry does not say police caused the disorder. Correction: add the balancing clause to the Thesis; in "What it changes in the map" replace "a cause of disorder" with "made confrontations worse".

3. **pew-2020-qanon-five-facts** (JC). Pew page (HTTP 200 today): the March and September figures come from the same panel members, and the page warns that re-asking may account for part of the rise. The note's frontmatter record says the caveat is in the note; the body does not have it. `cases/digital/qanon-2017-2021.md` line 98 does. Correction: add the caveat to Key findings next to the 23% to 47% line. Replace "None yet" in the dependents line: the case cites it.

4. **pfander-2025-news-judgements-meta** (JC). PMC12018262: acknowledgements thank H. Mercier; references 13 and 14 are Altay and Mercier papers; first author's affiliation is Institut Jean Nicod. `sperber-2010` carries `independence_group: mercier-sperber`. Correction: set a shared label or `shares_authors_with: [altay-2023-misinformation-on-misinformation]` on both notes; reword to "by authors who did not write the 2010 paper but are close to its group". No grade hinges on it: the epistemic-vigilance card is `contested`.

5. **stein-2023-realtime-user-ratings** (JC). `library/bench/van-de-rijt-2019-self-correcting.md` has `independence_group: van-de-rijt-lab`; `library/frontier-2020s/frey-2021-sequential-wisdom.md` has none; this note has `frey-van-de-rijt` and says all three are one line. Correction: one label on all three. Dependents line: [[wisdom-of-crowds]], [[informational-cascades]], [[informational-conformity]], [[homophily]], [[echo-chambers]] and [[misinformation-spread]] do not cite the note; only frontier files do. Say "no card cites it yet". No grade hinges on it.

6. **stray-2026-prosocial-ranking-challenge** (JC). arXiv author list (44 names, https://export.arxiv.org/api/query?id_list=2603.19626) against library `authors` fields: Smitha Milli is an author of `milli-2025-engagement-divisive-content`, Chris Bail of `bail-2018-opposing-views-polarization` and `bail-2021-social-media-prism`, Yphtach Lelkes of `holliday-2025-depolarization-hard`. All sit in `ledger/claims/algorithms-drive-polarization.md` beside this note (Milli as supporting, line 6). Correction: add these three overlaps to the Independence bullet with "the data differ". The paper also cites Levy 2021 as a similar result (0.96 points); a pointer to [[levy-2021-social-media-news-polarization]] would help. The claim is `contested`; no grade moves.

7. **tiratelli-2021-riot-patterns** (JC). OpenAlex abstract: riots are "often short-lived". Correction: "Riots were often short". The UCL repository copy returned 403, so the full text was not opened.

8. **un-hrc-2023-korea-concluding-observations** (JC). UN PDF para 27: the Committee "is concerned" that the state "allegedly failed"; an independent investigation "does not appear" to have been carried out. Correction: Thesis to read "voiced concern that South Korea allegedly lacked adequate prevention and response, and said no full independent investigation appeared to have been carried out by late 2023"; map line "no independent inquiry appeared to exist". The Committee says nothing about crowd behaviour, so "not crowd behaviour" is the note's reading and should be marked as such.

9. **valgardsson-2025-crisis-political-trust** (JC). Open full text at Cambridge Core (HTTP 200 today): country trends use the whole dataset; regional and global trends use 2,799 surveys from 89 countries that were democracies for most of the period. The six institutions are parliament, government, political parties, civil service, legal system and police. The multilevel models give about 8.4 points lower for parliament and about 12.5 points higher for police over 1990 to 2019. Correction: replace "worldwide" with "across 89 democracies in the pooled models"; fill the "Not verified" line from the full text. Twin to check: `ledger/claims/trust-migration-from-institutions-to-in-groups.md`.

10. **white-2026-ai-moral-persuasion**. PsyArXiv v4 PDF p. 4: 47% vs 27% and 42% vs 33% are unadjusted means; 18.4 and 7.7 points are the model estimates. Correction: "18.4 points in the model (unadjusted means 47% vs 27%)" and the same for the follow-up. Dependents line: `ai-persuasion` does not cite the note.

## Dependents lines (W42, reported, not graded)

- Topics only, no file named: 20 of 28 (nguyen, nyc-doi, oconnell, papasavva, pfander, pfundmair, philpot, piccardi, qin, radhakrishnan, rebechi, sec-2021, select-committee, sieben, simchon, thorp, tiratelli, un-hrc, valgardsson, welch).
- Stale or wrong: 5 (pew-2020 and rose-2023 say "None yet" though a case or hypothesis file cites them; vohs-2021 says "Planned ledger claim" though `ledger/claims/ego-depletion.md` exists and cites it; stein-2023 names six cards that do not cite it; white-2026 names one).
- Names files that do cite it: 3 (stray-2026, tyson-2024, walasek-2024).

## Not re-opened

- CDC MMWR page and PDF for radhakrishnan-2022: HTTP 403. Record and abstract checked at Crossref and OpenAlex only.
- sec.gov PDF for sec-2021: HTTP 403. Checked against the wording tool's cached copy of the same PDF (45 pages, page 42 unread).
- OSF API for the Stein project (osf.io/p5byq): HTTP 403. Creation date taken from DataCite.
- UCL repository copy of tiratelli-2021: HTTP 403. Abstract only.
- Europe PMC REST full text for pfander-2025: HTTP 500. NCBI E-utilities returned the same article.
- select-committee-2022: pages 161 to 845 not read. Every statement in the note was found in pages 1 to 160.
- thorp-2024: paywalled; only the abstract passage was read, as the note says.
- OpenAlex citing-works search returned 429 for piccardi-2025 and radhakrishnan-2022 and was not repeated; Crossref `update-to` and OpenAlex `is_retracted` were read for both.
- Abstract-only notes where an open full text exists (W31): pfundmair-2022, qin-2024, valgardsson-2025, tiratelli-2021, piccardi-2025.

## Outside finds (titles seen in citing-works searches; not opened unless stated)

- vohs-2021: Baumeister, Tice and Bushman 2022 (doi 10.1177/17456916221121815) and 2023 (doi 10.1017/sjp.2023.6), reviews of multisite replications by the theory's originators; Dang, Xiao and Mao 2025, "Revisiting Ego Depletion" (doi 10.1177/18344909251386084). None is in the library. Titles only.
- qin-2024: the open full text dates the Weibo posts to 2009 to 2013 and the events to 2006 to 2017; the note follows the abstract's single range.
- pfundmair-2022: a 2026 preprint by an overlapping team (doi 10.31234/osf.io/a7hsy_v1), record confirmed at Crossref.
- simchon-2026: a 2026 review on signal detection in misinformation research cites it. Title only.
- un-hrc-2023: later Korean steps toward an inquiry are not in the library and were not searched for here.
