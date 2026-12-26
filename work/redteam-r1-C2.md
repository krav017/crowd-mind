# Red-team round 1, part C2: 14 model cards

- Date: 2026-12-26. Agent: skeptic. No repo file edited except this one. No git command run.
- Units: 14. Pass: 1. Minor: 5. Fail: 8. **Fail rate: 8 of 14 (57.1%).**
- Four of the eight fails are clear: liquidity-cascades, ai-persuasion, fandoms, sport-crowds. Four are judgement calls and are marked: minsky-kindleberger-anatomy, noise-traders, affective-polarization, policing-legitimacy. **Without the judgement calls: 4 of 14 (28.6%).**
- Fails by class (primary class): W50 later or contrary item held in the library and missing from the card 3 (minsky-kindleberger-anatomy, liquidity-cascades, affective-polarization); W48 absence or "not shown" line that a held note answers 3 (noise-traders, policing-legitimacy, sport-crowds); both W48 and W50 2 (ai-persuasion, fandoms). W49 twin drift is part of three: ai-persuasion (the ledger claim carries the item, the card does not), affective-polarization (the piccardi line), and the fandoms and sport-crowds pair (same wrong line about display outside sport).
- Two of the five minors are judgement calls that a stricter reading would fail: structural-virality and riot-escalation. With those two the count would be 10 of 14.
- All 14 audited. Every card was read in full. All 114 citations in the `sources` lists were opened as library notes (all `verified: true`), plus 2 notes linked only in a body and about 25 held notes that no C2 card cites. About 38 abstracts were re-opened today (OpenAlex by DOI, Crossref for six records, arXiv export API for two). No full text was opened by me.

## How the rules were applied

- **Fail or minor for a held item the card omits (W50) and for absence lines (W48).** Fail when the omitted held item, or the held answer to an absence line, bears on a sentence under Evidence, Best counter-evidence or Boundary conditions, on the grade paragraph, or on a key study of the card. Minor when it bears only on Real example or a side source, when the omitted item supports the card and changes no sentence, or when the card's own scope line puts the item outside the card.
- **Judgement call (JC).** Marked when no card sentence is literally false as worded (the item is a contrary or later study that the card should carry), or when the held item answers the absence line only in part. The gate can be computed with and without these.
- **Grade.** All 14 cards are graded `contested`. Counted in independent units, none reaches `solid`, and none should be `dead` or `hypothesis`. No grade change is proposed.
- **Typed sources the grade could lean on, confirmed from the notes.** `meta-analysis`: holbling-2025, huang-2023, banas-2010, lu-2023, simchon-2026 (cambridge-inoculation), kwon-2022, tukachinsky-2020, holliday-2025 (westwood-lab), amsalem-2020, vanzomeren-2008, mazerolle-2013. `large-preregistered`: bai-2025, hackenburg-2024, hackenburg-2026 (a preprint; its Study 4 and its follow-up were not formally registered, which the card says), roozenbeek-2022 and maertens-2025 (both cambridge-inoculation, one unit), piccardi-2025, allcott-2024. `replication`: ardia-2025 (rerun of Boehmer by another team), sigelman-1986 (a failed conceptual replication; does not count toward solid), asimovic-2023 (same lab as the original, one unit), ma-2013 (filed as a conceptual replication by the skeptic; the paper does not call itself one). No card grade leans on a mistyped source.
- **Wording (W54).** `tools/wording_check.py --offline --cross` over the 14 files: 2 prose hits, 4 exempt runs, 0 long quotes. `panic-myth.md` line 75 is the name of the Station nightclub fire (8 tokens, a proper name). `policing-legitimacy.md` line 58, "did not find a significant effect on" (7 tokens), is a stock phrase matched to a note the card does not link. Neither is a copied run.
- **Known open item, not counted.** 11 cited notes read `status: draft` with `verified: true`: garber-2000, goel-2016, greenwood-2022, gu-2025, hackenburg-2024, hackenburg-2025-levers, hackenburg-2026, helbing-2007, holliday-2025, kelley-2013, kirilenko-2017. Two uncited held notes used below are also draft: gric-2023, gauthier-2026.
- **Other checks, all 14.** Every source in every `sources` list is `verified: true`. Every grade label beside a link equals the linked file's grade. No broken link. No buy or sell instruction.

