# Red-team fix, round 1, librarian B (parts L5 to L8)

- Date: 2026-12-26. Agent: librarian. Results files: `work/redteam-r1-L5.md`, `-L6.md`, `-L7.md`, `-L8.md` (118 audited notes: 12 failed, 38 minor with a content finding, 68 passed).
- Fixed: all 12 failed notes and 37 of the 38 minors. The 38th, `schelling-1978-micromotives`, already carried a `redteam_fix_r1` record from the other librarian when I reached it; its text meets the L5 finding (reply opened in full text, code error, 2006 continuous-function results withdrawn), so I left it.
- Also changed, as library twins: `bai-2025-llm-messages-policy`, `salvi-2025-conversational-persuasiveness-gpt4`, `gauthier-2026-x-feed-algorithm`, `rathje-2025-unfollowing-hyperpartisan-influencers` (one sentence each).
- Not touched: the 68 passes, including every note whose only finding is the dependents line (class W42). That class goes to HANDOFF.md.
- Every changed file: `status: draft`, `reviewer_agent` cleared, `last_checked: 2026-12-26`, one `redteam_fix_r1` record. No grade changed. No new library note. No git.
- Checks after the last edit: `python3 tools/build_index.py && python3 tools/validate.py`: 0 errors, 2018 warnings. `wording_check.py --offline --notes` on the 53 changed notes: 0 prose hits, 0 quote-rule hits (three runs found in my new text and reworded: un-hrc twice, valgardsson once; mueller-vahl once earlier). `--offline --cross --paths` on the 53 files: 5 hits; one was in my new text (schroeder) and is reworded; four are older text I did not write this round, each exactly 7 tokens of numbers or stock words (vosoughi Method "more than 4.5 million times by"; gu frontmatter review record; stray Method and Key findings).
- `python3 tools/carryback.py --paths library --min-score 7`: 56 notes with candidates; two are among my 118. haidt-2024: thrul-2025 added (one sentence, from the held note). braghieri-2022 (a pass): the three candidates (thrul-2025, asimovic-2023, odgers-2024) are reached through other notes and are not replications or critiques of that paper; not added.

## Failed notes (12)

| note | what changed | source opened today or held note |
|---|---|---|
| core-50/moscovici-1980-conversion | The "not opened until source notes exist" line is replaced by what the held note on Martin and Hewstone 2003 says (two experiments; processing pattern reverses under personal cost; one lab, no preregistration). The 1969 experiment is linked. Latané and Wolf, Tanford and Penrod: stated as having no note, with the grep. | held notes `martin-2003-source-status-processing`, `moscovici-1969-consistent-minority` |
| core-50/schroeder-2026-ai-swarms | "Crowd-scale impact is untested" narrowed to "not tested in the field at platform scale", with the search. Carried in: go-2026 (1,000 adults; +0.27 against +0.29, p = .781; human +0.02; d = +0.17, p = .028 among opposed readers; variance down 11.9%; limits) and costello-2026-llm-bunking. | held notes `go-2026-coordinated-llm-comments`, `costello-2026-llm-bunking-conspiracies` |
| core-50/vosoughi-2018-true-false-news | "Librarian's reading, not from an opened critique" replaced by four held notes: prollochs-2021 (same data, names the selection), drolsbach-2023 (36.62% fewer retweets), cinelli-2020 (sources, not stories), altay-2023. | held notes |
| frontier/castro-2022-deterrence-or-defiance | Published: Mobilization 30(4), 387-408, December 2025, doi 10.17813/1086-671x-30-4-387. `year`, `venue`, `doi_or_url`, `verified_via` updated; status lines dated. Journal abstract equals the preprint abstract except for apostrophe characters. Findings and pages stay from the version 2 preprint. | Crossref and OpenAlex for the journal DOI; OpenAlex for 10.31219/osf.io/2nfhz_v2 |
| frontier/dahlke-2026-ai-untrustworthy-websites-2024 | Published: Nature Communications, online 2026-12-19, doi 10.1038/s41467-026-80223-2 (article in press). Title, authors, venue, DOI, `verified_via` updated. The note says how the published abstract differs: same sample and same main figures (16.5 / 26.1 / 44.3; 46.0 against 22.8; 6.5 against 2.6); it adds 1.5% of news visits in 2024 against 1.7% in 2020 and drops the age and party gap, the X referrer line and the no-skew line. | Crossref and OpenAlex for the journal DOI; Crossref for the preprint DOI. nature.com answered 503: article text not opened. |
| frontier/fang-2025-chatbot-psychosocial-rct | arXiv version 3 (2026-12-23): new title; arXiv comment says accepted at Nature Communications Psychology; no journal DOI found by OpenAlex title search on 2026-12-26. Method and Key findings rewritten from v3 (equivalence tests: 19 of 24 contrasts equivalent, all 12 for loneliness and socializing; heavier use slightly worse, coefficients 0.04 to 0.12). | arXiv API, abs page and HTML v3 |
| frontier/holbling-2025-llm-persuasion-meta-analysis | The seven pooled studies are listed with their sizes; five are held notes (15,443 of 17,422 participants); the pooled estimate is stated as not separate support. g = 0.023 and the peer-reviewed-only estimate added. | Europe PMC full text PMC12705996 |
| frontier/katsagounos-2021-superforecasting-reality-check | "The only independent test" replaced: one of two outside tests; himmelstein-2021 carried in with its figures and its tie to the original project. | held note `himmelstein-2021-forecasting-forecaster-accuracy` |
| frontier/koont-2024-digital-bank-walks | Thesis direction corrected: duration always longer, value effect ambiguous. Working-paper status re-checked and dated. | OpenAlex for 10.3386/w32601 and title search; IDEAS page |
| frontier/mueller-vahl-2022-social-media-illness | Article and authors' reply read: about half male; reply gives 32 patients, equal sex split, Tourette also in 47%, maintaining factors in 97%, all unpublished data; channel launch and first-patient dates. `shares_authors_with: [martino-2022-functional-tic-registry]` added. The video creator is not named (ethics rule). | Europe PMC full text PMC9014744 and PMC9129092 |
| frontier/papasavva-2022-gospel-according-to-q | Move to 8chan dated November 2017 from the paper's Table 5 and section 5.3; section 2.2's other date marked a likely slip; zadrozny-2018 and dezeeuw-2020 cited. | arXiv PDF 2101.08750 |
| frontier/piccardi-2025-feed-reranking | 3 baseline days plus 7 days of reranking; 727 and 529 participants; +2.11 (0.15 to 4.06) and -2.48 (-4.79 to -0.17); no test of persistence; stray-2026 follow-up (overlapping team, preprint, checked today) and rathje-2025 carried in. Science text not opened; figures are the preprint's. | arXiv PDF 2411.14652v2; arXiv API 2603.19626; held notes |

