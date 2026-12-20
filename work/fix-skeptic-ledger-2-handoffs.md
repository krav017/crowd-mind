# Skeptic ledger batch 2, phase 8 steps 2 and 3: handoffs to other owners

Written by the skeptic, 2026-12-20. Record key in every changed or new claim: `skeptic_fix_p8` (a `pass_2` sub-block where the key already existed from the morning pass). Not a repo note.

## For the orchestrator

- 10 claims changed and 3 claims created in `ledger/claims/`. All 13 are `status: draft` with `reviewer_agent` empty. Lists at the end.
- No grade changed in an existing claim, so no downgrade row is owed in `ledger/changelog.md`.
- Three first gradings to log in `ledger/changelog.md`, dated 2026-12-20:
  - `consistent-minorities-convert-private-judgment`: new, contested. One meta-analysis reports the private-over-public pattern, for indirect measures only; the second source is the founding study of the tradition it pools and reports no such contrast; the two-process mechanism is disputed.
  - `two-systems-fast-and-slow`: new, contested. Support is a theory review and a popular book; a theoretical critique rejects the trait bundle; one large preregistered replication found no causal effect for one derived prediction; the slim two-type version is untested in the library.
  - `time-ordered-feed-leaves-affective-polarization-unchanged`: new, solid. The 2026-12-13 ruling in `frontier/frontier-feeds-and-polarization.md` is confirmed with a narrower sentence (it names the two experiments and says "no statistically significant change"). Open check: two errata to the Meta paper are unread; if either changes the affective polarization result the grade falls to contested.
- Solid rule re-applied where an evidence discussion changed. No list (`supporting`, `opposing`) changed in any existing claim; newly cited notes are in the body only, with the reason in each record.
  - `untrustworthy-source-volume-is-concentrated`: solid stands (deverna-2024 shares no author with the others; bergeron-boutin-2026 is large-preregistered).
  - `influencers-start-cascades`, `mass-social-media-induced-illness`, `us-elite-outparty-posts-draw-more-engagement`, `conformity-under-ambiguity-and-unanimity`, `crowds-follow-shared-identity-and-norms`, `institutional-herding-is-modest`: contested stands in each.
  - `identity-first-sorting-by-feeds` (hypothesis), `outrage-is-socially-reinforced-online` (contested), `algorithms-drive-polarization` (contested): wording or link only.
- `tools/wording_check.py` and `tools/tests/test_wording_check.py` are modified in the working tree by someone else, and 3 of its tests fail today (`test_cross_index_keeps_only_the_wanted_shingles`, `test_cross_mode_removes_quotes_and_breaks_runs_like_the_plain_mode`, `test_paths_scan_other_folders_against_every_source_text`). I did not touch `tools/`. I ran the checker offline on the 13 files (0 prose hits after rewording) and my own 7-token script against the abstracts and texts opened today (0 prose hits; number runs only).

## For the librarian

Countersign (two-key rule): the 13 claims listed at the end. Each `skeptic_fix_p8` record lists the notes and pages opened.

Library items. No new note is asked for (owner rule).

