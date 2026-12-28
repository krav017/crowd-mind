---
id: ye-2021-inertia-trend-seeking
type: source-note
title: "Collective patterns of social diffusion are shaped by individual inertia and trend-seeking"
authors: ["Ye, Mengbin", "Zino, Lorenzo", "Mlakar, Zan", "Bolderdijk, Jan Willem", "Risselada, Hans", "Fennis, Bob M.", "Cao, Ming"]
year: 2021
venue: "Nature Communications, 12, 5698"
doi_or_url: 10.1038/s41467-021-25953-1
verified: true
verified_via: https://api.openalex.org/works/doi:10.1038/s41467-021-25953-1
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: groningen-social-diffusion
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-20
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Crossref and OpenAlex re-fetched: metadata match; no retraction flag."
    - "Full text opened at Europe PMC (PMC8481279): 180 enrolled, 148 played, 20 groups, 12 players with 2, 3 or 4 bots, 16 of 20 diffused, 15 explosive, 3 delayed, 99 players (67%), 36% and 31%, 24 rounds, and the 25% model threshold all found. No preregistration statement found."
librarian_fix_r6s:
  date: 2026-12-19
  agent: librarian
  answers: "sweep-r6-g1 finding F3-3 (outcomes by number of bots sit in a supplement the note had not opened)"
  opened:
    - "https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-021-25953-1/MediaObjects/41467_2021_25953_MOESM1_ESM.pdf (HTTP 200): Supplementary Information, 35 PDF pages. Read: Supplementary Note 1 (pp. 3-4) and Supplementary Table 1 (p. 32)."
    - "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8481279 (HTTP 200): full text of PMC8481279. Read: Results (experiment), Methods (participants, game, data cleaning)."
    - "https://api.crossref.org/works/10.1038/s41467-021-25953-1 (HTTP 200): no update notice."
  changes:
    - "Key findings: outcomes by number of committed bots added from Supplementary Table 1; the bullet that said the supplement was unopened is removed."
    - "Key findings: 'took over completely' corrected. The paper's count of 16 is diffusion among regular players at some point. Three two-bot groups held one stubborn human each; two of them went back to the old choice and one ended split."
    - "Method and critique: '8 to 10 humans per group' corrected. Groups had 8 to 10 recruits; 32 recruits dropped out and were replaced by bots that copy the majority; 5 to 10 humans played in each group."
    - "Method: four trials left out of model fitting, and the robustness check, added."
    - "Critique: 'no tipping rate per share' replaced by the per-level counts and their limits."
    - "status set to draft and reviewer_agent cleared."
  computed_by_note:
    - "6 of 7, 4 of 6 and 6 of 7 are tallies of the per-trial rows of Supplementary Table 1; the table prints no totals by number of bots."
    - "Humans who played per group (5 to 10) = regular plus missed-rounds plus stubborn columns of the same table; the column sums give 148 players and 32 dropouts, which match the text."
    - "3 of 7 two-bot groups ending on the alternative = 6 groups with diffusion minus the 3 groups with a stubborn player (trials 14, 16 and 18), read with Supplementary Note 1."
  not_confirmed:
    - "Which four trials were left out of model fitting: the table marks them in red, which the extracted text does not show."
    - "Supplementary Figure 2 (the per-trial curves) was not read by eye."
  wording_check: "Script check of the body and this block against the PMC full text, the supplement and the OpenAlex abstract: no shared run of 7 or more tokens."
review_r6sign:
  date: 2026-12-20
  agent: skeptic
  verdict: minor
  opened:
    - "https://api.crossref.org/works/10.1038/s41467-021-25953-1 (HTTP 200): title, seven authors, Nature Communications 12, 5698; no update notice."
    - "https://api.openalex.org/works/doi:10.1038/s41467-021-25953-1 (HTTP 200): W3197526462, not retracted."
    - "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8481279 (HTTP 200): Results (experiment), Methods (game, bots, reward, data cleaning, parametrisation)."
    - "https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-021-25953-1/MediaObjects/41467_2021_25953_MOESM1_ESM.pdf (HTTP 200): 35 pages, text layer on all; read Supplementary Note 1 (pp. 3-4) and Supplementary Table 1 (p. 32)."
  checked:
    - "Main text: 180 recruits, 8-10 per group, 32 dropouts, 148 played; 2, 3 or 4 bots (17, 25, 33%) for 12 seats; 16 of 20 full diffusion at some point; 15 explosive; 3 delayed; 99 players (67%) y <= 0.046; 36% and 31%; 4 trials removed, 119 regulars in 16 trials; robustness check with all 20 (Supplementary Fig. 4)."
    - "Supplementary Note 1: dropout bots copy the majority and pick the status quo on a tie; 32 dropouts; 3 stubborn players; 2 of 3 trials reversed, the third ended about 50-50."
    - "Supplementary Table 1 re-tallied by row: 2 bots 6 of 7, 3 bots 4 of 6, 4 bots 6 of 7; non-diffusion trials 1, 2 (3 bots), 12 (4 bots: 3 dropouts, 2 missed), 20 (2 bots: 10 regular, 0 dropout); stubborn in trials 14, 16, 18; humans per group 5 to 10; column sums 148 and 32. 3 of 7 two-bot groups ending on the alternative follows."
    - "Own words: 0 shared 7-token runs against PMC text, supplement and OpenAlex abstract. evidence_type, access and group (same value as mlakar-2026) right."
  fixed_in_place:
    - "Key findings, line 'A minority of \"explorers\" tried the alternative early' changed to 'Some players, whom the paper calls \"explorers\", tried the alternative early'. The paper classes 85 of 138 regular players (Results) and 74 of 119 (Methods, parametrisation) as explorers, a majority; the quantifier was false and is cut. Pre-dates the r6s fix."
    - "Replication and critique: 'should share its independence group' changed to 'shares its independence group'; mlakar-2026 frontmatter already carries groningen-social-diffusion."
