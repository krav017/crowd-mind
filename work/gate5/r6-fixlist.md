---
id: r6-fixlist
type: note
title: Gate 5 round 6 fix list for the theorist
status: draft
author_agent: orchestrator
reviewer_agent:
last_checked: 2026-12-19
---

# Round 6 fix list (seed 20261222: 4 of 18 failed)

Line numbers are as of commit 825f1d8; find statements by their text. Each failed file carries a `redteam_r6` frontmatter block with the full finding. Read the block before editing. Notes named here are being extended by the librarian (`librarian_fix_r6`); write from the note as it then stands, and cite locations.

## A. Failed units

1. `frontier/review.md` (draft). Section 2, Unknown, last sentence of the bullet on attitude effects of feeds outside the United States: "Also unknown: behaviour (votes, violence)". The allcott-2024-deactivation-2020-election note records a test of turnout and Trump vote. State the scope; report the one test of votes; then list what stays untested, each with a `(searched: ...)` record: votes under a ranking change, votes outside the US, violence beyond survey measures. Keep it in step with the Behaviour bullet of `frontier/frontier-feeds-and-polarization.md` (about line 171), which the red-team already corrected.
   Also in review.md, from the block's `also_fix`:
   - Seven Shown items carry no contested label though their theme twins are graded contested or they cite no replication, meta-analysis or large preregistered study: section 1 (panic buying; tic wave), section 2 (the two YouTube panels), section 9 (warnings before deaths; accidents counted), section 10 (advice discount), section 12 (average exposure low). Label each, or move it to Suspected, to match its theme twin.
   - Section 4, finfluencers (about line 467): "without measuring followers" omits that Dim 2025 measures popularity as comments per article and finds authors above median popularity more often high-skill (15.4% against 9.7%; Table 4 Panel B, p. 3094). Wait for the dim-2025 note extension, then correct.
   - "What changed", item 6: "visible earlier answers hurt" is flatter than section 10. Match section 10.
   - Section 6 Unknown may name the Jovancevic 2026 near-test (see hypothesis-synthetic-majority-perception, Searched round-6 bullet) as an outside find, not support.
   - Section 12 (about line 626): "Most studies in the first pool are lab tasks" citing chan-2017. The note now says 69.2% of samples came from laboratory settings. Use that.
   - About line 469: "76,977 people" should be 76,977 participations by 42,357 people (same in `frontier/hypothesis-ai-persuasion-attention-cap.md` about line 116).
   - Lines about 386, 427, 625, 640: twins of items 2 to 4 below.

2. `frontier/hypothesis-tic-wave-recedes-with-restrictions.md` (draft). Jack 2023 publishes monthly rates: for girls aged 12 to 18 a peak in March 2021, then a decline, still above baseline in December 2021. The file says the turn month is unknown and that a fall beginning in the first half of 2021 would refute it. As posed (rise over the 12 months to 19 July 2021, then a turn at that date) it is already answered against. Power section: A1 says person-years are back-calculated, but Table 2 reports them; A2 assumes a mid-January 2022 peak. Restate or retire. If restated, keep only what is untested (for example the level after 2021, or a views-based claim), set the break date openly, and say the March 2021 peak was known when the new version was written. The claim "no population or clinic series of new cases after 2022 was found" still holds (the red-team re-ran the search).
   Twins: `frontier/review.md` about lines 427 and 640; `frontier/frontier-pandemic-collective-behaviour.md` about line 224.

3. `frontier/hypothesis-fresh-falsehood-discernment-gap.md` (draft). The Searched section says the Aslett Study 2 and 3 pair "shows false articles only, so it gives no discernment". Wrong: both studies hold pre-search ratings of true and false articles, for the same articles at two ages, in different readers, and the data are public. Correct the sentence, the tested-section bullet on Study 3, re-scope point 2 and "No direct test was found". Either make a reanalysis of those public ratings the first step of the test, or explain why it cannot serve. Recompute power if the design changes.
   Twins: `frontier/review.md` about line 625; `frontier/frontier-misinformation-and-correction.md` about lines 187 and 204.