1. `guess-2023-feed-algorithms`. It carries one leg of a solid claim and is read from the abstract (W31). Two errata exist (10.1126/science.adu8261, 2024-12-05; 10.1126/science.aeh2575, 2026-03-19). On 2026-12-20 Crossref, PubMed (PMIDs 39637002, 41855352) and Europe PMC returned records with no text and science.org answered 403. If any route opens the errata or the full text, record what they change and the interval for affective polarization. This is the first downgrade trigger of `time-ordered-feed-leaves-affective-polarization-unchanged`.
2. `gauthier-2026-x-feed-algorithm`. The point estimates for affective polarization sit in Supplementary Table 2.16, not opened. The ledger line stops at the authors' description (precise nulls, both directions).
3. `brady-2026-redesigning-algorithms-norms`. The note records perceived partisan animosity and no measure of users' own feeling toward the parties; the main text is paywalled. If the paper has a thermometer outcome, it bears directly on the new solid claim.
4. `wood-1994-minority-influence-meta-analysis`. Read from the abstract. Two facts would settle the contested grade's first bullets: whether the 97 experiments include the 1969 blue-green study, and the pooled sizes for the three kinds of measure.
5. `chen-2023-youtube-subscriptions`. The full text (Results, Fig. 2 paragraph, re-opened today) also says 3.8% of participants (interval 0.0 to 7.7) made 80% of mainstream media channel views. The note does not hold it. It matters when the 1.7% and 0.6% figures are read as special to fringe channels. Optional.
6. `kim-2015-network-targeting-trial`. The PubMed abstract states the trial's aim as finding which targeting methods give the greatest cascades or spillovers. The note's Thesis frames it as a seeding question. Both are fair; the ledger line says it compares seeding rules by village-wide uptake and does not count who starts which chain.
7. Two notes for one DOI (10.1111/j.2044-8309.1990.tb00892.x): `abrams-1990-knowing-what-to-think` (draft) and `abrams-1990-self-categorization-influence` (verified). Already raised in `work/absence-triage-T3.md`; the conformity claim now names the duplicate in its search list.
8. "Cards that depend on it" lines now stale because a claim newly cites the note:
   - `untrustworthy-source-volume-is-concentrated`: dahlke-2026, altay-2026, chen-2023.
   - `mass-social-media-induced-illness`: arbuckle-2022.
   - `us-elite-outparty-posts-draw-more-engagement`: milli-2025.
   - `crowds-follow-shared-identity-and-norms`: paez-2015, pizarro-2022.
   - `institutional-herding-is-modest`: cipriani-2009.
   - `consistent-minorities-convert-private-judgment`: wood-1994, moscovici-1969, moscovici-1980, martin-2003, mlakar-2026.
   - `two-systems-fast-and-slow`: evans-2013, kahneman-2011, melnikoff-2018, bouwmeester-2017.
   - `time-ordered-feed-leaves-affective-polarization-unchanged`: guess-2023-feed-algorithms, gauthier-2026, piccardi-2025, stray-2026, brady-2026, bagchi-2024.
9. Outside finds named in the new claims, with no note (candidates only if the owner lifts the freeze): Martin 1995 (10.1002/ejsp.2420250402) and Martin 1998 (10.1006/jesp.1997.1339) afterimage replications; the four Trends in Cognitive Sciences comments on Melnikoff and Bargh; Rand 2016 (10.1177/0956797616654455); De Neys 2023 (10.1017/S0140525X2200142X).

List questions for the countersign:

- `time-ordered-feed-leaves-affective-polarization-unchanged`, `opposing`: piccardi-2025, stray-2026 (one line with Piccardi), brady-2026 and bagchi-2024. None finds that the switch changes affective polarization. They are listed as the strongest counter-evidence and critique, as moore-2023 is in the untrustworthy-source claim. If the librarian reads `opposing` more strictly, bagchi-2024 is the only one that bears on a supporting leg.
- `two-systems-fast-and-slow`, `supporting`: kahneman-2011 is the popular statement and a book that was not opened. It is listed so the claim's origin is on record; the grade does not rest on it.

## For the theorist (`frontier/`, `map/`, `mind/`, `synthesis/`)

Lines made stale by the three new claims. Corrected sentence for each, written from the claim files.

