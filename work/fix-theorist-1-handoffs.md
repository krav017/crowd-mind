# Theorist fix batch 1, phase 8 step 2: handoffs to other owners

Written by the theorist, 2026-12-20. Record key in every changed file: `theorist_fix_p8`. Not a repo note.

## For the orchestrator

- 24 files changed, all now `status: draft` with `reviewer_agent` empty: 8 in `frontier/`, 16 in `map/`. List at the end.
- No grade changed. No changelog row is owed.
- `frontier/review.md`, hypotheses table: three rows and the intro sentence now say `draft` for hypothesis-hostile-content-dose, hypothesis-model-ensembles-share-errors and hypothesis-synthetic-majority-perception. When the skeptic re-signs those files, the rows and the sentence must be set back ("all 24 are verified").
- Validator after the batch: 0 errors, 1373 warnings (verified files that link draft files, expected).

## For the skeptic (recheck) and second key

- `map/2-social-influence/group-decisions/group-polarization.md`. Grade kept at contested. The grade paragraph was rewritten because two of its sentences were false against the library ("one experiment from one team", "no modern preregistered replication"). It now cites three free-discussion experiments from three teams and points to both ledger claims. Please check the grade paragraph against [[unstructured-like-minded-talk-polarizes]].
- `map/4-collective-dynamics/networks/small-world-networks.md`. Triage T1 (X0088) called eckles-2024-long-ties field data. Its PubMed abstract (PMID 38649461, opened 2026-12-20) describes a mathematical analysis with simulations. The card sentence calls it a model. The only field experiment cited there is lee-2025, and it does not compare long ties with clustered ones.
- `frontier/frontier-feeds-and-polarization.md` and `frontier/review.md`, vote bullets (T2-1). I placed the 0.100 coefficient under the authors' road-distance correction, as the enikolopov-2020 note does (Key findings: Section 2, Table IX, column 1), and the weak first stage (effective F about 0.7) under the two corrected spherical distances. The triage draft put both in one clause.
- Extra twin fixes not in the triage lists, all inside theorist folders:
  - `frontier/review.md` section 3 Shown (ranking changes what people see) and `frontier/frontier-feeds-and-polarization.md` Shown item 1: bagchi-2024 caveat added to the untrustworthy-content comparison, as on the engagement-ranking card.
  - `map/7-media-digital-crowds/ai/synthetic-consensus.md`, Best counter-evidence: "left no trace" narrowed to attitudes, Dutta posting result added, source added (dutta-twins, related line).
  - `map/4-collective-dynamics/networks/simple-versus-complex-contagion.md`: also took the optional st-onge-2023 method caution (X0195, X0202) as a rival explanation, and "two experiments" became "three experiments".

## For the skeptic as ledger owner (copies outside my folders; triage already lists them)

Corrected sentences as written in the cards, for the ledger twins:

- `ledger/claims/retail-attention-herds-predict-poor-returns.md` (Boehmer line): "A re-run on 2016 to 2021 found the signal much weaker under the original method: past retail imbalance no longer predicted weekly returns of large-cap stocks, and the conclusions changed with the method used to flag retail trades ([[ardia-2025-revisiting-retail-order-imbalance]], Key findings; abstract only)."
- `ledger/claims/crowd-wisdom-needs-independence.md` (Becker 2017 line): "A later paper by the same first author marks a limit: when numeric answers are turned into yes-or-no votes, exchange tends to enlarge whichever side led at the start, so a group that begins wrong becomes more wrong even where its mean estimate improves ([[becker-2021-crowd-classification]]). That split rests on a reanalysis by one team, with vote thresholds set after the fact."
- `ledger/claims/preference-falsification-and-sudden-cascades.md` (Lohmann line): "A second rival is exit. Across East German counties in 1989 and 1990, protest rose with emigration up to a point and fell beyond it ([[pfaff-2003-exit-voice-dynamics]], abstract only; counties, not people)."
- `ledger/claims/troll-farms-shift-opinion.md`, line 111: see `work/dutta-twins.md`. The frontier lines now read "the nulls hold for attitudes and votes; for on-platform behaviour the library holds one uncontrolled before-and-after association".
- `ledger/claims/complex-contagion.md` cites one of wan-2025 and lee-2025 by grep count. Not opened by me. Worth a look that it carries both, since the card now does.

## For the analyst

- `cases/digital/ira-troll-farm-2016.md:186` (Rival 2) and `:161`: see `work/dutta-twins.md`. Frontier wording to match: users whom IRA accounts had retweeted, replied to and mentioned; tweets and candidate tags rose from the six months before first contact to the six months after; change tested within contacted users only; baseline of 8,023 users compared on calendar-span levels, 2009 to 2016 and 2014 to 2016; no attitude or vote measure; authors claim no cause and effect.
- `cases/digital/meta-election-studies-2020.md` already carries the bagchi-2024 dissent. No change needed.
- No case or application file repeats the other statements fixed here (grep for the Boehmer 10 basis points, "one event" at Mina, the Centola 2010 clustered-network result, the Becker 2017 gain).

## For the librarian (no new notes asked for; owner rule)

- "Cards that depend on it" lines that are now stale. The dutta-2021 note says no card cites it; `synthetic-consensus` now does. Newly cited by cards in this batch: ardia-2025 (retail-herding, noise-traders), bagchi-2024 (engagement-ranking), wan-2025 (small-world-networks, diffusion-of-innovations, simple-versus-complex-contagion), lee-2025 and st-onge-2023 (simple-versus-complex-contagion; lee-2025 also small-world-networks), eckles-2024 and centola-2010 (small-world-networks), hobolt-2023 and strandberg-2017 (group-polarization), ma-2013 (crowd-density-and-flow), becker-2021 (wisdom-of-crowds), pfaff-2003 (preference-falsification, critical-mass), ballot-2026 (conspiracy-belief), juul-2021 (narrative-economics), dezecache-2021 (collective-fear).
- enikolopov-2020 note, optional (from T2-1): the corrigendum's Table IX also prints a weak-instrument-robust interval and an OLS coefficient for the Putin-vote estimate; the note records neither. The frontier lines give no unit for the coefficient because the note gives none.
- Outside studies named in frontier files with no note, recorded only as finds, not support: Hasso, Müller, Pelster and Warkulat 2022 (doi 10.1016/j.frl.2021.102140; Crossref and OpenAlex serve no abstract); Tiwari, Bandaru and Ji 2026 (arXiv 2609.12101); Peng, Luo, Chen and Tang 2026 (arXiv 2609.33257); Aitchison and colleagues 2026 (arXiv 2606.29661); Jovancevic, Smith and Quayle 2026 (doi 10.1016/j.actpsy.2026.106811). Candidates for notes if the owner lifts the freeze.

## Files changed

frontier/: frontier-generative-ai-and-synthetic-crowds, review, frontier-feeds-and-polarization, frontier-collective-intelligence-and-forecasting, frontier-retail-investors-and-social-finance, hypothesis-model-ensembles-share-errors, hypothesis-synthetic-majority-perception, hypothesis-hostile-content-dose.

map/: synthetic-consensus, companion-bots, retail-herding, noise-traders, engagement-ranking, small-world-networks, diffusion-of-innovations, simple-versus-complex-contagion, group-polarization, crowd-density-and-flow, wisdom-of-crowds, preference-falsification, critical-mass, conspiracy-belief, narrative-economics, collective-fear.