4. `library/frontier-2020s/chen-2023-youtube-subscriptions.md` (librarian rewrites). Twins for the theorist: `frontier/review.md` about line 386, `frontier/frontier-feeds-and-polarization.md` about line 132, `frontier/frontier-movements-and-mobilization.md` about line 155. All three present the Yesilada and Lewandowsky review of 23 studies as counter-evidence to the two panels, but its 14 "implicating" studies include the earlier report of the Chen panel and its 2 "not implicating" include the preprint of hosseinmardi-2021. Two of the three also say many of its studies used automated accounts, which the review does not support. Rewrite from the corrected chen-2023 note.

## B. Other lines found by the round 6 red-team

5. `frontier/hypothesis-finfluencer-audience-ignores-accuracy.md` about lines 64 and 90, and `frontier/frontier-retail-investors-and-social-finance.md` about line 145 ("Popularity selects against skill"): same Dim 2025 omission as in item 1. The popularity result bears on the claim itself.
6. `frontier/frontier-feeds-and-polarization.md` about line 134: says yu-2024 is preregistered support; the engagement test was a registered open question (RQ1) and the registered supply hypothesis H1 was rejected. Match the note as corrected.
7. `frontier/hypothesis-run-chatter-follows-large-exits.md`: advisory, may mention Briola 2023 as an outside find.

## C. Sweep findings

Findings from the full-text sweep (`work/gate5/sweep-r6-g1.md` to `-g4.md`) are appended to this list by the orchestrator as they arrive.

## D. Twins reported by the librarian after the note fixes (2026-12-19)

8. `ledger/claims/identity-first-sorting-by-feeds.md` about line 20: "Identity came first and the feed followed." The chen-2023 paper disclaims causal direction (Discussion, limitation 2). Skeptic rewords; librarian countersigns.
9. `ledger/claims/moral-outgroup-content-spreads-further.md` about line 51 and `ledger/claims/us-elite-outparty-posts-draw-more-engagement.md` about line 30: lean on "preregistered" for yu-2024; the engagement test was a registered open question. Skeptic rewords; librarian countersigns.
10. `map/7-media-digital-crowds/misinformation/misinformation-spread.md` about line 47: shares a 7-token run with the Allen 2020 abstract ("0.15% of Americans' daily media diet"). Theorist rewords.
11. `map/7-media-digital-crowds/attention-ranking/engagement-ranking.md`: cites hosseinmardi-2021; check against the note as extended.

### C1. Sweep g1 (`work/gate5/sweep-r6-g1.md`), received 2026-12-19

Material findings in three of four files; the report gives the file line, the full-text location, the librarian fix and the theorist fix for each. Summary:
- hypothesis-ai-persuasion-attention-cap: F1-1 (Velez: exposure is not the only cut; complier estimate), F1-2 (Rauchfleisch: 98% of the unlabelled arm knew it was an AI), F1-3 (Chen and Kalla 2026 logged uptake of an offered AI chat on Meta; Searched statement wrong), F1-4 (Shen 2025 has a free-choice arm; design described wrongly), F1-5 (Skurka appendix: selection rate).
- hypothesis-ai-persuasion-edge-fades: clean; optional additions E2-1.
- hypothesis-synthetic-majority-perception: F3-1 (Lewandowsky 2019 used ten fictitious identities and measured perceived share out of 100 readers; about 16 points), F3-2 (as F1-2), F3-3 (Ye 2021 Supplementary Table 1).
- hypothesis-model-ensembles-share-errors: F4-1 (Schoenegger: median rule; one community forecast; no factor of 77), F4-2 (ForecastBench: pooled medians on both sides; individual forecasts public), F4-3 (Abels and Lenaerts 2025: equal-size human and model groups, error agreement and pooling reported), F4-4 (Douven: clean set is 94 questions).
- Twins named in the report: `frontier/review.md`, `frontier/frontier-generative-ai-and-synthetic-crowds.md`, `frontier/frontier-misinformation-and-correction.md`, `frontier/frontier-collective-intelligence-and-forecasting.md`, `frontier/hypothesis-identity-tags-block-tipping.md` (Ye supplement; power assumption A1), `map/7-media-digital-crowds/ai/synthetic-consensus.md`, `ledger/claims/committed-minorities-flip-conventions.md` (skeptic).

### C2. Sweep g2 (`work/gate5/sweep-r6-g2.md`), received 2026-12-19