librarian_countersign_l5: "2026-12-20, librarian: confirmed the skeptic's in-place fix against https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8481279 (HTTP 200): Results classes 85 explorers and 53 non-explorers among 138 regular players; Methods (parametrisation) classes 74 and 45 among the 119 in 16 trials; explorers are a majority, so 'Some players' is right and 'A minority' was wrong. No other change; status left verified."
---
## Thesis
Two habits of individuals shape how a convention flips. Inertia keeps people on their current choice and delays take-off. Trend-seeking makes people follow a visible shift, so the flip is explosive once it starts.

## Method
Online multi-round coordination game plus an agent-based model fitted to it. 180 people enrolled in 20 groups of 8 to 10 recruits; 148 played. Each game had 12 players: the recruits plus 2, 3 or 4 committed computer bots (17%, 25% or 33% of the 12). Players chose between two strategies and saw the share choosing each in the last round. A money reward was paid only on full consensus and shrank with time. Bots first helped set a status quo, then held the alternative every round. A game ran until consensus or 24 rounds. Record and abstract opened via OpenAlex; full text opened at Europe PMC (PMC8481279). No preregistration is mentioned in the text I read.

Added 2026-12-19 from the full text (PMC8481279 through NCBI efetch) and the Supplementary Information PDF:

- **Dropouts.** 32 of the 180 recruits never started the game. Each was replaced by a second kind of bot that copied the current majority and chose the old option on a tie (Supplementary Note 1, p. 3). So some of the 12 seats were neutral bots, not people. Between 5 and 10 humans played in each group (computed by this note from Supplementary Table 1, p. 32).
- **Model fitting.** Four of the 20 trials had too many irregular recruits and were left out when the model was fitted, leaving 119 regular participants in 16 trials. The authors report that fitting on all 20 trials gave similar results (Methods, Data cleaning and pre-processing).
- **What counts as diffusion.** The paper counts a trial as diffused when the regular players all chose the alternative at some round (Methods, same section; Supplementary Table 1, column "diff.").

## Key findings
- In 16 of 20 groups the regular players all moved to the alternative at some point. In 15 of those the switch was explosive (Results). This is not the same as the group ending on the alternative: see the bullet on stubborn players.
- Three groups showed a long delay before a rapid switch. Some groups never switched, including one shown with a 25% bot minority.
- 99 of 148 players (67%) almost never switched. Some players, whom the paper calls "explorers", tried the alternative early.
- Choosing a strategy in the previous round raised the chance of choosing it again by 36%. A trend in the rest of the group raised the chance of following it by 31%.
- **Outcomes by number of committed bots** (Supplementary Table 1, PDF p. 32; the table lists each trial, and the totals here are counted by this note). 2 bots of 12 (17%): diffusion in 6 of 7 groups. 3 bots (25%): 4 of 6. 4 bots (33%): 6 of 7. Total 16 of 20. The rate does not rise with the number of bots. With 6 or 7 groups per level, the data cannot separate the three levels.
- **The four groups without diffusion** (same table): two with 3 bots, one with 4 bots and one with 2 bots. The 4-bot group had three dropouts and two people who missed many rounds. The 2-bot group had ten humans and no dropout.
- **Stubborn players.** In 3 trials one human chose the old option in every round, even when all others had switched. All three were 2-bot groups (trials 14, 16 and 18 in the table). In two of them the rest of the group later switched back to the old option; in the third the game ended roughly half and half (Supplementary Note 1, p. 4). The table still codes all three as diffusion. So 3 of the 7 two-bot groups ended on the alternative (computed by this note).
- In the fitted model, diffusion is assured above a 25% committed share, and can still happen below it if enough people are trend-sensitive.

## Replication and critique
No retraction in OpenAlex. No replication or critique found. The human sample is small: 20 groups of 8 to 10 recruits, with 5 to 10 humans actually playing in each (Supplementary Table 1). The committed players were bots, not people, and dropouts were replaced by majority-copying bots. The paper was built to fit a model, not to estimate a threshold. Its supplement gives the outcome of every trial, but with 6 or 7 groups per bot level the rates per share (6 of 7, 4 of 6, 6 of 7) are too coarse to locate a tipping point, and three of the 2-bot successes did not last. It is from a lab unrelated to [[centola-2018-tipping-points]], used real money and a different game, and still saw committed minorities of 17% to 33% start a full switch among regular players in most groups. [[mlakar-2026-consistent-minorities-tipping]] comes from the same group and shares its independence group. Compare [[andreoni-2021-social-tipping]], where costly deviation blocked change.

## What it changes in the map
It is the first independent human experiment in which committed minorities overturn an established convention. It supports "a committed minority well under half can flip a convention" and shows that the flip is not guaranteed at 25%: 4 of 6 groups at that level. It also shows that one human who never moves can undo a switch that bots started.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[committed-minorities]]`, `[[critical-mass]]`, `[[synthetic-consensus]]`; claims: `[[committed-minorities-flip-conventions]]`; frontier: `[[frontier-generative-ai-and-synthetic-crowds]]`, `[[frontier-movements-and-mobilization]]`, `[[hypothesis-identity-tags-block-tipping]]`, `[[hypothesis-synthetic-majority-perception]]`, `[[review]]`; mind: `[[detect-synthetic-consensus]]`; synthesis: `[[unified-model]]`; other notes: `[[mlakar-2026-consistent-minorities-tipping]]`.

Committed minorities and tipping. Threshold models. Diffusion curves and take-off.
