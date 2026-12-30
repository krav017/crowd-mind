# Red-team round 2, part L12: 20 library source notes

Date: 2026-12-28. Agent: skeptic. Round: 2. All 20 units are source notes in `library/frontier-2020s/`. No repo file edited except this one.

## Counts

- Units: 20. Pass: 13. Minor: 5. Fail: 2. Fail rate: 10% (2 of 20).
- Fails by class: W54 (copied run in a frontmatter record): 1, firm. W53 (open full text answers what the note calls unconfirmed, and the typing rests on it): 1, JC.
- Minor by class: W50 (held related note not linked): 3. W44 (detail word not in the abstract): 1. Dropped hedge: 1.
- Could not audit: none. One unit (sec-2021) was checked against the repo tool's cached text of the report, because the live PDF returned 403 today; see "Not re-opened".

What was done for every note. The OpenAlex and Crossref records were fetched again today by DOI (the institute page for ross-arguedas-2022; the report text for sec-2021) and compared with title, authors, year and venue. Every sentence under Thesis, Method and Key findings was read against the abstract, and against the open full text where the note cites one (reny corrigendum PDF, robertson PMC10202797, steinert-threlkeld PMC10722884, sun PDF and supplement, urman PLOS ONE PDF, valgardsson Cambridge PDF, wan PMC12280932). Later items: Crossref `update-to` and `updated-by`, OpenAlex `is_retracted`, an OpenAlex citing-works scan for comment, reply, correction and replication titles, `tools/carryback.py --unit <slug>`, the Replication and critique sections of the notes each unit cites, and a grep of `library/` for held studies that answer each absence line. `tools/wording_check.py --offline --notes` over the 20 notes: 1 prose hit, 0 quote-rule hits. `--offline --cross --paths`: 0 hits. `tools/dependents.py --check`: 0 stale lines.

## How three rules were applied

- A held note that bears on the unit, but is not a reply to or a replication of this paper and makes no sentence of the unit wrong, was scored minor (W50), as in parts L1 and L7.
- A registered-report or preregistration fact that the note calls unconfirmed, that the open full text states, and on which `evidence_type` rests, was scored fail, JC (W53), as in part L9 unit 13.
- The copied-run rule covers frontmatter change records (DECISIONS.md, 2026-12-20). A run of 7 or more words shared with the open full text is a firm fail wherever it sits in the note file.

## Table