All four files have findings; none is fatal. The report gives file lines, full-text locations and fixes. Summary:
- hypothesis-stockpiling-follows-announcements: 1.1 (O'Connell: UK staples peaked 14 March 2020, before the 16 March guidance; onset end of February), 1.2 (Keane and Neal: panic led domestic announcements in the UK and late-acting countries; effect sizes exist; the index also counts school closures and gathering bans), 1.3 (Bentall shares by country), 1.4 (Prentice 2020 missing from Searched).
- hypothesis-warning-to-stop-interval: 2.1 (two of the cited databases hold non-fatal incidents; one is public; "Time" field meaning), 2.2 (Duisburg: the stop came first and was breached; the delay measure is undefined for a breached stop; expert's point of no return about 16:31).
- hypothesis-staff-guidance-cuts-delay: 3.1 (van der Wal codes in-person staff and live announcements separately; the staff result is not significant on the timed measure), 3.2 (Forssberg drill counts).
- hypothesis-oscillation-onset-warning: 4.1 (Gerlach dates wave onset 7 to 19 minutes before the pile; "shows no lead" is wrong; east-entry waves without a fatal pile).
- Twins named: `frontier/frontier-pandemic-collective-behaviour.md` (about lines 191, 200), `frontier/review.md` (about lines 376, 386, 586, 588), `frontier/frontier-crowd-safety-and-dynamics.md` (about lines 109, 118). The love-parade case already has the right times; the hypothesis files must match it.
- Counts taken from the Feliciani Zenodo file are one skeptic's own count: not to be written into any file until recounted.

## E. Twins reported by skeptic E after signing the six round-6 notes (2026-12-19)

12. `frontier/frontier-misinformation-and-correction.md` about line 184: "Neither note gives a share figure". The chen-2023 note now gives 15.4% and 6.1% of participants watching, and 1.7% and 0.6% of participants supplying 80% of watch time.
13. `frontier/frontier-movements-and-mobilization.md` about line 168: says the Parler result rests on "a panel shared with" hosseinmardi-2021. The notes record the same supplier and research group, not the same panel or months. Say that.
14. `frontier/frontier-pandemic-collective-behaviour.md` about line 236 and `frontier/review.md` about line 661: repeat the tic hypothesis as posed; follow item 2.

## F. Assignment plan for the theorist passes (orchestrator, 2026-12-19)

Theme files and hypothesis files are fixed first, by topic cluster. `frontier/review.md` is edited by ONE final pass only (T-R), which mirrors the corrected theme and hypothesis files; no cluster pass edits review.md. Each pass waits until the notes it needs are skeptic-signed.

- T-A, pandemic and misinformation: hypothesis-tic-wave-recedes-with-restrictions (item 2), hypothesis-fresh-falsehood-discernment-gap (item 3), hypothesis-stockpiling-follows-announcements (C2 1.1 to 1.4); twins in frontier-pandemic-collective-behaviour and frontier-misinformation-and-correction (items 12, 14; C2 twins); misinformation-spread card (item 10). Notes: jack-2023, aslett-2023 (signed); oconnell-2021, keane-2021, bentall-2021 (librarian L3).
- T-B, AI and collective intelligence: hypothesis-ai-persuasion-attention-cap, hypothesis-synthetic-majority-perception, hypothesis-model-ensembles-share-errors, hypothesis-ai-persuasion-edge-fades (optional E2-1), hypothesis-identity-tags-block-tipping (Ye supplement, power assumption A1); twins in frontier-generative-ai-and-synthetic-crowds and frontier-collective-intelligence-and-forecasting; synthetic-consensus card. Notes: librarian L1 (eight notes, skeptic F signing) and L2 (schoenegger, karger, douven, Abels).
- T-C, crowd safety: hypothesis-warning-to-stop-interval, hypothesis-staff-guidance-cuts-delay, hypothesis-oscillation-onset-warning; twins in frontier-crowd-safety-and-dynamics. Notes: librarian L3 (van-der-wal, forssberg, yang, feliciani, edelmann, gerlach).
- T-D, feeds, movements, finance: items 4 (chen twins in the feeds and movements themes), 5 (finfluencer and the retail theme; dim-2025 from L2), 6 (yu line), 7, 11, 13; findings of sweeps g3 and g4.
- T-R, review.md: item 1 and every review.md twin named in items 2 to 14 and in the sweep reports; then a line-by-line mirror check of each review.md section against its theme file.
- Skeptic (ledger; librarian countersigns): items 8 and 9; committed-minorities-flip-conventions (Ye: outcome per share now read; three of seven two-bot groups ended on the alternative); ai-dialogue-reduces-conspiracy-belief (Boissin label was "expert"; Ballot exclusions).

### C3. Sweep g3 (`work/gate5/sweep-r6-g3.md`), received 2026-12-19

Five of seven files have material findings; none is fatal. Summary (details, lines and locations in the report):
- hypothesis-hostility-edge-from-ranking: minor only (F1-1 Nextdoor viewed-toxicity result; F1-2 Prosocial Ranking Challenge split preregistered and pending; F1-3 Falkenberg engagement definition and its ranking confound; F1-4 optional).
- hypothesis-network-level-feed-effects: F2-1 (Enríquez 2024 saturation design and Oswald 2025 whole-community treatment are nearer than the find the file names), F2-2 (7 days of treatment in a 10-day study).
- hypothesis-protest-news-not-calls: minor only (F3-1 classifier benchmark below precondition b; F3-2 article count; F3-3 optional).
- hypothesis-police-force-next-week-turnout: F4-1 (Gezi: backlash under chemical agents, decline under arrests; cited for one side only), F4-2 (force-event pool about 388 to 698; Portland description).
- hypothesis-science-trust-fall-is-partisan: F5-1 (Ireland 2026 Table S22: seven country-level moderators including 2018 polarisation, unresolved on the gap outcome).
- hypothesis-identity-tags-block-tipping: F6-1 (Mlakar 2026 tested 25% in groups of 12: 37 of 56 and 28 of 56 sessions; preregistered outcome 30 and 22 of 56; power assumption A1 must drop from 0.8; the sweep's own simulation gives joint power about 0.52, to be recomputed by the theorist), F6-2 (Centola 2018: 194 subjects, 10 groups of 20 to 30, five trials).
- hypothesis-run-chatter-follows-large-exits: F7-1 (Terra wallet onset published to the hour; public replication package), F7-2 (BIS bulletin: on-chain bitcoin balances, not app use, not the stressed token), F7-3 (staff report threshold is $1 in the April 2024 revision; daily data), F7-4 (Xiang 2026: 15-minute holder-class timing; small holders first in one of two episodes).
- Twins named: `frontier/frontier-feeds-and-polarization.md` (about line 165), `frontier/review.md` (about lines 425, 480, 571), `frontier/frontier-pandemic-collective-behaviour.md` (about lines 206, 222, 232), `frontier/frontier-movements-and-mobilization.md` (about line 171), `frontier/frontier-retail-investors-and-social-finance.md` (about line 168); cards `committed-minorities` (about lines 58, 66, 86) and `minority-influence-and-conversion` (about lines 43, 77); ledger claim `committed-minorities-flip-conventions` (about lines 63, 75; skeptic); cases `gezi-park-2013` and `crypto-cycle-2021` (analyst).
- Cluster assignment: files 1, 2 to T-D; 3, 4 to T-D; 5 to T-A; 6 to T-B; 7 to T-D. A fifth pass, T-E (movements and finance: files 3, 4, 7 plus the movements and retail themes), is split off T-D to keep each pass small.

### C4. Sweep g4 (`work/gate5/sweep-r6-g4.md`), received 2026-12-20

All four files have findings; none fatal. Material: F1-1, F1-2 (kontalexi-2026 used the Simoiu 2019 data, so six lines of evidence not seven; the Simoiu experiment has three binary event-forecast domains where a shown running median scored slightly above control; the Simoiu data are public), F2-1, F2-2 (Becker 2021's mean-vs-vote split is a reanalysis of three datasets from three teams with after-the-fact thresholds and no no-exchange control; Gürçay chat data behaved like the no-chat sets), F3-1 (Dim popularity, item 5), F4-1, F4-2 (Dim splits skill by tenure: 8.4% against 20.2%; Dim Table 1 implies a design value near 0.3%, below the 0.40% floor). Minor: F3-2 (Cookson 2022 bullish tags followed by lower 5-day returns; power sign). Librarian L5 extends existing notes only. Theorist: files 1 and 2 to T-B2, files 3 and 4 to T-E. Twins: collective-intelligence theme lines 111, 112, 132; review.md 600; retail theme 147; wisdom-of-crowds card 39. Analyst: gamestop-2021 line 45 (Desiderio locator, minor).
