---
id: sweep-r6-g3
type: note
title: Gate 5 round 6 full-text sweep, group g3 (seven hypothesis files)
status: draft
author_agent: skeptic
reviewer_agent:
last_checked: 2026-12-19
---

# Full-text sweep, group g3 (report only)

Brief: `work/gate5/sweep-r6-fulltext.md`. No file under `frontier/`, `library/`, `map/`, `ledger/` or `cases/` was edited. No git command was run. All requests used the client name `research-client/1.0`. No bot challenge was solved and no web-archive copy was requested. Slugs are written in backticks, not as wikilinks. Downloads sit in the scratch directory, apart from scripts, and were read with `python3 -I`.

Effort went to notes written from an abstract or record whose full text is open. Notes with a recorded full-text read were skipped, with one exception (Ireland 2026, file 5), where the note says it leaves out a table that bears on the hypothesis. The three items listed as already known (guess-2023 full text and errata; Ye 2021 Supplementary Table 1; yu-2024's open question) are not re-reported.

## Summary

| file | verdict | worst severity | findings |
|---|---|---|---|
| `frontier/hypothesis-hostility-edge-from-ranking.md` | clean on the hypothesis, partial (2 texts unopened) | minor | F1-1 to F1-4 |
| `frontier/hypothesis-network-level-feed-effects.md` | finding, partial | material | F2-1, F2-2 |
| `frontier/hypothesis-protest-news-not-calls.md` | clean, partial (4 texts unopened) | minor | F3-1 to F3-3 |
| `frontier/hypothesis-police-force-next-week-turnout.md` | finding, partial | material | F4-1, F4-2 |
| `frontier/hypothesis-science-trust-fall-is-partisan.md` | finding | material | F5-1 |
| `frontier/hypothesis-identity-tags-block-tipping.md` | finding | material | F6-1, F6-2 |
| `frontier/hypothesis-run-chatter-follows-large-exits.md` | finding, partial | material | F7-1 to F7-4 |

No finding is fatal. In all seven files the hypothesis sentence, as posed, is still unanswered. Eight findings are material: F2-1, F4-1, F5-1, F6-1, F6-2, F7-2, F7-3, F7-4. The one with the largest practical effect is F6-1: an open paper reports the tipping rate at a 25% committed share in groups of 12 as 66%, not the 80% the power calculation assumes, and joint power falls from 0.84 to about 0.52.

Numbers marked "my arithmetic" or "my simulation" were computed by me from figures printed in the source. Everything else was read at the place named. PDF pages are counted from the first page of the file unless "printed" is written.

---

## File 1: `frontier/hypothesis-hostility-edge-from-ranking.md`

Verdict: **clean on the hypothesis, partial**. No opened full text splits participants' own engagement by attack and praise under ranked and time-ordered feeds. Four minor points.

### Texts opened

| source | URL opened | HTTP | what was read |
|---|---|---|---|
| Piccardi 2025 (`piccardi-2025-feed-reranking`) | `https://arxiv.org/html/2411.14652v2` | 200 | whole text, supplement S9 (engagement) |
| Grüning and Katsaros 2026 (`gruning-2026-nextdoor-filtering`) | `https://arxiv.org/html/2607.21853v2` | 200 | whole text |
| Bagchi 2024 (letter on the break-glass period) | `https://arxiv.org/html/2409.18393` | 200 | whole letter |
| Stray 2026 (`stray-2026-prosocial-ranking-challenge`) | `https://arxiv.org/html/2603.19626v2` | 200 | keyword read: engagement, toxic, preregistered outcomes, SI 1.1 and 1.5, limits |
| Huszár 2022 | NCBI efetch `db=pmc`, PMC8740571 | 200 | keyword read: outcomes |
| Gauthier 2026 (`gauthier-2026-x-feed-algorithm`) | NCBI efetch `db=pmc`, PMC13061628 | 200 | keyword read: toxic, hostile, out-party, engagement |
| Epstein 2026, PNAS Brief Report (no note; outside find 4) | NCBI efetch `db=pmc`, PMC13506001 | 200 | whole report |
| Falkenberg 2024 (no note; file lines 176, 214) | NCBI efetch `db=pmc`, PMC11564638 | 200 | Methods, Results on engagement, Discussion |

### Unopened

- `brady-2026-redesigning-algorithms-norms` main text: OpenAlex lists it as closed, with no open location.
- `guess-2023-feed-algorithms` full text and errata: known, not re-reported.
- Other outside finds in the Searched section (PLOS ONE item, tandfonline items): not attempted; none is cited in the tested section.

### Confirmed against full text (no change needed)

- Piccardi 2025: individual randomization; engagement is not split by the type of post. In the reduced-exposure arm over the 7 treatment days, views fell by 169.52 (CI -325.48 to -13.56) and likes by 24.06 (-39.53 to -8.59); reposts did not change reliably (S9). The file's "None splits participants' engagement by attack and praise" holds.
- Bagchi 2024: 63 break-glass changes; the letter's concern is untrustworthy news, and it says other results may also be affected. The file's use is fair.
- Huszár 2022 and Gauthier 2026: no engagement split by hostile or out-party content.

### Findings

**F1-1 (minor, description). Nextdoor: one measure did move.**
- File line 155: "no measure of visits, reading or posting changed".
- Full text, Study 2 results: the average toxicity of comments that users viewed fell more in the treated group (F = 7.779, p = .005; a 4.8% against a 2.6% pre-to-post decrease). The visit, reading and posting measures did not move, so the sentence is true as worded but reads as "nothing else changed".
- Also in the text: Study 1 ran in the United States from 10 August 2022 with 12 measures; Study 2 ran in four countries with enrolment 28 November to 2 December 2023, a toxicity cut-off of 0.70 and 15 measures. Data and code are on OSF. The note says affiliations and data terms were unread.
- Librarian: re-read the note from the arXiv HTML; add the viewed-toxicity result and the OSF deposit.
- Theorist: add "the toxicity of comments viewed fell" after the null on activity; drop "abstract only" once the note is updated.
- Twins: none found for this sentence.

**F1-2 (minor, description). Prosocial Ranking Challenge: the split by post type was preregistered and is pending.**
- File line 153 region: the note records no engagement split by post type.
- Full text, SI 1.1 and 1.5: two preregistered secondary outcomes, the engagement rate on toxic posts and on political or civic posts, could not be computed because of a view-logging fault on Facebook before September. The text says they will be reported in a companion study. It also says the design cannot estimate second-order or network effects.
- Theorist: say the split was preregistered, not yet reported, and promised in a companion paper. That paper would be the nearest test when it appears; add it to "What would change the picture".
- Librarian: add the two unreported outcomes to the note's Key findings.

**F1-3 (minor, caveat omitted). Falkenberg 2024: what "engagement" means.**
- File lines 176 and 214: out-group interactions "drew lower engagement".
- Full text, Methods and Discussion: engagement is the like count on posts that mention another user, in a 24-hour sample, counted in the first 10 minutes after posting; 66% to 78% of such posts had no like. The authors say lower engagement with toxic posts may be real or may come from down-ranking by the platform's recommender.
- Theorist: add both points. The second matters here: the counter-evidence is itself confounded with ranking, which is the treatment in this hypothesis.
- Librarian: if a note is written, record the 10-minute like window.

**F1-4 (minor, optional). Epstein 2026: a sourced figure for sparse engagement.**
- Full text: 715 US users, September to October 2024, with both the ranked and the following feed collected for each user (within user, not randomized). Logged own engagement over 24 hours: 31,536 view events from 1,023 participants, and 961 labelled engagement events from 149 participants; replies were 6.8% of engagement events. Anonymized data are public.
- Bears on power only: engagement events per user are rare, so the low-activity case in the file's power section is the realistic one. No sentence is wrong.

---

## File 2: `frontier/hypothesis-network-level-feed-effects.md`

Verdict: **finding, partial**. No feed experiment randomized by cluster or by treated share was found in any opened text. The Searched record names the wrong nearest find.

### Texts opened

| source | URL opened | HTTP | what was read |
|---|---|---|---|
| Bak-Coleman 2025 (no note; file line 98, "abstract opened") | `https://arxiv.org/html/2505.09254` | 200 | whole text |
| Oswald, Schulz and Lorenz-Spreen 2025, SocArXiv p2jaq_v1 (no note) | `https://osf.io/download/67ea57fbbcc7ffbd7ab2510d/` (file id from the OSF API) | 200 | 21-page PDF, last page empty; whole text |
| Enríquez, Larreguy, Marshall and Simpser 2024, JEEA 22(4), doi 10.1093/jeea/jvae011 (no note) | `https://api.openalex.org/works/doi:10.1093/jeea/jvae011` and the Crossref record | 200 | abstract and record only |
| Piccardi 2025 | as in file 1 | 200 | limits section |
| Stray 2026 | as in file 1 | 200 | limits section |
| Braghieri 2022, working-paper copy | `https://rationality-and-competition.de/wp-content/uploads/2022/02/320.pdf` | 200 | 81 pages, keyword scan only: political, polariz, partisan |

### Unopened

- Enríquez 2024 full text: `academic.oup.com` returned 403 (challenge); other copy on SSRN.
- `guess-2023-reshares` repository copy at `cdr.lib.unc.edu`: connection reset twice.
- Bursztyn 2026 (the file's nearest find): SSRN only.
- `dspace.mit.edu` copy of Braghieri: 405.
- `allcott-2024` note records a full-text read; skipped.

### Findings

**F2-1 (material, Searched record; hypothesis sentence untouched). Two group-randomized social-media experiments are nearer than the find the file names.**
- File lines 94 and 98 to 99: searched for experiments that assign a change to whole clusters "or vary the treated share within clusters"; Bak-Coleman 2025 is recorded at abstract level; Bursztyn 2026 is named as the nearest find.
- Bak-Coleman full text names group-randomized designs that the abstract does not: Stein, Keuschnigg and van de Rijt 2023 (laboratory networks), Oswald and colleagues 2025, Enríquez and colleagues 2024, and a planned teen trial with a group-level design.
- Enríquez 2024 (abstract at OpenAlex): randomized saturation across Mexican municipalities in 2018. Facebook ads about municipal spending irregularities were shown to 20% or 80% of the electorate. Vote shares of incumbent parties with zero or negligible irregularities rose 6 to 7 points in directly targeted precincts, and both the direct effect and the spillover were larger at 80% than at 20%, mainly in socially connected municipalities. This is a social-media experiment that varies treated share by cluster and finds that the effect per treated unit rises with the share. It tests ads and votes, not a feed change and not out-party feeling.
- Oswald 2025 (PDF, whole text): 520 US participants randomly assigned to six private subreddits (two with incentives, two with moderation norms, two control) for 4 weeks; 5,819 comments from 331 commenters; preregistered. Whole communities were treated. No reliable change against control in affective polarization, efficacy, interest or trust. Six clusters, so it cannot estimate a cluster effect, but it is a whole-community treatment with the file's outcome.
- "No feed experiment randomized by cluster or by treated share was found" stays true. What is wrong is the implied picture that no social-media experiment varies treated share.
- Librarian: notes for Enríquez 2024 (abstract level until a full text is opened) and Oswald 2025 (full text open).
- Theorist: in Searched, record the three named designs from the Bak-Coleman full text and mark it "full text opened". In "What is already tested", add one bullet each for Enríquez (saturation design, larger per-unit effect at 80%; other treatment, other outcome) and Oswald (whole-community treatment, null on affective polarization, six clusters). Enríquez supports the plausibility of the claim; Oswald leans against a large community-level effect.
- Twins: `frontier/frontier-feeds-and-polarization.md` line 165 and `frontier/review.md` line 425 carry the same absence statement and should name the two near finds.

**F2-2 (minor, number and locator). The 2-point benchmark.**
- File line 78: "about the whole 10-day individual effect of demotion".
- Piccardi full text: the study lasted 10 days, 3 baseline and 7 treatment. The effect is 2.11 degrees (0.15 to 4.06; P = 0.035) after 7 days of treatment. The limits section says cluster randomization is hard with a browser-extension method and that the full feed inventory could not be collected.
- Theorist: write "7 days of treatment in a 10-day study" and give the interval. In Feasibility, state that the method the design borrows has not been run by cluster and that its authors name this as a limit; Stray 2026 says the same of its design.
- Twins: none found for "10-day".

---

## File 3: `frontier/hypothesis-protest-news-not-calls.md`

Verdict: **clean, partial**. No opened text models protest onset on reports and calls together. Three minor points.

### Texts opened

| source | URL opened | HTTP | what was read |
|---|---|---|---|
| Jost and Dogruel 2026 (Searched, line 112; no note) | `https://osf.io/ne93f/download` | 200 | 38-page PDF, last page empty; whole text |
| Yeaton 2025, SocArXiv y93s2_v1 (line 59; no note) | OSF download, file id from `https://api.osf.io/v2/preprints/y93s2_v1/` | 200 | 76-page PDF; text read; pp. 49, 61, 62, 65, 76 are tables or figures and were not read by eye |
| LeBas and Young 2023 (no note) | Cambridge open-access PDF from the OpenAlex location | 200 | 19 pages, whole text |
| Slobozhan 2023 | NCBI efetch `db=pmc`, PMC9811864 | 200 | Methods, Results |
| arXiv 2603.11057, 2611.00845, 2602.02640 | `https://arxiv.org/html/<id>` | 200 | design and outcome sections |

### Unopened

- `grechanaya-2026` and `mateo-2022`: tandfonline only.
- `miner-2026`: OUP and sagepub only.
- Doroshenko and Wilson 2026: sagepub.
- `kadivar-2024` and `castro-2022` notes record full-text reads; skipped.

### Confirmed against full text

- Jost and Dogruel: calls only, and the outcome is crime, not protest. The authors had no data on protester numbers (p. 25).
- Yeaton 2025: no coding of reports against calls and no onset model.
- LeBas and Young 2023: stated intentions only; the authors chose not to ask about actual participation.
- Slobozhan 2023 and the three arXiv papers: none models onset.

### Findings

**F3-1 (minor, feasibility). A published call classifier sits below precondition (b).**
- File line 93: classifier F1 of at least 0.80 for each label.
- Jost and Dogruel PDF p. 12: their call classifier reached Fleiss kappa .74 for coders and precision and recall of .73.
- Theorist: cite this as the one benchmark found and say the 0.80 bar has not been met in the nearest published classifier. The precondition already protects the test; the feasibility paragraph should say the risk is real.

**F3-2 (minor, number). Yeaton's article count differs inside the preprint.**
- File line 59: "about 2.6 million news articles".
- PDF pp. 1, 4 and 36 say 2.6 million; the Data section (p. 20) says 1.18 million collected for 2018 to 2022. The file follows the abstract.
- Theorist: write "2.6 million in the abstract; 1.18 million in the Data section (p. 20)", or drop the figure. It is a record-only line, not support.

**F3-3 (minor, optional). A coding precedent.**
- arXiv 2602.02640 codes posts into categories that include a call to action and news sharing, then models how far posts spread, not protest. The file lists it as "none a direct test", which is right. It is the nearest published codebook for the report and call labels, and could be named under precondition (a).

---

## File 4: `frontier/hypothesis-police-force-next-week-turnout.md`

Verdict: **finding, partial**. The US 2020 matched test is still not run. One cited source is used for one side only, and it supports both sides.

### Texts opened

| source | URL opened | HTTP | what was read |
|---|---|---|---|
| Demirel-Pegg 2018, author manuscript (`demirel-pegg-2018-gezi-escalation`; note: abstract only, download failed) | `https://scholarworks.indianapolis.iu.edu/bitstreams/bec3376f-8d83-4174-a21b-499f6d6d9802/download` | 200 | 29-page PDF; text pp. 1 to 19 and 24 to 29; pp. 20 to 23 are figures and were not read by eye |
| ACLED report (`kishi-2020-acled-summer-demonstrations`) | `https://acleddata.com/report/demonstrations-and-political-violence-america-new-data-summer-2020` (after redirect) | 200 | section on the government response; Portland and Seattle passages |
| LeBas and Young 2023 | as in file 3 | 200 | whole text |

### Unopened

- `onursal-2026`: sagepub only.
- `steinert-threlkeld-2021` appendix S9.9; `pressman-2022` (paywalled); Gomez-Ruiz 2025 (sciencedirect).
- `castro-2022`, `siddiqui-2025` notes record full-text reads; skipped.

### Findings

**F4-1 (material, "What would count against it"; hypothesis sentence untouched). Gezi is cited for demobilization only. The paper reports backlash under chemical agents and decline under arrests.**
- File line 93: fewer events after force would fit "the Gezi path, where a campaign demobilized".
- Manuscript p. 12: 1,416 hand-coded events from one daily paper, at daily intervals.
- pp. 13 and 15: in the first three weeks, policing with tear gas, water cannon, pepper spray and plastic bullets went with escalation, which the author reads as backlash.
- p. 14: from 18 June 2013, waves of targeted arrests coincided with decline. The average count of protest events was 211 in the first three weeks and 75 in the fourth, a 64% fall. Arrest waves are dated 18 June, 5 July, 8 to 15 July and 22 July.
- The analysis is descriptive, with no model and no matched comparison.
- Why it matters: the file's claim covers arrests, chemical agents and projectiles together. This source splits them: the first two tool types went with more protest, arrests with less. The file reports from `castro-2022` that in Chile arrests were followed by rising protest over 7 days. So the file would hold two daily event series that disagree on arrests. Gezi is a fifth study with daily event data; line 63 counts four.
- Librarian: rewrite the note from the manuscript; add the event count, the two phases, the 211 and 75 figures with page numbers, and the single-newspaper limit.
- Theorist: in "What is already tested", add a Gezi bullet with both halves. In line 93, keep Gezi under "fewer events after force" for arrests only. Add to "Reported, not decisive" a split of the outcome by tool type, since two sources now disagree on arrests.
- Analyst: `cases/movements/gezi-park-2013.md` lines 39, 48, 80, 88 and 107 say the source was read as an abstract or make absence claims against it; the daily series and the 64% fall are now locatable. The case needs a procedure-2 pass against the manuscript.
- Twins: the Gezi case lines above. No other file cites the 211 or 75 figures.

**F4-2 (minor, bears on precondition c). The pool of force events is smaller than the file's upper figure, and the report holds a US before-and-after description.**
- File line 111: interventions of any kind were more than 9% of over 7,750 movement events, "about 698 or more"; 524 treated events are needed.
- ACLED page, government-response section: authorities used force in over 54% of the demonstrations where they engaged; over 5% of movement-linked events met force, against under 1% of other demonstrations. In July 2020 force was used in at least 65 events, against 3 in July 2019.
- My arithmetic: 5% of 7,750 is about 388. ACLED's "force" leaves out interventions with arrests only, which the file counts as treatment. So the pool lies between about 388 and about 698 before the non-overlap rule. The file already says the main source may fall short; it should give the lower figure.
- Same page: after federal agents arrived, the share of Oregon demonstrations with intervention rose from about 8% to nearly 28%, the share of Portland demonstrations met with force from under 24% to 40%, and the violent share of Portland demonstrations from 53% to nearly 62%. This is a descriptive before-and-after on shares, not on event counts, with no control. "None tests it in the United States" (line 63) holds, but the file should mention it as the nearest US description.
- Librarian: add the 54%, 5% and 65-event figures and the Oregon figures to the note.
- Theorist: line 111, add "about 388 by the report's force share (5% of 7,750), more once arrest-only interventions are counted". Line 63 region, add the Portland description with its limits.
- Twins: `cases/movements/black-lives-matter-2020.md` lines 47 and 49 already carry these figures correctly. No change there.

---

## File 5: `frontier/hypothesis-science-trust-fall-is-partisan.md`

Verdict: **finding**. The party-gap index is still untested. The preprint already ran the file's main control, pre-2020 polarisation, as a predictor, and the file does not say so.

### Texts opened

| source | URL opened | HTTP | what was read |
|---|---|---|---|
| Ireland 2026 preprint (`ireland-2026-science-versus-scientists-trust`) | OSF download, file id from `https://api.osf.io/v2/preprints/sbgjq_v1/` | 200 | PDF; methods p. 12, results p. 22, Supplementary Table S22 on p. 43; pp. 2, 46 and 49 are sparse |
| 119-country paper, doi 10.3389/fcomm.2026.1975700 | publisher page | 200 | design and moderators |

### Unopened

- Milkoreit and Smith 2024, Starr 2025, Hyde (sagepub); tandfonline items; Bryan, Schulman (OUP).
- `cologna-2025`, `tyson-2024`, `kennedy-2023`, `gallup-2019`: notes record page or full-text reads; skipped.

### Confirmed against full text

- The 119-country paper has no party or ideology moderator. The file's description holds.

### Findings

**F5-1 (material, re-scope point 2 and the proposed model; hypothesis sentence untouched). The preprint reports seven country-level moderators, one of them polarisation, that the note and the file leave out.**
- File line 94: the preprint "tested two candidate moderators", plus a third; "None of the three is a party gap". File line 118: the model controls for "a pre-2020 political polarization score from an expert-coded country dataset". File lines 109 and 130 name old polarisation as the rival.
- Note line 66 says the paper's exploratory meta-regressions exist (printed p. 11; Table S22) and that the note "reports none of them".
- Table S22 (PDF p. 43): country-level meta-regressions of the 2018 to 2025 change in the gap between strong trust in science and strong trust in scientists, per standard deviation of each predictor, in percentage points, without and with six region terms:
  - political polarisation in 2018 (expert-coded country index), 95 countries: 0.83 (-0.71 to 2.37); with regions 0.90 (-0.39 to 2.18);
  - electoral democracy in 2018, 95 countries: 2.14 (0.52 to 3.75); with regions 1.30 (-0.40 to 3.00);
  - freedom of expression, 95: 1.04 (-0.47 to 2.56); with regions 0.36 (-1.11 to 1.83);
  - freedom from media censorship, 95: 1.39 (-0.27 to 3.05); with regions 0.46 (-1.13 to 2.05);
  - log GDP per head, 94: 0.47 (-1.54 to 2.49); with regions 0.22 (-2.26 to 2.71);
  - excess deaths per 100,000 in 2020 and 2021, 93 countries: 1.93 (0.50 to 3.35); with regions 1.29 (-0.25 to 2.84);
  - vaccination coverage in December 2021, 87: 1.16 (-0.47 to 2.78); with regions 1.37 (-1.17 to 3.92).
- The table note says the intervals are not adjusted for testing seven correlated predictors.
- Reading: pre-pandemic polarisation did not reliably predict the shift in the gap. The interval is wide, so this is an unresolved estimate, not a null. The outcome is the gap between the two items, not the scientists item alone, and the predictor is a general polarisation index, not the file's party gap in approval of pandemic handling. So the hypothesis is not answered. But the file's main control and named rival has already been run on the same 95 countries and waves, with a public result, and the file says only three moderators were tried.
- The preprint says country-wave estimates, code and result tables are in a supplementary archive. If the scientists-only change by country is in that archive, the "old polarization" half of the test can be run now, before any party-gap index is built.
- Librarian: add Table S22 to the note's Key findings, with the seven rows and the outcome definition; drop "reports none of them". Check whether the supplementary archive is deposited and what it holds.
- Theorist: line 94, replace "two candidate moderators ... a third" with the full list and say the polarisation index was unresolved on the gap outcome. Line 118, name the index the preprint used, or say why a different one is chosen. Line 148 (grade reasoning), add the same. In "What would count against it", add that excess deaths and electoral democracy, not polarisation, were the only predictors resolved without region terms, and neither survived them.
- Twins: `frontier/review.md` line 571; `frontier/frontier-pandemic-collective-behaviour.md` lines 206, 222 and 232 (same "two moderators" account).

---

## File 6: `frontier/hypothesis-identity-tags-block-tipping.md`

Verdict: **finding**. No opened text plants a committed minority in groups with identity-labelled options. Two descriptions of tested work are wrong against open full texts, and one of them changes the power calculation.

### Texts opened

| source | URL opened | HTTP | what was read |
|---|---|---|---|
| Mlakar 2026 (`mlakar-2026-consistent-minorities-tipping`; note: abstract only) | `https://www.nature.com/articles/s41598-026-39481-9` | 200 | Methods, Results, Table 1 text, data statement |
| Centola 2018, accepted manuscript (`centola-2018-tipping-points`; note: record and editor's summary) | `https://openaccess.city.ac.uk/id/eprint/20031/1/CM_CRO_Version.pdf` | 200 | 25-page PDF; text pp. 1 to 17 and 20 to 24; pp. 18, 19 and 25 are sparse (figures) and were not read by eye |
| Galeotti, Krutaj and Villeval 2026, PNAS (no note; review line 39) | NCBI efetch `db=pmc`, PMC13037901 | 200 | design and results |

### Unopened

- `ehret-2022-group-identities-tipping` version of record (paywalled; the note used the working paper).
- von Flue 2026 (university copy not attempted); `iacopini-2022` full text.
- Ye 2021 supplement: known, not re-reported.

### Confirmed against full text

- Galeotti 2026: societies of 21, a random leader, no identity label, no committed minority and no bots. The file's description holds.

### Findings

**F6-1 (material, tested section and power assumption A1; hypothesis sentence untouched). Mlakar 2026 tested a 25% committed share in groups of 12 and reports the tipping rate.**
- File line 75: "Group size, minority share and labels are not in the abstract". File line 118, A1: p_N = 0.8, from 16 of 20 groups pooled over three bot shares, "not a rate at 25%".
- Full text, Methods: 952 recruited, 826 analysed, 112 sessions with 12 seats each. Consistent condition: 9 humans and 3 bots (25%) that chose the alternative in every round. Inconsistent condition: 8 humans and 4 bots, 2 always choosing the alternative and 2 switching at random, for 25% support on average. Up to 24 rounds. Neutral product names. A real bonus that decayed to zero by round 24. Participants did not know about the bots. Preregistered. Run 25 April to 13 May 2022. Data and code are public on OSF.
- Full text, Results: tipping in 37 of 56 consistent sessions (66%) and 28 of 56 inconsistent sessions (50%). Under the preregistered outcome, full conversion of every participant, 30 of 56 (54%) and 22 of 56 (39%), 52 of 112 overall. A further 41 sessions, in which a majority followed the bots at some point without full conversion, were classed by five blind raters. The 66% and 50% figures count full conversions plus the sessions rated as tipping (13 of the 41; my arithmetic, 65 minus 52).
- What this contradicts:
  1. Line 75: size, share and labels are all stated in the open paper.
  2. Note line 54 and card line 58: "did not test the roughly 25% share". It tested exactly 25%, with bots, in the Ye 2021 setting.
  3. A1: the only published rate at 25% with neutral labels in groups of 12 is 0.66 (0.54 on the preregistered outcome), not 0.8.
- My simulation (20,000 draws, seed 20261219, 45 groups per arm, the file's two tests and precondition f; it reproduces the file's 0.84 at p_N 0.8 and p_P 0.2, and 0.63 at 0.7 and 0.2): joint power is 0.52 at p_N 0.66 and p_P 0.20, and 0.21 at p_N 0.54 and p_P 0.20. At p_P 0.10 it is 0.95 and 0.63. Precondition f holds in 0.99 and 0.71 of draws.
- My arithmetic: with the known Ye supplement count at 3 bots (4 of 6), the pooled rate at 25% is 41 of 62, 0.66.
- The design's 30-round window against Mlakar's 24 rounds, and a decaying bonus, may move the rate. That is a reason to state the assumption, not to keep 0.8.
- Librarian: rewrite the note from the full text (design, counts, both outcome definitions, data location). Change "did not test the roughly 25% share". Note that it shares the Ye 2021 platform, so `independence_group` should be checked.
- Theorist: line 75, give size, share and counts. Line 118, reset A1 to 0.66, show power at 0.66 and at 0.54, and resize the arms or narrow the smallest effect of interest. At 45 groups per arm the test as written has about even odds of detecting a label that removes three quarters of tipping.
- Skeptic (ledger, mine to fix, librarian to countersign): `ledger/claims/committed-minorities-flip-conventions.md` lines 63 and 75 say one independent human experiment exists and that group sizes and counts were not on an opened page. Both need rewriting. The grade stays `contested`: Mlakar and Ye share a platform, and Centola's design differs.
- Twins: `map/2-social-influence/minority-influence/committed-minorities.md` lines 58, 66 and 86; `map/2-social-influence/minority-influence/minority-influence-and-conversion.md` lines 43 and 77; `frontier/frontier-movements-and-mobilization.md` line 171; `library/bench/centola-2018-tipping-points.md` line 40 ("abstract opened", "no note yet").

**F6-2 (material, tested section). Centola 2018 group sizes and counts are on an open page.**
- File line 71: "Group sizes and counts were not on an opened page".
- Accepted manuscript p. 4: 194 subjects in 10 online groups of 20 to 30. p. 5: five trials, each pairing two communities. With a committed share below 25%, on average 6% of the others had adopted the alternative by the final round. With a share from 25% to 31%, the alternative reached the majority in all five groups; uptake was 72% to 100% at 25% to 27%, and consensus came at 31%. p. 6: the authors say the 25% value should not be expected to hold everywhere.
- So the "roughly 25%" result rests on five treated groups above the threshold and five below.
- Librarian: add the counts and pages to the note; set `verified_via` to the repository copy as well.
- Theorist: line 71, replace the sentence with the counts. Add to the grade reasoning that the threshold rests on 10 groups.
- Twins: ledger claim line 63 (as above); card line 58 region.

---

## File 7: `frontier/hypothesis-run-chatter-follows-large-exits.md`

Verdict: **finding, partial**. No opened text sets the onset of large-wallet outflows against the onset of posts. Four statements need change. Three of them rest on notes or records written from an abstract or a landing page.

### Texts opened

| source | URL opened | HTTP | what was read |
|---|---|---|---|
| Liu, Makarov and Schoar, JFE 184 (2026) 104359 (`liu-2026-terra-luna-run`; note: abstract only) | `https://researchonline.lse.ac.uk/id/eprint/137575/8/1-s2.0-S0304405X26001303-main.pdf` | 200 | 19-page version of record; whole text; last page sparse |
| Replication package for the same paper | `https://data.mendeley.com/public-api/datasets/j5d8n7hzdy` | 200 | record only: version 4, one zip of 97.8 MB, data CC BY 4.0, code MIT; zip not downloaded |
| BIS Bulletin 69 (`cornelli-2023-crypto-shocks-retail-losses`; note: PDF not read) | `https://www.bis.org/publications/bulletin-69-crypto-shocks-and-retail-losses.pdf` | 200 | 9-page PDF; text pp. 2 to 8; cover and last page sparse |
| Cookson and colleagues, working-paper version of 23 July 2024 (`cookson-2026-social-media-bank-run`) | `https://hal.science/hal-04660083/document` | 200 | 55 pages; data, timing and results sections; pp. 51 and 55 sparse |
| Xiang 2026 (search record, line 129) | `https://arxiv.org/html/2612.14298` | 200 | setup, sections IV-B and IV-C |
| Sankaewtong 2026 (search record) | `https://arxiv.org/html/2606.07442` | 200 | design |
| Anadu 2023, NY Fed Staff Report 1073, April 2024 revision (search record, line 131) | `https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr1073.pdf` | 200 | 55-page PDF; abstract, section 4.2, footnote 18, section 4.3 |
| Same report, first-version abstract | `https://api.openalex.org/works/doi:10.59576/sr.1073` | 200 | abstract only |

### Unopened

- The 2025 dissertation on Terra (line 134): repository returned 403; other copy on SSRN. It is the one near find with both outflows and sentiment, so the "no order test" statement rests on its abstract.
- Klaucke 2026: Wiley returned 403. Solanki: SSRN.
- NBER copy of Liu: 403. An older LSE file path: 404.
- Cookson version of record (sciencedirect). The working-paper version opened has no deposit-outflow analysis, so the file's sentence on first-quarter 2023 deposit outflows (line 124) could not be checked against a full text.
- `cipriani-2024` and `kelly-2025` notes record page reads; skipped.

### Confirmed against full text

- Cookson working paper: hourly tweets over the previous four hours against hourly stock returns; the run is dated from 9 am on 9 March 2023 (p. 6); 428 banks (p. 14). No contradiction with the file.
- Sankaewtong 2026: hourly synchronization of accounts, no posts.
- Liu 2026: the paper says first signs of trouble were reported in industry reports and on social media (footnote 12) and has no post series. "It orders holders against holders, not holders against posts" holds.

### Findings

**F7-1 (minor by rule, large practical effect: finer grain and public data). The Terra wallet onset is published to the hour, with a public replication package.**
- File line 121: the note "describes ledger records and no post series". File line 169: "Ledger data and labels are open. Post archives are the constraint."
- Version of record, section 3.1 and Fig. 7 (p. 9), all times UTC on 7 May 2022: one wallet withdrew 45 million UST from the savings protocol at about 5:00; a second withdrew 175 million at about noon; the first withdrew a further 30 million at about 17:00, 18 million at about 20:30 and 15 million at about 21:30, and sent 85 million to a trading pool at 21:48. The paper gives 368 million as the total for the two wallets. Other large wallets began leaving from about noon.
- The Mendeley Data record lists a public package of data and code.
- Why it matters: for the Terra cluster, half of the proposed test is already done and public. Only a post series is missing. The file's review block (line 29) records one candidate, a set of 2,683 Reddit posts with a sentiment reading for 7 May 2022; I did not open it. The file could say that one cluster can be run now as a pilot of the onset rules.
- Librarian: rewrite the note from the version of record; add the clock times with the figure and page, and the data deposit as opened.
- Theorist: line 121, add the 7 May clock times and the package. Feasibility, add the pilot. No change to Confirms or Refutes.
- Analyst: `cases/markets/crypto-cycle-2021.md` lines 52, 62, 66, 79, 81 and 88 cite this source at abstract level; the clock times are now locatable and the case timeline should use them.
- Twins: `frontier/review.md` line 480; `frontier/frontier-retail-investors-and-social-finance.md` line 168.

**F7-2 (material, tested section). The BIS bulletin's "who sold" result is on-chain bitcoin holdings, not app use, and not the stressed token.**
- File line 123: "large holders sold while small app users bought ... App use is a proxy for holdings".
- Bulletin PDF pp. 3 to 5: the selling result uses daily on-chain bitcoin holdings by wallet balance (under 1, 1 to 1,000, over 1,000 bitcoin) from a ledger analytics firm, five days either side of each shock (Graph 1.C). The largest wallets cut their bitcoin holdings in the days after the shocks while the smallest added. App data (a mobile analytics firm, 95 countries, over 200 apps) measure trading activity (Graph 1.B), not holdings.
- So the file's caveat is wrong in two ways. The holdings data are direct ledger balances at daily grain. And the asset is bitcoin, so the result says who sold bitcoin after the Terra and FTX shocks, not who left the token or lender under stress. The second point weakens the bullet as evidence for this hypothesis more than the file's caveat does.
- Librarian: read the PDF and fix the note's Method and Key findings (two data sources, what each measures, daily grain, bitcoin).
- Theorist: line 123, replace the last sentence: daily ledger balances in bitcoin by wallet size, five days either side; another asset than the one under stress; no post series.
- Analyst: `cases/markets/crypto-cycle-2021.md` lines 58, 60, 82 and 110 carry the same reading.

**F7-3 (material, search record and event rule). The staff report's threshold is $1 in the current version, not $0.99.**
- File line 131: "redemptions sped up once a coin fell below $0.99". File line 158: the $0.97 line "sits below the $0.99 level at which one staff report finds redemptions speed up". File line 167 reports "the first hour the token's price falls below $0.99".
- First-version abstract (OpenAlex, September 2023): threshold of $0.99.
- April 2024 revision, abstract and section 4.2 (PDF p. 21): the threshold is $1. A coin priced below 100 cents has daily outflows larger by 0.3 percentage points than one at or above the peg (Table 2, column 5); no other price level on a grid from 100 down to 98.5 cents shows a reliable effect. Footnote 18: below 99.1 cents outflows rise by 3.4 points a day, significant only at the 10% level.
- The estimate is on daily data. "Sped up once" in an hourly design overstates the grain.
- No post series in the report; only issuer statements on Twitter are quoted (p. 28). That part of the file holds.
- Theorist: lines 131, 158 and 167, write "$1 in the April 2024 revision ($0.99 in the first version's abstract); daily data". The $0.97 event line still sits below it. Decide whether the reported price marker should be $1 or stay at $0.99, and say why.
- Librarian: if a note is written, cite the revision and record the change between versions.
- Twins: none outside this file (grep of `frontier/`, `map/`, `ledger/`, `cases/`, `library/` for the figure with this source).

**F7-4 (material, "Why it is plausible"). Xiang 2026 has clock timing by holder class, and in one of two episodes small holders' flows went abnormal before whale redemptions.**
- File line 129: established whales "were the main source of net flows to the issuer ... Who redeemed, with no post series and no onset order against posts". File line 145, under plausibility: "established whales led redemptions to the issuer".
- Full text, setup: measures are evaluated every 15 minutes over 24-hour windows. Depeg onset is the first 15-minute close below $0.99: 05:45 UTC on 12 May 2022 for USDT and 03:00 UTC on 11 March 2023 for USDC.
- Section IV-C: the last unbroken run of abnormal values before onset began 13.25 hours ahead for large-transfer counts and 2.50 hours ahead for exchange counts (USDT); 11.00 hours ahead for large-transfer counts and 10.50 hours for exchange activity (USDC). In the USDC episode, net flows from non-whales to exchanges first crossed their threshold 21.75 hours ahead, and their last unbroken run began 9.25 hours ahead; net flows from whales to the issuer were abnormal from 5.50 hours ahead. Net flows from whales to exchanges showed no abnormal value before onset in either episode. The paper's own summary of this is that non-whale exchange flows came before whale redemptions in the USDC episode.
- So line 129 is right on who redeemed but leaves out that the paper orders holder classes on a 15-minute clock. Line 145's "led" reads as timing in a section that argues large holders move first; on timing the source is mixed. Large transfers were early in both episodes; whale redemptions were not first in one.
- The first episode is the Tether dip of 12 May 2022, not the Terra token itself. "Terra-period" in line 129 is fair; the file should name the coin.
- Theorist: line 129, add the 15-minute grain, the two onset times and the lead times. Line 145, replace "led" with "were the main source of", and move the USDC timing result to "What would count against it" as evidence that small holders can move first on exchanges. In "Why the claim is still open", this is a fourth study that orders holders against holders (no note, so the count of library studies holds).
- Librarian: a note for this paper would let the file cite it as support and counter-evidence at a location.
- Twins: none found.

---

## Requests

- **Librarian:** rewrite from full text: `mlakar-2026-consistent-minorities-tipping`, `centola-2018-tipping-points` (counts), `liu-2026-terra-luna-run`, `cornelli-2023-crypto-shocks-retail-losses`, `demirel-pegg-2018-gezi-escalation`, `gruning-2026-nextdoor-filtering`. Add Table S22 to `ireland-2026-science-versus-scientists-trust`. Add the force figures to `kishi-2020-acled-summer-demonstrations`. New notes: Enríquez 2024, Oswald 2025, Xiang 2026; optional Anadu 2023 (April 2024 revision), Falkenberg 2024.
- **Theorist:** the per-finding fixes above. F6-1 needs a new power section. F5-1 and F4-1 need new tested-section bullets. F7-2, F7-3 and F7-4 need corrected sentences.
- **Analyst:** `cases/movements/gezi-park-2013.md` (F4-1) and `cases/markets/crypto-cycle-2021.md` (F7-1, F7-2). `cases/movements/black-lives-matter-2020.md` already matches the ACLED page.
- **Skeptic, with librarian countersign:** `ledger/claims/committed-minorities-flip-conventions.md` lines 63 and 75 (F6-1, F6-2). Grade unchanged.
- **Orchestrator:** files 2, 4, 5, 6 and 7 carry `status: verified` reviews that predate these reads. Each needs a recheck after the fixes.

## Not verified

- Pages read as text only; figure pages not read by eye: Demirel-Pegg pp. 20 to 23; Centola pp. 18, 19, 25; Yeaton pp. 49, 61, 62, 65, 76.
- The Liu replication zip and the Ireland supplementary archive were not opened. Their contents are as their records or the papers describe.
- Enríquez 2024 is described from its abstract only.
- The Cookson deposit-outflow sentence (file 7, line 124) and the dissertation's "no order test" (line 134) could not be checked against a full text.
- The 211 and 75 figures for Gezi are averages as printed on p. 14; the paper does not state the unit of averaging in that sentence, and I read it as events per week.
- Nothing in this report came from memory; the memory store was empty.