| # | note (`library/frontier-2020s/`) | verdict | class | finding |
|---|---|---|---|---|
| 1 | pfander-2025-news-judgements-meta | minor | W50 | All abstract figures match. The held critique `tay-2026-short-format-claims` names this note's evidence base and is not linked back. "Did not change discernment" drops the abstract's "no evidence". |
| 2 | philpot-2020-cctv-intervention | pass | | N = 219, three countries, 9 in 10 and the bystander-number result match the abstract. Later CCTV studies found are from the same team. |
| 3 | reny-2021-floyd-protests-opinion | pass | | Abstract and corrigendum PDF match (6,100 a week, about 870 a day). Nagel and Nivette 2022 matches its abstract; no note held, as the note says. |
| 4 | rhodes-2020-changing-norms | minor | W44 | Method says the pool covers "health, drinking and other topics". The abstract says "various outcomes" and names drinking campaigns as an example of use, not as a topic of the pool. |
| 5 | robertson-2023-negativity-news | **fail** (JC) | W53 | Line 42 leaves open whether the study was a registered report; `evidence_type: primary-study`. The open full text says it is a Registered Report, Stage 1 accepted in principle on 11 March 2022. |
| 6 | ross-arguedas-2022-echo-chambers-review | pass | | Institute page opened: date, DOI, six to eight percent, the one quote (7 words) and each finding match. |
| 7 | salvi-2025-conversational-persuasiveness-gpt4 | pass | | Abstract and the Author Correction (P = 0.07, CI -2.9% to +127.6%) match. Held notes that reuse the data agree. |
| 8 | sec-2021-gamestop-staff-report | pass | | Every figure matches the cached text of the report. The live PDF returned 403 today and was not re-opened. |
| 9 | steinert-threlkeld-2021-state-protester-violence | minor | hedge | All figures match the PMC manuscript. Thesis says protester violence is followed by smaller protests "at every level"; the full text reports that this result loses significance in three robustness models. |
| 10 | sternisko-2021-national-narcissism | pass | | Abstract matches (N = 950; 56 countries, N = 50,757). One outside replication of the preprint found; no note held. |
| 11 | sun-2025-prebunking-ipd-network-meta | pass | | PDF and supplement opened: every count and estimate matches. OSF page still 403, as the note says. No journal version found. |
| 12 | swire-thompson-2020-backfire-review | pass | | Abstract matches. The 2022 follow-up matches its abstract and has no note, as the note says. |
| 13 | tang-2026-short-form-video | pass | | 58 studies, 96,676 people, every r value and the two misprinted intervals match the abstract. No citing comment. |
| 14 | urman-2021-telegram-hong-kong | minor | W50 | Every page-located figure holds in the PLOS ONE PDF. The held `grechanaya-2026-belarus-telegram-leaders`, a contrasting leadership test on Telegram, links here and is not linked back. |
| 15 | valgardsson-2025-crisis-political-trust | **fail** (firm) | W54 | Frontmatter record `skeptic_redteam_fix_r1` (line 55) shares an 8-word run with the Cambridge full text. The body figures all match the full text. |
| 16 | wan-2025-reach-reinforcement | minor | W50 | Abstract and the limits paragraph match the PMC full text. The held later field experiment by two of the same authors, `lee-2025-complex-contagion-field-experiment`, links here and is not mentioned. |
| 17 | wang-2026-tiktok-ai-label-deepfakes | pass | | Record and abstract match (787 videos, 30 creators, dates). The handle page still returns a browser check; not bypassed. |
| 18 | wardlaw-2020-flow-pressure | pass | | Every sentence matches the abstract. Berger 2023 matches its abstract (58(3), 1039-1077); no note held, as the note says. |
| 19 | wolf-2025-online-experience-sharing | pass | | N = 144, preregistered, pre-recorded partners, equivalence tests: all in the abstract. Four citing works, none a replication. |
| 20 | zimbardo-2020-dehumanizing-environments | pass | | Record, abstract and the one quote (6 words) match. The Reicher reply (75(3), 406-407) and the Le Texier preprint match their records. |

## Failed and minor units