## Table

| # | card | verdict | class | JC | finding |
|---|---|---|---|---|---|
| 1 | `map/6-markets/mania-anatomy/minsky-kindleberger-anatomy.md` | **fail** | W50 | yes | Counter-evidence gives Fama's "nobody has shown that large price declines are predictable" flat. The held direct test, greenwood-2019-bubbles-for-fama, is missing. |
| 2 | `map/6-markets/microstructure/liquidity-cascades.md` | **fail** | W50 (W48 secondary) | no | The single-seller account of 6 May 2010 is given three times as settled. menkveld-2019 and the joint staff report, both held and named in the cited kirilenko note, are missing. |
| 3 | `map/6-markets/sentiment/noise-traders.md` | **fail** | W48 | yes | "The library holds no replication or meta-analysis of the model": gric-2023 (meta-analysis, 30 studies) is held, and the card itself cites a source typed `replication`. |
| 4 | `map/7-media-digital-crowds/ai/ai-persuasion.md` | **fail** | W48, W49, W50 | no | "None with a human persuader arm" points to a ledger search that now records one (chen-2026, Study 1). The field-attention data in chen-2026 and velez-2026 are missing; the limit is given only as a commentary "with no new data". |
| 5 | `map/7-media-digital-crowds/misinformation/prebunking.md` | minor | number scope | no | d = 0.416 and d = 0.010 are study 1's figures; the card gives them as if for both studies. |
| 6 | `map/7-media-digital-crowds/online-collectives/fandoms.md` | **fail** | W48, W50 | no | "Untested in fandoms" and "The samples were not fans": newson-2018 (465 football fans, fusion) is held. "Did not appear for political yard signs": the cited cialdini note holds a second political test that went the other way. |
| 7 | `map/7-media-digital-crowds/polarization/affective-polarization.md` | **fail** | W50, W49 | yes | "Content can move it" rests on piccardi-2025 alone. Held and missing: stray-2026 (follow-up, overlapping team), gauthier-2026 (independent 7-week feed test, null), guess-2023, marks-2025. |
| 8 | `map/7-media-digital-crowds/virality/structural-virality.md` | minor | W50-adjacent | yes | Real example ends on "false checked stories reached more people"; drolsbach-2023, which its note calls the clearest direct counter-result to that study, is not mentioned. |
| 9 | `map/8-movements-physical-crowds/crowd-physics/crowd-density-and-flow.md` | minor | W44 | no | "Luggage" is in no cited note. The counterflow sentence has no source. |
| 10 | `map/8-movements-physical-crowds/emergencies/panic-myth.md` | pass | | | All numbers and designs match the notes and three re-opened abstracts. The absence line was tried and holds. |
| 11 | `map/8-movements-physical-crowds/mobilization/collective-action-framing.md` | minor | W50-adjacent | no | The larger repeat of the 2008 synthesis, agostini-2021, is held and named in the cited note; the card omits it. It supports the card. |
| 12 | `map/8-movements-physical-crowds/riots/policing-legitimacy.md` | **fail** | W48 | yes | "The crowd extension has no independent test": three held notes name this card as a related test (castro-2022, steinert-threlkeld-2021, siddiqui-2025), one with a survey arm on perceived police abuse. A later same-network study (stott-2025) is also missing. |
| 13 | `map/8-movements-physical-crowds/riots/riot-escalation.md` | minor | W50-adjacent | yes | Four held notes say they bear on this card (one "against simple readings" of it). The card's scope line (inside one event) keeps its sentences true, but it gives no pointer to them. |
| 14 | `map/8-movements-physical-crowds/ritual-crowds/sport-crowds.md` | **fail** | W48, W49 | no | "Display after wins is shown in sport. It is not shown elsewhere." The cited cialdini note records a political field study where it was shown. Twin of the fandoms line. |

## Failed units

### 1. minsky-kindleberger-anatomy: fail (W50), judgement call

