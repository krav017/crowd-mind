# Red-team round 2 fix list, part LIB3 (owner: librarian)

Brief: `work/brief-redteam-fix-r2.md`. Edit only the files listed here.

## library/bench/van-de-rijt-2014-success-breeds-success.md

- **MINOR, wrong fact only**; audit part `work/redteam-r2-L6.md` (the block on this unit has the full evidence). Class: W53, access field
- Finding: The significance statement matches. access is 'paywalled' and line 26 says platforms and sample sizes are not given, but https://pmc.ncbi.nlm.nih.gov/articles/PMC4024896/ opened today with the full text.
- Auditor's correction: Set access: open. Add: kickstarter.com, 200 new projects, 100 given a donation; epinions.com, 305 new reviews; wikipedia.org, 521 editors from the top 1%; change.org, 200 early campaigns, 100 given a dozen signatures (PMC4024896).

## library/bench/van-knippenberg-2011-embodying.md

- **MINOR, wrong fact only**; audit part `work/redteam-r2-L7.md` (the block on this unit has the full evidence). Class: wrong small detail
- Finding: Record matches (Leadership Quarterly 22(6), 1078-1091); the 'no abstract' line holds at OpenAlex, Crossref and Semantic Scholar. Line 39 says Steffens 2021 was written 'with the authors of' haslam-2020; the OpenAlex author list is Steffens, Munt, van Knippenberg, Platow, Haslam, so Reicher is not on it.
- Auditor's correction: Line 39: 'which he wrote with two of the three authors of `haslam-2020-leadership` (Platow and Haslam)'.

## library/bench/walter-2019-continued-influence-meta.md

- **MINOR, wrong fact only**; audit part `work/redteam-r2-L7.md` (the block on this unit has the full evidence). Class: stale line
- Finding: Abstract figures match (32 studies, N = 6,527, r = -.05, p = .045); six reference DOIs shared with Chan 2017 confirmed on Crossref. Line 124 'No other card cites this note (searched 2026-12-19)' is false today: map/2-social-influence/persuasion/source-credibility.md line 52 cites it, and the generated line above lists both cards.
- Auditor's correction: Delete the sentence 'No other card cites this note (searched: map/ for the slug, 2026-12-19)' at line 124.

## library/bench/wermers-1999-mutual-fund-herding.md

- **FAIL (JC)**; audit part `work/redteam-r2-L7.md` (the block on this unit has the full evidence). Class: W50, W49
- Finding: Abstract and the Frey working paper (section 2.2.1 pp. 6-7, footnote 9) match. The held library/bench/sias-2004-institutional-herding.md line 45 says its result 'contrasts with the weak herding in' this study (cross-quarter following); the note's Replication and critique (lines 63-68) never names it.
- Auditor's correction: Add a bullet: '`sias-2004-institutional-herding` measures whether institutional demand follows last quarter's demand and finds that it does. The same-quarter measure used here cannot see that following, so little herding in the average stock is a statement about this measure.'

## library/bench/yamagishi-2008-shared-group-membership.md

- **FAIL (JC)**; audit part `work/redteam-r2-L7.md` (the block on this unit has the full evidence). Class: W50, W49
- Finding: Matches the abstract. Line 41 does not name the held library/frontier-2020s/romano-2021-national-parochialism.md, whose line 40 says it shares authors with this note and that bias under private choice 'fits less easily with a pure reputation account'; card social-identity-theory line 78 says it 'cuts the other way' on this study's point.
- Auditor's correction: Add after the Balliet sentence: 'A later 42-nation study by an overlapping team found in-group favouritism under private as well as public choice, which fits a pure reputation account less well (`romano-2021-national-parochialism`; nations, not arbitrary groups).'

## library/core-50/aliber-2023-manias-panics-crashes.md

- **FAIL (firm)**; audit part `work/redteam-r2-L7.md` (the block on this unit has the full evidence). Class: wrong fact; W50, W48
- Finding: Line 37 gives 'five stages from displacement to revulsion' from the Saqib 2001 abstract; that abstract (OpenAlex and Crossref, doi 10.1590/0101-31572001-1462) lists displacement, boom, overtrading, revulsion and tranquility. The same line says Garber's counter-argument was 'not opened' and 'not summarised here' while the library holds verified garber-2000-famous-first-bubbles; held gorton-2020 and goetzmann-2015, which name this note, are also absent.
- Auditor's correction: 'five stages: displacement, boom, overtrading, revulsion and tranquility (abstract of Saqib 2001)'. Link `garber-2000-famous-first-bubbles` with its thesis in one sentence and drop 'not opened'; add `gorton-2020-good-booms-bad-booms` and `goetzmann-2015-bubble-investing`. Twin: minsky-kindleberger-anatomy line 22 glossary calls revulsion 'the final stage'.

