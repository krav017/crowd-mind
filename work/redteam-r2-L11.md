# Red-team round 2, part L11: 20 library source notes

Date: 2026-12-28. Agent: skeptic. Round: 2. No repo file edited except this one.

## Counts

- Units: 20. Pass: 13. Minor: 4. Fail: 3. Fail rate: 15% (3 of 20). Firm fails only: 10% (2 of 20).
- Fails by class: W52 (absence line false today): 1. W50 (later revision flagged by the record itself): 1. W49 (twin drift, held meta-analysis that pools this paper): 1.
- Firm: 2 (lucchini, mehdizadeh). JC: 1 (liu-2025-llm).
- Minor by class: W50 (held study or follow-up not linked): 3. W44 (selective restatement of a held note): 1.
- Could not audit: none.

Every unit was re-audited from scratch. For each note the record was fetched again today (Crossref and OpenAlex by DOI; the arXiv API for the three arXiv notes; the two Pew pages). Every sentence under Thesis, Method and Key findings was read against the abstract, and against the open full text where one opened (arXiv HTML or PDF for kontalexi, liu-2025-llm and mehdizadeh; PMC for liang, liu-2025-youtube, lucchini, mlakar and oconnell; the KIT repository PDF for ludwig; the Chicago Fed PDF of Kelly and Rose for the second-hand figure in koont). Later items were searched in four places: `tools/carryback.py`, the Replication and critique sections of the linked notes, sibling files, and a grep of `library/` for each absence line. The record's update fields, PubMed comment links and an OpenAlex citing-works title screen were read for replies and corrections. `tools/dependents.py --check` reports 20 notes, 0 stale. `tools/wording_check.py --offline` reports 0 quote-rule hits and no copied run in prose; my own 7-token scan of the notes against the opened full texts found only runs of dates and counts.

## How three rules were applied

- A later item was scored as a fail when the record itself now shows a revision that changes the note's findings, when an absence line is false today, or when a held study contains this paper and its pooled result is missing from the note. A held note that bears on the same event or the same data, does not reply to this paper and makes no sentence of the unit wrong, was scored minor. This is the rule part L1 used.
- A study that is only outside the library (no note) is an outside find, not a fail, even where a sibling file already names it (ludwig).
- One call was close: unit 20 (pew-2025). The bullet is true as written but states only half of the held note it cites, and the missing half points the other way for the kind of institution Pew measures. Part L1 scored the same class (loose restatement of a held note) as minor, so this is minor, not a JC fail.

## Table