- Card, Best counter-evidence, line 58: "[[fama-2014-two-pillars]]: nobody has shown that large price declines are predictable."
- Evidence: `library/bench/greenwood-2019-bubbles-for-fama.md` (verified). It tests Fama's statement directly: sharp industry run-ups do not predict low average returns, but the probability of a crash is substantially higher after them. The notes for fama-2014 and goetzmann-2015, both cited by the card, name it in their Replication sections. The card has no mention of greenwood-2019. The greenwood-2019 note also records a 2026 working paper (Goetzmann, Manninen and Tyler, NBER w34903, no note) that reports booms do not reliably predict crashes.
- Why a judgement call: the omitted item answers the counter-evidence, so the card is more cautious without it. The Fama sentence is still stated as a present fact.
- Correction: "[[fama-2014-two-pillars]]: Fama's position in 2014 was that nobody had shown large price declines to be predictable. A held test, [[greenwood-2019-bubbles-for-fama]], agrees that average returns after sharp industry run-ups are not low but finds a substantially higher chance of a crash. A 2026 working paper recorded in that note (no source note yet) reports that booms do not reliably predict crashes. The question is open." Add greenwood-2019-bubbles-for-fama to `sources`.
- Secondary, minor: line 42, "A price boom paid for with cash can fall without a banking crisis", has no source in the eight notes. Mark it as an inference.
- Checked and holding: 14 countries 1870 to 2008; 40% against roughly 7% within three years; about 10% of booms followed by a crash (abstracts re-opened on OpenAlex). "No source in the library tests the sequence itself": grep of the library for Minsky and Kindleberger finds no such test.

### 2. liquidity-cascades: fail (W50; W48 secondary), clear

- Card, Evidence, line 50: "The crash followed the rapid execution of one large automated selling program." Rival explanations, line 64: "The 2010 event began with a single selling program."
- Evidence: the cited note `library/bench/kirilenko-2017-flash-crash.md` itself records that a different reading exists. `library/bench/menkveld-2019-flash-crash-fragmented.md` (verified; its "Cards that depend on it" names Liquidity cascades) gives suggestive evidence that arbitrage between venues broke down, so the seller drew on one venue's liquidity. `cftc-sec-2010-flash-crash-findings` has high-frequency traders selling about 2,000 contracts between 2:41 and 2:44 and cross-market firms withdrawing. `cftc-2015-sarao-spoofing-complaint` is a third account. `cases/markets/flash-crash-2010.md` uses all three and calls who moved first contested. The card cites none of them.
- Correction, add to the kirilenko bullet: "This single-seller account is contested. [[menkveld-2019-flash-crash-fragmented]] gives suggestive evidence that arbitrage between venues broke down, so the large seller drew on one venue's liquidity only; the joint staff report [[cftc-sec-2010-flash-crash-findings]] has high-frequency traders selling to cut inventory. See the case flash-crash-2010." Reword line 64 to "On the first official account, the 2010 event began ...". Add both slugs to `sources`.
- Secondary (JC, W48), line 59: "Direct evidence that margin increases cause sales in real crises is not in this library." `library/frontier-2020s/house-financial-services-2022-game-stopped.md` records a clearing deposit demand of about $3.7 billion on 28 January 2021 that led a broker to restrict buying, and says the mechanism matches the margin loop in brunnermeier-2009; it lists Liquidity cascades as dependent. Narrow the line: "Direct evidence that margin increases force sales by leveraged holders in a crisis is not in this library. The nearest held case is a collateral demand that forced a broker to restrict buying in January 2021 ([[house-financial-services-2022-game-stopped]])."
- Checked and holding: the note in the card that the two Brunnermeier and Pedersen papers are one voice; the kirilenko abstract (re-opened).

### 3. noise-traders: fail (W48), judgement call