## library/core-50/asch-1956-minority-of-one.md

- **FAIL (firm)**; audit part `work/redteam-r2-L7.md` (the block on this unit has the full evidence). Class: W50, W49
- Finding: Line 48 lists one failed replication (perrin-1981). The library holds a second, lalancette-1990-asch-fails-again (line 40: 'a second one after Perrin and Spencer'), and mori-2010-asch-without-confederates line 33 (unanimity 'made almost no difference'), which contradicts note line 53 'one dissenter breaks most of the effect'. Both sibling claims carry them.
- Auditor's correction: Add: 'A second failed replication is held: `lalancette-1990-asch-fails-again` made the stimuli more ambiguous and observed no conformity. `mori-2010-asch-without-confederates` used sincere majorities (104 Japanese students): minority women conformed, minority men did not, and unanimity made almost no difference.' Reword line 53: the dissenter result is Asch's own, known from a secondary summary, and one held study did not find it.

## library/core-50/bak-coleman-2021-stewardship.md

- **MINOR, wrong fact only**; audit part `work/redteam-r2-L7.md` (the block on this unit has the full evidence). Class: W52 (narrow)
- Finding: Abstract, 17 authors and both PNAS letter records match. Line 38 'Neither record carries an abstract' holds at Crossref, but https://api.openalex.org/works/doi:10.1073/pnas.2114477118 now carries the opening paragraph of the authors' reply; the letter's own OpenAlex abstract belongs to an unrelated paper.
- Auditor's correction: 'Neither Crossref record carries an abstract. OpenAlex shows the first paragraph of the reply (restating the paper's case); the letter's text was not read, so its argument is not summarised here.'

## library/core-50/bernays-1928-propaganda.md

- **FAIL (JC)**; audit part `work/redteam-r2-L7.md` (the block on this unit has the full evidence). Class: W48
- Finding: Line 51: 'I did not open a source that measures those effects in this batch, so the size of the effect stays not verified here.' The library holds the measurements, two in notes that link this one (mercier-2017-how-gullible line 49, shapiro-2021-tv-advertising line 39), plus kalla-2018 and coppock-2020; ledger claim mass-persuasion-is-easy is graded dead and names this book at line 21.
- Auditor's correction: Replace with: 'Measured effects are small: see `kalla-2018-minimal-persuasive-effects`, `coppock-2020-political-advertising`, `shapiro-2021-tv-advertising` and the review `mercier-2017-how-gullible`; the ledger claim `mass-persuasion-is-easy` is graded dead.'

## library/core-50/brady-2017-moral-contagion.md

- **FAIL (JC)**; audit part `work/redteam-r2-L7.md` (the block on this unit has the full evidence). Class: W50, W49
- Finding: Line 49 reads 'around 13% per word' with no ceiling. Held candia-2026-moral-saturation (1,621,147 observations; engagement falls with moral density, peak at 0.30; line 41: a card should not say 'more moral words, more spread') cites this note and is absent, though the card and claim carry it. Line 49 also says the elite effect is for negative language only; Brady 2019 (abstract opened) found it for moral-emotional language in general. batson-2007, which names this note, is absent.
- Auditor's correction: Line 49: 'about 13% per word in the lab's own pooled estimate. An outside study finds a ceiling: engagement rises with moral relevance and falls when moral words are packed densely (`candia-2026-moral-saturation`). For political elites one study found it for negative moral language only and another for moral-emotional language in general.' Add `batson-2007-anger-at-unfairness` to Replication and critique.

## library/core-50/mackay-1841-delusions.md

- **FAIL (JC)**; audit part `work/redteam-r2-L7.md` (the block on this unit has the full evidence). Class: W48, W50
- Finding: Line 41: 'No source in this batch checks his South Sea or Mississippi chapters'; line 44 holds them 'until checked against modern financial history'. The library holds hoppit-2002-myths-south-sea-bubble (line 43: 'cuts against the colourful narrative in' this book) and garber-2000-famous-first-bubbles (both episodes), plus temin-2004 and dale-2005; mcclure-2017 and goetzmann-2015, which name this note, are also absent.
- Auditor's correction: Replace the last sentence of line 41: 'For the South Sea chapter the library holds `hoppit-2002-myths-south-sea-bubble`, which argues much of the popular account is later myth, and for the South Sea and Mississippi chapters `garber-2000-famous-first-bubbles`, which gives fundamentals readings. Neither traces Mackay's text line by line.' Update line 44 and the twin line 82 of cases/markets/south-sea-bubble-1720.md.

## library/core-50/van-bavel-2020-covid-response.md

- **FAIL (JC)**; audit part `work/redteam-r2-L8.md` (the block on this unit has the full evidence). Class: W50
- Finding: Record and PubMed abstract (PMID 32355299) match. Line 41 calls IJzerman 2020 "the main critique" and omits the held 2026 critique graso-2026-behavioural-science-pandemic-response, whose Crossref reference list (https://api.crossref.org/works/10.1038/s41562-026-02506-4) cites this paper as reference 1; the sibling note ruggeri-2024-covid-synthesis line 52 records Graso.
- Auditor's correction: Add to line 41: "A 2026 Perspective, `graso-2026-behavioural-science-pandemic-response`, cites this paper (reference 1 in its Crossref list) and argues that pandemic behavioural science treated concern and compliance as the rational default. Only its abstract was read, so treat it as a field-level critique." Change "The main critique is" to "The main early critique is".

## library/frontier-2020s/bai-2025-llm-messages-policy.md

- **FAIL (firm)**; audit part `work/redteam-r2-L8.md` (the block on this unit has the full evidence). Class: W53, W44
- Finding: Line 47 says each participant read one of three texts (model, lay human, control). The open full text (Europe PMC PMC12215518) has four arms in Studies 1 and 2 (LLM, Human, Human-in-the-Loop, Control) and only LLM and Control in Study 3, so the human comparison rests on two studies.
- Auditor's correction: "Studies 1 and 2 (N = 1,203 and 2,016) had four arms: a model message, a lay-human message, a model message picked by a human (Human-in-the-Loop) and a neutral control. Study 3 (N = 1,610) had only the model and control arms. The model-against-human comparison rests on Studies 1 and 2 (public smoking ban, assault weapons ban)." Twin: ai-persuasion card line 211 lacks the two-study scope.

## library/frontier-2020s/brown-2024-loss-aversion-meta-analysis.md

- **FAIL (firm)**; audit part `work/redteam-r2-L8.md` (the block on this unit has the full evidence). Class: W50, W49
- Finding: Abstract matches (607 estimates, 150 articles, 1.955). The note omits Yechiam and Zeif 2025 (10.1016/j.joep.2025.102801, abstract opened at IDEAS), a re-analysis of its own dataset that walasek-2024 line 51, gal-2018 line 43, kahneman-1979 line 48, the loss-aversion-model card line 78 and the loss-aversion claim line 64 record and that moved the claim to contested on 2026-12-20. Line 53 still calls the paper the leg "for a solid grade".
- Auditor's correction: Add to Replication and critique: "Yechiam and Zeif (2025, Journal of Economic Psychology 107, 102801; abstract read at IDEAS; no note of its own) re-analysed this dataset: 84 papers, 163 estimates, n = 149,218. Strong loss aversion where losses were smaller than gains or items were ordered by size; about 1.07, not significantly above 1, for symmetric, unordered items." Line 53: "It was the meta-analytic leg for the claim's first grade; the claim `loss-aversion` has been contested since 2026-12-20."

## library/frontier-2020s/carrillo-2026-talk2ai-llm-persuasion.md

- **FAIL (JC)**; audit part `work/redteam-r2-L9.md` (the block on this unit has the full evidence). Class: W48
- Finding: Line 59 says it is the only multi-week chatbot study found that tracks the same people across weeks; the library holds velez-2026-stealth-ai-persuasion (eight weeks, seven weekly surveys), kirk-2025-relationship-seeking-ai and fang-2025-chatbot-psychosocial-rct (four weeks each), and frontier/hypothesis-ai-persuasion-edge-fades.md line 234 lists Velez beside Talk2AI. All numbers match arXiv v1.
- Auditor's correction: One of four multi-week chatbot panels held (with velez-2026, eight weeks and seven weekly surveys; kirk-2025, four weeks; fang-2025, four weeks). It is the one that models weekly self-rated persuasion with a per-person intercept and has no comparison arm.
