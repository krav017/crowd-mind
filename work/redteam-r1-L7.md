# Red-team round 1, part L7: 30 library source notes

- Date: 2026-12-26. Reviewer: skeptic. No repo file edited except this one.
- Units: 30. Pass: 16. Minor: 10. Fail: 4. Fail rate: 13.3% (4 of 30).
- Judgement calls are marked `JC` in the table, so the gate can be computed three ways:
  - firm fails only (holbling, koont): 2 of 30, 6.7%;
  - my verdicts (adds katsagounos and mueller-vahl, both JC): 4 of 30, 13.3%;
  - strictest reading (also counts the minors gu, keane, khiani, mitts as fails): 8 of 30, 26.7%.
- Fails by class: W53 2 (holbling firm; mueller-vahl JC), wrong direction in Thesis 1 (koont, firm), W48 1 (katsagounos, JC).
- Records: Crossref and OpenAlex re-fetched by DOI for 27 notes (HTTP 200); khiani has no Crossref record (404, as the note says) and was confirmed on OpenAlex and DataCite; the two web reports (house-oversight, kennedy) were re-fetched at their own pages (HTTP 200). Title, authors, year, volume, issue and pages match in all 30. No record has `is_retracted: true` or a Crossref `updated-by`.
- Duplicate-DOI check (`grep` of each DOI or URL over `library/`): no second note carries any of the 30 as its `doi_or_url`. Four DOIs appear in another note's prose only.
- Open full texts I fetched and read against the notes: gu (PMC11798876), hartung (PMC13042426), holbling (PMC12705996), jakesch (PMC10089155), katsagounos (PMC7333631), keane (PMC7447232), lemahieu (PMC11880199), liang (PMC10078856), maertens (PMC11897321), maier (PMC9351501), martin-gutierrez (PMC11231175), milli (PMC11894805), mueller-vahl (PMC9014744), all at `https://www.ebi.ac.uk/europepmc/webservices/rest/<PMCID>/fullTextXML`; heath (Federal Reserve IFDP 1339 PDF); koont (Kelly and Rose PDF, footnote 90); kakhbod (both EconPapers abstracts); jiang (IDEAS abstract, NBER abstract); kennedy (three Pew pages); house-oversight (committee page); khiani (Zenodo copies of the plan and both addenda).
- Wording: `python3 tools/wording_check.py --offline --notes <30 slugs>`: 0 prose hits, 0 quote-rule hits. `--cross --paths <30 files>`: 3 prose hits, 0 long quotes (gu: frontmatter only; lemahieu: 7 common words against an unrelated source, not a copy; keane: see below). The cache held no abstract and no full text for jiang, and only a page text for house-oversight and kennedy; maier had full text only. For 18 notes I ran my own 7-token comparison against the texts I fetched (list above, plus the Mertens reply and the Müller-Vahl reply): no copied prose run; the hits are names, number strings and survey stock phrases (kennedy: "margin of sampling error for the full sample", JC, not counted).
- "Cards that depend on it" (class D, reported as a count, not used for any verdict on its own): 28 of 30 lines name topics, name cards that do not cite the note, or are stale. Clean (only files that cite the note): jiang, khiani. Partly file-named: house-oversight, ireland, kim, laestadius, liang, murray. Cards named that do not cite the note: jakesch (`synthetic-consensus`, `epistemic-vigilance`, `ai-persuasion`), kennedy (`source-credibility`, `ingroup-and-outgroup`, `affective-polarization`), liang (`feedback-loops`, `affect-heuristic`). Stale lines: guess ("Planned ledger claim": `ledger/claims/backfire-effect.md` exists and cites it), kakhbod (a to-do the card has already done), koont and mitts ("None yet": two and four frontier files cite them).

## Table