### 1. pfander-2025-news-judgements-meta: minor (W50, plus a dropped hedge)
- Evidence. `library/frontier-2020s/tay-2026-short-format-claims.md` line 56: "Applies to the evidence base of [[pfander-2025-news-judgements-meta]], which pools headline-rating studies". Crossref record of Tay 2026 (https://api.crossref.org/works/10.1016/j.metip.2026.100286) lists the Pfänder paper as reference bib30. `tools/carryback.py --unit pfander-2025-news-judgements-meta --min-score 3` gives it score 5. The note's Replication and critique states the same limit in its own words (survey ratings, not a feed; ratings are not sharing) but does not link the held critique.
- Evidence. Key findings, line 50: "Whether a story matched the reader's politics did not change discernment." Abstract (https://api.openalex.org/works/doi:10.1038/s41562-024-02086-1): "We found no evidence that the political concordance of the news had an effect on discernment".
- Correction. Add to Replication and critique: "[[tay-2026-short-format-claims]] argues that short-claim rating tasks sample one stage of misinformation processing; it applies to the studies pooled here and does not re-analyse them." Change line 50 to: "The authors found no evidence that political concordance affected discernment."
- All else matches: 303 effect sizes, 67 articles, 194,438 participants, 40 countries, d = 1.12 [1.01, 1.22], 0.32 [0.24, 0.39], 0.78 [0.62, 0.94].

### 4. rhodes-2020-changing-norms: minor (W44)
- Evidence. Line 32: "pools findings from 110 articles on social norm manipulations, across health, drinking and other topics". Abstract (OpenAlex, by the note's DOI): support "across various outcomes"; safe-drinking campaigns for college students are named as an example of where norm messages are used. The word "health" is not in the abstract, and no topic list of the pool is given.
- Correction. "pools findings from 110 articles on social norm manipulations, across various outcomes (the abstract names no topics for the pool)."

### 5. robertson-2023-negativity-news: fail (W53, JC)
- Evidence. Line 42 ends: "Whether the study was a registered report was not confirmed on an opened page." Frontmatter line 15: `evidence_type: primary-study`. The article is open (Europe PMC, PMC10202797, full text XML opened today). Section "Protocol registration": the Stage 1 protocol for this Registered Report was accepted in principle on 11 March 2022. The confirmatory analyses use a reserved sample of 22,743 trials; 12,448 remain after the preregistered filter.
- Why JC. The sentence is true of the pages its author opened. The typing that rests on it is contradicted by the open full text, and `large-preregistered` is one of the three evidence types that can carry a `solid` grade.
- Correction. Replace the last sentence of line 42 with: "The article is a Registered Report: the Stage 1 protocol was accepted in principle on 11 March 2022 (full text, PMC10202797, Protocol registration). The confirmatory sample is 22,743 trials, of which 12,448 pass the preregistered filter." Set `evidence_type: large-preregistered`, or state in Method why it stays a primary study.
- All else matches the abstract: 22,743 trials, about 105,000 headline variations, more than 370 million impressions, about 5.7 million clicks, 2.3% per negative word. The Banerjee and Urminsky preprint matches its abstract (398 platforms, five preregistered experiments, N = 8,369).

### 9. steinert-threlkeld-2021-state-protester-violence: minor (dropped hedge)
- Evidence. Thesis: "Violence by protesters is followed by smaller protests at every level." Key findings bullet 4 reports the robustness checks for state violence only. PMC manuscript (PMC10722884, read through NCBI efetch), Robustness checks: inferences about protester violence do not change "except for one model, model 3", restored when city-days are weighted by tweets; with fuller time dynamics, "Models 1 and 4 no longer find significant results for protester violence"; and for the country splits in S9.9 its coefficient is at times not distinguishable from zero.
- Correction. Add to Key findings bullet 4: "The protester-violence result is weaker: it loses significance in one strategic-behaviour model and in two of the time-dynamics models (Robustness checks, Table 7), and in the country splits its coefficient is sometimes not distinguishable from zero."
- Small: line 24 says the country splits are in "S9.9, not opened"; the main text summarises them, as above. The citation count in line 21 (112) is now 115.
- All else matches: 42.6 million tweets, 4.6 million with an image, 24 cities, 6,303 images, 4,143 city-days, 137% at 0.3, 77 of 1,467, 63% and 12%.

### 14. urman-2021-telegram-hong-kong: minor (W50)
- Evidence. `library/frontier-2020s/grechanaya-2026-belarus-telegram-leaders.md` line 45: "It contrasts with the leaderless reading of Hong Kong Telegram data in [[urman-2021-telegram-hong-kong]], in a different regime and wave." The card `networked-protest` (line 95) uses that note. The Urman note's Replication and critique does not link it. The Urman paper itself asks for work on other Telegram-aided movements to see whether its observations generalise (PDF p. 17).
- Why minor. Grechanaya 2026 studies Belarus, not Hong Kong, and OpenAlex does not list it among the works citing Urman. It is not a replication. "I found no direct replication" stays true.
- Correction. Add: "A study of the 2020 Belarus protests found that posts from a few central Telegram channels led protest ([[grechanaya-2026-belarus-telegram-leaders]]). Another country and another method, so it limits how far the leaderless reading travels; it does not test Hong Kong."
- Confirmed in the PLOS ONE PDF opened today: 1,806 channels and groups from one seed channel (pp. 6-7); 3,558,662 messages, k = 12 (p. 8); eight monthly snapshots, May to December 2019 (p. 8); more than 50% of high-authority messages in the police-spotting topic (p. 13); turnover and district hubs (p. 14); the "not a central stage" footer (p. 15); 14,990 and 9,229 new edges a day (p. 15); limits (pp. 14, 17).

### 15. valgardsson-2025-crisis-political-trust: fail (W54, firm)
- Evidence. `python3 tools/wording_check.py --offline --notes valgardsson-2025-crisis-political-trust` reports one prose hit: line 55, frontmatter `skeptic_redteam_fix_r1 > checked`, 8 tokens, "countries that were liberal or electoral democracies in". The Cambridge full-text PDF opened today has the same run in the sentence that introduces the 2,799-survey subset. The same record ends "No shared run of 7 words with the full text", which the tool contradicts.
- Rule. DECISIONS.md, 2026-12-20: the copied-run rule covers the whole note file, frontmatter change records included.
- Correction. In the record, replace "2,799 surveys in 89 countries that were liberal or electoral democracies in most years by the Varieties of Democracy measure" with "2,799 surveys in 89 countries, each a democracy (liberal or electoral) for most of the period on the Varieties of Democracy measure", and delete the closing sentence about no shared run or restate it after a tool run.
- The body is clean and correct. Confirmed in the PDF: 3,377 surveys, 50 projects, 143 countries, 1958 to 2019; 2,799 surveys in 89 countries for regional and global models; six institutions split as the note has them; multi-level models over 1990 to 2019: parliament about 8.4 points down, government about 7.3 down, police about 12.5 up, civil service about 5.2 up; Stimson's algorithm: parliament about 18 lower, police about 15 higher.
- Advisory (JC, not scored): the note says the series "says nothing about the pandemic years or after". The library holds a later series, `ireland-2026-science-versus-scientists-trust` (preprint; strong trust in national government up 3.6 points from 2018 to 2025 across 88 countries, per the claim `trust-migration-from-institutions-to-in-groups`). It is not linked here. A link sentence would help: "For 2018 to 2025 see [[ireland-2026-science-versus-scientists-trust]], another measure and an unreviewed preprint."

### 16. wan-2025-reach-reinforcement: minor (W50)
- Evidence. `library/frontier-2020s/lee-2025-complex-contagion-field-experiment.md` (Sociological Science, October 2025; Lazer and Riedl are authors of both papers) carries `shares_authors_with: [wan-2025-reach-reinforcement]` and says: "The same group's model, [[wan-2025-reach-reinforcement]], argues that they usually do not. Lazer and Riedl wrote both papers, so the two notes are linked and count as one source." The Wan note says "It is a model, so it shows what follows from assumptions, not what people do" and does not name the group's own field experiment or the shared-author link.
- Why minor. Lee 2025 tests reinforcement from a second source, not whether clustered networks spread farther. No sentence of the Wan note is made wrong.
- Correction. Add to Replication and critique: "Two of the authors later ran a field experiment on about 4 million people that found reinforcement from a second exposed friend ([[lee-2025-complex-contagion-field-experiment]]). It tests the reinforcement step, not the network comparison modelled here. The two notes share authors and count as one source."
- Confirmed in the PMC full text: one- and two-dimensional lattices and networks with clustering and short paths; limits (uniform degree, mostly identical agents, no empirical networks); 22% of the parameter space at a 5% margin. Crossref record: volume 122, issue 28, e2422892122, three authors, no update notice.

## Not re-opened

- sec-2021-gamestop-staff-report: the SEC PDF returned 403 to a plain request today and was not retried by another route. Every figure in the note was compared with the text the repo's wording tool cached on an earlier fetch (45 pages): the five prices, about 144 million against about 7 million shares, under 10,000 to nearly 900,000 accounts, short interest 122.97%, the short-covering and gamma-squeeze findings, the 28 January restrictions and the clearing-house margin calls, the date 14 October 2021. All match the cached text. None was read on a live page today.
- wang-2026-tiktok-ai-label-deepfakes: the full text. The handle page (hdl.handle.net/10125/111748) returned a browser-check page today, as the note records for 2026-12-14. Not bypassed. The note keeps to the abstract.
- sun-2025-prebunking-ipd-network-meta: the OSF page (osf.io/qpuz8), 403 today, as the note says.
- wardlaw-2020-flow-pressure: the full text (publisher closed; the only open copy listed is the SSRN submitted version, not requested). The note keeps to the abstract. Cespa, Keswani and Urzúa 2023 has no abstract on OpenAlex.
- wolf-2025, tang-2026, rhodes-2020, philpot-2020, swire-thompson-2020, zimbardo-2020: checked against abstracts only, which is all the notes claim to have read.
- steinert-threlkeld-2021: appendix sections S8 and S9 (the note says they were not opened either).
- zimbardo-2020: the Le Texier preprint beyond its OpenAlex record. That record says the reply was rejected by the journal's editors; the note does not say so and is not wrong.
- Crossref returned 429 for the ross-arguedas DataCite DOI; the institute page and OpenAlex record were used.

## Outside finds (no note held; none is a fail)

- Reiss and Roggenkamp 2025, a replication-report comment on Robertson 2023 (Zenodo, doi 10.5281/zenodo.24894078). A 2026 PsyArXiv version of Banerjee and Urminsky (doi 10.31234/osf.io/wzdym_v1), still a preprint.
- Marcoci and colleagues 2024, Nature Human Behaviour, doi 10.1038/s41562-024-01961-1 (PMC11860236, Table 1): lists a replication of one claim from the 2020 preprint of Sternisko and colleagues; original 293 participants, replication 1,552, f-squared 0.2915 and 0.3688.
- Steinert-Threlkeld and Steinert-Threlkeld 2021, PLOS ONE, doi 10.1371/journal.pone.0250784: a simulation paper named only in the frontmatter of the steinert-threlkeld note.
- Prike and colleagues 2023 (doi 10.1186/s41235-023-00492-z), Ecker and colleagues 2020 (doi 10.1186/s41235-020-00241-6) and Ecker and colleagues 2023 (doi 10.1371/journal.pone.0281140): later backfire tests relevant to swire-thompson-2020.
- Sassine and Rahmandad 2024, Organization Science 35, 52-70: a third model of network structure and reinforced diffusion, cited by Wan 2025 as reference 14.
- Huang, Ringgenberg and Zhang 2022, Management Science, doi 10.1287/mnsc.2022.4585 (fire-sale trades split into expected and discretionary), and Cespa, Keswani and Urzúa 2023, SSRN, doi 10.2139/ssrn.4654179: later work on the Wardlaw critique.
- Chan and colleagues 2020, the second comment answered by the Reicher, Van Bavel and Haslam reply (doi 10.1037/amp0000627) in the Zimbardo exchange.
- Saeki and colleagues 2026, doi 10.1145/3841580.3845715: joint attention with a virtual agent and bonding; cites Wolf 2025, not a replication.

## Remarks outside my units (not scored)

- `library/frontier-2020s/fatfouta-2021-collective-narcissism-replication.md` says sternisko-2021 supports a link to outgroup hostility. Sternisko 2021 tests conspiracy belief (abstract).
- ross-arguedas-2022 says "its reference list was not checked"; the open institute page shows the references, Dubois and Flaxman among them.
- sec-2021: the held `desiderio-2025-gamestop-collective-action` and `mancini-2022-gamestop-consensus` notes keep the short-squeeze label for January 2021; the SEC note does not mention them. They are not critiques of the report.