- Card, line 73: "The library holds no replication or meta-analysis of the model."
- Evidence: `library/frontier-2020s/gric-2023-sentiment-meta-analysis.md` (verified; evidence_type meta-analysis; 30 studies, 1,311 estimates; after correction for publication bias a negative effect of sentiment on later returns, stronger for individual investors). The card's own source ardia-2025 is typed `replication` (of Boehmer 2021).
- Why a judgement call: read narrowly, "of the model" means the DeLong risk mechanism, which neither item tests. Read as a reader will, the line says the library has no pooled or repeated evidence on this card's subject, which is false.
- Correction: "The library holds one meta-analysis of the model's main prediction, [[gric-2023-sentiment-meta-analysis]] (30 studies; a negative effect of sentiment on later returns after bias correction, stronger for individual investors), and one replication of a retail-flow result ([[ardia-2025-revisiting-retail-order-imbalance]], as already cited). Neither tests the model's risk mechanism." Add gric-2023 to `sources`.
- Secondary, line 80: "Mechanism step 7 is a model result with no data test in the library." The held retail-loss results in the card's own sources (barber-2009: 4.4 points; barber-2024) bear against noise traders earning more. Soften to "no direct data test; the held retail-loss results point against it".
- Checked and holding: 4.4 points, -14.8%, 6.6%, 10 basis points; lee-1991 and tetlock-2007 abstracts re-opened.

### 4. ai-persuasion: fail (W48, W49, W50), clear

- Card, Boundary conditions, line 200: other library notes re-measure AI chats later, "none with a human persuader arm; the ledger claim lists them (searched: that claim, Why this grade, whose search of 2026-12-19 ...)".
- Evidence: `ledger/claims/llms-persuade-as-well-as-humans.md` as it stands dates its search 2026-12-20 and records two delayed model-against-human measures. The second is the preregistered five-week re-measure in Study 1 of `library/frontier-2020s/chen-2026-persuasion-risks-framework.md` (verified): chat 0.363 falling to 0.206, a teacher's recorded video 0.349 falling to 0.196, differences not significant (p = 0.601 and 0.758). The card never mentions chen-2026. Record re-opened today at Crossref (two experiments, N = 10,417).
- Card, Best counter-evidence, line 217: the attention limit is given through simon-2023, "a commentary with no new data". Line 202: "In the field, people must first choose to pay attention."
- Evidence: data on exactly this point are held. chen-2026 field arms: 8,253 users saw a paid advert, 102 conversations reached one statement and 73 reached two (about 0.9% to 1.2%). `library/frontier-2020s/velez-2026-stealth-ai-persuasion.md` (verified, preprint): eight weeks of undisclosed nudging moved attitudes 0.034 SD against 0.36 SD for one open chat; the note calls itself the field counterpart to the two Hackenburg lab notes this card cites.
- Corrections: (a) line 200: "Other library notes re-measure AI chats weeks or months later. One has a human-made comparison: Study 1 of [[chen-2026-persuasion-risks-framework]], preregistered, where a chat and a teacher's video stood at 0.206 and 0.196 scale points five weeks later, with no detectable difference. The human side is a recorded video, not a live persuader. The rest have no human arm (ledger claim, search of 2026-12-20)." (b) add under Best counter-evidence: "Field data now back the attention limit. In [[chen-2026-persuasion-risks-framework]], 8,253 users saw a paid advert for the chat and about 1% held a conversation that reached one statement. In [[velez-2026-stealth-ai-persuasion]] (preprint), eight weeks of undisclosed nudging moved attitudes 0.034 SD, against 0.36 SD for one open chat." Add both slugs to `sources`.
- Secondary: line 203, "personal tailoring add little". The hackenburg-2024 note calls the tailoring question contested and points to held notes that find matching gains (matz-2024, simchon-2024). Line 218 already limits the null to one test; line 203 should say "in one large test".
- Twins: the same "none with a human arm" wording should be searched for in `frontier/` and in the ledger claim's dependants.
- Checked and holding: 7 studies, 17,422 people, g = 0.02; 64.4% and N = 900 (Crossref shows a 2026 correction notice, already in the note); 4.83 against 6.20, P = 0.226, n = 8,587; three preregistered studies, N = 4,829. "Face-to-face talk is untested": no held note answers it.

### 6. fandoms: fail (W48, W50), clear

