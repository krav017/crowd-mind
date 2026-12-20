# Wording batch 4: flags (W44 doubts, substance not changed)

Date: 2026-12-20. Agent: librarian. Seen while rewording. The source context of every run was read from the cache (about 220 characters each side). The notes were not compared with their sources sentence by sentence.

## W44 doubts

| note | line | doubt |
|---|---|---|
| library/bench/sheppard-2006-panic-prone-public.md | 37 (Key findings) | The note states flatly that the public is not panic-prone after attacks. The abstract says evidence from five incidents suggests this. The hedge is missing in the note. |
| library/frontier-2020s/tay-2026-short-format-claims.md | 36 (Method) | The note defines system efficacy as improving "a real outcome" where "all stages operate together". The abstract says a specified outcome, in a setting and time frame where the relevant processes can operate together. "Real" and "all stages" are the note's reading. |
| library/bench/weng-2013-virality-community.md | 31 (Key findings) | The note says a few viral memes cross communities the way simple contagions do. The abstract says they spread like diseases. "Simple contagion" is an interpretation, not the abstract's term. |
| library/bench/scharfstein-1990-herd-behavior-investment.md | 32 (Key findings) | The note says the authors apply the model to three areas. The EconPapers abstract says they discuss applications of the model. Small gain in strength. |
| library/bench/snow-1986-frame-alignment.md | 35 (Method) | The note calls the field research the authors' own. The abstract names the field research as the empirical base and does not say who did it. |

## Not W44: stale "no note" lines and unlinked studies seen in the same sentences

These belong to the absence and twin sweeps. Nothing was changed here.

| note | line | what |
|---|---|---|
| library/bench/baker-2007-investor-sentiment-stock-market.md | 47 | Says the Leong 2025 replication has no note yet. `leong-2025-sentiment-replication` exists. |
| library/bench/sibley-2016-information-content-sentiment.md | 48 | Same line, same stale claim. |
| library/bench/navajas-2018-debates.md | 41 | Says Mercier and Claidiere has no note yet. `mercier-2022-discussion-crowds-wiser` exists; the note gives 2021, the slug 2022. |
| library/bench/watts-2007-influentials.md | 42 | Says two field tests have no notes yet. `beaman-2021-network-targeting` exists for one of them. |
| library/bench/mercier-2020-not-born-yesterday.md | 38 | Cites Pfänder and Altay 2025 by DOI with no link to `pfander-2025-news-judgements-meta`. |
| library/core-50/cialdini-2021-influence.md | 40 | Cites Barton 2022 by DOI with no link to `barton-2022-scarcity-meta`. |
| library/core-50/bond-1996-culture-conformity.md | 43 | Cites Bond 2005 by DOI with no link to `bond-2005-group-size-conformity`. |
| library/core-50/kahneman-1979-prospect-theory.md | 37 | Cites Ruggeri 2020 by DOI with no link to `ruggeri-2020-prospect-theory-replication`. |

## Tool gap: runs shared with another note's abstract

`tools/wording_check.py` compares a note only with its own source. The two runs the triage skeptic listed for baker-2007 and sibley-2016 are shared with the Leong 2025 abstract, so the tool cannot see them. A one-off scan of every note against every cached abstract (965 abstracts, 7 tokens, title runs set aside) found 25 such runs in 23 notes. 20 runs in 19 notes described the other paper in its abstract's words and were reworded (record `librarian_wording_p8`, status draft). 5 were left: each is a generic phrase that happens to match an abstract the sentence is not about.

| note | line | run starts | matched abstract |
|---|---|---|---|
| library/bench/rosenthal-1964-thirty-eight-witnesses.md | 28 | "the 1964 murder of Kitty Genovese in" | kassin-2017-killing-kitty-genovese |
| library/bench/simoiu-2019-wisdom-at-scale.md | 64 | "each participant was randomly assigned to one of" | go-2026-coordinated-llm-comments |
| library/frontier-2020s/boulianne-2020-twenty-years-digital-media.md | 30 | "the link between digital media use and" | lorenz-spreen-2022-digital-media-democracy |
| library/frontier-2020s/hosseinmardi-2021-radical-content-youtube.md | 93 | "a small and stable share of news" | dahlke-2026-ai-untrustworthy-websites-2024 |
| library/frontier-2020s/stray-2026-prosocial-ranking-challenge.md | 74 | "and after the 2024 US presidential election" | brady-2026-redesigning-algorithms-norms |

The scan covered abstracts only, not other notes' full texts.

## Status calls

- `welch-2022-robinhood-crowd`: the only change is a cut of two old-wording quotes stored in a `fixes` record, not a `before:` field. Set to draft, as batch 3 did for kakhbod-2023-finfluencers.
- `tyson-2024-trust-scientists-policymaking`: the survey question wording and two section-heading labels, accepted as runs in earlier reviews, are now paraphrased, in the body and in three records.
- `velez-2026-stealth-ai-persuasion`: two section titles in quote marks are now paraphrased without quotes; the one quote kept is the six-word Discussion quote.
- `prollochs-2021-emotions-rumors`: the section heading used as a location in the body and two records is now described, not copied.
