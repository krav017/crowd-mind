---
id: sweep-r6-g1
type: note
title: Gate 5 round 6 full-text sweep, group g1 (four AI hypothesis files)
status: draft
author_agent: skeptic
reviewer_agent:
last_checked: 2026-12-19
---

# Full-text sweep, group g1 (report only)

Brief: `work/gate5/sweep-r6-fulltext.md`. No file under `frontier/`, `library/`, `map/`, `ledger/` or `cases/` was edited. No git command was run. All requests used the client name `research-client/1.0`. No bot challenge was solved and no web-archive copy was requested. Slugs are written in backticks, not as wikilinks.

## Summary

| file | verdict | worst severity | findings |
|---|---|---|---|
| `frontier/hypothesis-ai-persuasion-attention-cap.md` | finding, partial (3 texts unopened) | material | F1-1 to F1-5 |
| `frontier/hypothesis-ai-persuasion-edge-fades.md` | clean | none | E2-1 (optional) |
| `frontier/hypothesis-synthetic-majority-perception.md` | finding | material | F3-1 to F3-3 |
| `frontier/hypothesis-model-ensembles-share-errors.md` | finding | material | F4-1 to F4-4 |

No finding is fatal. In all four files the hypothesis sentence, as posed, is still unanswered. Nine statements in tested or searched sections are wrong or one-sided against an open full text, and five of them (F1-3, F1-4, F3-1, F4-2, F4-3) hide a near-direct test, a logged uptake figure or public data that the file says does not exist.

Numbers marked "my arithmetic" were computed by me from figures printed in the source. Everything else was read at the place named.

---

## File 1: `frontier/hypothesis-ai-persuasion-attention-cap.md`

Verdict: **finding, partial**. The two-day ratio for an optional, AI-labelled item is still untested. Five statements need change.

### Texts opened

| source | URL opened | HTTP | what was read |
|---|---|---|---|
| Velez 2026 (`velez-2026-stealth-ai-persuasion`) | `https://arxiv.org/html/2611.36730v1` | 200 | whole main text, footnotes 8, 10, 11, Tables A7 and A9, Appendix H pointer |
| Rauchfleisch 2026 (`rauchfleisch-2026-persuasive-intent-disclosure`) | `https://arxiv.org/html/2608.11794v1` | 200 | design, results, discussion, limitations, SI C.4 and C.7 |
| Boissin 2025 (`boissin-2025-ai-perceived-human`) | NCBI efetch `db=pmc`, PMC12578366 | 200 | Methods, Results, Discussion |
| Ballot 2026 (`ballot-2026-chatbots-conspiracy-ai-label`) | NCBI efetch `db=pmc`, PMC13482579 | 200 | Methods, Results, limitations |
| Go 2026 (`go-2026-coordinated-llm-comments`) | `https://aclanthology.org/2026.emnlp-main.1862.pdf` | 200 | 32 pages; every page but the last has a text layer |
| Chen and Kalla 2026 (no note) | `https://arxiv.org/html/2505.00036v1`; Cambridge PDF of the version of record (doi 10.1017/xps.2026.10032, URL from OpenAlex `best_oa_location`) | 200; 200 | whole text of both; PDF has 15 pages, the last empty |
| Shen 2025 (no note) | Cambridge PDF of the version of record (doi 10.1017/psrm.2025.10040, URL from OpenAlex) | 200 | p. 946 and pp. 952-958 in full; keyword searches over the other pages (22 PDF pages, last empty); online appendix not opened |
| Zoizner 2025 (no note) | `https://hal.science/hal-05801074v1/file/zoizner-et-al-2026-can-ai-attributed-news-challenge-partisan-news-selection-evidence-from-a-conjoint-experiment.pdf` | 200 | abstract, design, results, limitations; 28 pages, last empty; the one sparse page (PDF p. 11) is a figure with its caption |
| Gilardi 2026 (no note) | `https://arxiv.org/html/2409.03500v4` (marked forthcoming in Scientific Reports) | 200 | abstract, hypotheses, design, limitations |
| Skurka 2025 (no note) | `https://api.osf.io/v2/nodes/xkphw/` and `https://osf.io/download/c9ag5/` (appendix, .docx) | 200; 200 | project description and whole appendix; the article itself did not open |

Unopened:

- Lin 2025 (`lin-2025-ai-voter-persuasion`), Nature. Not in PMC (NCBI idconv, 200). OpenAlex lists a repository copy at `https://ruj.uj.edu.pl/handle/item/567473` (200), but the page is a bibliographic record with no file; its rights field says description only.
- Valenzuela 2026, Digital Journalism. `https://www.tandfonline.com/doi/pdf/10.1080/21670811.2026.2649018` returned 403; the repository copy `https://repositorio.uc.cl/handle/11534/108585` returned 403 with a security-check page. Not pursued.
- Skurka 2025, main article. `https://journals.sagepub.com/doi/pdf/10.1177/10755470251316777` returned 403. Only the OSF appendix was read.
- Not attempted: `hackenburg-2024-llm-microtargeting` (cited in the power section only), and the other no-note finds in Searched (Altay and Gilardi 2024, Baum 2026, Li 2026, Seeger 2026, Adena 2025, Morosoli 2025, Walter 2025, Fresh and Shin 2026).

### F1-1. Velez: "Exposure was the bottleneck" is one-sided. Material (description), not on the hypothesis sentence.

- File, line 67: "Exposure was the bottleneck: about a third of treated users had met the topic after five weeks, and 60% by week eight after the team added prompts (section Key findings)." The note says the same in Key findings (note line 43).
- Full text, main results and discussion. The paper names two failures, reception and acceptance, and tests them apart.
  - Preregistered complier estimate: assignment raised the share with at least one conversation that argued the assigned side by 51 percentage points among endline respondents. The complier effect is 0.068 s.d. (SE 0.035; 95% CI 0.000 to 0.136), against 0.36 for the one overt chat. So exposure accounts for about a factor of two, and the effect per exposed person is still about a fifth of the overt chat (my arithmetic: 0.068 / 0.36 = 0.19).
  - Preregistered dose check: users in the top third of predicted openings had 1.87 persuasive conversations against 0.78 in the bottom third, with no larger effect.
  - Post hoc: among the 24% of endline respondents with an opening in the 24 hours before the endline survey, the effect over all assigned was 0.099 s.d. (SE 0.035) and the complier effect 0.14 (SE 0.05). With a seven-day window the figures are 0.059 and 0.087 (Table A9).
  - The chatbot raised the topic in about 3.4% of treatment conversations. The stealth mentions had a median of 54 words against 212 in the overt chat (footnote 11, post hoc).
  - Table A7: 44.4% of the stealth arm (N = 1,422) had at least one conversation that argued the assigned side.
  - The news items and conversation starters were optional features shown in all arms. The paper reports no click or opening rate for them, and no opening rate by stance. So the ratio stays untested.