| # | note (`library/frontier-2020s/`) | verdict | class | finding |
|---|---|---|---|---|
| 1 | kontalexi-2026-mean-vs-median | pass | | arXiv still at v1. Every count, table value, slope and p-value checked matches the arXiv HTML. Figure 7 readings not re-opened. |
| 2 | koont-2024-digital-bank-walks | pass | | Record and abstract match. The 14% to 22% figure is on printed p. 29, footnote 90 of Kelly and Rose, as the note says. No journal version exists yet. |
| 3 | liang-2024-seoul-crowd-crush | minor | W50 (held study of the same event not linked) | Abstract and PMC full text match every figure and time. The critique section does not link the held `su-2024-itaewon-preventable`, a critique that puts the cause in institutions, or `kim-2026-itaewon-early-warning-index`. |
| 4 | linvill-2020-troll-factories | minor | W50 (held study on the same accounts not linked) | Record and abstract match. Line 65 lists eady-2023 and bail-2020 for effects; the held `dutta-2021-ira-contact-behavior`, which the bail note already carries, is missing. |
| 5 | liu-2021-risks-returns-cryptocurrency | pass | | Record and abstract match all findings. Both Grobys papers confirmed on OpenAlex; neither has a note, as the note says. |
| 6 | liu-2025-llm-incentivized-humans | **fail (JC)** | W49 | The held meta-analysis `holbling-2025-llm-persuasion-meta-analysis` pools this preprint's earlier version (S_1, n = 708) and finds no overall gap between models and humans. This note never mentions it. |
| 7 | liu-2025-youtube-filter-bubble | pass | | Record, abstract and PMC full text match all samples, dates and effect sizes. No reply among the citing works. |
| 8 | lucchini-2022-reddit-committed-minorities | **fail (firm)** | W52 | Line 80 says the Hasso 2022 abstract "could not be opened". It opens today at IDEAS/RePEc and bears on the note's reading: the buyers were prior speculators, not a pure protest. |
| 9 | ludwig-2023-news-recommender-polarization | pass | | Record, abstract and the KIT full text match every count and both interaction coefficients. Same-lab 2025 follow-up is an outside find. |
| 10 | madigan-2023-youth-depression-anxiety-meta | pass | | Every figure matches the abstract. PubMed links the Daly letter and the authors' reply, as the note says. |
| 11 | mehdizadeh-2026-llm-naming-topology | **fail (firm)** | W50 | The note rests on arXiv v1. The note's own `verified_via` now returns v2 (18 December 2026), whose abstract reverses the clustering finding, drops fictitious play and adds runs with three other models. |
| 12 | mehrvarz-2021-mina-trauma-management | pass | | Every count matches the OpenAlex abstract. The absence line on other national clinical series holds on an OpenAlex search. |
| 13 | mlakar-2026-consistent-minorities-tipping | pass | | Every count, share and interval matches the PMC full text. The nature.com page answered 503 and was not re-opened. |
| 14 | moore-2023-untrustworthy-websites-2020 | minor | W50 (held same-team follow-up not linked in the body) | PubMed abstract matches all four figures. The body does not link the held `dahlke-2026-ai-untrustworthy-websites-2024`, the same team's 2024 wave, which reuses these 2020 data and prints 26.1% for 2020. |
| 15 | muravyev-2025-anomalies-short-sale-costs | pass | | Record and abstract match all five figures. Linked notes say what the note uses them for. |
| 16 | nagy-2025-online-media-fuel-panic-buying | pass | | Record and OpenAlex abstract match every sentence. Publisher full text answered 403; not re-opened. |
| 17 | oconnell-2021-pandemic-panic-buying-uk | pass | | Every figure, date and footnote matches the PMC full text. The four absence strings return no hit there. |
| 18 | olvera-2021-tiktok-tics | pass | | Crossref abstract matches every figure. Zea Vera 2022 record confirmed. PubMed lists no comment or correction. |
| 19 | pew-2020-qanon-five-facts | pass | | The Pew page matches every figure, date and caveat. |
| 20 | pew-2025-public-trust-government | minor | W44 (selective restatement of a held note) | The Pew page matches every figure. Line 49 gives only the implementing-institutions half of valgardsson-2025; the same note reports falling trust in government and parliament across 89 democracies. |

## Failed units

### 6. liu-2025-llm-incentivized-humans: fail, W49 (JC)

- Evidence. `library/frontier-2020s/holbling-2025-llm-persuasion-meta-analysis.md` line 38 lists study S_1 (n = 708) as the Schoenegger preprint arXiv 2505.09662, "the earlier version of" this note, and line 56 repeats it. That meta-analysis finds no overall difference between model and human persuaders across its seven studies (g = 0.02, p = .530, as the holbling note records). The twin note `salvi-2025-conversational-persuasiveness-gpt4` carries the holbling result; this note's Replication and critique (line 68) has one linked note, salvi-2025, and no word on the meta-analysis. `grep holbling` on the unit returns only the generated "Cited by" line.
- Why JC and not firm. No sentence of the unit is wrong. The arXiv record (v4, 13 August 2026, 40 authors) and the v4 PDF match the note. The omission misleads on a strict reading: "What it changes in the map" says the study "still finds a model edge" and the reader is not told that the pooled result, which includes this study, is null.
- Correction. Add to Replication and critique: "The meta-analysis in [[holbling-2025-llm-persuasion-meta-analysis]] pools the earlier version of this preprint (its study S_1, n = 708) among its seven studies and finds no overall gap between models and humans (g = 0.02, p = .530). The two are not separate lines of evidence, and the edge found here is one result inside a null pooled estimate."

### 8. lucchini-2022-reddit-committed-minorities: fail, W52 (firm)

- Evidence. Line 80: "(Hasso and colleagues, 2022) examined actual participants; its abstract could not be opened, so it is not summarised here." Crossref and OpenAlex serve no abstract for doi 10.1016/j.frl.2021.102140. The abstract opens today at IDEAS/RePEc, https://ideas.repec.org/a/eee/finlet/v45y2022ics154461232100221x.html (HTTP 200), a source this library already uses for the koont note.
- What the abstract says, in my words. From brokerage accounts: GameStop traders had a record of speculative trading, including lottery-type stocks. They were more likely than others to close their positions before the price peak. Many retail investors shorted GameStop at the start. The authors conclude the episode was speculative trading by a group of retail investors and not purely a protest against Wall Street.
- Why it matters. The note's own limit is that forum posts are not trades. This paper is the trade-side evidence, and it cuts against a committed-minority reading. The rest of the note holds: all counts, dates, the precision and recall figures and the stated limits match PMC8984357.
- Correction. Replace the clause with: "Hasso, Müller, Pelster and Warkulat (2022, Finance Research Letters 45, 102140; abstract read at IDEAS/RePEc on 2026-12-28; no note, not cited as support) studied brokerage accounts. GameStop traders had a history of speculative, lottery-type trading, tended to close positions before the peak, and many retail investors shorted the stock at the onset. The authors read the episode as speculation by a group of retail investors, not purely a protest."
- Same stale line in sibling files (outside this unit): `frontier/frontier-retail-investors-and-social-finance.md` line 193 and `frontier/review.md` line 749 say the Hasso findings are unread.