| # | unit | verdict | JC | class | one-line finding |
|---|---|---|---|---|---|
| 1 | library/frontier-2020s/griffin-2020-bitcoin-untethered.md | minor | | wording | "Neither abstract tests the effect of issuance on the Bitcoin price" can be read as covering Wei 2018, whose abstract does test issuance against Bitcoin returns. Held note `cftc-2021-tether-bitfinex-order` on the reserve claim is not linked (JC). |
| 2 | library/frontier-2020s/gu-2025-collective-oscillations.md | minor | JC | attribution | The turbulence label the full text disputes is cited to Helbing and Mukerji 2012 (held as `helbing-2012-love-parade`, not linked); the full text credits Ma 2013 with reporting periodic oscillations. |
| 3 | library/frontier-2020s/guess-2020-counter-attitudinal-backlash.md | minor | JC | W50 (thin) | Corrigendum is named but "content was not opened"; it opens today and reports a coding error in Table 1. |
| 4 | library/frontier-2020s/hartung-2025-msmi-tic-followup.md | pass | | | Every number is in the abstract; full text has no control group. |
| 5 | library/frontier-2020s/heath-2023-reusing-natural-experiments.md | pass | | | Abstract matches; 434, 219 and "about one in ten" read in IFDP 1339; Chu is not named there. |
| 6 | library/frontier-2020s/holbling-2025-llm-persuasion-meta-analysis.md | **fail** | | W53 | Note says the list of pooled studies "was not read" and that liu-2025 "may be" pooled. The open full text lists the seven: four are library notes (liu-2025 earlier version, chen-2026, salvi-2025, bai-2025). |
| 7 | library/frontier-2020s/house-oversight-2021-astroworld-letter.md | pass | | | All dates, times and counts read on the committee page. |
| 8 | library/frontier-2020s/ireland-2026-science-versus-scientists-trust.md | pass | | | Record and abstract match (34% to 30%, 5.5, 4.1 to 6.9, 150 million, 112, about 6 points). Full text not re-opened (OSF 403). |
| 9 | library/frontier-2020s/jakesch-2023-ai-language-heuristics.md | pass | | | All figures read in the PMC full text. |
| 10 | library/frontier-2020s/jiang-2024-bank-fragility-2023.md | pass | | | Journal abstract (IDEAS), NBER abstract and the Drechsler abstract match. |
| 11 | library/frontier-2020s/juul-2021-cascade-size-matching.md | pass | | | Abstract and significance statement match. |
| 12 | library/frontier-2020s/kakhbod-2023-finfluencers.md | minor | | stale line | Both abstracts match. The deps line still tells the card to make fixes that the card already carries. |
| 13 | library/frontier-2020s/katsagounos-2021-superforecasting-reality-check.md | **fail** | JC | W48 | "The only independent test ... found in this search", but the library holds `himmelstein-2021-forecasting-forecaster-accuracy`, an outside-tournament test of persistence; not linked. |
| 14 | library/frontier-2020s/keane-2021-consumer-panic-covid.md | minor | JC | W54 (category phrase) | 8-token run shared with the O'Connell full text in Replication and critique. Every checked figure matches the full text. |
| 15 | library/frontier-2020s/kennedy-2026-confidence-scientists-2025-wave.md | pass | | | Every figure read on the three Pew pages. |
| 16 | library/frontier-2020s/khiani-2026-correlated-minds-prereg.md | minor | JC | stale check, outside find | Zenodo now has a fourth version (15 December 2026, addendum 2, deviations 25 to 30); the note's dated check says three versions and 24 deviations. No results posted. |
| 17 | library/frontier-2020s/kim-2026-itaewon-early-warning-index.md | pass | | | Abstract matches. |
| 18 | library/frontier-2020s/koont-2024-digital-bank-walks.md | **fail** | | wrong direction | Thesis says digital banking "shortens the life of the deposit franchise"; the abstract says it increases the franchise's duration, and the note's own Key findings say "lengthens". |
| 19 | library/frontier-2020s/laestadius-2022-replika-emotional-dependence.md | pass | | | Abstract matches; Maples and Zimmerman records match. |
| 20 | library/frontier-2020s/lemahieu-2025-social-media-abstinence.md | pass | | | Abstract matches. |
| 21 | library/frontier-2020s/levy-2021-social-media-news-polarization.md | pass | | | Abstract matches. |
| 22 | library/frontier-2020s/liang-2023-vaccine-mobility-107-countries.md | minor | JC | independence_group | Group `google-mobility-oxcgrt-panels` is carried by this note alone; the note it names as overlapping, petherick-2021, carries `oxcgrt`. Content matches the full text. |
| 23 | library/frontier-2020s/maertens-2025-booster-shots.md | pass | | | Abstract matches; full text gives dated AsPredicted registrations, so `large-preregistered` stands. |
| 24 | library/frontier-2020s/maier-2022-nudging-publication-bias.md | minor | JC | W50 (thin) | Reply by the original authors is named but "not opened"; it opens today on Europe PMC. Table 1 figures all match. |
| 25 | library/frontier-2020s/martin-gutierrez-2024-in-party-love.md | pass | | | Abstract matches. |
| 26 | library/frontier-2020s/milli-2025-engagement-divisive-content.md | pass | | | Abstract and full-text details (806, dates, waves, 53/33, 56/43) match. |
| 27 | library/frontier-2020s/mitts-2022-anti-vaccine-removal.md | minor | JC | W50 (related note) | Held note `horta-ribeiro-2023-parler-deplatforming` measures cross-platform displacement in the same users; not linked. Abstract matches. |
| 28 | library/frontier-2020s/mueller-vahl-2022-social-media-illness.md | **fail** | JC | W53 | "The full text was not opened" and the reply was "not read"; both are open and hold data that bear on the critique (Tourette also diagnosed in 47%; 32 patients; equal sex split). |
| 29 | library/frontier-2020s/murray-2024-astroworld-crisis-management.md | pass | | | Abstract matches. |
| 30 | library/frontier-2020s/nagy-2025-online-media-fuel-panic-buying.md | minor | | W44 | "Fuel shortage" (Thesis, Replication and critique) is on no opened page; the abstract says panic buying under fixed prices. |