- `frontier/frontier-feeds-and-polarization.md:197`, last sentence. Current: "No ledger claim grades this narrow sentence; [[algorithms-drive-polarization]] (contested) is the broad claim." Replace with: "The ledger claim [[time-ordered-feed-leaves-affective-polarization-unchanged]] grades this narrow sentence solid, in the wording 'no statistically significant change' and for the two named experiments; [[algorithms-drive-polarization]] (contested) is the broad claim." The claim is `status: draft` until the librarian countersigns. The ruling sentence in the same paragraph says "left affective polarization with no detectable change"; the ledger wording is narrower because the Meta leg is read from an abstract that says only "not significantly".
- `frontier/review.md:654`, last sentence. Current: "no ledger claim grades this narrow one." Replace with: "[[time-ordered-feed-leaves-affective-polarization-unchanged]] grades the narrow one solid." Same heading note: "no detectable change" in the bold heading may stay, or become "no statistically significant change" to match the ledger.
- `map/5-judgment-uncertainty/heuristics-prospect/dual-process-thinking.md:50`. Current: "No ledger claim exists for it." Replace with: "The ledger claim is [[two-systems-fast-and-slow]], graded contested like this card."
- `map/2-social-influence/minority-influence/minority-influence-and-conversion.md`. The body has no ledger line. Suggested addition at the end of Evidence: "The ledger claim is [[consistent-minorities-convert-private-judgment]], graded contested: the private-over-public pattern rests on one meta-analysis and holds for indirect measures only."
- `synthesis/unified-model.md` and the final `mind/` pass (step 4): three more ledger claims are available. The switch-off null is the only solid statement about feeds and affective polarization; cite it with its scope (two US experiments, 7 weeks and 3 months, one outcome) and never as "ranking has no effect".

Twins of the step-2 fixes in `map/`, checked with `tools/twins.py`. All agree with the ledger text; no change asked:

- arbuckle-2022: `map/7-media-digital-crowds/online-collectives/social-media-induced-illness.md:70`.
- cipriani-2009: `map/6-markets/herding/institutional-herding.md:66`.
- kim-2015: `map/4-collective-dynamics/networks/network-degree-and-hubs.md:47`.
- abrams-1990: the two conformity cards.
- paez-2015: `social-identity-model-of-crowds.md:64` is scoped to conduct and holds.

## For the analyst (`cases/`, `applications/`)

No change asked. `cases/digital/tiktok-tics-2021.md` lines 67 and 73 agree with the ledger's arbuckle-2022 sentence.

## Not applied, and why

- arbuckle-2022 was not added to `supporting` in `mass-social-media-induced-illness`. It shows a distinct clinical picture and says nothing on spread through social media, the contested half.
- cipriani-2009 was not added to `supporting` in `institutional-herding-is-modest`. It replicates a laboratory result, not the fund-holdings studies; listing it would meet the count for solid in name only.
- altay-2026, dahlke-2026 and chen-2023 were not added to the lists of `untrustworthy-source-volume-is-concentrated`. The review summarises primary studies already listed; the 2024 wave is outside the years in the sentence and gives no user share; the YouTube study classes channels by type.
- `fake-news-exposure-is-concentrated.md:51` was left as it is. The triage marks it as holding for its own measure; the optional altay-2026 pointer would drop a verified claim to draft for no correction.
- The proposal sentences in the triage were not pasted. Each line was written from the note, after the abstract or full text was re-opened. Two differences from the proposals: the kim-2015 line does not say the trial "tests seeding rules, not cascades", because its abstract states cascades as the aim; and the shared-identity line does not say "one field programme", because the library also holds a meta-analysis from the same group and a fan survey.

## Sources re-opened on 2026-12-20

PubMed 25952354 (kim-2015). Crossref and the 131-page PDF for dahlke-2026. The 44-page PDF for altay-2026. PMC10468121 for chen-2023. OpenAlex abstracts for arbuckle-2022, milli-2025, abrams-1990, paez-2015, cipriani-2009, wood-1994, moscovici-1969, martin-2003, Martin 1995, guess-2023 and gauthier-2026. Crossref abstracts for evans-2013 and bouwmeester-2017. PubMed 29571664 (melnikoff-2018). The nature.com full text of gauthier-2026. Crossref, PubMed and Europe PMC records of the two errata to guess-2023 (no text served). None is flagged retracted.

## Files

Changed: influencers-start-cascades, untrustworthy-source-volume-is-concentrated, mass-social-media-induced-illness, us-elite-outparty-posts-draw-more-engagement, conformity-under-ambiguity-and-unanimity, crowds-follow-shared-identity-and-norms, institutional-herding-is-modest, identity-first-sorting-by-feeds, outrage-is-socially-reinforced-online, algorithms-drive-polarization.

New: consistent-minorities-convert-private-judgment, two-systems-fast-and-slow, time-ordered-feed-leaves-affective-polarization-unchanged.

Validator after `build_index.py`: 0 errors.
