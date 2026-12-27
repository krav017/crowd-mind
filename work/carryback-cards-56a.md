# Carry-back sweep: cards-56a (branch 5 heuristics and wisdom, branch 6 herding and mania)

Theorist, 2026-12-27. 14 cards swept, 14 changed, none left unswept. 58 carried citations, 14 thin lines rewritten. No grade changed. Every changed card is `status: draft`, `reviewer_agent` empty, `last_checked: 2026-12-27`, with one `carryback_p8` record. `build_index.py` was not run, as the task says.

Checks: `validate.py`: 0 errors. `wording_check.py --offline --cross` on the four sub-folders: 0 prose hits, 0 long quotes, after rewording one older 7-token run in affect-heuristic (Real example).

"Inline" means a study that a cited source note records but that has no note of its own. Each is relayed as logged in that note and is not in `sources`.

## Branch 5, one line per unit

- affect-heuristic: bouwmeester-2017-rrr-time-pressure-cooperation; Slovic bullet rewritten from the corrected note. Thin 0; "a scare is easier to start than undo" tried and kept. sheppard-2006 read and not carried.
- dual-process-thinking: kahneman-2017-priming-comment, carpenter-2014-elm-argument-quality-meta; inline De Neys 2023, the unopened comments on Melnikoff, Rand 2016. Thin 2.
- heuristics-and-biases: kahneman-2017-priming-comment; inline Röseler and Schütz 2022 (still a preprint on Crossref, 2026-12-27) and the preregistered Linda repeat logged in the gigerenzer-1996 note; Many Labs 2 anchoring sizes. Thin 1.
- loss-aversion-model: no slug added; the two 2018 commentaries and the authors' reply, from the corrected gal-2018 note. Thin 0; the "no note yet" and "same lab" lines on Yechiam and Zeif 2025 tried and kept.
- prospect-theory (solid, untouched grade; C1 minor applied): ivandic-2024-football-alcohol-domestic-abuse, gal-2018-loss-of-loss-aversion, yechiam-2019-acceptable-losses; inline Kirby 2013. Thin 1.
- epistemic-vigilance: mercier-2020-not-born-yesterday, costello-2025-just-the-facts, yanagizawa-drott-2014-propaganda-rwanda, straus-2007-hate-radio, dellavigna-2007-fox-news, kalla-2020-exclusionary-attitudes, amsalem-2020-framing-meta-analysis, lin-2025-ai-voter-persuasion, tay-2026-short-format-claims, godel-2021-crowdsourced-fact-checking, aslett-2023-online-search-misinformation; handed-on twin on pfander-2025 fixed; inline Ye 2026, Fazio 2015, Déry 2026. Thin 0; "no source note yet" for Gilbert 1993 and Michaelian 2013 is still true.
- wisdom-of-crowds: kontalexi-2026-mean-vs-median, almaatouq-2020-adaptive-networks, mercier-2022-discussion-crowds-wiser, gurcay-2015-social-influence-estimation, stein-2023-realtime-user-ratings, van-de-rijt-2019-self-correcting, da-2020-harnessing-wisdom-crowds, markou-2025-fda-voting-protocols; handed-on twin on almaatouq-2022 fixed (its four datasets are the four studies the card already names); two Galton lines corrected from the note. Thin 3.

## Branch 6, one line per unit

- analyst-herding: roider-2016-reputational-herding-lab, scharfstein-1990-herd-behavior-investment, chevalier-1999-career-concerns-fund-managers, sec-2003-global-research-settlement; inline Yan 2025 and the two later uses of the Bernhardt test; the kim-2023 bullet now says which studies it opposes. Thin 1. "No replication or meta-analysis" of recommendation herding tried and kept.
- attention-driven-trading: cookson-2024-social-signal, barber-2024-resolving-paradox, hvidkjaer-2008-small-trades, han-2013-speculative-retail-trading, leung-2014-systematic-trading-omxh, kelley-2013-how-wise-are-crowds, boehmer-2021-tracking-retail, ardia-2025-revisiting-retail-order-imbalance; inline Venkatesan 2026. Thin 1. barber-2009 (score 5) and frey-2014 read and not carried: the first is on retail-herding and from the same team, the second concerns a statistic the hsieh-2020 abstract does not name.
- institutional-herding: griffin-2011-tech-bubble, drehmann-2005-herding-contrarian-internet, bikhchandani-2000-herd-behavior-financial-markets (linked before, missing from `sources`), coval-2007-asset-fire-sales, wardlaw-2020-flow-pressure. One line gave the term "spurious herding" to bikhchandani-2000; the note does not record it, so the attribution is cut (same fix as A3 made in the choi-2009 note). The Bellando abstract was opened at Crossref on 2026-12-27 and one sentence relayed, as the ledger claim already does. Thin 2. "No replication of herding in fund holdings" tried and kept. The Hachicha 2010 chapter (inline, score 4) is not carried: the note calls it a pointer.
- retail-herding: leung-2014-systematic-trading-omxh, barber-2022-attention-induced-trading, hvidkjaer-2008-small-trades, han-2013-speculative-retail-trading, jones-2025-retail-trading-china. Thin 0; the "same team" and "no replication of the clustering" lines tried and kept.
- market-reflexivity: cross-2013-reflections-soros, griffin-2011-tech-bubble, greenwood-2019-bubbles-for-fama; the flat Fama line got the same fix as the Minsky card; inline Fehr and Tyran 2008. Thin 1. shiller-2015, bree-2013, chang-2006, battalio-2006 read and not carried (crash timing or short-sale limits, not the loop).
- minsky-kindleberger-anatomy (C2 fail): Fama line rewritten and greenwood-2019-bubbles-for-fama added; the cash-boom line is marked as an inference; goldgar-2007-tulipmania; inline Baron, Verner and Xiong 2020 and Keen 1995. Thin 1. "No source in the library tests the sequence itself" tried and kept.
- narrative-economics: tetlock-2007-media-sentiment, desiderio-2025-gamestop-collective-action, cookson-2026-social-media-bank-run, cinelli-2020-covid-infodemic, drolsbach-2023-community-fact-checked. Thin 1 (steps 3 and 5 still have no direct test; the nearest work is named). altay-2023 (score 10) read and not carried: an argument paper on misinformation, whose data points are the two studies carried.