## Failed units

### 6. holbling-2025-llm-persuasion-meta-analysis: fail, W53 (firm)

- Note, Replication and critique: liu-2025 "is in the reference list ... so it may be one of the pooled studies; a reference-list entry does not show that, and the list of included studies was not read." The note is `access: open`.
- Opened: `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12705996/fullTextXML` (HTTP 200). Table "Overview of included studies" lists the 12 effect sizes from 7 studies:
  - S_1 "Large Language Models Are More Persuasive Than Incentivized Human Persuaders" (ref. 22, arXiv 2505.09662), n = 708. This is the earlier version of `liu-2025-llm-incentivized-humans`.
  - S_2 "A Framework to Assess the Persuasion Risks Large Language Model Chatbots Pose to Democratic Societies", n = 3,900 and 4,511. Held as `chen-2026-persuasion-risks-framework`.
  - S_3 "On the Conversational Persuasiveness of GPT-4", n = 300 and 300. Held as `salvi-2025-conversational-persuasiveness-gpt4`.
  - S_4 "Can AI tell good stories? Narrative transportation and persuasion with ChatGPT", n = 348 and 386.
  - S_5 "How persuasive is AI-generated propaganda?", n = 4,116.
  - S_6 "Working With AI to Persuade ..." (pro-vaccination messages), n = 802 and 443.
  - S_7 "LLM-generated messages can persuade humans on policy issues", n = 600 and 1,008. Held as `bai-2025-llm-messages-policy`.
  - The twelve n sum to 17,422, the abstract's total.