- Card, Mechanism, line 37: fusion "is untested in fandoms". Evidence, line 50: "The samples were not fans".
- Evidence: `library/bench/newson-2018-football-warriors.md` (verified): a survey of 465 Brazilian football fans; fusion with the fan group together with perceived standing threat from rivals went with reported violence. The sport-crowds card and the claim crowds-follow-shared-identity-and-norms already cite it.
- Card, Boundary conditions, line 41: "It did not appear for political yard signs." Best counter-evidence, line 53: "A conceptual replication outside sport failed."
- Evidence: `library/bench/cialdini-1976-basking-reflected-glory.md`, Replication and critique: "A second political test went the other way" (Boen and colleagues 2002, doi 10.1207/s15324834basp2403_3). Abstract re-opened today on OpenAlex: houses in Flanders with posters (N = 482) or lawn signs (N = 180); the better the party's result, the more houses kept the display. The note's own summary: outside evidence is mixed.
- Corrections: line 37: "Fusion has been measured in football fans: in a survey of 465 Brazilian fans, fusion with the fan group together with perceived threat from rivals went with self-reported violence ([[newson-2018-football-warriors]]). Cross-sectional and self-reported. Untested outside sport." Line 50: drop "The samples were not fans" for the Swann samples only, and add the Newson sentence. Lines 41 and 53: "Political tests disagree. Supporters of winning candidates did not keep yard signs up longer in one US test ([[sigelman-1986-birg-replication]]). A field study in Flanders, recorded in the note for [[cialdini-1976-basking-reflected-glory]], found posters and lawn signs stayed up more the better the party had done; it has no source note yet." Add newson-2018 to `sources`.
- Secondary: the swann-2009 note holds varmann-2023-fusion-meta (the edge of fusion over identification may be confined to published studies) and klein-2024; the card cites Swann without either. Add one clause.
- Request to the librarian: source notes for Boen 2002 and for Lee, Lee and Kang 2023 (doi 10.1080/24704067.2023.2246137; abstract re-opened: 52 studies, 43,608 participants, r = .47 and .49). With the second, lines 57 ("one meta-analysis") and "the pools are small" need revisiting.

### 7. affective-polarization: fail (W50, W49), judgement call

- Card, Evidence, line 120: "Content can move it. A preregistered 10-day field experiment on X with 1,256 people ... a little over 2 points". Best counter-evidence, line 126, "Platforms as cause", lists deactivation trials only.
- Evidence, all held and verified, none mentioned in the card:
  - `stray-2026-prosocial-ranking-challenge`: a later, months-long study from an overlapping team; 9,386 people on three platforms; pooled 0.03 SD; a 1.5-point drop in the thermometer gap. Not independent of piccardi-2025.
  - `gauthier-2026-x-feed-algorithm`: named in the piccardi note's critique section; ranked against chronological feed on X for 7 weeks, N = 4,965; precisely estimated nulls on affective polarization.
  - `guess-2023-feed-algorithms`: chronological feed, no change.
  - `marks-2025-ingroup-solidarity-crises`: a boundary on rathje-2021.
  - Part L8 (`work/redteam-r1-L8.md`, lines 84 to 103) found in the open preprint that the 10 days were 3 of baseline and 7 of reranking, with estimates +2.11 (95% CI 0.15 to 4.06) and -2.48 (-4.79 to -0.17), and lists this card's line 120 as a twin.
- Why a judgement call: the card's wording matches the piccardi abstract (re-opened on arXiv today), and the follow-up is from an overlapping team. The omitted independent null (gauthier-2026) is the stronger half.
- Correction: line 120, after the piccardi sentence: "The 10 days were 3 of baseline and 7 of reranking. A later months-long study from an overlapping team found a smaller pooled drop of 1.5 points ([[stray-2026-prosocial-ranking-challenge]]); it is not independent." Line 126, add: "Switching X's ranked feed on or off for 7 weeks left affective polarization unchanged in a test of 4,965 people ([[gauthier-2026-x-feed-algorithm]]); a chronological feed on Facebook and Instagram also left it unchanged ([[guess-2023-feed-algorithms]])." Add the marks-2025 boundary to the rathje bullet. Bring Real example ("Read together") into line. Add the slugs to `sources`.
- Checked and holding: 77 treatments in 25 studies, 5.4 points (SE 0.4); 19,857 and 15,585, 27%, 6 weeks against 1 week; 0.16 SD (SE 0.04) and -0.06 SD (SE 0.04, p = 0.16); 0.24 SD among 353; the independence note.

