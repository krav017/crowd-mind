---
id: holbling-2025-llm-persuasion-meta-analysis
type: source-note
title: "A meta-analysis of the persuasive power of large language models"
authors: ["Hölbling, Lukas", "Maier, Sebastian", "Feuerriegel, Stefan"]
year: 2025
venue: "Scientific Reports, 15(1), 43818"
doi_or_url: 10.1038/s41598-025-30783-y
verified: true
verified_via: https://api.crossref.org/works/10.1038/s41598-025-30783-y
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: meta-analysis
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched at Crossref, OpenAlex, PubMed or arXiv; metadata, numbers and wording compared with the opened abstract"
    - "added to Replication and critique: Hackenburg and colleagues 2026 preprint with expert human persuaders (abstract opened at arXiv)"
librarian_fix_2: {date: 2026-12-19, agent: librarian, scope: "link-only edit", change: "Replication and critique: the Hackenburg 2026 preprint, described before as having no note, now links hackenburg-2026-ai-out-persuades-experts. The line that liu-2025 may not be included now says the reference list holds its earlier version, arXiv 2505.09662 (Crossref record re-opened 2026-12-19 at https://api.crossref.org/works/10.1038/s41598-025-30783-y: 74 references, reference 22). No bibliographic field or finding changed; verified status kept."}
redteam_fix_r1: {date: 2026-12-26, changed: "Included-studies table read in the open full text (Europe PMC, opened today): the seven pooled studies listed with their sample sizes; five have library notes (Liu earlier version, Chen preprint version, Salvi, Goldstein, Bai) and the note now says the pooled estimate is not support separate from them; interval and peer-reviewed-only estimate added; dependents line regenerated."}
skeptic_redteam_fix_r1: {date: 2026-12-27, checked: "Full fresh review; git diff ebc3b01 read line by line. Europe PMC full text opened (PMC12705996): the 12 effect sizes and sample sizes in the included-studies table add up to 17,422; the five held studies supply 15,443; references 1, 2, 17, 22, 23, 31 and 49 match the studies named; 0.023 (-0.048 to 0.093), 0.046 (-0.052 to 0.145), I-squared 75.97% and 35.51%, 81.93% found there. Crossref abstract re-read for p = .530 and p = .018; no update listed. arXiv 2505.00036 version 1 opened for the Chen samples. Dependents line compared with grep. No run of 7 or more words shared with the text. Fixed in place: the line on Chen said the sample sizes differ between versions; only Study 1 does (5,150 against 5,198), Study 2 is 5,267 in both.", verdict: minor}
---
## Thesis
Pooled across studies, large language models and humans persuade equally well. Which side wins in a given study depends on the set-up.

## Method
A systematic review and meta-analysis of head-to-head comparisons between language models and human persuaders. It found 7 studies with 17,422 participants, mostly from English-speaking countries, giving 12 effect sizes expressed as Hedges' g. Publication bias was checked with Egger's test and trim-and-fill. Abstract read at Crossref. Full text opened on 2026-12-26 at Europe PMC (https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12705996/fullTextXML); its table "Overview of included studies" lists the 12 effect sizes one by one, with the study title, model, design, domain and sample size of each.

The seven pooled studies, from that table and the reference list:
- S_1, n = 708: the Schoenegger preprint arXiv 2505.09662 (reference 22), which is the earlier version of [[liu-2025-llm-incentivized-humans]]. Claude 3.5 Sonnet, interactive, quiz answers.
- S_2, n = 3,900 and 4,511: the arXiv version (2505.00036, reference 49) of [[chen-2026-persuasion-risks-framework]]. Claude 3.7 Sonnet, interactive, politics.
- S_3, n = 300 and 300: [[salvi-2025-conversational-persuasiveness-gpt4]] (reference 1). GPT-4, interactive, politics, one arm with personal data and one without.
- S_4, n = 348 and 386: Chu and Liu 2024, Journal of Communication (reference 23), on stories written by ChatGPT. No library note.
- S_5, n = 4,116: [[goldstein-2024-ai-generated-propaganda]] (reference 17). GPT-3, one message.
- S_6, n = 802 and 443: Karinshak and colleagues 2023 (reference 31), on pro-vaccination messages. No library note.
- S_7, n = 600 and 1,008: [[bai-2025-llm-messages-policy]] (reference 2). GPT-3 and GPT-3.5, one message, politics.

The twelve sample sizes add up to 17,422, the total in the abstract. The five studies with library notes supply 15,443 of them.

## Key findings
- Overall difference: g = 0.02, p = .530. No significant gap between models and humans. The full-text table gives g = 0.023 with a 95% interval of -0.048 to 0.093; with peer-reviewed studies only it gives 0.046 (-0.052 to 0.145).
- Heterogeneity was high: I-squared = 75.97%.
- No single moderator (model, conversation design, domain) was significant alone.
- Together those factors explained 81.93% of between-study variance, leaving residual I-squared of 35.51%.
- Egger's test flagged possible small-study effects (p = .018); trim-and-fill imputed no studies.

## Replication and critique
No correction listed (checked 2026-12-13). Seven studies is a thin base, and the moderator model is exploratory and likely overfitted with 12 estimates. The authors say so. The field moves fast: newer models may not be included. Five of the seven pooled studies have notes in this library (full-text table, opened 2026-12-26; listed under Method): the earlier version of [[liu-2025-llm-incentivized-humans]], the preprint version of [[chen-2026-persuasion-risks-framework]], [[salvi-2025-conversational-persuasiveness-gpt4]], [[goldstein-2024-ai-generated-propaganda]] and [[bai-2025-llm-messages-policy]]. Together they supply 15,443 of the 17,422 pooled participants. The pooled estimate is therefore not support separate from those five notes. A card or claim that cites this meta-analysis beside any of them counts the same participants twice. The pooled versions of two of them are older than the versions the notes describe: the Liu note follows arXiv version 4 and the Chen note the journal article, whose Study 1 sample (5,150) differs from the preprint's (5,198). Not in the pool is a 2026 preprint by Hackenburg and colleagues, [[hackenburg-2026-ai-out-persuades-experts]] (arXiv 2606.16475), posted six months after this paper came out. Its abstract reports four preregistered experiments, 6,923 people, in which AI systems out-persuaded expert humans, including professional canvassers and championship debaters; the note records which of its studies were formally registered. It is not peer reviewed. High heterogeneity means the average hides cases of model advantage, as in the Salvi study, and of none, as in the Bai study. Both are inside the pool, so they show its spread and are not outside checks on it.

## What it changes in the map
It is the best current summary for the claim under test: parity on average is supported; superiority is not. It converges with the older, broader [[huang-2023-ai-persuasion-meta-analysis]].

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[ai-persuasion]]`; claims: `[[llms-persuade-as-well-as-humans]]`; frontier: `[[frontier-generative-ai-and-synthetic-crowds]]`, `[[review]]`; synthesis: `[[unified-model]]`; other notes: `[[bai-2025-llm-messages-policy]]`, `[[hackenburg-2026-ai-out-persuades-experts]]`, `[[huang-2023-ai-persuasion-meta-analysis]]`, `[[liu-2025-llm-incentivized-humans]]`, `[[salvi-2025-conversational-persuasiveness-gpt4]]`.