### 11. mehdizadeh-2026-llm-naming-topology: fail, W50 (firm)

- Evidence. The note (last_checked 2026-12-14) reads arXiv v1. Its `verified_via`, http://export.arxiv.org/api/query?id_list=2606.04197, returns v2 today, updated 2026-12-18. The v1 PDF still supports every sentence of the note as a statement about v1. The v2 abstract and PDF differ in five places:
  1. Line 47, "agents in tightly clustered neighbourhoods did better (abstract)". The v2 abstract says the benefit of local clustering is small once betweenness is controlled. v2 paragraph 3.22: clustering and betweenness correlate at r = -0.72; with betweenness controlled the clustering slope is significant only at memory 10 (+0.16).
  2. Line 48, fictitious play "(abstract)". The v2 abstract no longer mentions it. v2 paragraph 2.19 uses the learning rules as outside benchmarks of fit, "not as models of the LLM's internal process".
  3. Line 53, "one main model". v2 adds runs with Gemini 2.5 Flash-Lite and GPT-4o-mini and a replication with Claude Haiku 5.5, each on one decentralised and one centralised network. The memory-by-network interaction recurs in all three. The Haiku replication reproduces the full sign reversal. The centralised speed-up is uncertain in Flash-Lite and absent in GPT-4o-mini.
  4. Line 40, the agreement check. v2 Appendix D: the 240 histories were drawn from 574 launched runs; 210 come from the 432 analysed runs, with agreement of 94.8% and 93.3%. The 95.4% and 94.2% figures are for all 240. v2 adds that repeating the agent's own last choice reproduces 97.1% of the choices, so the check mostly shows shared inertia.
  5. New in the v2 abstract: decentralised networks reach near-universal consensus under short memory; centralised networks reach it far less often at any memory depth; longer memory sustains more conventions in every network.
- What still holds in v2: 432 runs, eight topologies, Gemini 2.0 Flash, the memory-by-network reversal, the worse coordination of high-betweenness agents, the JASSS submission comment, no journal reference, and no "leak", "contamin", "memoriz" or "Barrie" string (the absence line in line 52 holds for v2).
- Correction. Set the venue and Method to "arXiv v2, 18 December 2026". Rewrite Key findings line 47 as "Agents in bridging positions coordinated less successfully in every network; the benefit of local clustering is small once betweenness is controlled (abstract, v2; section 3.22)". Rewrite line 48 as "The authors compare choices with fictitious play and a mean-payoff rule as benchmarks of fit, not as models of the agents' process (v2, section 2.19)". Replace "one main model" with the three cross-model results in item 3. Give the agreement check as 210 histories, 94.8% and 93.3%, with the 97.1% inertia caveat. Add the consensus and diversity findings in item 5.

## Minor units

### 3. liang-2024-seoul-crowd-crush: minor, W50

- Evidence. The note's Replication and critique (line 59) links helbing-2007 and helbing-2012 and an outside editorial. `library/frontier-2020s/su-2024-itaewon-preventable.md` (evidence type critique) names this note, says it "lists panic as a cause" and puts the cause in institutions. `kim-2026-itaewon-early-warning-index` also names this note. Neither is linked back. The card `crowd-crush` (line 81) already sets liang and su side by side.
- The absence line "the one opened source that lists panic among primary causes of a documented crush" was tried by library grep and holds.
- Correction. Add: "A commentary on the same event puts the cause in official complacency and weak prevention, not in the crowd: [[su-2024-itaewon-preventable]]. A later model of the same alley is in [[kim-2026-itaewon-early-warning-index]]."

### 4. linvill-2020-troll-factories: minor, W50

- Evidence. Line 65 names two linked-data studies, eady-2023 and bail-2020, and says they found no meaningful link with "change in attitudes". That is true. The held `dutta-2021-ira-contact-behavior` works on the same account release and reports more posting and more naming of the 2016 candidates after first contact, with no control group and no causal claim. The bail-2020 note already carries that sentence; this note does not.
- Correction. Add after the eady and bail links: "A third study reports changes in posting, not attitudes, among heavily contacted users, with no comparison group and no causal claim: [[dutta-2021-ira-contact-behavior]]."