## Minor notes (37 fixed, 1 found fixed)

| note | what changed | source |
|---|---|---|
| bench/turner-1987 | The two meta-analyses are no longer "independent support"; authorship ties stated. | held notes barreto-2017, steffens-2021 |
| bench/wilson-1993 | Pornpitakpan 2004 summarised (main effect favours high credibility; a liability under some conditions; five groups of moderators). | OpenAlex abstract, doi 10.1111/j.1559-1816.2004.tb02547.x |
| core-50/costello-2024 | Same lab's mixed 1 to 2 month follow-up carried in. | held note costello-2026-unfolding-conspiracies |
| core-50/gonzalez-bailon-2023 | The letter by González-Bailón and Lazer that the Freiling letter answers is named (record only, text not read); the break-glass sentence now names the Bagchi letter; the "two points" are marked as the note's reading. | Crossref 10.1073/pnas.2522011122 |
| core-50/haidt-2024 | Haidt and Rausch reply to Odgers; the two pooled analyses of reduction experiments; the Thrul reanalysis. | held notes |
| core-50/richerson-2004 | Two held critiques, not one: acerbi-2016 added. | held notes |
| core-50/schelling-1978 | Found already fixed by the other librarian. Not edited. | |
| core-50/soros-1987 | cross-2013, hommes-2013, bond-2012 carried in. | held notes |
| frontier/allcott-2020 | Both sides of the well-being dispute: thrul-2025 (d = 0.156 and -0.175, exploratory) and the 2020 trial's own result (0.060 SD, same team). | held notes thrul-2025, allcott-2024 |
| frontier/almaatouq-2022 | The four reanalysed datasets are four held notes; 99 groups, 54 tasks; not independent of them. | Europe PMC full text PMC9530231 |
| frontier/benjamin-2023, go-2026 | Dependents line: citing files listed; cards that do not cite marked as candidates. | grep |
| frontier/brady-2026 | Citing count 16 became 32 (31 in the work record), titles screened; dependents line corrected. | OpenAlex work record and citing list; Crossref |
| frontier/chenoweth-2023 | "Rioting" replaced by the abstract's "unarmed collective violence"; riot example attributed to kadivar-2018. | OpenAlex abstract |
| frontier/choi-2024 | Both waves inside the first 10 days. | OpenAlex abstract |
| frontier/costello-2026-unfolding-conspiracies | Thesis cut to the abstract; fact-sheet inference marked as the note's reading; costello-2025-just-the-facts linked. | OpenAlex abstract; held note |
| frontier/desmet-2022 | Unnamed second source removed as a basis (it could not be identified); Key findings say who relayed the account. | note's own named sources |
| frontier/eady-2023 | N = 1,496, three-wave YouGov survey; dutta-2021 carried in. | Europe PMC full text PMC9829855; held note |
| frontier/griffin-2020 | "Neither Lyons abstract"; Wei's test called direct; cftc-2021 linked (27.6% of days). | the note's own quoted abstracts; held note |
| frontier/gu-2025 | Disputed label attributed to helbing-2012-love-parade (reference 4); ma-2013 credited with periodic oscillations (reference 21). | Europe PMC full text PMC11798876 |
| frontier/guess-2020-counter-attitudinal-backlash | Corrigendum summarised: coding error in Table 1 (Study 1), standard deviations and standard errors, corrected table. | Cambridge Core page via doi 10.1017/s0007123419000024 (HTTP 200, no bot check); Crossref |
| frontier/kakhbod-2023 | Stale to-do in the dependents line replaced by the list of citing files. | grep |
| frontier/keane-2021 | 8-token run reworded. | |
| frontier/khiani-2026 | Four Zenodo versions; addendum 2 (deviations 25 to 30) summarised; no results. | Zenodo versions API; addendum file of record 25258818 |
| frontier/liang-2023 | One-member `independence_group` cleared; prose states the two public sources shared with petherick-2021 and that no author is shared. | held note petherick-2021 |
| frontier/maier-2022 | Original authors' reply summarised (d = 0.31 moderate, 0.08 severe). | Europe PMC full text PMC9351449 |
| frontier/mitts-2022 | horta-ribeiro-2023 linked as a different event and outcome. | held note |
| frontier/nagy-2025 | "Shortage" replaced by "a period of fixed fuel prices", "one episode". | abstract as held in the note |
| frontier/nguyen-2025 | tang-2026 no longer "independent". | held note |
| frontier/nyc-doi-2020 | "Most officers acted appropriately" added; "made confrontations worse", not "a cause of disorder". | nyc.gov report PDF, Executive Summary |
| frontier/pew-2020 | Same-panel caveat added beside 23% and 47%; dependents line names the case. | Pew page |
| frontier/pfander-2025 | "Outside the founding team" replaced by "close to its group"; `shares_authors_with: [altay-2023-misinformation-on-misinformation]`. | OpenAlex records of this paper and of Sperber 2010 (affiliations); Crossref reference list |
| frontier/stein-2023 | `independence_group: van-de-rijt-lab` (the 2019 note's label) and `shares_authors_with: [frey-2021-sequential-wisdom]`; dependents line corrected. | author fields of the three notes |
| frontier/stray-2026 | Preprint status re-dated; Milli, Bail and Lelkes overlaps; Levy 2021 named as the similar result the full text cites (0.96 points). | arXiv API and HTML v2 |
| frontier/tiratelli-2021 | "Riots were often short". | OpenAlex abstract |
| frontier/un-hrc-2023 | Thesis and map line carry the Committee's hedges; "not crowd behaviour" marked as the note's reading. | UN PDF, paragraph 27 |
| frontier/valgardsson-2025 | "Worldwide" narrowed to the 89 democracies of the pooled models (2,799 surveys); six institutions named; sizes added. | Cambridge Core article page via the DOI; OpenAlex |
| frontier/white-2026 | 18.4 and 7.7 points are model estimates; 47% vs 27% and 42% vs 33% are unadjusted means. | PsyArXiv v4 PDF (link from OpenAlex, HTTP 200) |

## Corrections declined or amended, with evidence

1. **holbling-2025.** The audit names four held notes in the pool. The table of included studies in PMC12705996 has a fifth: Goldstein 2024 (n = 4,116), held as `goldstein-2024-ai-generated-propaganda`. The note lists five.
2. **liang-2023.** The audit offers: say the overlap is one control variable and the outcome data differ. The petherick-2021 note's Method lists Google mobility data for 124 countries as well as the Oxford tracker, so the outcome source overlaps too for 2020. The note now says both sources are shared, no author is, and the one-member group is cleared. I did not give it petherick's `oxcgrt` label: that note defines the label as the tracker's own team.
3. **stein-2023.** "One label on all three" would mean editing two notes outside my files. The validator joins notes by group or by a `shares_authors_with` link in either direction, so the stein note alone now joins all three.
4. **pfander-2025.** The audit cites acknowledgements in PMC12018262. Europe PMC answered 500 on three tries and NCBI 429 once; I did not re-open that line and the note says so. The ties stated come from records I did open. I did not put the note in the `mercier-sperber` group: no author is shared with the 2010 paper.
5. **valgardsson-2025.** The 8.4 and 12.5 point figures come from the paper's sensitivity analysis (multi-level regressions, 1990 to 2019), not from its main Bayesian models. The note says so and adds the second method's larger figures.
6. **dahlke-2026.** The audit adds received and accepted dates from a cached copy of the article-in-press PDF. nature.com answered 503 today, so those are not entered.
7. **castro-2022.** "Word for word": the two abstracts differ in apostrophe characters only.
8. **brady-2026.** OpenAlex gives 32 in the citing list and 31 in the work record; the note gives both.
9. **desmet-2022.** The unnamed profile could not be identified, so the clause is replaced by a statement that nothing rests on it.

## Judgement calls (for DECISIONS.md)

- castro-2022: `year` is now 2025; the slug keeps the first-posting year.
- mueller-vahl-2022, pfander-2025, stein-2023: `shares_authors_with` added; liang-2023: group cleared. Effect on counting: Müller-Vahl and Martino are one unit; Pfänder and Altay 2023 are one unit; Stein, Frey 2021 and the van de Rijt lab notes (2014, 2019, Bol 2018) are one unit. The validator still reports 0 errors, so no `solid` grade lost its second source.
- benjamin-2023, brady-2026, go-2026: a dependents line that names cards which do not cite the note is a wrong line, not W42 only; fixed.
- bai-2025, salvi-2025, gauthier-2026, rathje-2025: edited as library twins named in L7 and L8.

## Twins for other owners (path, line, corrected fact)

### dahlke-2026 (now Nature Communications, online 2026-12-19, doi 10.1038/s41467-026-80223-2; figures unchanged in the published abstract; page numbers in twins are preprint page numbers)
- `ledger/claims/untrustworthy-source-volume-is-concentrated.md` line 63, last sentence "It is a preprint.": now "Published in Nature Communications on 2026-12-19; the figures and page numbers here are from the version 1 preprint."
- `frontier/frontier-misinformation-and-correction.md` line 242 (Shown, contact) and line 274 (Unknown, AI-written falsehood): the locators "pp. 7-8", "pp. 6 and 25-27", "p. 16" are preprint pages; say so, or name the venue once. No figure changes. Line 274 "Neither its text nor its supplement says how that 2020 baseline was built" and "tests two hypotheses by party ... without saying why" were checked against the preprint only; the article text did not open today (nature.com 503).
- `frontier/review.md` line 889: locator "pp. 7-8" is a preprint page; same change.
- Possible addition for the theorist (from the published abstract, opened on OpenAlex today): untrustworthy sites were 1.5% of news visits in 2024 and 1.7% in 2020.
- `library/frontier-2020s/moore-2023-untrustworthy-websites-2020.md` lines 32-33 are a dated frontmatter review record that cites the preprint DOI and PDF; left as history (not my unit; record is true for its date).

### castro-2022 (now Mobilization 30(4), 387-408, December 2025, doi 10.17813/1086-671x-30-4-387; findings and pages still from the version 2 preprint; note `year` is now 2025, slug unchanged)
- `frontier/hypothesis-police-force-next-week-turnout.md` line 97, sentence "Preprint.": now "Published in Mobilization 30(4) in December 2025; the figures and pages here are from the version 2 preprint." Lines 18, 26, 31, 39 are dated review records ("Castro 2022 preprint"): history.
- `frontier/frontier-movements-and-mobilization.md` line 196 and `frontier/hypothesis-protest-news-not-calls.md`: cite the note without calling it a preprint in the body (grep "preprint" near castro: no body hit); no change needed.

### fang-2025 (arXiv v3 of 2026-12-23: new title; accepted at Nature Communications Psychology per the arXiv comment, not yet published on 2026-12-26; heavier use now "slightly worse" on all four outcomes, coefficients 0.04 to 0.12; equivalence shown for loneliness and socializing only)
- `map/7-media-digital-crowds/ai/companion-bots.md` line 94: "preprint" -> "preprint, accepted at a journal and not yet published on 2026-12-26"; "People who used the bot more had worse outcomes on all four" -> "slightly worse outcomes on all four (coefficients 0.04 to 0.12, version 3)". "had no significant effect on loneliness, socializing, dependence or problematic use": true; version 3 adds that equivalence was confirmed for loneliness and socializing and was inconclusive for five contrasts on dependence and problematic use. Line 104 ("four authors employed by the firm"): still true; version 3 puts it in the funding statement and declares no competing interests.
- `frontier/review.md` line 816: "A four-week preprint trial ... worse outcomes with heavier use" -> "slightly worse"; status as above.
- `frontier/frontier-generative-ai-and-synthetic-crowds.md` line 364: "Two four-week trials, both preprints": the Fang trial is accepted, not yet published (checked 2026-12-26).

### koont-2024 (corrected direction: digitalization always LENGTHENS the deposit franchise's duration; its effect on franchise value is ambiguous; the authors say the longer duration undermines stability)
- No twin repeats the old direction. Every file that cites the note was read on the koont lines: `frontier/frontier-retail-investors-and-social-finance.md` line 193 ("Banks with mobile apps lose deposits faster when rates rise ... slow, rate-driven outflows, not runs"), `frontier/review.md` line 744 (names it as a proxy study), `library/frontier-2020s/rose-2023-speed-size-bank-runs.md` line 49, `benmelech-2023-branch-density-runs.md` line 47, `kelly-2025-rushing-to-judgment.md` line 91. None mentions franchise life, duration or value. No card, claim or case cites the note. Grep of the repo for "shorten" near "franchise": no hit outside the note.

### holbling-2025 (the open full text lists the 7 pooled studies; FIVE have library notes: Schoenegger preprint arXiv 2505.09662 = earlier version of liu-2025 (n 708); Chen arXiv 2505.00036 = preprint of chen-2026 (n 3,900 and 4,511); salvi-2025 (300 and 300); goldstein-2024-ai-generated-propaganda (4,116); bai-2025 (600 and 1,008). They supply 15,443 of 17,422 participants. Not held: Chu and Liu 2024; Karinshak and colleagues 2023. The audit named four; goldstein-2024 is the fifth.)
- `ledger/claims/llms-persuade-as-well-as-humans.md`: `supporting` lists holbling beside bai, salvi, liu and chen, and `opposing` lists holbling beside liu and chen. Line 237 ("Three notes share no author with any other note ... Hölbling, Bai ...", "five independent units among its seven notes: Hölbling; Bai; ...") counts Hölbling as a unit separate from Bai, Salvi, Liu and Chen. Corrected fact: Hölbling pools all four (and Goldstein), so it is not a unit separate from them; shared authorship is not the test here, shared participants are. Frontmatter line 42 ("which studies they pool ... stay unread") and line 68 are dated records; the body should now state the pool from the table. Line 229 figure (7 studies, 17,422, g = 0.02) is right.
- `map/7-media-digital-crowds/ai/ai-persuasion.md`: `sources` holds holbling, bai and salvi together; line 206 states the pooled figure with no overlap line. Add: the pool includes the Bai and Salvi studies (and the earlier Liu, the Chen preprint and Goldstein 2024), so the meta-analysis and those notes are one line of evidence on parity.
- `frontier/frontier-generative-ai-and-synthetic-crowds.md` line 337: "So it may pool them ... the list of its 7 studies was not read, and its library note does not give it" -> "It pools them: its table of included studies lists the Bai paper, the Salvi paper, the Schoenegger preprint (earlier version of liu-2025), the Chen preprint and Goldstein 2024 (note, Method)." The sentence "such as salvi-2025 against untrained debaters" should say Salvi is inside the pool.
- `frontier/review.md` line 754: holbling and bai are set side by side as two findings, and Salvi as a case "the model sometimes wins"; add that both are inside the pooled 7 studies.
- `synthesis/unified-model.md` line 248: figure right; no overlap statement needed unless it lists the primary studies beside it (it does not).
- Library twins fixed by me: `library/frontier-2020s/bai-2025-llm-messages-policy.md` and `library/frontier-2020s/salvi-2025-conversational-persuasiveness-gpt4.md` (one sentence each; both now `status: draft`).
- Not changed, for a later pass: `liu-2025-llm-incentivized-humans`, `chen-2026-persuasion-risks-framework` and `goldstein-2024-ai-generated-propaganda` do not say they are pooled in holbling-2025 (a back-link would help; goldstein-2024 is outside my four files). `huang-2023-ai-persuasion-meta-analysis` line 54 and `hackenburg-2026-ai-out-persuades-experts` line 172 mention the pooled result correctly.

### mueller-vahl-2022 (open article and authors' reply read today: about half of the Hannover patients were male; reply: 32 patients, equal sex split, Tourette syndrome also diagnosed in 47%, maintaining factors in 97%, all "unpublished data"; first patient May 2019, channel launched 21 February 2019)
- `ledger/claims/mass-social-media-induced-illness.md` line 48: "Independent clinics in several countries reported the same picture from 2020: teenage girls and young women ... See mueller-vahl-2022 (Hannover)". Corrected facts: the Hannover report describes about half male patients (article) and an equal split among 32 patients (reply), so it does not fit "teenage girls and young women"; and its first patient came in May 2019, before 2020. The Hannover note now carries `shares_authors_with: [martino-2022-functional-tic-registry]` (Müller-Vahl and Fremer are on both), so the two count as one unit; the claim is `contested`, no grade moves.
- `frontier/frontier-pandemic-collective-behaviour.md` line 266 and `frontier/review.md` line 641: "Separate clinics saw the same picture / saw it (hull-2021, mueller-vahl-2022)". Same two points: Hannover's sex split differs from the other clinics, and its onset predates the pandemic (May 2019). Line 641 sets the registry's 87% female beside it.
- `cases/digital/tiktok-tics-2021.md`: cites the note as "abstract only" (line 127) and uses "(searched: ... abstract)" lists; lines 64, 108, 109 say the ten records give no counts or comparison group. Still true for the article (no patient count); the reply (not one of the ten records) gives 32 patients. Line 74 "The two abstracts do not say these are the same person": unchanged. For the analyst: the open full text dates the channel launch and first patient, and says all patients had watched the videos before or during onset (bears on Who moved first, line 68).
- `map/7-media-digital-crowds/online-collectives/social-media-induced-illness.md` line 64 and `parasocial-bonds.md` line 69: statements still match. Possible addition for the theorist: co-occurring Tourette syndrome in 47% (authors' unpublished figure) supports the Conelea objection that the two conditions overlap.

### papasavva-2022 (corrected: Q's move to 8chan is November 2017 per the paper's own Table 5 and section 5.3; "December 2018" in section 2.2 is a likely slip; arXiv full text re-opened today)
- No twin carries the old reading. `cases/digital/qanon-2017-2021.md` lines 89, 176 and 181, `library/bench/zadrozny-2018-three-conspiracy-theorists-qanon.md` lines 41, 45, 48 and `library/frontier-2020s/dezeeuw-2020-tracing-normiefication.md` line 46 already give both dates and settle on November 2017.
- `HANDOFF.md` line 518 (open librarian request "Update papasavva-2022 ... to record the conflicting 8chan dates"): the date part is now done. The second half of that request (section 2.1 bans) was not in this round's finding and is not done.

### piccardi-2025 (facts added from the open preprint v2, opened today: the 10 days were 3 baseline days plus 7 days of reranking; reduced exposure +2.11 degrees, 95% CI 0.15 to 4.06, P = 0.035, n = 727; increased exposure -2.48 degrees, 95% CI -4.79 to -0.17, P = 0.036, n = 529; the study did not test persistence; held follow-up by an overlapping team: stray-2026, pooled 1.5 points, cites 2.1 for Piccardi). These are preprint figures; the Science text was not opened.
The 12 twin files that repeat "10 days" (and "about 2 points") and what each should say:
1. `map/7-media-digital-crowds/polarization/affective-polarization.md` line 120: "A preregistered 10-day field experiment (3 baseline days, 7 days of reranking) ... Out-party feeling moved by about 2 points in each direction (+2.11, 95% CI 0.15 to 4.06; -2.48, 95% CI -4.79 to -0.17; preprint figures)". "a little over 2 points" is right for the point estimates; add that both intervals come close to zero.
2. `map/7-media-digital-crowds/attention-ranking/engagement-ranking.md` line 95: same change; line 102 ("The 10-day study found about 2 points") already carries stray-2026; add "7 days of reranking".
3. `ledger/claims/algorithms-drive-polarization.md` line 119: "a preregistered 10-day experiment (7 days of reranking after 3 baseline days) ... shifted feeling by about 2 points (intervals 0.15 to 4.06 and -4.79 to -0.17)". Line 129 already treats stray-2026 and piccardi as one line; no grade moves.
4. `ledger/claims/time-ordered-feed-leaves-affective-polarization-unchanged.md` line 85: same wording change; "(note, Key findings)" can now cite the interval.
5. `cases/digital/meta-election-studies-2020.md` line 118: "reranked the X feeds of 1,256 participants for 10 days" -> "for 7 days, after 3 baseline days, in a 10-day experiment"; "short-run, over 10 days" -> "short-run: 7 days of reranking". "Per its abstract" and "abstract" locators can become Method and Key findings of the note. Line 164: "Abstract only" is no longer true of the note (preprint full text read); add the intervals.
6. `frontier/review.md` line 677: "One preregistered 10-day experiment (7 days of reranking) with 1,256 X users: about 2 points ... both directions, each interval close to zero".
7. `frontier/frontier-feeds-and-polarization.md` line 223: same; line 237 ("The 10-day study and the Challenge measured feelings while the reranking was running"): the Piccardi estimates above come from a survey at the end of the 10 days; the preprint also reports in-feed measures during reranking and says it does not address persistence. The bullet stays true in substance; the theorist should re-read it against the note.
8. `frontier/hypothesis-hostile-content-dose.md` line 185: heading "Demotion alone, 10 days" and "for 10 days" -> "for 7 days (10-day experiment with 3 baseline days)"; "roughly 2 points" -> give the two estimates with intervals. Line 221: "moved out-party feeling in 10 days" -> "within 7 days of reranking". Line 251 power assumptions: check against the intervals.
9. `frontier/hypothesis-network-level-feed-effects.md` line 147: "the note holds no exact estimate or interval" is now false. Corrected: "+2.11 degrees (95% CI 0.15 to 4.06) for demotion, preprint figure".
10. `methods/computational-social-science.md` line 52: "reranked the real feeds of 1,256 participants on X for 10 days" -> "for 7 days, in a 10-day experiment with 3 baseline days".
11. `library/frontier-2020s/gauthier-2026-x-feed-algorithm.md` line 69: "about 2 points in 10 days" (library twin; fixed by me: now reads "in a 10-day experiment, with 7 days of reranking hostile posts after 3 baseline days").
12. `library/frontier-2020s/rathje-2025-unfollowing-hyperpartisan-influencers.md` line 63: "(10 days, reranking)" (library twin; fixed by me: now reads "(a 10-day experiment with 7 days of reranking)").

### Units fixed after the list above

- **nagy-2025** ("shortage" is on no opened page; the abstract says a period of fixed fuel prices). `frontier/frontier-pandemic-collective-behaviour.md` line 281: "in a Hungarian fuel shortage under capped prices" -> "during a period of fixed fuel prices in Hungary". `frontier/hypothesis-stockpiling-follows-announcements.md` lines 181 and 196: "during a shortage under fixed prices" -> the same. `frontier/hypothesis-run-chatter-follows-large-exits.md` lines 236 and 239: check the word; lines 104 and frontier-pandemic lines 34 and 39 are dated records.
- **chenoweth-2023** (the abstract says unarmed collective violence, not rioting). `frontier/frontier-movements-and-mobilization.md` line 199: "unclear effects of rioting" -> "unclear effects of unarmed collective violence". `ledger/claims/nonviolent-campaigns-succeed-more-often.md` line 24 is already right.
- **valgardsson-2025** (global trend = 2,799 surveys in 89 democracies; multi-level models 1990 to 2019: parliament about 8.4 points down, police about 12.5 up). `ledger/claims/trust-migration-from-institutions-to-in-groups.md` line 96: "pooled 3,377 surveys from 143 countries up to 2019. Trust in representative institutions fell." The fall is the global result, which rests on the 89-democracy subset; say so.
- **moscovici-1980.** `ledger/claims/consistent-minorities-convert-private-judgment.md` line 63: "the single-process models that the moscovici-1980 note names as not opened" -> "names as having no source note". The Martin and Hewstone part is now in the note.
- **almaatouq-2022** (reanalysis of lorenz-2011, becker-2017, gurcay-2015, becker-2019). `map/5-judgment-uncertainty/vigilance-wisdom/wisdom-of-crowds.md` line 93 and `ledger/claims/exchange-after-first-estimates-helps.md` line 109 say "four datasets" without naming them; both files also cite two or three of the four. Add "not independent of them", as `frontier/frontier-collective-intelligence-and-forecasting.md` line 204 already does.
- **pfander-2025** (not an arm's-length test of the vigilance thesis). `map/5-judgment-uncertainty/vigilance-wisdom/epistemic-vigilance.md` line 40 and `map/7-media-digital-crowds/misinformation/misinformation-spread.md` line 80 give the figures correctly and make no independence claim; the second file also cites altay-2023, now one unit with it. `frontier/frontier-misinformation-and-correction.md` line 244 already says "one synthesis".
- **eady-2023.** `cases/digital/ira-troll-farm-2016.md` line 188 can now give N = 1,496 (note, Method).
- **schroeder-2026, katsagounos-2021, turner-1987, nguyen-2025, nyc-doi-2020, un-hrc-2023, choi-2024, tiratelli-2021, khiani-2026, white-2026, gu-2025, costello-2024, stein-2023, liang-2023:** grep of `map ledger/claims cases frontier mind synthesis applications methods exams` for the old wording found no twin. The card, claim and case lines read were already right (for example `cases/movements/black-lives-matter-2020.md` line 85, `cases/physical/love-parade-2010.md` line 89, `ledger/claims/ai-dialogue-reduces-conspiracy-belief.md` line 49, `frontier/review.md` line 767).
- **HANDOFF.md:** the W42 class for the 68 untouched passes; back-links from liu-2025, chen-2026 and goldstein-2024 to holbling-2025; the Dahlke article text and the Pfänder acknowledgements to re-open when the hosts answer; `frey-2021-sequential-wisdom` could carry the `van-de-rijt-lab` label itself.

## Grade doubts for the skeptic

No grade needs to move on what I found. Files to re-read because a counted source changed:

- `ledger/claims/llms-persuade-as-well-as-humans.md` and `map/7-media-digital-crowds/ai/ai-persuasion.md` (both `contested`): holbling-2025 is counted beside five notes it pools.
- `ledger/claims/mass-social-media-induced-illness.md`, `map/7-media-digital-crowds/online-collectives/social-media-induced-illness.md` (both `contested`), `cases/digital/tiktok-tics-2021.md`: Hannover and the registry are one unit; Hannover's sex split and onset date differ from the claim's wording.
- `map/5-judgment-uncertainty/vigilance-wisdom/epistemic-vigilance.md` and `map/7-media-digital-crowds/misinformation/misinformation-spread.md` (both `contested`): pfander-2025 is close to the thesis's authors and is one unit with altay-2023.
- `map/5-judgment-uncertainty/vigilance-wisdom/wisdom-of-crowds.md`, `ledger/claims/exchange-after-first-estimates-helps.md`, `ledger/claims/crowd-wisdom-needs-independence.md` (all `contested`): almaatouq-2022 adds no data beyond four held notes.
- `ledger/claims/trust-migration-from-institutions-to-in-groups.md` (`hypothesis`): scope of the Valgarðsson global trend.
- `ledger/claims/algorithms-drive-polarization.md` (`contested`): stray-2026 shares authors with milli-2025 (in `supporting`), both Bail notes and holliday-2025; both Piccardi intervals come close to zero.
- `ledger/claims/short-form-video-shortens-attention.md` (`hypothesis`): nguyen-2025 and tang-2026 likely pool many of the same studies.

## Outside finds (no library note; not cited as support)

- Chu and Liu 2024 and Karinshak and colleagues 2023: two of the seven studies pooled in holbling-2025.
- González-Bailón and Lazer 2025, PNAS 122(47), e2522011122, doi 10.1073/pnas.2522011122 (record only).
- Pornpitakpan 2004, doi 10.1111/j.1559-1816.2004.tb02547.x (abstract read).
- Mertens, Herberz, Hahnel and Brosch 2022, reply, doi 10.1073/pnas.2202928119 (full text read).
- Guess and Coppock corrigendum, doi 10.1017/s0007123419000024 (page read).
- Müller-Vahl and colleagues' reply in Brain, PMC9129092 (full text read).
- Khiani addendum 2, Zenodo record 25258818 (file read).
- Allcott and colleagues 2026, AEJ: Economic Policy 18(4), doi 10.1257/pol.20240806 (described in the allcott-2024 note).
- Fang trial: a Research Square copy and a Zenodo data record seen in the OpenAlex title search; the journal article is not out.
- Dahlke, Moore and Hancock, Nature Communications article page and PDF: 503 today.
- The outside finds listed in the four results files stand as written there.

## Not opened today

- nature.com (Dahlke article, 503). Europe PMC PMC12018262 (Pfänder, 500 three times). NCBI BioC for the same paper (429 once; not retried). Science text of Piccardi 2025. Castro journal article text. Koont full text. No 403, captcha or bot check was worked around.