- Why it matters: the note presents salvi-2025 and bai-2025 as cases "hidden" by the average and leaves liu-2025 open, and does not mention chen-2026. All four are inside the pool, so the meta-analysis is not a line of evidence separate from them.
- Exact correction: replace the hedge with "The full text (Table of included studies) lists the seven pooled studies. Four have notes here: the earlier version of [[liu-2025-llm-incentivized-humans]] (n = 708), [[chen-2026-persuasion-risks-framework]] (n = 3,900 and 4,511), [[salvi-2025-conversational-persuasiveness-gpt4]] (n = 300 and 300) and [[bai-2025-llm-messages-policy]] (n = 600 and 1,008). The pooled estimate is therefore not independent of those four notes."
- Twins to fix from the page, not from this note (W49, W55): `ledger/claims/llms-persuade-as-well-as-humans.md` (line 237 treats holbling and bai as sharing nothing; an earlier record says "may pool" and "not read"; the supporting list counts holbling, bai, salvi, liu and chen as 5 units), `map/7-media-digital-crowds/ai/ai-persuasion.md`, `frontier/frontier-generative-ai-and-synthetic-crowds.md` line 337 (holbling and bai side by side), and the bai-2025 note ("The pooled estimate in holbling-2025 agrees").

### 13. katsagounos-2021-superforecasting-reality-check: fail, W48 (JC)

- Note, Replication and critique: "This is the only independent test of the superforecasting hypothesis found in this search." The note never mentions `himmelstein-2021-forecasting-forecaster-accuracy`.
- Repo evidence: `library/frontier-2020s/himmelstein-2021-forecasting-forecaster-accuracy.md` line 52 calls itself "the outside test of persistence that mellers-2015-superforecasters needed: a different tournament, different forecasters", and links this note. `ledger/claims/forecasting-accuracy-differences-persist.md` line 21: "Three teams with three sets of forecasters agree", naming Mellers, Himmelstein and Katsagounos.
- Why a judgement call: the Himmelstein note limits its own independence (second author worked on the Good Judgment Project; same funder), so "only independent test" can be defended on a narrow reading. The library still holds a second outside-tournament test and this note says there is none.
- Exact correction: "One of two outside tests held in the library. [[himmelstein-2021-forecasting-forecaster-accuracy]] found split-half persistence of accuracy in a later tournament (its second author worked on the original project and the funder is the same); it does not single out a top 2% band, which is the test run here."
- The rest of the note matches the full text (314, 195, 86 and 109 against 89, 14 questions as 6 plus 8, one superforecaster per group, 9 against 7, 24 against 14, not significant on four metrics, 2 confirmed in the top 2%, section 5 "inconclusive").

### 18. koont-2024-digital-bank-walks: fail, wrong direction (firm)

- Note, Thesis, third sentence: "That shortens the life of the deposit franchise and makes banks less stable."
- Opened: `https://api.openalex.org/works/doi:10.3386/w32601` and `https://ideas.repec.org/p/nbr/nberwo/32601.html` (both 200). The abstract says digitalisation has ambiguous effects on the franchise's value and "unambiguously increases the deposit franchise duration". The note's own Key findings, third bullet, says "always lengthens the franchise's duration".
- Exact correction: "Its effect on the value of the deposit franchise is ambiguous, but it always lengthens the franchise's duration, which the authors say undermines bank stability."
- No twin found: a grep of every file that cites koont-2024 for shorten, lengthen, duration or life returned nothing.
- Checked and right: the 14% to 22% figure and "very important finding ... fewer implications for the behavior of bank runs" (Kelly and Rose PDF, footnote 90, printed p. 29); the Fascione abstract; four SSRN versions on Crossref; no journal version on Crossref or OpenAlex today.

### 28. mueller-vahl-2022-social-media-illness: fail, W53 (JC)

- Note, Method: "The full text was not opened, so no patient count is given here." Replication and critique: "The Hannover authors replied (doi 10.1093/brain/awac029; not read)"; "titles of citing papers show other authors weighing the COVID-19 pandemic ...; those papers were not opened." The note is `access: open`.
- Opened: the article, `.../PMC9014744/fullTextXML`, and the reply, `.../PMC9129092/fullTextXML` (both 200).
  - Article: the channel launched on 21 February 2019 and the first patient came to the clinic in May 2019; all patients said they had watched the videos before or during onset; "some patients did indeed suffer in addition from mild Tourette syndrome"; the authors rule out pandemic worsening of existing Tourette syndrome and call more social media use in lockdown a possible reinforcing factor; the article gives no patient count.
  - Reply: 32 patients analysed; an equal sex distribution, set by the authors against the roughly 9 to 1 female share reported elsewhere; an additional diagnosis of Tourette syndrome in 47% (unpublished data); maintaining factors in 97%.