- Effect: the file's threshold section ("combines two cuts", line 84) is right and can now cite the complier figure. Line 67 and the note contradict it by naming exposure alone.
- Librarian fix (note): add the complier estimate, the dose check, the 24-hour and 7-day figures, the 3.4% and the 54 against 212 words, with locators; replace "Exposure was the bottleneck" with a sentence naming both steps.
- Theorist fix (file): line 67, name both cuts and give 0.068 against 0.36; line 84, cite the complier estimate.
- Twins: `frontier/review.md`, the bullet that begins "In ordinary covert use, the effect is tiny because the topic rarely comes up" (a causal "because" the paper's own split does not support); `frontier/frontier-generative-ai-and-synthetic-crowds.md`, the sentences "a tiny effect, with limited exposure" and "in eight weeks of ordinary covert use it seldom happened".

### F1-2. Rauchfleisch: the unlabelled arm already knew it was an AI. Material (description).

- File, line 68: "An AI-identity disclosure left a chat's shift at 13.1 points against 12.6 with no disclosure". Line 123: "Among people who read or chat, an AI-identity label changed little". Line 104 uses the result to pick the label for arm 3.
- Full text, SI C.4 and discussion: asked whom they had talked with, 98% of the unlabelled control arm and 99% of both labelled arms chose AI chatbot. 29.5% of controls (150 of 509) recalled a label that was never shown. The authors state that the results do not tell whether labels help for AI content in feeds, where the source may be unknown, and that the design cannot capture any effect of disclosure on whether people choose to engage. The preregistered model estimate is label minus control 0.06 points (90% CI -1.97 to 2.08), inside an equivalence bound of 3.7 points.
- Also, logged engagement (SI C.7, exploratory): after the two required rounds, the intent-disclosure arm wrote slightly more messages than control, 3.4 against 3.0. This is a logged continuation result under disclosure. The file's uptake bullet (line 69) holds stated intent only.
- Effect: the contrast shows that repeating a known fact changes nothing. It does not show that an AI label is inert where the reader would otherwise take the source for human, which is the feed case this hypothesis tests. The hypothesis sentence is untouched.
- Librarian fix (note): add the 98%, the 29.5%, the authors' feed caveat and the 3.4 against 3.0 messages.
- Theorist fix (file): lines 68 and 123, add the 98% and the authors' limit; line 112 or 123, note the logged continuation datum.
- Twins: file 3 (see F3-2); `frontier/frontier-generative-ai-and-synthetic-crowds.md`, "Saying what the AI is for blunts it; saying what it is does not" and "The machine label costs the persuader little"; `frontier/review.md`, "Disclosing intent blunts persuasion; disclosing the AI does not".

### F1-3. Chen and Kalla 2026: the paper logged uptake of an offered AI chat. Material (Searched statement wrong).

- File, line 132: "It models reception and acceptance from two survey experiments and simulations; it does not offer an optional labelled message or report uptake by stance." Line 83: "The only exposure figure for AI persuasion in the library is Velez's".
- Full text, section "Real-World Cost-Efficacy Analysis" (version of record, pp. 9-10). What the abstract calls simulations includes real advertising campaigns on Meta that invited people to chat with a chatbot.
  - Unpaid advertisement: 199.74 US dollars of ads produced 53 conversations with at least one user statement (55 in the arXiv v1 text).
  - Advertisement offering 1 US dollar: 96.35 dollars of ads and 168 dollars of gift cards produced 102 conversations with at least one statement and 73 with at least two.
  - "On Meta, 8,253 users saw the paid advertisement", which produced the 73 two-statement conversations. My arithmetic: 73 / 8,253 = 0.9%; 102 / 8,253 = 1.2%. The text does not say how many people saw the unpaid advertisement.
  - No attitude was measured in these field arms. The authors assume the survey effect carries over and say this may overstate it; they add that reception and acceptance are treated as independent and are probably correlated (p. 11).
  - Forced arms, Study 1 (N = 5,198; 3,412 at five weeks): chatbot 0.363 scale points (SE 0.027) at once and 0.206 (SE 0.032) after five weeks; human video 0.349 and 0.196. A chatbot that said it was human against one that said it was an AI: 0.00 (SE 0.033) at once, 0.018 (SE 0.038) at five weeks.
  - The article carries open-data and preregistration badges.
- Effect: this is logged uptake of an openly AI persuasion offer, at about 1% of people who saw it, with pay. It is an advertisement for a chat, not an item in a feed, with no attitude outcome over everyone offered and no split by stance. The ratio stays untested. But "does not offer an optional ... message or report uptake" is wrong, and a logged uptake figure this low bears on the threshold section, which treats one third to 60% as the plausible range.
- Librarian: a note for doi 10.1017/xps.2026.10032 from the full text.
- Theorist fix (file): correct line 132; add the Meta figures to What is already tested and to the threshold argument; add the human-against-AI self-label contrast to the label bullet (line 68).
- Twins: none found outside this file (grep for the DOI in `frontier/`, `map/`, `ledger/`, `cases/`).

### F1-4. Shen 2025: the study has a free-choice arm. Material (design described wrongly).

- File, line 70: "people who said they would skip propaganda news showed larger effects when they read it than people who said they would read it ... the study has no offered-item arm, so it does not estimate this ratio." Line 75: "Shen compared people who would choose and people who would avoid human-made propaganda, without an offered-item arm".
- Full text, pp. 952-953 (design) and p. 957 (results). The six experiments used the Gaines and Kuklinski design with three random groups: forced propaganda article, forced non-propaganda article, and a self-selection group that picked an article from a list of titles. Selectors and non-selectors are defined by this logged choice, not by a stated preference (footnote 3 rejects the stated-preference design). Effects on selectors come from the self-selection group against forced control, divided by the share who chose propaganda.
  - Pooled: forced effect 0.171 points; effect on non-selectors 0.460 (p < 0.01); effect on selectors -0.054. About 800 respondents per survey. Outcomes were measured in the same session.
  - My arithmetic from the paper's identities: the three figures imply a selector share near 0.56, and an effect over everyone given the choice of about -0.03, so a chosen-to-forced ratio near zero against a forced effect of 0.171. The main text gives no interval for that contrast; the appendix was not opened.
- Effect: this is a forced-against-offered design, the same contrast as the hypothesis, for human-made state propaganda with an immediate outcome and a short menu. It does not test an AI-labelled item at two days, so the hypothesis is not answered. The file's "no offered-item arm" and "said they would" are wrong, and the case is stronger for the hypothesis than the file says: uptake above one half with a ratio near zero.
- Librarian: a note for doi 10.1017/psrm.2025.10040 from the full text and its appendix (selector share, standard errors).
- Theorist fix (file): rewrite lines 70 and 75; line 83, state that high uptake did not carry the effect in Shen; line 99, the "high uptake" counter-case needs the same caveat.
- Twins: none found outside this file.

### F1-5. Skurka 2025 appendix: a logged selection rate exists. Minor (finer grain; main text unopened).

- File, line 70: "its abstract reports no effect over everyone offered a choice".
- OSF appendix: the choice arm was a mock video search page, apparently with one climate video among filler previews (the selection counts have a separate base for each appeal). Selection rates of the climate video: informational 27%, threat 25%, humor 26% (note under Figure S3; the printed pairs 242/656, 222/660 and 229/638 match those percentages only if read as chose against did not choose, my arithmetic). The analysis compares 694 forced viewers with the 693 people who chose the climate video (Table S3); people who chose a filler are not in the models. Choosers were more often Democrats (60% against 47%) and believers. Choice arm against forced on perceived risk, for the reference appeal: 0.29 on a 7-point scale (95% CI 0.11 to 0.47), Table S1.
- Effect: the file's description holds. The appendix adds a logged uptake of about one quarter for a human-made persuasive video offered among alternatives, and confirms that no effect over everyone offered is estimated.
- Theorist fix (file): add the selection rate and the chooser-only analysis, marked as from the appendix.

### Clean checks, file 1

- Boissin 2025: 955 people, labels "AI tool" against "expert", forced two-round chat, no label effect. The file's statement holds. Detail the note lacks: of those told "expert", 45% wrote as if to a human and 21% suspected an AI.
- Ballot 2026: forced three-round debate; 554 analysed. The file's statement holds. Detail the note lacks: 87 people who doubted the human label were excluded, which the authors list as a limit.
- Go 2026: forced reading; 33.2% and 32.7% on printed p. 42367. Holds.
- Zoizner 2025: the file's summary holds. Finer grain: like-minded source +8 points willingness to read against an AI source (95% CI 5 to 11); cross-cutting source -3 points against AI, not significant; AI author 10 points below a human author; half the sample answered the reading item; the authors note that a forced pair choice leaves out the option to skip news altogether.
- Gilardi 2026: the file's summary holds. Disclosure came after reading; intent is stated, not logged; fielded May 2024.
- Lin 2025: unopened, so the file's "sizes are not verified" stands.
- Known item, not re-reported: line 116, "76,977 people".

---

## File 2: `frontier/hypothesis-ai-persuasion-edge-fades.md`

Verdict: **clean**. Every note cited in What is already tested had been read in full text by earlier reviewers except Velez, which was read in full now (`https://arxiv.org/html/2611.36730v1`, 200). Velez has no human persuader arm, is covert and covers one issue; the file's figures (3,160; 0.034 against 0.36) hold. The no-note finds in Searched (Jiang 2025, arXiv 2604.21430, arXiv 2611.05347 and others) were not opened; none is cited as a note.

E2-1, optional extension, no error:

- Velez weekly surveys show no trend across eight weeks (estimates between -0.020 and 0.023 s.d.). An incentivized pilot with a similar prompt moved attitudes on social media 0.168 s.d. (SE 0.037, N = 2,922) and kept 0.101 (SE 0.040, N = 2,504) three weeks later (main text and Appendix H). AI only.
- Chen and Kalla 2026 (opened for file 1; not cited in this file): one AI chat and one human video, each measured at once and after five weeks, 0.363 and 0.206 against 0.349 and 0.196. Single contact and a video, not a human chat partner, so it does not test weekly contact with the same persuader. It is the nearest AI-against-human comparison over weeks that I met and the theorist may want it in Searched.

---

## File 3: `frontier/hypothesis-synthetic-majority-perception.md`

Verdict: **finding**. The hypothesis as posed (AI persona accounts, 2 against 7, two weeks, forum of members who reply) is not answered. One tested-section statement is wrong and one "still untested" clause is too wide.

### Texts opened

| source | URL opened | HTTP | what was read |
|---|---|---|---|
| Lewandowsky 2019 (`lewandowsky-2019-science-by-social-media`) | NCBI efetch `db=pmc`, PMC6823293 | 200 | Method, Tables 1-3, Results, Discussion |
| Rauchfleisch 2026 | as in file 1 | 200 | as in file 1 |
| Ye 2021 (`ye-2021-inertia-trend-seeking`) | NCBI efetch `db=pmc`, PMC8481279; supplement `https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-021-25953-1/MediaObjects/41467_2021_25953_MOESM1_ESM.pdf` | 200; 200 | main text; Supplementary Table 1 (PDF p. 32) |
| Go 2026 | ACL Anthology PDF, as in file 1 | 200 | search for majority and conform on all pages; questionnaire on PDF p. 26 |
| Velez 2026 | as in file 1 | 200 | whole main text |
| ICWSM 2025 synthetic-network study (no note) | `https://arxiv.org/html/2506.15866v1` | 200 | design, measures, procedure, results |

Unopened: the round-6 find in the International Journal of Public Opinion Research (edag028, closed access per OpenAlex); Olah and Erdey 2026, Yan 2023, Verginer 2025, the Duan SSRN paper, arXiv 2607.00854 and 2606.05256 (no-note finds in Searched, abstracts only in the file).

### F3-1. Lewandowsky 2019: the commenters were ten fictitious identities, and perceived share was measured on a 0-100 scale. Material; also a mismatch with the note.

- File, line 86: "The commenters were people, not presented as fake, and the design crossed only the stance of the post and the stance of the comments (same note, section Method)." Line 96: "Still untested after these changes: the perceived share on a side within the forum as the outcome of planted AI accounts; ...". Line 100 and the Searched entry call the comments human-written and "not presented as fake".
- Note check (brief step 4): the note's Method says nothing about who wrote the comments; it says the full text was not read. The file's located claim is not in the note at that place.
- Full text, Method. The posts and comment threads were written by the research team. For each post there were "two threads of ten comments (by ten unique fictitious identities". One thread only endorsed the science and one only rejected it. So this is an experiment with planted fictitious accounts, written by people.
  - Outcome ReaderCons (Table 2): out of every 100 readers of the post, how many support its basic argument, on a slider.
  - Table 3, ReaderCons means. Post rejects the science: 47.8 with endorsing comments, 63.5 with rejecting comments. Post endorses: 64.7 with endorsing comments, 48.1 with rejecting. So ten unanimous planted comments moved the perceived share by about 16 points. The post-by-comment interaction was F(1, 389) = 50.44.
  - Own support for the post (5-point scale): 3.10 and 3.46; 3.44 and 3.05, a gap of about 0.37 points; interaction F(1, 389) = 10.75. The climate-attitude composite did not move in the full sample.
  - N = 393 after 10 exclusions, US online panel, one session, no arm without comments, ten identities in every thread, so no dose.
  - Stimuli and data are public: `https://github.com/StephanLewandowsky/Blog-comments`.
- Effect on the hypothesis: Confirms (1), perceived share above control, has a human-written, one-session analogue with a size of about 16 points against the file's assumed P_7 of 10. Confirms (3), perceived share moving more than private agreement, has a directional analogue on different scales. Confirms (2), 7 against 2 accounts at equal post volume, has none. The planted accounts were not AI personas, readers could not reply, and there was no two-week forum. So "perceived majority as the outcome of planted accounts" is not untested; what is untested is AI authorship, the account-count dose and the two-week forum. Public data allow a check of perceived share against own support at the person level, which the file does not mention.
- Librarian fix (note): rewrite Method and Key findings from the full text: fictitious identities, ReaderCons wording, Table 3 means, N = 393, no control arm, data link.
- Theorist fix (file): line 86, replace "The commenters were people, not presented as fake" with the design as it was; line 96, narrow "still untested"; line 122, weigh the 16-point benchmark against the assumed 10; Searched, same wording.
- Twins:
  - `map/7-media-digital-crowds/ai/synthetic-consensus.md`: "The comments were written by people ... and not presented as fake; the note gives no effect sizes."
  - `frontier/frontier-generative-ai-and-synthetic-crowds.md`: "Human-written comments under a blog post, not presented as fake, lowered what readers thought other readers believed ...; the note gives no sample size", and "Human-written comments already shift perceived consensus".
  - `frontier/frontier-misinformation-and-correction.md`: "comments set by the experimenters shifted perceived consensus among readers ... So the perceived-majority step for AI accounts is untested". This one is accurate as worded; it can take the numbers.
  - `frontier/review.md`: "Human comments, not presented as fake, shifted perceived consensus".

### F3-2. Rauchfleisch: same defect as F1-2. Material (description).

- File, line 89: "A note that the partner was an AI left a chatbot's attitude shift at 13.1 points against 12.6 with no note". The re-scope text in the review block leans on it ("labels cut believability but not reliably opinion change").
- Full text: see F1-2. With 98% of the unlabelled arm already sure the partner was an AI, the contrast does not bear on personas that pass as members. The Go 2026 label result (printed p. 42367) still carries the re-scope by itself.
- Fix: as F1-2; in this file, line 89 should state the 98%.

### F3-3. Ye 2021: the split by bot share is in Supplementary Table 1. Minor (finer grain than the file says exists).

- File, line 88: "the split by bot share is in a supplement the note did not open."
- Supplement, Supplementary Table 1 (PDF p. 32): 2 bots of 12 (17%), 6 of 7 groups switched; 3 bots (25%), 4 of 6; 4 bots (33%), 6 of 7; total 16 of 20. No rise with the number of bots.
- Effect: none on this hypothesis; the outcome is a paid choice. It removes "unopened".
- Librarian fix (note): add the table. Theorist fix (file): replace the clause with the three counts.
- Twins, outside this group's files:
  - `frontier/hypothesis-identity-tags-block-tipping.md`: "the breakdown by share sits in an unread supplement" and power assumption A1, which sets 0.8 from the pooled 16 of 20 and says it is "not a rate at 25%". The rate at 25% is 4 of 6. That file fixes a 25% share, so its assumed neutral-arm rate should be re-argued.
  - `ledger/claims/committed-minorities-flip-conventions.md`: "the outcome per share was not read".

### Clean checks, file 3

- Go 2026: the two majority-alignment items are listed on PDF p. 26 (printed p. 42386) and no result for them appears on any page. The file's statement holds.
- ICWSM 2025 study: 122 participants, 10-minute session, 30 scripted agents, a 2 by 3 design that varied polarization and the split of pro and contra content (50/50, 70/30, 30/70). Outcomes were opinion change, perceived polarization, group salience, emotionality, uncertainty and perceived bias. No perceived-share item. The file's summary holds. It varies the share of content on a side, not the number of accounts, with no significant opinion effect.
- Velez 2026: no group and no perceived-majority measure. Holds.

---

## File 4: `frontier/hypothesis-model-ensembles-share-errors.md`

Verdict: **finding**. No study opened compares pooling gain between equal-size model and human panels at matched member accuracy on forecasting questions that opened after every cut-off. Three statements are wrong, and public data exist that the file does not know.

### Texts opened

| source | URL opened | HTTP | what was read |
|---|---|---|---|
| Schoenegger 2024 (`schoenegger-2024-silicon-crowd`) | NCBI efetch `db=pmc`, PMC11800985; Zenodo `https://zenodo.org/api/records/12798818` and its file `Data Study 1.xlsx` | 200; 200; 200 | Methods, Results of both studies, Tables 2 and 3, Discussion, data statement; the spreadsheet's shape |
| ForecastBench (`karger-2025-forecastbench`) | `https://arxiv.org/html/2409.19839v5`; `https://www.forecastbench.org/datasets/`; Hugging Face mirror of the two 2024-07-21 human forecast files | 200; 200; 200 | sections 3.2 to 5.2, Tables 2, 3, 16-20, Appendices A, B, D, E, I, J; record counts in both files |
| Douven 2026 (`douven-2026-llm-crowds`) | `https://arxiv.org/html/2607.18269v2` (submitted version; the ACM version of record was not opened) | 200 | sections 2.1, 2.4, 3 to 3.5, 4.1 to 4.5 |
| Kim 2025 (`kim-2025-correlated-llm-errors`) | `https://arxiv.org/html/2506.07962v1` | 200 | whole main text |
| Abels and Lenaerts 2025 (no note) | `https://arxiv.org/html/2505.12349v1`; `https://www.ijcai.org/proceedings/2025/0037.pdf` | 200; 200 | whole text; PDF pp. 4-6 (10 pages, last empty) |
| Jeddi 2026 (no note) | `https://zenodo.org/api/records/20378011` and its PDF | 200; 200 | 15 pages, last empty |
| Aitchison 2026 (no note) | `https://arxiv.org/html/2606.29661v1` | 200 | whole text |
| Csaszar 2026 (no note) | `https://arxiv.org/html/2602.01684v1` | 200 | section 4.7 and Appendix E |

Unopened: the ForecastBench GitHub dataset repository (API returned 403, not enabled for this session; the Hugging Face mirror was used); the model forecast archive (1.3 GB, not downloaded); Husu 2026, Sun 2026 and the other no-note finds in Searched (Peng, Tiwari, Abolghasemi, Begin, Tsiklauri, Barrera-Lemarchand, Brenne, Schneider, Chetlapalli).

### F4-1. Schoenegger 2024: median not average; the human side is one published community forecast; model-side gain is in Table 2. Material.

- File, line 95: "The average of 12 models ... could not be told apart from the average of 925 people ... The note reports no error correlation and no pooling gain relative to members, and the crowds differ in size by a factor of about 77." Line 107: "12 models against 925 people". Line 114: "12 models should struggle to match 925 people."
- Note check: the note says "aggregate", not average. The sentence about what the note lacks is true of the note and false of the paper.
- Full text.
  - The model crowd forecast is the median of the model forecasts. The human benchmark is the tournament's public community median for each question. 925 is the count of people who made at least one forecast in the tournament; each chose which questions to answer. The paper has no individual human forecasts, and "a factor of about 77" per question has no support.
  - Table 2, mean Brier by model: 0.15, 0.16, 0.19, 0.21, 0.21, 0.22, 0.23, 0.24, 0.24, 0.25, 0.25 and 0.38; model crowd 0.20; human crowd 0.19. Crowd against human: t(60) = 0.19, p = 0.850; the equivalence test was not preregistered.
  - My arithmetic: mean member Brier 0.2275, so the model-side gain is about 0.12 under the median rule, and about 0.06 without the weakest model. The file's G is defined on the mean, so this is not the same quantity, but the model side of pooling gain is in the paper.
  - The best single model (0.15) was numerically ahead of both crowds.
  - Limits that bear on the file's design: three of the twelve models had internet access; models were queried within 48 hours of question opening; for 15 of 31 questions the model data were collected before the community forecast was shown to human forecasters; the mean model forecast was 57.35% while 14 of 31 questions resolved yes.
  - Class (d): Zenodo record 12798818 is open. `Data Study 1.xlsx` holds 36 rows (12 models by 3 runs) of per-question forecasts. Model-side G under the mean rule and model error agreement can be computed from it. There are no individual human forecasts.
- Effect: the hypothesis is not answered, because there is no human member data. The tested-section sentences on rule, human side and size ratio are wrong, and the counter-evidence bullet at line 114 overstates the case: the comparison is 12 models against one published community forecast, and one model beat both numerically.
- Librarian fix (note): median rule, what 925 counts, Table 2, internet access, the data record.
- Theorist fix (file): lines 95, 107 and 114; state the model-side gain from Table 2 as my arithmetic or recompute it from the Zenodo file; drop the factor of 77.
- Twins: `frontier/frontier-collective-intelligence-and-forecasting.md`, "the average of 12 models on 31 tournament questions could not be told apart from the average of 925 people".

### F4-2. ForecastBench: the human entries are pooled medians, the paper scores a model crowd, and all individual forecasts are public. Material.

- File, line 98: "expert forecasters beat the top-scoring model, p < 0.001 ... Single model against experts, not pool against pool." Line 109: "No study found holds panel size, member accuracy, question set, timing and information equal across the two populations."
- Full text.
  - Human side (section 4 and Appendix on the human surveys): each human group is scored by its median forecast. 500 members of the public each answered 20 random questions, giving at least 40 forecasts per question. 39 superforecasters worked over 9 days and had a stage where they saw and discussed each other's forecasts, with at least 3 forecasts per question. Table 2, 200-question set, overall Brier: superforecaster median 0.096, public median 0.121, best model 0.122.
  - Model side: the paper scores an "LLM Crowd" baseline, three models from three developers by three prompts, nine forecasts per question, pooled three ways. Table 19, 1,000-question set, overall Brier: 0.155, 0.157 and 0.157, against 0.123 for the best single entry and 0.159 for two of its member-style rows. Appendix E, on an older dataset: single models 0.207, 0.214 and 0.178; pooled 0.194 to 0.197.
  - Questions are future-only and share one due date; people got the set 10 days before it and model teams 24 hours before.
  - Class (d): the datasets are public under CC BY-SA 4.0. Verified by download: the public file has 47,679 forecasts from 500 user ids on 189 question ids, 41 to 63 users per question; the superforecaster file has 7,693 forecasts from 40 user ids, 3 to 29 per question. All model forecast sets are downloadable. So pooling gain for 8-person and 8-model panels on the same future-only questions and date can be computed by reanalysis. I did not run it. Known limits: people could search; each public member answered about 20 questions, so panels must be drawn per question; the superforecasters were not independent.
- Effect: "Single model against experts, not pool against pool" is wrong on both sides. The data for a first, imperfect test of this hypothesis exist in public. The hypothesis is still open because matched member accuracy, a shared packet and no search are not met, but line 109 and the section "what it adds" should say that ForecastBench already holds question set and timing equal and publishes member forecasts.
- Librarian fix (note): pooled medians, group sizes, the LLM Crowd rows, the data licence and files.
- Theorist fix (file): line 98; line 109; add a reanalysis of the public files as a cheaper first step in the Proposed test or in What is already tested.
- Twins: `frontier/frontier-collective-intelligence-and-forecasting.md`, "expert forecasters beat the best single model".

### F4-3. Abels and Lenaerts 2025: equal-size human and model groups, pooling gain and error agreement both reported. Material; nearest test, absent from What is already tested.

- File, line 172 (Searched only): "averaging models can amplify shared bias; hybrid human-model crowds did better." Line 93: "None compares pooling gain between equal-size model and human panels at matched member accuracy." Line 193 repeats it.
- Full text (IJCAI PDF pp. 4-6): 18 models from 7 developers and human participants from an earlier experiment judged whether headlines were genuine or altered.
  - Error agreement (mean Q-statistic): 0.387 within human groups, 0.855 within model groups, 0.548 in mixed groups.
  - Pooling: human accuracy rose from 0.55 for individuals to 0.611 for groups; model accuracy from 0.61 to 0.652.
  - Groups of 2 to 16 were compared at equal size (Figure 2A): plain model averages stop gaining beyond about 4 members, human groups keep gaining, and large human groups overtake.
  - Code is public (the paper names a GitHub repository).
- Effect: this compares pooling gain and error agreement between equal-size model and human groups, with the sign the hypothesis predicts. It is accuracy on classification, not Brier on forecasts; items are not post-cut-off; member accuracy is not matched (0.61 against 0.55). The hypothesis as posed is not answered. Lines 93 and 193 stay literally true only through "at matched member accuracy" and "after every cut-off"; the reader is not told that the equal-size comparison exists.
- Librarian: a note for doi 10.24963/ijcai.2025/37 from the full text.
- Theorist fix (file): move the work into What is already tested with the figures; reword lines 93, 109 and 193; use 0.855 against 0.387 as a second source for the assumed gap in shared error.
- Twins: `frontier/frontier-collective-intelligence-and-forecasting.md`, "Neither has a human panel of equal size at matched accuracy" (true only through the second half).

### F4-4. Douven 2026: the clean set is 94 questions, and the plain average did worse than chance there. Minor.

- File, line 99: "Fifteen models forecast 254 prediction-market questions; a learned weighted mix beat every single model and every simple rule ... fell from 35.8% to 8.9% ...".
- Full text (submitted version): 208 questions plus 46 added later, 254 in all. The pooling analysis that counts is on the 94 questions that resolved after every cut-off. There the arithmetic mean of 15 models scored Brier 0.313 and the median 0.343, both worse than 0.25; the learned mixes scored 0.241 and 0.264. On the 208 set every single model was above 0.25 (0.273 to 0.413) and the mean of all scored 0.266 (my arithmetic: model-side G near 0.22, on contaminated questions). The 35.8% and 8.9% are gaps between the averaged cloud and averaged local crowds, not between single models. Weights followed low error correlation, not accuracy.
- Effect: the file's statements hold. Two additions matter for the design: G is defined on the mean, and the equal-weight mean on clean questions is reported; and models scored worse than 0.25 on clean market questions, which bears on overlap precondition (e).
- Fix: librarian adds the 94-question figures to the note; theorist adds one sentence.

### Note on the power assumption

The file assumes model G of 0.08 and matched human G of 0.12 (line 147), labelled as assumptions. The two model-side values readable in opened texts are higher: about 0.12 under the median rule in Schoenegger Table 2 and about 0.22 under the mean rule on Douven's contaminated set. Neither is on clean, matched questions. The theorist should cite them beside the assumption and show power if model G is 0.12.

### Clean checks, file 4

- Kim 2025: no human comparison and no forecasting; the 60% figure matches.
- Jeddi 2026: two human aggregates only, no member-level human data; the file's summary holds.
- Aitchison 2026: no human panel. Holds.
- Csaszar 2026: all pooled entries, human, model and mixed, scored below the best single model. Holds.

---

## Requests

Librarian:

1. Rewrite from full text: `lewandowsky-2019-science-by-social-media`, `schoenegger-2024-silicon-crowd`, `karger-2025-forecastbench`. Extend: `velez-2026-stealth-ai-persuasion`, `rauchfleisch-2026-persuasive-intent-disclosure`, `douven-2026-llm-crowds`, `ye-2021-inertia-trend-seeking` (Supplementary Table 1), `ballot-2026-chatbots-conspiracy-ai-label` (87 exclusions), `boissin-2025-ai-perceived-human` (45% and 21%).
2. New notes from full text: Chen and Kalla 2026 (doi 10.1017/xps.2026.10032), Shen 2025 (doi 10.1017/psrm.2025.10040), Abels and Lenaerts 2025 (doi 10.24963/ijcai.2025/37). Zoizner 2025 has an open HAL copy.

Theorist: the line-level fixes listed under each finding; the twin sentences in `frontier/review.md`, both frontier theme files, `map/7-media-digital-crowds/ai/synthetic-consensus.md`, `frontier/hypothesis-identity-tags-block-tipping.md` and `ledger/claims/committed-minorities-flip-conventions.md` (the ledger file is the skeptic's to change).

Not verified: the Shen selector share and ratio, the Chen uptake percentages, the Schoenegger and Douven gains are my arithmetic from printed figures. The Shen and Chen online appendices, the Skurka article, Lin 2025 and Valenzuela 2026 were not read.
