# Red-team round 2 fix list, part LIB4 (owner: librarian)

Brief: `work/brief-redteam-fix-r2.md`. Edit only the files listed here.

## library/frontier-2020s/chiossi-2023-short-form-videos-prospective-memory.md

- **FAIL (JC)**; audit part `work/redteam-r2-L9.md` (the block on this unit has the full evidence). Class: W53
- Finding: The note was written from the abstract and calls the study one of few causal tests. The open full text (https://arxiv.org/pdf/2302.03714, p. 3) says each participant was randomized only between the app they used most in the previous week and Rest, so the TikTok, Twitter and YouTube contrast is not randomized.
- Auditor's correction: Add: assignment was not fully random; each participant was randomized between a break on their own most-used app and a rest break (full text, p. 3), so the platform groups are different kinds of users. Replace 'one of few causal tests' with 'one of few experiments, with a platform contrast confounded with the user's own habits'.

## library/frontier-2020s/coppock-2020-political-advertising.md

- **MINOR, wrong fact only**; audit part `work/redteam-r2-L9.md` (the block on this unit has the full evidence). Class: wording
- Finding: Abstract and full text (Europe PMC, PMC7467695) support the note. Line 15 says 'a single forced exposure', but from 14 March to 6 June one arm saw two ads; the authors' own limit is the marginal effect of one additional ad.
- Auditor's correction: Survey experiments with one forced viewing session (one ad, or two ads in one arm of the early weeks) and immediate measurement. Point estimates on the opened full text: 0.049 scale points (1 to 5 favourability), 0.7 percentage points on vote choice, not significant.

## library/frontier-2020s/corcoran-2020-goal-contagion-null.md

- **FAIL (JC)**; audit part `work/redteam-r2-L9.md` (the block on this unit has the full evidence). Class: W53
- Finding: Method types it a primary study because the abstract does not state preregistration. The open full text (Europe PMC, PMC7909217) says all three studies were preregistered at OSF (osf.io/ef59b), calls the paper a Registered Report, and frames it as a conceptual replication and extension of Aarts et al. (2004).
- Auditor's correction: All three studies were preregistered at OSF (osf.io/ef59b); the paper is a Registered Report and a conceptual replication and extension of Aarts et al. (2004), Study 1. Set evidence_type: replication.

## library/frontier-2020s/cornelli-2023-crypto-shocks-retail-losses.md

- **MINOR, wrong fact only**; audit part `work/redteam-r2-L9.md` (the block on this unit has the full evidence). Class: wording
- Finding: BIS Bulletin 69 PDF confirms every figure and page. Line 31 says the Working Paper 1049 page calls its loss figure a rough estimate; the page (https://www.bis.org/publ/work1049.htm) says only 'an estimated 73-81% ... have likely lost money'. The paper's journal version is not recorded.
- Auditor's correction: The working-paper page words its loss figure as an estimate ('an estimated 73-81% ... have likely lost money'). Add: published as Auer et al., IMF Economic Review 74(2), 425-460, 2025, DOI 10.1057/s41308-025-00275-0.

## library/frontier-2020s/costello-2026-llm-bunking-conspiracies.md

- **MINOR, wrong fact only**; audit part `work/redteam-r2-L9.md` (the block on this unit has the full evidence). Class: record
- Finding: arXiv v4 (21 December 2026, after the note's last check) changed the title and added a tenth author; the note carries the v3 title and 9 authors, and OpenAlex now shows the new record. The v4 abstract and full text (p. 4: -12.1 and +13.6 points, N = 3,996) still support every finding.
- Auditor's correction: Title: 'AI can effectively promote belief in conspiracies unless truth constrained' (v4, 21 December 2026). Authors: add Mosleh, Mohsen after Timm (10 authors).

## library/frontier-2020s/dutta-2021-ira-contact-behavior.md

- **FAIL (firm)**; audit part `work/redteam-r2-L9.md` (the block on this unit has the full evidence). Class: W48
- Finding: Line 52 calls it the library's only individual-level study of on-platform behaviour after troll contact. The held bail-2020-ira-twitter-attitudes measured two behaviours from respondents' Twitter accounts (political accounts followed; share from own party) and found no change (PMC6955293, opened). All numbers match arXiv 2008.01273v2 (pp. 90:5 to 90:21).
- Auditor's correction: It is the library's only individual-level study of posting behaviour after troll contact. Bail and colleagues also measured two on-platform behaviours (number of political accounts followed; share of them from the user's own party) and found no change over one month; add that null to the safe statement.

## library/frontier-2020s/gric-2023-sentiment-meta-analysis.md

- **FAIL (JC)**; audit part `work/redteam-r2-L10.md` (the block on this unit has the full evidence; it also has a "Second look" section). Class: W52
- Finding: Line 47 'No second meta-analysis was found in the search for this note' names no search and does not hold when tried: OpenAlex W4382499130 (https://api.openalex.org/works/W4382499130) is Mohammadzadeh, Heirany, Taftiyan 2021, a meta-analysis of investor sentiment and stock returns (72 of 134 studies). JC because the line is hedged to its own search and the item is outside the library; the record and the 1,311 estimates from 30 studies match.
- Auditor's correction: Replace the sentence with: 'An earlier meta-analysis exists outside the library: Mohammadzadeh, Heirany and Taftiyan (2021), Journal of Securities Exchange, DOI 10.22034/jse.2020.11249.1460, 72 of 134 studies, significant relationship (abstract only, OpenAlex W4382499130; no note). (searched: OpenAlex title search, 2026-12-28.)' Twin: ledger/claims/investor-sentiment-predicts-returns.md line 54, 'The only meta-analysis' becomes 'The only meta-analysis held in the library'.

## library/frontier-2020s/liu-2025-llm-incentivized-humans.md

- **FAIL (JC)**; audit part `work/redteam-r2-L11.md` (the block on this unit has the full evidence). Class: W49
- Finding: The held holbling-2025-llm-persuasion-meta-analysis (lines 38, 56) pools this preprint's earlier version as study S_1 (n = 708) and finds no overall model-human gap (g = 0.02, p = .530). This note's Replication and critique (line 68) never mentions it, while the twin salvi-2025 note does. No sentence of the unit is wrong against arXiv v4.
- Auditor's correction: Add to Replication and critique: "The meta-analysis in `holbling-2025-llm-persuasion-meta-analysis` pools the earlier version of this preprint (its study S_1, n = 708) among its seven studies and finds no overall gap between models and humans (g = 0.02, p = .530). The two are not separate lines of evidence."

## library/frontier-2020s/lucchini-2022-reddit-committed-minorities.md

- **FAIL (firm)**; audit part `work/redteam-r2-L11.md` (the block on this unit has the full evidence). Class: W52
- Finding: Line 80 says the Hasso 2022 abstract "could not be opened, so it is not summarised here". It opens today at https://ideas.repec.org/a/eee/finlet/v45y2022ics154461232100221x.html (200) and bears on the note's reading. All other figures match PMC8984357.
- Auditor's correction: Replace the clause with: Hasso, Mueller, Pelster and Warkulat (2022, Finance Research Letters 45, 102140; abstract read at IDEAS/RePEc; no note, not support) studied brokerage accounts: GameStop traders had a history of speculative, lottery-type trading, tended to close positions before the peak, many retail investors shorted at the onset, and the authors read the episode as speculation, not purely a protest.

## library/frontier-2020s/mehdizadeh-2026-llm-naming-topology.md

- **FAIL (firm)**; audit part `work/redteam-r2-L11.md` (the block on this unit has the full evidence). Class: W50
- Finding: The note (last_checked 2026-12-14) rests on arXiv v1. Its own verified_via (http://export.arxiv.org/api/query?id_list=2606.04197) now returns v2, updated 2026-12-18. The v2 abstract says the clustering benefit is small once betweenness is controlled (against line 47), drops fictitious play (line 48) and adds runs with three other models (against line 53).
- Auditor's correction: Update to v2: clustering benefit small once betweenness is controlled (r = -0.72; significant only at M = 10, +0.16); learning rules are benchmarks of fit only; memory-by-network interaction recurs in Gemini 2.5 Flash-Lite, GPT-4o-mini and Claude Haiku 5.5 (full sign reversal in Haiku only); agreement check is 210 histories, 94.8% and 93.3% (95.4% and 94.2% on all 240, drawn from 574 launched runs).

## library/frontier-2020s/pew-2025-public-trust-government.md

- **MINOR, wrong fact only**; audit part `work/redteam-r2-L11.md` (the block on this unit has the full evidence). Class: W44 (selective restatement of a held note)
- Finding: The Pew page matches every figure (73%, 77%, 17% against 22%). Line 49 states only the implementing-institutions half of valgardsson-2025; that note's Key findings report falling trust in government and parliament across 89 democracies, the kind of institution Pew measures.
- Auditor's correction: "Across 89 democracies the pattern is split: trust in representative institutions (parliament, government, parties) has declined, while trust in implementing institutions (civil service, courts, police) has not (`valgardsson-2025-crisis-political-trust`)."

## library/frontier-2020s/robertson-2023-negativity-news.md

- **FAIL (JC)**; audit part `work/redteam-r2-L12.md` (the block on this unit has the full evidence). Class: W53
- Finding: Line 42: 'Whether the study was a registered report was not confirmed on an opened page'; line 15 evidence_type: primary-study. The open full text (Europe PMC PMC10202797, Protocol registration) states it is a Registered Report, Stage 1 accepted in principle on 11 March 2022. Same pattern as L9 unit 13.
- Auditor's correction: Replace the sentence with: 'The article is a Registered Report: the Stage 1 protocol was accepted in principle on 11 March 2022 (full text, PMC10202797, Protocol registration). The confirmatory sample is 22,743 trials, of which 12,448 pass the preregistered filter.' Set evidence_type: large-preregistered, or state in Method why it stays a primary study.

## library/frontier-2020s/steinert-threlkeld-2021-state-protester-violence.md

- **MINOR, wrong fact only**; audit part `work/redteam-r2-L12.md` (the block on this unit has the full evidence). Class: hedge
- Finding: All figures match the PMC manuscript (PMC10722884). Thesis says protester violence is followed by smaller protests 'at every level'; Robustness checks say the result fails in strategic model 3 and that 'Models 1 and 4 no longer find significant results for protester violence'. The note reports robustness for state violence only.
- Auditor's correction: Add to Key findings bullet 4: 'The protester-violence result is weaker: it loses significance in one strategic-behaviour model and in two of the time-dynamics models (Robustness checks, Table 7), and in the country splits its coefficient is sometimes not distinguishable from zero.'

## library/frontier-2020s/valgardsson-2025-crisis-political-trust.md

- **FAIL (firm)**; audit part `work/redteam-r2-L12.md` (the block on this unit has the full evidence). Class: W54
- Finding: tools/wording_check.py reports an 8-word run at line 55, frontmatter skeptic_redteam_fix_r1: 'countries that were liberal or electoral democracies in', also in the Cambridge PDF opened today. DECISIONS.md (2026-12-20) puts frontmatter records under the copied-run rule. Body figures all match the full text.
- Auditor's correction: In the record write: '2,799 surveys in 89 countries, each a democracy (liberal or electoral) for most of the period on the Varieties of Democracy measure', and remove or re-run its closing 'No shared run of 7 words' sentence. Advisory: link the held ireland-2026-science-versus-scientists-trust for 2018 to 2025.

## library/frontier-2020s/katsagounos-2021-superforecasting-reality-check.md

- **FAIL (JC, raised from minor by the second look)**; audit part `work/redteam-r2-L10.md`, section "Second look".

katsagounos-2021-superforecasting-reality-check: minor, W50-thin

- The note's map section says the existence of consistent forecasters has an outside confirmation and that "Trainability does not". The library now holds a second outside test of training: `benjamin-2023-hybrid-forecasting` line 58 (random assignment, one session of about 30 minutes, d = 0.56; one shared author with the first project, same funder, no group sizes). The card `forecasting-and-calibration` line 127 cites it beside this note. This note does not name it. The held `chang-2016-forecasting-training` note (line 69) links here and is not linked back.
- All of this note's own figures hold in the full text (PMC7333631): 314, 195, 86 and 109 against 89, 14 questions (6 and 8), 2 in the top 2% band, 8, 16 and 38, 1 superforecaster per arm, 9 against 7, 24 against 14, not significant on four metrics, stochastic dominance, "inconclusive".
- Exact correction: add to "Replication and critique": "A second outside test of training is held: `benjamin-2023-hybrid-forecasting` reports d = 0.56 for one session of about 30 minutes, in one paragraph with no group sizes, from a team that shares one author and the funder with the first project. The first project's own training study is `chang-2016-forecasting-training`." Reword the map line to "This study does not confirm trainability".