## C2 correction: one departure from the auditor's wording

- minsky-kindleberger-anatomy. The abstract of the 2026 working paper (Goetzmann, Manninen and Tyler) was opened again at OpenAlex on 2026-12-27. It says two things: the authors repeat the Greenwood findings out of sample, and booms do not reliably predict crashes, only higher volatility. The card gives both. The suggested text gave only the second.

## Grade doubts (for the skeptic; no grade changed)

1. wisdom-of-crowds (contested, follows its ledger claim). stein-2023-realtime-user-ratings is a second large preregistered study on the influence half, but it shares a lab line with frey-2021 and van-de-rijt-2019, so it is one unit with them. simoiu-2019 is a broad conceptual repeat of the averaging result by an unrelated team. Whether the narrow averaging claim now meets the rule is worth a look.
2. epistemic-vigilance (contested). pfander-2025, its strongest pooled support, comes from close to the authors of the thesis. The grade stands; the count of independent support is lower than it looks.

## Twins for other owners

Ledger (skeptic):
- crowd-wisdom-needs-independence: line on "787 separate guesses" (the Galton note does not say entrants judged alone; the Wallis 2014 correction is logged there); stein-2023, kontalexi-2026 and markou-2025 are not named, and stein-2023 bears on the line that no large preregistered study is on the harm side.
- exchange-after-first-estimates-helps: almaatouq-2022 is not independent of the four datasets it pools.
- loss-aversion: the two 2018 commentaries and the authors' reply (gal-2018 note) are not carried.
- two-systems-fast-and-slow: kahneman-2017-priming-comment and carpenter-2014-elm-argument-quality-meta are not named.
- analysts-herd-for-career-reasons: kim-2023-do-analysts-herd and roider-2016-reputational-herding-lab (with Yan 2025 logged there) are not named.
- retail-attention-herds-predict-poor-returns: cookson-2024-social-signal (attention goes with lower next-day returns, another team) and the Venkatesan 2026 working paper logged in the barber-2022 note are not named.
- institutional-herding-is-modest: drehmann-2005-herding-contrarian-internet (an unrelated lab for the priced-market result) and griffin-2011-tech-bubble are not named.
- mass-persuasion-is-easy: optional, amsalem-2020-framing-meta-analysis, lin-2025-ai-voter-persuasion and the Déry 2026 repeat are not named.
- A skeptic record on institutional-herding says "37 PDF pages" for the Frey working paper; the later record and the note say 36.

Library (librarian):
- sias-2004-institutional-herding: `independence_group` is still empty; choi-2009 carries `sias-institutional-demand`. Until it is set, institutional-herding counts one unit too many. No grade effect.
- greenwood-2019-bubbles-for-fama, goetzmann-2015-bubble-investing and greenwood-2022-predictable-financial-crises: the Goetzmann, Manninen and Tyler sentence leaves out that the abstract also says the Greenwood findings were repeated out of sample. The ledger claim bubbles-are-identifiable-in-advance has both halves.

## Not settled

- Papers named in the cards or their notes with no source note, worth one: Goetzmann, Manninen and Tyler 2026 (10.3386/w34903), Bellando 2010 (10.2139/ssrn.1622700), Yan 2025 (10.1287/stsc.2023.0116), Fehr and Tyran 2008 (10.1111/j.1468-0262.2008.00836.x), Baron, Verner and Xiong 2020 (10.1093/qje/qjaa034), Venkatesan 2026 (10.2139/ssrn.6921699).
- No study held follows a coded economic story from person to person and on to a price. That gap in narrative-economics is real, not an omission.