- Why it matters: the note weighs the Conelea objection (the two conditions often occur in the same patient) without the authors' own 47% figure, which supports that objection. The equal sex split differs from the 87% female registry figure the note sets beside it.
- Why a judgement call: no sentence in the note is contradicted; the defect is unread open text that tests the claim.
- Exact correction: replace "The full text was not opened ..." with the article facts above, with locators; replace "(not read)" with the three reply figures; drop "those papers were not opened" in favour of the article's own statement on the pandemic.
- Twin: `ledger/claims/mass-social-media-induced-illness.md` line 48 groups the Hannover paper under "teenage girls and young women"; the Hannover reply reports an equal sex split.
- Also (JC, no verdict): the note says the registry paper shares two authors and "is not fully independent", but martino-2022 carries `independence_group: tic-clinic-network` and this note `hannover-tourette-clinic`, so the ledger tool counts them as two units.

## Minor units

- **1. griffin-2020.** Opened `https://api.crossref.org/works/10.2139/ssrn.3175876`: Wei's abstract builds a VAR and says Tether issuance does not affect later Bitcoin returns but does affect volume. The note reports this correctly, then says "Neither abstract tests the effect of issuance on the Bitcoin price, so this is indirect counter-evidence." Read as the two Lyons abstracts, the sentence is right; read as both papers, it is wrong. Correction: "Neither Lyons abstract tests the effect of issuance on the Bitcoin price, so that paper is indirect counter-evidence; Wei's test is direct." JC, not counted: `cftc-2021-tether-bitfinex-order` (held, cites this note) bears on the "thin reserves" finding and is not linked.
- **2. gu-2025 (JC).** Full text, Results: the 2010 dynamics "have been consistently referred to as 'turbulent'" (ref. 4, Helbing and Mukerji 2012), while "ref. 21 reported periodic velocity oscillations" (ref. 21 is Ma 2013); the authors differ from Ma only on the form (chiral orbits, not linear swaying). The note says the paper disagrees with `helbing-2007-crowd-disasters` and `ma-2013-crowd-quakes`. Correction: name [[helbing-2012-love-parade]] as the source of the disputed label and say the full text credits [[ma-2013-crowd-quakes]] with reporting periodic oscillations. Full-text figures (more than 5,000 people, 50 m by 20 m, 2019, 2022, 2023, 2024, 8 plus or minus 1 per square metre) all match.
- **3. guess-2020 (JC).** `https://doi.org/10.1017/s0007123419000024` resolved to the Cambridge page (200): the corrigendum reports a coding error in Table 1 (Study 1) that made the treatment groups' standard deviations and their standard errors inaccurate, with a corrected table. Add that sentence in place of "whose content was not opened".
- **12. kakhbod-2023.** `map/6-markets/retail-era/finfluencers.md` already labels the figures as March 2023, gives the 2025 engagement reading and has replaced "Returns are before costs". Rewrite the deps line as a plain list of citing files.
- **14. keane-2021 (JC).** Line 96: "of household spending on staples and household supplies" is an 8-token run in the O'Connell full text (PMC8209877, "the distribution of household spending on staples and household supplies"). It is that paper's category label plus common words. Correction: "dates the peak of spending on staples and on household supplies to 14 March 2020".
- **16. khiani-2026 (JC).** `https://zenodo.org/api/records/22220263/versions` now lists four versions; the newest, 25258818, dated 15 December 2026, is "1.3-addendum-2". Its addendum file (opened) logs deviations 25 to 30: a second model retired from 10 October, so the primary panel ends at seven models with one within-family pair; H3 and H6 are now judged on the questions asked before 10 October; 299 filing questions cannot resolve by the freeze; the human benchmark moves to seven-forecaster panels. It says no hypothesis or primary outcome changed and reports no results. The note says three versions, the last on 3 October, 24 deviations and one model dropped. Its "no results posted" still holds. By the brief's letter this is an outside find (W40); a strict reading is W50. Also: OpenAlex now types the record "other", not "preprint"; "the primary outcome or the multiple-testing correction" is an 8-token list shared with addendum 1 (JC, not counted). The registered values 0.9961, 0.126, 0.086, 36 pairs and about 23,625 observations were read in the Zenodo copy of the plan.
- **22. liang-2023 (JC).** Either give petherick-2021 and this note one group value, or say in the prose that the overlap is one control variable (the stringency tracker) and that the outcome data differ, and clear the single-member group. No claim cites both, so no grade moves.
- **24. maier-2022 (JC).** `.../PMC9351449/fullTextXML` (200): the original authors accept that publication bias is a problem, restate their own sensitivity figures (d = 0.31 under moderate and 0.08 under severe bias) and agree heterogeneity needs explaining. Add one sentence in place of "not opened".
- **27. mitts-2022 (JC).** Add a link: [[horta-ribeiro-2023-parler-deplatforming]] follows the same users across platforms after a removal and finds displacement to other fringe sites. It is a different event and outcome, not a replication.
- **30. nagy-2025.** Replace "a Hungarian fuel shortage under capped prices" with "a period of fixed fuel prices in Hungary", and "one shortage" with "one episode", unless the full text is opened and says shortage.

