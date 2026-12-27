# Carry-back sweep: cards-56b (branch 6 microstructure, retail-era and sentiment; branch 7 ai)

Theorist, 2026-12-27. 14 cards swept, 14 changed, none left unswept. 73 carried citations (64 distinct studies with notes), 14 thin lines rewritten. No grade changed. Every changed card is `status: draft`, `reviewer_agent` empty, `last_checked: 2026-12-27`, with one `carryback_p8` record.

Checks: `validate.py`: 0 errors. `wording_check.py --offline --cross` on the four folders: 0 prose hits, 0 long quotes. `build_index.py` was not run, as the task asked.

"Inline" means a study that a cited source note records in its Replication and critique section but that has no note of its own. Each is relayed as "the note records ..." and is not in `sources`.

## One line per unit

- forced-selling: cai-2019-bond-herding, brown-2022-crowded-trades, house-financial-services-2022-game-stopped; inline Berger 2023. Thin 2.
- liquidity-cascades (C2 fail): cftc-sec-2010-flash-crash-findings, menkveld-2019-flash-crash-fragmented, cftc-2015-sarao-spoofing-complaint, house-financial-services-2022-game-stopped, coval-2007-asset-fire-sales, wardlaw-2020-flow-pressure, andersen-2014-vpin-dispute. The single-seller account of 2010 is now given as disputed in Evidence, Rivals and Real example. Thin 1.
- positioning-and-crowding: griffin-2011-tech-bubble, wardlaw-2020-flow-pressure; inline Lou and Polk 2022. Thin 0.
- short-squeezes: muravyev-2025-anomalies-short-sale-costs, sec-2021-gamestop-staff-report; inline Stice-Lawrence 2025. "The one base-rate study" is now "the base-rate study held here". Thin 1.
- crypto-cycles: cornelli-2023-crypto-shocks-retail-losses, benedetti-2021-digital-tulips, goetzmann-2015-bubble-investing, cftc-2021-tether-bitfinex-order, liu-2026-terra-luna-run, roos-2024-narratives-economics, hale-2018-futures-bitcoin-prices; inline Grobys and Shahzad 2025. One overclaim about the Grobys and Sapkota design corrected. Thin 2.
- finfluencers (known-line twin, r1-resign-results): dim-2025-social-media-analysts-skill, cookson-2024-social-signal, goel-2016-structural-virality, aral-2012-influential-susceptible, jin-2026-learning-digital-crowd. Claim, Boundary and counter-evidence now say popularity went with skill on Seeking Alpha. Thin 1.
- meme-stocks: desiderio-2025-gamestop-collective-action, mancini-2022-gamestop-consensus, cookson-2024-social-signal, sec-2021-gamestop-staff-report, jin-2026-learning-digital-crowd, house-financial-services-2022-game-stopped. The three Reddit papers are given as one unit. Thin 0.
- trading-apps: da-2011-in-search-of-attention, cornelli-2023-crypto-shocks-retail-losses, gargano-2018-pay-attention, kelley-2013-how-wise-are-crowds, boehmer-2021-tracking-retail, ardia-2025-revisiting-retail-order-imbalance, jones-2025-retail-trading-china. One older sentence close to the kalda-2021 abstract reworded. Thin 3.
- limits-to-arbitrage: du-2018-cip-deviations, froot-1999-location-of-trade, lamont-2003-carve-outs, brunnermeier-2004-hedge-funds-bubble, pontiff-1996-costly-arbitrage, jacobs-2020-anomalies-across-globe, muravyev-2025-anomalies-short-sale-costs; inline Chen and Zimmermann, and Jensen, Kelly and Pedersen 2023. "One source is an out-of-sample re-test" is now two (this line is not on the tool's thin list). Thin 0.
- noise-traders (C2 fail): baker-2006-investor-sentiment, leong-2025-sentiment-replication, gric-2023-sentiment-meta-analysis, barber-2022-attention-induced-trading, sibley-2016-information-content-sentiment, jones-2025-retail-trading-china; inline Garcia 2013. "The library holds no replication or meta-analysis of the model" replaced; the step 7 line softened. Thin 2.
- sentiment-measures: baker-2012-global-local-sentiment, stambaugh-2012-short-of-it; inline Novy-Marx 2014, Garcia 2013, and Goyal, Welch and Zafirov 2024. Thin 0.
- ai-persuasion (C2 fail): chen-2026-persuasion-risks-framework, velez-2026-stealth-ai-persuasion, goldstein-2024-ai-generated-propaganda, liu-2025-llm-incentivized-humans, hackenburg-2025-scaling-diminishing-returns, caffier-2026-llm-donation-appeals, lin-2025-ai-voter-persuasion, matz-2024-generative-ai-personalized-persuasion, simchon-2024-ai-political-microtargeting, rauchfleisch-2026-persuasive-intent-disclosure, costello-2024-ai-conspiracy-dialogues. The human-arm line, the tailoring line, the durability line and "the only behavioural result" rewritten; the overlap of the pooled studies stated. Thin 1.
- companion-bots (LB twin): no new source. The Fang bullet written from the note as corrected: accepted and not yet published, "slightly worse", the equivalence tests, the loss of participants. Three sentences that followed from the old reading fixed; the emotional-topic result added from the kirk-2025 note; inline Maples and the critical letter. Thin 0; both absence lines tried and kept.
- synthetic-consensus: ehret-2022-group-identities-tipping, jakesch-2023-ai-language-heuristics, ye-2021-inertia-trend-seeking, mlakar-2026-consistent-minorities-tipping, andreoni-2021-social-tipping, monsted-2017-twitter-bots, eady-2023-ira-exposure-2016, ruck-2019-ira-twitter-polls; inline the later paper led by Schroeder. The absence line now says which held experiments varied the number of planted accounts. Thin 1.

## C2 corrections: where the card departs from the auditor's wording

- noise-traders: the auditor missed leong-2025, a replication of the 2006 return pattern. The card names it, and says that neither it nor the meta-analysis tests the model's risk mechanism.
- ai-persuasion: the pool of holbling-2025 holds five library studies, not two (the note's table, opened 2026-12-26).
- liquidity-cascades: the joint report's page returned 403 to the script and was not pursued. The point about high-frequency sellers is cited through the case flash-crash-2010, with no contract count.

## Grade doubts (for the skeptic; no grade changed)

1. limits-to-arbitrage (contested). Persistence after publication now has mclean-2016 and an independent repeat of its design in 39 markets (jacobs-2020), and the link to cost has several teams. Against: only the United States shows a reliable decline, and the abstract measures no barriers. The ledger parent is contested.
2. sentiment-measures (contested). The return pattern alone has an outside replication and a meta-analysis of a different measure. What the index measures is still disputed.
3. ai-persuasion (contested). Parity with lay writers has several teams, but holbling-2025, bai-2025, salvi-2025, goldstein-2024, liu-2025 and chen-2026 overlap and should be counted as one line. That lowers the count behind the claim llms-persuade-as-well-as-humans and does not raise it.

## Twins for other owners

Ledger (skeptic):
- llms-persuade-as-well-as-humans says holbling-2025 "may pool three" of its comparisons and that the list of included studies was not read. The note now lists all seven; five are in this library (15,443 of 17,422 participants). The count of five independent supporting units rests on treating it as separate. The claim also does not name caffier-2026-llm-donation-appeals, an outside team with a human-written arm, except in its search record.
- limits-to-arbitrage-let-mispricing-persist: the noise-trader half (known K1 item 7).

Frontier (theorist):
- frontier/review.md line 816 and frontier/frontier-generative-ai-and-synthetic-crowds.md line 364: the Fang trial is still "preprint" with "worse outcomes" (known LB item). The second file says both trials "found no gain", which neither design can show without an arm that had no chatbot.

Library (librarian):
- mancini-2022-gamestop-consensus says the later paper shares Aiello and Alessandretti with it; desiderio-2025 says the shared authors are Desiderio and Cimini. One is wrong.
- Stale "Cards that depend on it" lines: hale-2018, cookson-2024, jin-2026, dim-2025, cornelli-2023, liu-2026, cftc-2021, benedetti-2021, kirk-2025 (all say no card cites them), and gargano-2018 (names one card only).
- white-2026 and costello-2024 list ai-persuasion as not citing them or leave it out: costello-2024 is now cited there, white-2026 is not.
- Inline studies used by these cards that have no note: Allen and colleagues 2025; Berger 2023; Chen and Zimmermann; Elton, Gruber and Busse 1998; Garcia 2013; Goyal, Welch and Zafirov 2024; Grobys and Sapkota 2019; Grobys and Shahzad 2025; Hattori and Ishida 2021; Jensen, Kelly and Pedersen 2023; Liu and colleagues 2020; Lou and Polk 2022; Maples 2024 with the Zimmerman and Ruiz 2025 letter; Novy-Marx 2014; Sias, Turtle and Zykaj 2016; Stice-Lawrence 2025; Wei 2018.

Cases (analyst):
- bitcoin-bubble-2017 line 65, "account data from one platform", lacks cornelli-2023 (known S1 item).

## Not settled

- costello-2024: the text of the 2026 erratum was not read by anyone. The card says an erratum was issued and an expression of concern withdrawn.
- huang-2015-sentiment-aligned: whether its index is among the 29 predictors that Goyal and colleagues re-tested is not known.
- Candidates read and not carried: battalio-2006 (forced-selling, positioning), frey-2014 (positioning), bree-2013, chang-2006, howell-2020 and cftc-2022-ftx (crypto-cycles), watts-2007 (finfluencers), nyhan-2023 (meme-stocks, finfluencers), huang-2015 (noise-traders), sun-2023 and hackenburg-2026 (companion-bots; symptoms, not loneliness, and a shared-team point), go-2026, white-2025, white-2026 and carrillo-2026 (ai-persuasion), velez-2026 (synthetic-consensus; no group). Opened after the last run, because newly added links raised them, and not carried: hou-2020 (sentiment-measures; it re-tests the anomalies, not the mood measure), iacopini-2022 (synthetic-consensus; a model with no new human data), holbling-2025 and hackenburg-2026 (synthetic-consensus; one-to-one persuasion). stray-2026 (ai-persuasion, synthetic-consensus) matched on an author list only: a feed re-ranking trial with no AI persuader.