### 12. policing-legitimacy: fail (W48), judgement call

- Card, Evidence, line 58: "The crowd extension has no independent test."
- Evidence: three held, verified notes name this card as a related test, by authors outside the social identity network.
  - `library/frontier-2020s/castro-2022-deterrence-or-defiance.md` (preprint; Chile 2019; 346 municipalities over 74 days): in its survey arm, exposure to tear gas and water cannon, the indiscriminate tactics, was the only repression type that moved both perceived police human-rights abuses and the view that protest is justified; beatings and arrests did not shift attitudes (pp. 31 to 33). That is a related independent test of step 5.
  - `library/frontier-2020s/steinert-threlkeld-2021-state-protester-violence.md`: mild state violence was followed by larger next-day protest and severe violence by smaller. The second half is counter-evidence to steps 5 and 6 that the card does not carry.
  - `library/frontier-2020s/siddiqui-2025-bangladesh-repression-backfire.md`: local deaths followed by more protest events.
  - Also held: `stott-2025-columbus-dialogue-policing` (same network as stott-2008; a US department's dialogue model across more than sixty events; three of five authors are from the department). Its note lists this card as a candidate.
- Why a judgement call: none of the three tests crowd self-policing (steps 6 and 7), and each note calls itself a related test, not a direct one. The line is too wide, not flatly false.
- Correction: "The self-policing steps (6 and 7) have no independent test. Step 5 has related independent tests at the level of towns and days, not crowds. In Chile in 2019, exposure to tear gas and water cannon was the only repression type that raised both perceived police abuse and the view that protest is justified ([[castro-2022-deterrence-or-defiance]], a preprint). Across five countries, mild state violence was followed by larger protest the next day and severe violence by smaller ([[steinert-threlkeld-2021-state-protester-violence]])." Add to Best counter-evidence: "Severe force was followed by smaller protests in that study: loss of legitimacy does not always bring more confrontation." Add to Evidence: "[[stott-2025-columbus-dialogue-policing]]: a later account from the same network of a US department's dialogue model across more than sixty events. Written with the department's own officers; no counted outcomes in the abstract. Feasibility, not effect." Add the slugs to `sources`.
- Checked and holding: the legitimacy odds ratio is not in the card; the Campbell abstract (re-opened) says legitimacy rose significantly while the note's results section gives 1.58 (0.85 to 2.95), and the card follows the results section. The panel study (7 waves, 1,354 young offenders; abstract re-opened) is described correctly. The Scottish trial sentence rests on the note only (see not re-opened).

### 14. sport-crowds: fail (W48, W49), clear

- Card, Boundary conditions, line 42: "Display after wins is shown in sport. It is not shown elsewhere." Best counter-evidence, line 56: Sigelman "found none. The founding effect does not travel automatically."
- Evidence: `library/bench/cialdini-1976-basking-reflected-glory.md`, cited by this card, records Boen and colleagues 2002 (doi 10.1207/s15324834basp2403_3): in Flanders, posters (N = 482) and lawn signs (N = 180) stayed up more often the better the party had done. Abstract re-opened today on OpenAlex. The note concludes that outside evidence is mixed. The same wrong line is in fandoms (unit 6).
- Correction: line 42: "Display after wins is shown in sport. Outside sport the two political tests on file disagree: none in US yard signs ([[sigelman-1986-birg-replication]]); in Flanders, posters and lawn signs stayed up more the better the party had done (recorded in the note for [[cialdini-1976-basking-reflected-glory]]; no source note yet)." Line 56: add "A second political test, in Flanders, went the other way."
- Secondary, not counted: line 49 gives the Kwon pooled effects (0.39, 0.42) without what the note holds on their stability: an earlier pool by the same first author gave .567 and .403, and an independent pool of 52 studies gave r = .47 and .49 (neither has a note). One clause, "the size is not stable across pools", would cover it.
- Checked and holding: 10% after upset losses; eight years of Greater Manchester calls, unexpected results no different; 26 studies; 0.39 over 13 studies and 0.42 over 9; 465 fans (four abstracts re-opened today; Newson from the note).

## Minor units

### 5. prebunking: minor

- Card, Best counter-evidence, line 60: "Two preregistered studies with 503 and 673 participants ... d = 0.416 ... d = 0.010".
- Evidence: capewell-2024 abstract, re-opened on OpenAlex: d = 0.416 (p = .007) and d = 0.010 (p = .854) are study 1 (video, N = 503); study 2 (game, N = 673) is reported as highly similar.
- Correction: "In study 1 (video, 503 participants), with the immediate test the gain held (d = 0.416); without it the gain was absent (d = 0.010). Study 2 (game, 673 participants) gave highly similar results."
- Observation: maertens-2021-long-term-inoculation is held and sits in the linked claim's opposing list; the card does not cite it. Same direction as the card. "No author reply was found" and "No neutral party has settled the dispute" were tried against OpenAlex citing works for lu-2023, simchon-2026 and modirrousta-galian-2023: they hold.

### 8. structural-virality: minor, judgement call

- Card, Real example, line 66: "What remained was size: false checked stories reached more people."
- Evidence: `library/frontier-2020s/drolsbach-2023-community-fact-checked.md` calls itself the clearest direct counter-result to vosoughi-2018 (misleading posts flagged by community notes got 36.62% fewer retweets); the juul-2021 note cites it. The card does not.
- Why minor: the sentence sits in Real example, on a side source, and is scoped to "checked" stories. A stricter reading fails it.
- Correction, add: "In a different sample, posts that community fact-checkers rated misleading were shared less than accurate ones ([[drolsbach-2023-community-fact-checked]]). Which stories get checked shapes the size result."
- Checked and holding: "the first three sources share authors"; "no replication, meta-analysis or large preregistered study of the measure" (grep: only prollochs-2021 uses the measure, as an outcome).

### 9. crowd-density-and-flow: minor (W44)

- Card, Boundary conditions, line 55: "Culture, body size, age, luggage and instructions all may shift it." Line 54: "Counterflow, crossings and standing people change the curve."
- Evidence: the chattaraj-2009 note lists culture, body size, age and instructions. "Luggage" is in none of the ten notes. No cited note states the counterflow sentence; ma-2013 comes closest.
- Correction: drop "luggage", or mark it as an inference. Mark line 54 as an inference or cite [[ma-2013-crowd-quakes]] (a congested counterflow with people standing still) for it.
- Checked and holding: seyfried-2005, chattaraj-2009 and templeton-2018 abstracts re-opened (280 trajectories; slower, further, closer); "two events and two teams".

### 11. collective-action-framing: minor (W50-adjacent)

- Card, Evidence, line 56: "[[vanzomeren-2008-simca]]: meta-analysis of 182 effects."
- Evidence: the cited note says the core pattern was repeated on a much larger pool in `agostini-2021-collective-action-meta` (verified; 1,235 effects, 403 samples, 123,707 participants; shares one author). The sibling card resource-mobilization cites both. This card omits the later one.
- Why minor: the later item supports the sentence and changes nothing.
- Correction, add: "Repeated on a larger pool, 1,235 effects from 403 samples, in [[agostini-2021-collective-action-meta]], which shares one author." Add the slug to `sources`.
- Observation: the bos-2020 note records a companion experiment with small, unsystematic effects (no source note); the card's bos bullet does not mention it.
- Checked and holding: 182 effects; 15 countries, N = 7,286; 138 experiments, negligible effects on behaviour; 720 and 241 (four abstracts re-opened today). "No ledger claim covers it" and "No direct test of alignment as a cause of joining is in the library": grep of `ledger/claims` and of the library finds none.

### 13. riot-escalation: minor, judgement call (W50-adjacent)

- Evidence: four held notes say they bear on this card and it cites none: castro-2022 and siddiqui-2025 (more protest after force), steinert-threlkeld-2021 (the sign flips at high severity), onursal-2026 (arrests delay the next protest; "against simple readings of [[riot-escalation]]"). stott-2025 lists the card as a candidate. The sunshine-2003 note lists Riot escalation as dependent for the legitimacy step.
- Why minor: line 46 limits the card to escalation inside one event, and these studies measure the next day or the next protest. No card sentence is false. "No replication, meta-analysis or preregistered study exists in the library" and "No study randomised police tactics" were tried and hold. A stricter reading fails it for the missing counter-result.
- Correction, add under Boundary conditions: "What force does to turnout on later days is a separate question with mixed held evidence: more protest after force in Chile and Bangladesh ([[castro-2022-deterrence-or-defiance]], [[siddiqui-2025-bangladesh-repression-backfire]]), a sign that flips at high severity ([[steinert-threlkeld-2021-state-protester-violence]]), and longer waits after arrests ([[onursal-2026-arrests-delay-protest]])."
- Checked and holding: 41 interview accounts; 414 riots, 1800 to 1939 (abstracts re-opened); the Haren wording ("a minority matched the profile") matches the note.

## Passed unit

### 10. panic-myth: pass

- All eight notes opened. Abstracts re-opened: drury-2013 (survey of police, safety professionals, stewards and public samples; described correctly), aguirre-2011 (100 dead, nearly 200 injured, 179 groups), dezecache-2021 (32 survivors). "None reports a frequency of panic across many incidents" was tried against van-der-wal-2021 and bernardini-2021: holds.

## Not re-opened

- huang-2023 (ai-persuasion): Crossref returned 429. 121 experiments and N = 53,977 are taken from the note.
- MacQueen and Bradford 2015 (policing-legitimacy, no note): OpenAlex holds no abstract and Crossref returned no record on one try. "Lowered trust in the stopping officers and left legitimacy unchanged" rests on the mazerolle note alone.
- No abstract on OpenAlex: brogaard-2018 (journal DOI), Chen, Kan and Miller 1993, Newson 2018, Pennycook 2024, stott-2025.
- Taken from the notes without a new fetch today: sunshine-2003, nagin-2017, stott-2008, reicher-2004, reicher-2007, gorringe-2012, stott-1998, reicher-1996, drury-2000, adang-2015, bonnasse-gahot-2018, and the theory and book sources of all cards.
- The piccardi estimates (+2.11, -2.48) and the 3 plus 7 day split are part L8's reading of the open preprint, not mine.
- No publisher page was opened. No 403, captcha or bot check was met or worked around.

## Outside finds and requests

For the librarian (studies recorded inside notes, without a source note of their own):

- Boen et al. 2002 (basking in politics, Flanders). Two cards now state its opposite.
- Lee, Lee and Kang 2023 and Kwon and Choi 2018 (team identification pools).
- Kirby, Francis and O'Flaherty 2013 (domestic abuse on England match days). The card-2011 note and the ivandic-2024 note describe its result in different words; reconcile them.
- MacQueen and Bradford 2015; Pina-Sanchez and Brunton-Smith 2020; Wood, Tyler and Papachristos 2020 with its correction (procedural justice).
- Schulte and Steinert 2023 (leader arrests and backlash); Hameleers and Fawzi 2020; Druckman 2001.
- Garcia 2013 (tetlock note); Sias 2016 (stein note); Goetzmann, Manninen and Tyler 2026 (greenwood-2019 note); Pennycook 2024 (prebunking); the mice faster-is-slower study (pastor note); Hill and Van Yperen 2021 and Wang and Qin 2023 (ghost games).
- Twin wording: the vosoughi-2018 note says about 126,000 stories; the prollochs-2021 note records 126,301 cascades of 2,448 rumours for the same data.

For the ledger (outside part C2, found on the way):

- `ledger/claims/indiscriminate-policing-escalates-crowd-conflict.md` says "no study found shows the opposite" and asks for a many-event comparison by an outside team. tiratelli-2021, castro-2022, steinert-threlkeld-2021, siddiqui-2025 and onursal-2026 are held and are in neither its supporting nor its opposing list.
- `ledger/claims/llms-persuade-as-well-as-humans.md` is ahead of the ai-persuasion card (search of 2026-12-20, chen-2026). The card should be brought to the claim, not the reverse.

For the theorist: eight cards back with the corrections above. The fandoms and sport-crowds lines on display outside sport should be fixed together.