## Not re-opened

- ireland-2026: the OSF preprint record and the 48-page PDF returned 403 (`https://api.osf.io/v2/preprints/sbgjq_v1/`, `https://osf.io/sbgjq_v1/download`). Every figure beyond the abstract is not re-opened: 330,363; 107 and 108 countries; 67 and 28; 3.96 billion; all Table S9, S16 and S22 values; 89 of 112; the mode, stringency, government-trust and vaccine figures; the 88-country set; the archive statement. The figures are arithmetically consistent with each other and with the abstract.
- khiani-2026: the OSF registration record and the OSF project logs (403). Design figures were read in the Zenodo copy instead.
- Full texts behind blocked hosts, not tried again: Wiley (griffin, heath journal version), Cambridge article (guess), SAGE (laestadius), ACM (mitts), Taylor and Francis (nagy), ScienceDirect (kim, jiang), Emerald (murray), AEA (levy), NBER and SSRN (koont, kakhbod), PNAS (juul full text; Europe PMC returned 500 three times).
- Not checked against a page: the echeverria-huarte full-text citation of gu-2025; the Crossref reference count (74) for holbling; keane's online appendix and figure images.

## Outside finds (W40, no verdict)

- Zenodo 25258818, addendum 2 to the Khiani preregistration (above).
- Bradley and colleagues 2026, "Is Limiting Social Media Use Feasible for Young Adults? A Four-Study Replication Failure of a Screen-Time-Reduction Intervention", doi 10.1177/21677026261466634 (title seen in the OpenAlex citing list of lemahieu-2025; not opened).
- The Khiani plan cites an earlier retrospective study of correlated model errors on 568 resolved questions (arXiv 2605.00844; not opened).

## Small points, no verdict

- jakesch-2023: "Cited about 660 times" is now 710 on OpenAlex.
- kakhbod-2023: cited_by_count is now 40, not 38.
- maertens-2025 and milli-2025: `venue` holds the journal name only; volume and article number are in the Method text.
- levy-2021: "by an outside researcher" is not in the abstract.
- murray-2024: `evidence_type: primary-study` for a model-application case study with no new data is arguable; the note says so in its own prose.
- katsagounos-2021: `evidence_type: replication` rests on a conceptual replication with no significance test of persistence; the note says so.