### 14. moore-2023-untrustworthy-websites-2020: minor, W50

- Evidence. PubMed (PMID 37055575) confirms 1,151 adults, over 7.5 million visits, 26.2% (22.5% to 29.8%) and 44.3% (40.8% to 47.7%). The frontmatter shares an independence group with `dahlke-2026-ai-untrustworthy-websites-2024`, but the body never links it. That note is the same team's 2024 wave. It reuses these 2020 data, prints 26.1% for 2020 where this abstract prints 26.2% (dahlke note, line 82), reports 16.5% for 2024, and gives a 2020 mean of 22.8 visits among the exposed.
- Correction. Add to Replication and critique: "The same team repeated the design for 2024 in [[dahlke-2026-ai-untrustworthy-websites-2024]] (not independent of this paper). Exposure fell again, to 16.5%. That paper prints 26.1% for 2020, against 26.2% in this abstract."
- Not re-opened: the OSF preprint (403), so the line that it holds no concentration statistic was not tried.

### 20. pew-2025-public-trust-government: minor, W44

- Evidence. Line 49: "Globally, trust in implementing institutions has not fallen: [[valgardsson-2025-crisis-political-trust]]." The valgardsson note's Key findings say trust in representative institutions (parliament, government, parties) has generally declined across 89 democracies, with trust in government predicted to fall about 7.3 points from 1990 to 2019, while trust in implementing institutions was stable or rising. Pew's question is about the national government, a representative institution in that scheme. The bullet reads as a contrast; the cited note mostly agrees with Pew.
- Correction. "The question covers one institution in one country. Across 89 democracies the pattern is split: trust in representative institutions (parliament, government, parties) has declined, while trust in implementing institutions (civil service, courts, police) has not ([[valgardsson-2025-crisis-political-trust]])."

## Not re-opened

- kontalexi: Figure 7 (image) and the code repository.
- koont: the NBER full text (403, as the note says); the 2025 SSRN version has no abstract on OpenAlex.
- liu-2021: the published Review of Financial Studies full text; the NBER PDF answered 403. Only the 2018 conference version was read for the momentum wording.
- liu-2025-llm: versions 2 and 3 of the preprint.
- lucchini: the supplementary material.
- madigan: the full text (PMC served the abstract only) and the text of the two letters.
- mehrvarz: the full text; Crossref lists no authors for this DOI.
- mlakar: the nature.com page (503 twice; the PMC copy was read) and Supplement 3.
- moore: the OSF preprint (403).
- muravyev, olvera: full texts. nagy: the publisher page (403).
- oconnell: the online appendix. pew-2020: the separate methodology page.
- Citing-works lists beyond the first 200 for linvill, madigan and liu-2021 (the second page answered 401).

## Outside finds (no note in the library)

- Hasso, Müller, Pelster and Warkulat 2022, Finance Research Letters 45, 102140, doi 10.1016/j.frl.2021.102140. Abstract open at IDEAS/RePEc. Trade-side evidence on the GameStop episode. Wanted as a note.
- Ludwig, Müller, Nikolajevic and Grote 2025, Information, Communication & Society 28(13), 2321-2340, doi 10.1080/1369118x.2024.2435998 (OpenAlex record and abstract opened today). Same lab as ludwig-2023; Germany n = 1,786, United States n = 1,306; ideological polarization up among moderates under a slanted recommender. Sibling files already name it; the ludwig-2023 note does not.
- Fascione and colleagues 2025, doi 10.2139/ssrn.5388190 (named in the koont note; still no note).
- Grobys and Sapkota 2019 and Grobys and Shahzad 2025, doi 10.1002/ijfe.70036 (named in the liu-2021 note; no notes).
- Liu, Tsyvinski and Wu 2022, Journal of Finance 77(2), doi 10.1111/jofi.13119 (Crossref record opened). The same authors' factor paper; no note.
- Chang and colleagues 2024, Cureus editorial on the Itaewon crush, doi 10.7759/cureus.68811 (named in the liang note; no note).
- Zea Vera and colleagues 2022, Pediatric Neurology 130, 14-20 (named in the olvera note; no abstract on OpenAlex; no note).

## Method note for the next round

- IDEAS/RePEc serves abstracts for Elsevier finance journals that Crossref and OpenAlex leave empty. An "abstract could not be opened" line should be tried there before it is signed.
- A note built on an arXiv preprint should have its version compared with the arXiv API at every audit. The mehdizadeh note went stale four days after its last check.
