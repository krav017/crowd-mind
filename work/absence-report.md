# Absence-claim check

- Date: 2026-12-20
- Command: `python3 tools/absence_check.py --calibrate --report work/absence-report`
- Counts: 3698 absence statements in 1613 files (3409 live, 289 record); 275 exact-check hits (229 live); 3059 live similarity pairs at or above 0.16 (384 fresh pairs at or above 0.24); 194 live paired statements with no candidate.
- Recommended triage list: 381 items. Exact hits: 28 (section 1), 74 (sections 2a and 2b), 28 (section 3). Similarity: 80 Unknown-bin items (section 4) and 171 other statements in frontier, map, ledger, cases and applications with a fresh strong candidate (section 5a). Section 5b (68 statements in exams, mind, methods, forecasts and library) is a second pass.

Answer by id: `X....` for an exact-check hit, `A....` for a statement. The JSON file beside this one holds every statement, candidate and record, one per line.

Quoted lines show wikilinks with single brackets (`[slug]`), so that this report adds no links to the repository. The JSON keeps the text as it stands in the file.

How to read a candidate line: cosine score, the study, marks, where it is recorded, the words it shares with the statement, then the recorded text. `fresh` means the statement's file does not name the study anywhere and does not point to the file that records it. A pair is a lead, not a verdict: open the note before changing a line.

## Summary

### Absence statements by folder

| folder | live | record | total |
|---|---|---|---|
| (root) | 0 | 71 | 71 |
| .claude | 0 | 11 | 11 |
| applications | 18 | 0 | 18 |
| cases | 233 | 6 | 239 |
| exams | 55 | 1 | 56 |
| forecasts | 6 | 1 | 7 |
| frontier | 441 | 160 | 601 |
| ledger | 182 | 23 | 205 |
| library | 2077 | 4 | 2081 |
| map | 345 | 4 | 349 |
| methods | 21 | 0 | 21 |
| mind | 31 | 3 | 34 |
| simulations | 0 | 4 | 4 |
| tools | 0 | 1 | 1 |
| **all** | 3409 | 289 | 3698 |

Live statements by kind: bibliographic 1068, critique-absence 258, no-note 351, source-scope 530, substantive 1103, unknown-bin 99.

Records by kind: legend 1, log-file 87, quoted 9, rule-text 29, searched-line 1, searched-paren 6, searched-section 156.

Kinds. `unknown-bin`: a bullet filed under an Unknown heading or label. `substantive`: says no study, test, replication, evidence or measurement exists, or that something is untested, unknown or open. `source-scope`: says what one source holds or what was read of it ("the abstract gives no figure"). `critique-absence`: a source note says no replication or critique was found. `bibliographic`: only no retraction or correction. `no-note`: a named study has no note or is not cited as support.

### Evidence index

1188 library notes; 1153 studies named without a note (1011 by DOI, arXiv, SSRN, PMC, PubMed, OpenAlex, NBER or registry id, the rest by author and year only); 312 request and outside-study lines from HANDOFF.md section 5, W40 and W57; 17741 text chunks.

### Exact checks

| check | hits | detail |
|---|---|---|
| no-note-but-note-exists | 27 live, 46 record | live: 25 by id, 2 by author and year |
| no-critique-but-critique-linked | 174 | 10 contradicted (Y's line matches the kind X denies); 164 later item not recorded, 64 of them with a critique, reply, failure or correction word |
| untested-but-tested-section | 28 in 34 hypothesis units | 8 a note links the unit on a test line; 6 own-text sentences; 14 cited-note designs close to the claim |

### Similarity pairs

- Threshold 0.16 (TF-IDF cosine), top 5 per statement. Strong pair: 0.24 or more.
- Live statements paired: 1202. With at least one candidate: 1008. With none: 194.
- Live pairs at or above the threshold: 3059; at or above the strong threshold: 853, of which fresh: 384.
- Record statements with a candidate: 155 (521 pairs); without: 27. Records are in the JSON only.
- Tuning. The index was asked to find the 938 library notes that live statements already link in the sentence, its two neighbours or the Unknown bullet. These are known true pairs. Share found at each threshold:

| threshold | linked notes scored at or above it | and ranked in the top 10 | live statements with some other candidate |
|---|---|---|---|
| 0.08 | 82% | 65% | 100% |
| 0.10 | 73% | 63% | 99% |
| 0.12 | 64% | 60% | 98% |
| 0.14 | 56% | 53% | 95% |
| 0.16 | 47% | 46% | 89% |
| 0.18 | 40% | 39% | 80% |
| 0.20 | 34% | 33% | 70% |
| 0.24 | 23% | 23% | 50% |
| 0.28 | 15% | 15% | 36% |
| 0.32 | 11% | 11% | 26% |
| 0.40 | 5% | 5% | 15% |

  The threshold 0.16 keeps about half of the known pairs. A lower one adds candidates for nearly every statement and no longer separates them. Similarity misses a study that answers a statement in other words; the exact checks and the Unknown-bin list (every bullet, fresh or not) are there for that reason.

### Cut by machine

- 1070 statements that only say no retraction or correction was found: not paired by similarity (a similar note is not a retraction). Exact check 2 reads them.
- 258 statements in source notes that say no replication, critique or reply was found: not paired by similarity (their neighbours are the same boilerplate in other notes). Exact check 2 reads them.
- 546 source-scope statements (what one abstract, report or book holds, or what was read of it): not paired.
- 440 statements that only say a named study has no note or is not cited as support: not paired. Exact check 1 reads them.
- 1032 candidates dropped because the statement's own paragraph already names the note or study.
- 377 bare `Name 2020` phrases kept out of the evidence index: the name is nowhere marked as an author (no second author, no `et al.`, no bracketed year, no id beside it), so it is most likely a place or an event.
- 746 record ids inside source notes (OpenAlex, PubMed, PMC, or an id on a line about versions, supplements or data) kept out of the evidence index: they are the note's own record, not a second study.
- Evidence text: sentences in source notes that only record what was read or that nothing was found are left out of the chunks.
- Exact check 1 cuts: {"note-linked-in-window": 23, "author-year-title-mismatch": 41, "self": 3}.
- Exact check 2 cuts: {"x-already-links-y": 180, "y-older-than-x": 272, "x-names-y-by-author-and-year": 22}.
- Frontmatter review blocks are not scanned for absence statements (only `claim:` and `unverified_reason`; `--include-frontmatter` adds them as records). They are scanned for study mentions.

## 1. Exact check: a line says no note, and a note exists

27 live hits. Id matches first, then author-and-year matches whose line shares at least two title words with the note (still check that it is the same paper). The fix is usually to link the note and reread the sentence against it.

- **X0058** `library/bench/mogan-2017-synchrony-meta.md:41` [id: doi:10.1162/opmi_a_00067] -> `atwood-2022-expectancy-synchrony` (status verified)
  > Atwood, Schachner and Mehr 2022 (Open Mind 6, 1-11, doi 10.1162/opmi_a_00067; abstract opened on OpenAlex, no note in the library yet) argue that experimenter and participant expectancy may explain the synchrony effect.
- **X0063** `library/bench/rennung-2016-synchrony-prosociality-meta.md:42` [id: doi:10.1162/opmi_a_00067] -> `atwood-2022-expectancy-synchrony` (status verified)
  > Atwood, Schachner and Mehr 2022 (Open Mind 6, 1-11, doi 10.1162/opmi_a_00067; abstract opened on OpenAlex, no note in the library yet) argue that experimenter and participant expectancy may explain the synchrony effect.
- **X0065** `library/bench/schelling-1971-dynamic-models-segregation.md:36` [id: doi:10.1086/507856] -> `bruch-2006-neighborhood-choice` (status verified)
  > Bruch and Mare (2006, American Journal of Sociology, doi 10.1086/507856; abstract opened on OpenAlex, no note yet) report that segregation in such models needs threshold-shaped preferences, and that survey vignettes show smooth preferences instead.
- **X0070** `library/frontier-2020s/hackenburg-2026-ai-out-persuades-experts.md:165` [id: arxiv:2604.03202] -> `caffier-2026-llm-donation-appeals` (status verified)
  > Added earlier by the skeptic: a separate team reports two preregistered experiments (N = 658 and N = 642) in which model-written donation appeals drew larger gifts than human-written ones, with small absolute differences (arXiv 2604.03202, abstract opened at OpenAlex, preprint, no note).
- **X0048** `ledger/claims/rational-herding-and-fragile-cascades.md:28` [id: doi:10.1257/000282805775014317] -> `drehmann-2005-herding-contrarian-internet` (status verified)
  > Drehmann, Oechssler and Roider (2005, doi 10.1257/000282805775014317, abstract opened at https://api.openalex.org/works/doi:10.1257/000282805775014317, no note yet) ran more than 6,400 subjects and found that a flexible market price prevented herding.
- **X0051** `library/bench/anderson-1997-cascades-laboratory.md:34` [id: doi:10.1257/000282805775014317] -> `drehmann-2005-herding-contrarian-internet` (status verified)
  > That paper has no note yet.
- **X0052** `library/bench/banerjee-1992-herd-behavior.md:34` [id: doi:10.1257/000282805775014317] -> `drehmann-2005-herding-contrarian-internet` (status verified)
  > An internet experiment with a flexible market price (Drehmann, Oechssler and Roider 2005, doi 10.1257/000282805775014317; abstract opened on OpenAlex, no note yet) found that the price prevented herding.
- **X0002** `cases/digital/ira-troll-farm-2016.md:186` [id: doi:10.1145/3449164] -> `dutta-2021-ira-contact-behavior` (status draft)
  > An outside find, named here and not used as support: Dutta and colleagues (2021, Proceedings of the ACM on Human-Computer Interaction, CSCW, doi 10.1145/3449164; no library note) report that Twitter users changed their behaviour in the year after first contact from an IRA account, in tweet count, t…
- **X0012** `frontier/frontier-generative-ai-and-synthetic-crowds.md:362` [id: doi:10.1145/3449164] -> `dutta-2021-ira-contact-behavior` (status draft)
  > An outside find with no note, not cited as support, points the other way for behaviour on the platform: Dutta and colleagues 2021 (doi 10.1145/3449164, abstract opened at OpenAlex by the librarian) compared contacted users' tweeting in the year before and after an IRA account first reached them, an…
- **X0037** `frontier/review.md:742` [id: doi:10.1145/3449164] -> `dutta-2021-ira-contact-behavior` (status draft)
  > An outside find with no note, not cited as support, reports changes in contacted users' tweeting in the year after first contact: Dutta and colleagues 2021, doi 10.1145/3449164 (searched: [bail-2020-ira-twitter-attitudes], What it changes in the map, record of 2026-12-20).
- **X0038** `frontier/review.md:895` [id: doi:10.1145/3449164] -> `dutta-2021-ira-contact-behavior` (status draft)
  > An outside find with no note, not cited as support, points the other way for behaviour on the platform: Dutta and colleagues 2021 (doi 10.1145/3449164) report changes in contacted users' tweeting in the year after an IRA account first reached them ([bail-2020-ira-twitter-attitudes], What it chang…
- **X0049** `ledger/claims/troll-farms-shift-opinion.md:111` [id: doi:10.1145/3449164] -> `dutta-2021-ira-contact-behavior` (status draft)
  > Outside find, not in the library and not support: Dutta, Hanscom, Zhang, Han and colleagues (2021, CSCW, doi 10.1145/3449164; abstract opened on OpenAlex 2026-12-20) compared Twitter users' behaviour in the year before and after first contact from an IRA account.
- **X0062** `library/bench/quarantelli-1954-panic.md:34` [id: doi:10.1073/pnas.1207156109] -> `elinder-2012-maritime-disasters` (status verified)
  > Skeptic addition: large-N counter-evidence on the cooperation side exists and has no note yet.
- **X0056** `library/bench/mawson-2005-mass-panic.md:37` [id: doi:10.1073/pnas.0911303107] -> `frey-2010-titanic-lusitania` (status verified)
  > That paper has no note yet.
- **X0044** `ledger/claims/automatic-obedience.md:33` [id: doi:10.1371/journal.pone.0093927] -> `haslam-2014-meta-milgram` (status verified)
  > A synthesis without a note yet, from a team outside the Haslam and Reicher group: Nick Haslam, Loughnan and Perry (2014, doi 10.1371/journal.pone.0093927, abstract opened at https://api.openalex.org/works/doi:10.1371/journal.pone.0093927) pooled 21 conditions (N = 740).
- **X0042** `ledger/claims/anomaly-returns-persist-where-arbitrage-is-costly.md:42` [id: doi:10.1093/rfs/hhy131] -> `hou-2020-replicating-anomalies` (status verified)
  > Rival reading: Hou, Xue and Zhang 2020 (doi 10.1093/rfs/hhy131, abstract opened, no note) report that 65% of 452 anomalies fail a standard test.
- **X0061** `library/bench/perrin-1981-asch-child-of-time.md:35` [id: doi:10.2224/sbp.1990.18.1.7] -> `lalancette-1990-asch-fails-again` (status verified)
  > Skeptic addition: a second failed replication exists and has no note yet.
- **X0054** `library/bench/kirilenko-2017-flash-crash.md:43` [id: doi:10.1287/mnsc.2018.3040] -> `menkveld-2019-flash-crash-fragmented` (status verified)
  > Menkveld and Yueshen (Management Science, 2019, DOI 10.1287/mnsc.2018.3040; abstract opened at OpenAlex, no note yet) give suggestive evidence that a breakdown of cross-market arbitrage made the large seller depend on one venue's liquidity.
- **X0060** `library/bench/navajas-2018-debates.md:40` [id: doi:10.1016/j.cognition.2021.104912] -> `mercier-2022-discussion-crowds-wiser` (status verified)
  > A later study by a different team points the same way: Mercier and Claidiere (2021, Cognition, doi 10.1016/j.cognition.2021.104912; abstract read on PubMed, PMID 34620497, no note yet) had N = 1,958 people discuss in large groups of 22 to 212.
- **X0055** `library/bench/kramer-2014-facebook-emotional-contagion.md:42` [id: doi:10.1080/1369118x.2015.1093525] -> `panger-2015-reassessing-facebook-experiment` (status verified)
  > It has no note in the library.
- **X0050** `ledger/claims/weak-ties-carry-novel-opportunities.md:30` [id: doi:10.1126/science.aau9735] -> `park-2018-long-range-ties` (status verified)
  > One relevant study has no source note.
- **X0047** `ledger/claims/group-polarization-in-deliberation.md:26` [id: doi:10.1177/0192512117692136] -> `strandberg-2017-like-minded-deliberation-norms` (status verified)
  > One paper with no source note bridges the two sides: Strandberg, Himmelroos and Gronlund (2017, International Political Science Review, doi 10.1177/0192512117692136, abstract opened at OpenAlex).
- **X0046** `ledger/claims/echo-chambers-enclose-most-users.md:44` [id: doi:10.12840/issn.2255-4165.028] -> `terren-2021-echo-chambers-systematic-review` (status verified)
  > A systematic review without a source note fits this split.
- **X0072** `library/frontier-2020s/ross-arguedas-2022-echo-chambers-review.md:43` [id: doi:10.12840/issn.2255-4165.028] -> `terren-2021-echo-chambers-systematic-review` (status verified)
  > Added by the skeptic: a peer-reviewed systematic review exists and has no source note yet.
- **X0069** `library/frontier-2020s/brown-2024-loss-aversion-meta-analysis.md:40` [id: doi:10.1016/j.joep.2024.102740] -> `walasek-2024-loss-aversion-meta` (status verified)
  > Walasek, Mullett and Stewart (2024, Journal of Economic Psychology, doi 10.1016/j.joep.2024.102740; abstract opened at https://api.openalex.org/works?search=meta-analysis%20of%20loss%20aversion%20in%20risky%20contexts, no note yet) refitted prospect theory to the few usable datasets of choices betw…
- **X0045** `ledger/claims/collective-effervescence-bonds-ritual-crowds.md:29` [author-year: atwood 2022] -> `atwood-2022-expectancy-synchrony` (status verified)
  > Counter-evidence, not in the library: Atwood, Schachner and Mehr, 2022, Open Mind.
- **X0043** `ledger/claims/anonymity-makes-crowds-antisocial.md:32` [author-year: chu 2026] -> `chu-2026-anonymity-cyber-aggression` (status verified)
  > Not in the library: Chu and colleagues, 2026, Trauma, Violence and Abuse, a meta-analysis.

Record hits: 46 (frontmatter review blocks, Searched lists, logs), in the JSON. Of these, HANDOFF.md request lines whose study now has a note, matched by id: 1.

- **X0001** `HANDOFF.md:202` [doi:10.24963/ijcai.2025/37] -> `abels-2025-hybrid-human-llm-crowds`

## 2. Exact check: a note says none was found, and another note discusses it

174 hits. X is the source note that states the absence. Y is another source note, no older than X, that links X (or names it by id or author and year) and that X never names.

### 2a. Contradicted (10)

Y's sentence uses a word for the very kind X says was not found (X: no replication, Y: replication). Several Y lines say "not a replication": those pass.

- **X0074** X `library/bench/van-knippenberg-2011-embodying.md:39` says none of: critique, retraction. Y `library/bench/van-knippenberg-2013-charisma-critique.md:43` (critique, 2013; via wikilink; words: critique)
  > X: No critique of this specific article was found in the searches run on 2026-12-13.
  > Y: One author's alternative is the group-based account in [van-knippenberg-2011-embodying], so the critique is not neutral between theories.
- **X0075** X `library/frontier-2020s/barrie-2025-llm-data-leakage.md:74` says none of: critique, retraction. Y `library/frontier-2020s/mehdizadeh-2026-llm-naming-topology.md:52` (primary-study, 2026; via wikilink; words: critique)
  > X: No reply from the original authors was found (searched 2026-12-14: OpenAlex works citing W4414855135, cited_by_count 23 with 22 returned by the cites filter; OpenAlex search "Baronchelli Aiello Flint naming game memoriz…
  > Y: It does not address the data-leakage critique in [barrie-2025-llm-data-leakage] (searched the arXiv PDF v1 text for "leak", "contamin", "memoriz" and "Barrie", 2026-12-14).
- **X0076** X `library/frontier-2020s/dim-2025-social-media-analysts-skill.md:131` says none of: critique, retraction. Y `library/frontier-2020s/jin-2026-learning-digital-crowd.md:71` (primary-study, 2026; via wikilink; words: comment)
  > X: No replication or direct critique found among 39 citing works in OpenAlex (searched 2026-12-13).
  > Y: It covers comments, not the long-form articles studied in [dim-2025-social-media-analysts-skill] on the same platform.
- **X0077** X `library/bench/centola-2018-tipping-points.md:98` says none of: replication, retraction. Y `library/frontier-2020s/ashery-2025-llm-conventions.md:123` (primary-study, 2025; via wikilink; words: replicat)
  > X: I found no independent human replication of the naming-game threshold. [mlakar-2026-consistent-minorities-tipping], from another lab, ran a 25% committed share with bots in groups of 12 in a different coordination gam…
  > Y: This is not a human replication of [centola-2018-tipping-points].
- **X0078** X `library/core-50/costello-2024-ai-conspiracy-dialogues.md:80` says none of: replication, retraction. Y `library/frontier-2020s/boissin-2025-ai-perceived-human.md:84` (primary-study, 2025; via wikilink; words: replicat)
  > X: As of 2026-12-13 I found no published replication by a different lab; OpenAlex lists only a preregistration for a replication in Japan (10.17605/osf.io/5kpd4).
  > Y: This is a conceptual replication of [costello-2024-ai-conspiracy-dialogues] by an overlapping author team, so it does not count as independent confirmation.
- **X0079** X `library/core-50/costello-2024-ai-conspiracy-dialogues.md:80` says none of: replication, retraction. Y `library/frontier-2020s/meyer-2024-street-epistemologist-chatbot.md:69` (primary-study, 2024; via wikilink; words: replicat)
  > X: As of 2026-12-13 I found no published replication by a different lab; OpenAlex lists only a preregistration for a replication in Japan (10.17605/osf.io/5kpd4).
  > Y: This is the nearest thing to an independent test found for [costello-2024-ai-conspiracy-dialogues], but it is not a direct replication.
- **X0080** X `library/frontier-2020s/brand-2020-prestige-online.md:40` says none of: replication, retraction. Y `library/frontier-2020s/brand-2021-domain-specific-prestige.md:43` (primary-study, 2021; via wikilink; words: replicat)
  > X: No replication was found.
  > Y: It reuses the quiz design of [brand-2020-prestige-online] with the same lead author, so it extends that study more than it independently replicates it.
- **X0081** X `library/bench/haslam-2014-nothing-by-mere-authority.md:39` says none of: replication, retraction. Y `library/bench/dolinski-2017-electric-shock-2015.md:39` (replication, 2017; via wikilink; words: none, typed replication)
  > X: No independent preregistered replication was found in this search.
  > Y: For the rival explanation see [haslam-2014-nothing-by-mere-authority] and [haslam-2012-contesting-conformity].
- **X0082** X `library/core-50/tetlock-2015-superforecasting.md:45` says none of: replication, retraction. Y `library/frontier-2020s/katsagounos-2021-superforecasting-reality-check.md:121` (replication, 2021; via wikilink; words: none, typed replication)
  > X: No independent replication or published critique was opened; that search stays open, and any claim resting on this source alone is contested at best.
  > Y: Forecasting skill and calibration, see [tetlock-2015-superforecasting].
- **X0083** X `library/frontier-2020s/chu-2020-causal-limits-arbitrage.md:42` says none of: replication, retraction. Y `library/frontier-2020s/jacobs-2020-anomalies-across-globe.md:42` (replication, 2020; via wikilink; words: none, typed replication)
  > X: No direct replication of this paper was found.
  > Y: The abstract reports no direct measure of arbitrage costs by country, so other differences between the US and other markets could contribute. [chu-2020-causal-limits-arbitrage] gives the direct causal test for one barrier, short-sale constraints, inside the US. [muravyev-2025-anomalies-short-sal…

### 2b. Later item not recorded, with a critique word (64)

X denies something else (most often a retraction) and never names Y, while Y's sentence about X carries a critique, reply, failure, challenge or correction word (HANDOFF W50).

- **X0084** X `library/bench/battalio-2006-options-bubble.md:41` says none of: retraction. Y `library/frontier-2020s/chu-2020-causal-limits-arbitrage.md:42` (primary-study, 2020; via wikilink; words: contradict)
  > X: No retraction (OpenAlex record).
  > Y: This is the only causal test of a limit to arbitrage in the library. [muravyev-2025-anomalies-short-sale-costs], an independent team with a different method, agrees that anomaly returns sit in the short leg and are tied to shorting costs. [battalio-2006-options-bubble] argues that shorting was…
- **X0085** X `library/bench/becker-2017-network-dynamics-wisdom.md:41` says none of: retraction. Y `library/frontier-2020s/becker-2021-crowd-classification.md:120` (primary-study, 2021; via wikilink; words: reanalys)
  > X: No retraction (OpenAlex).
  > Y: Becker is first author of [becker-2017-network-dynamics-wisdom], whose data are one of the three reanalysed sets, and Becker and Guilbeault co-wrote [guilbeault-2018-complex-contagions-review] with Centola; hence the centola-lab group.
- **X0086** X `library/bench/becker-2017-network-dynamics-wisdom.md:41` says none of: retraction. Y `library/bench/simoiu-2019-wisdom-at-scale.md:87` (primary-study, 2019; via wikilink; words: contradict)
  > X: No retraction (OpenAlex).
  > Y: Results that social information can help, as in [becker-2017-network-dynamics-wisdom] and [jayles-2017-social-information], are not contradicted: two of the three displays did no harm.
- **X0087** X `library/bench/campbell-2010-getting-it-wrong.md:43` says none of: retraction. Y `library/bench/schwartz-2015-broadcast-hysteria.md:42` (book, 2015; via wikilink; words: critique)
  > X: No retraction or published rebuttal was found in this search.
  > Y: Its direction agrees with the independent critiques [pooley-2013-panic-myth], [socolow-2008-hyped-panic] and [campbell-2010-getting-it-wrong].
- **X0088** X `library/bench/centola-2007-complex-contagions.md:35` says none of: retraction. Y `library/frontier-2020s/wan-2025-reach-reinforcement.md:41` (theory, 2025; via wikilink; words: challeng)
  > X: No retraction (OpenAlex).
  > Y: It extends the argument of [eckles-2024-long-ties] and directly challenges the network half of [centola-2007-complex-contagions] and the reading of [centola-2010-online-network-experiment] as a general rule.
- **X0089** X `library/bench/centola-2010-online-network-experiment.md:34` says none of: retraction. Y `library/frontier-2020s/wan-2025-reach-reinforcement.md:41` (theory, 2025; via wikilink; words: challeng)
  > X: No retraction (OpenAlex).
  > Y: It extends the argument of [eckles-2024-long-ties] and directly challenges the network half of [centola-2007-complex-contagions] and the reading of [centola-2010-online-network-experiment] as a general rule.
- **X0090** X `library/bench/centola-2018-tipping-points.md:98` says none of: replication, retraction. Y `library/bench/efferson-2019-harmful-traditions.md:48` (theory, 2019; via wikilink; words: challeng)
  > X: I found no independent human replication of the naming-game threshold. [mlakar-2026-consistent-minorities-tipping], from another lab, ran a 25% committed share with bots in groups of 12 in a different coordination gam…
  > Y: It challenges the reading of [centola-2018-tipping-points] as a fixed share that flips any convention, and it agrees with the payoff-dependent thresholds in [andreoni-2021-social-tipping].
- **X0091** X `library/bench/cohen-cole-2008-obesity-contagious.md:38` says none of: retraction. Y `library/bench/christakis-2013-social-contagion-theory.md:39` (review, 2013; via wikilink; words: reply)
  > X: No retraction listed.
  > Y: This is the reply to [shalizi-2011-homophily-contagion], [lyons-2011-evidence-poor-medicine], [cohen-cole-2008-obesity-contagious] and [cohen-cole-2008-implausible-network-effects].
- **X0092** X `library/bench/fowler-2008-spread-happiness.md:39` says none of: retraction. Y `library/bench/christakis-2013-social-contagion-theory.md:39` (review, 2013; via wikilink; words: criticis)
  > X: No retraction is listed.
  > Y: It is written by the authors under criticism, so it is not independent support for [christakis-2007-spread-obesity] or [fowler-2008-spread-happiness].
- **X0093** X `library/bench/godinho-de-matos-2016-culling-the-herd.md:40` says none of: replication, retraction. Y `library/bench/lederrey-2018-when-sheep-shop.md:39` (primary-study, 2018; via wikilink; words: correction)
  > X: No replication was found in OpenAlex searches on 2026-12-13.
  > Y: It conflicts with the quick correction in [godinho-de-matos-2016-culling-the-herd].
- **X0094** X `library/bench/gronlund-2015-enclave-deliberation.md:55` says none of: retraction. Y `library/frontier-2020s/hobolt-2023-partisan-echo-chambers.md:43` (large-preregistered, 2023; via wikilink; words: contradict)
  > X: No retraction found.
  > Y: It does not contradict [gronlund-2015-enclave-deliberation], where like-minded groups worked under deliberative rules.
- **X0095** X `library/bench/guilbeault-2018-complex-contagions-review.md:35` says none of: retraction. Y `library/frontier-2020s/becker-2021-crowd-classification.md:120` (primary-study, 2021; via wikilink; words: reanalys)
  > X: No retraction (OpenAlex).
  > Y: Becker is first author of [becker-2017-network-dynamics-wisdom], whose data are one of the three reanalysed sets, and Becker and Guilbeault co-wrote [guilbeault-2018-complex-contagions-review] with Centola; hence the centola-lab group.
- **X0096** X `library/bench/haghani-2019-panic-irrationality-herding.md:35` says none of: retraction. Y `library/frontier-2020s/fletcher-2024-understanding-mass-panic.md:56` (theory, 2024; via wikilink; words: fail)
  > X: Crossref lists no correction or retraction.
  > Y: Withdrawing deposits from a failing bank or stocking up before a shortage can be a sensible response to what others are doing, which is the definitional problem set out in [haghani-2019-panic-irrationality-herding].
- **X0097** X `library/bench/hatfield-1994-emotional-contagion.md:35` says none of: retraction. Y `library/bench/parkinson-2011-interpersonal-emotion-transfer.md:36` (review, 2011; via wikilink; words: criticis)
  > X: No retraction.
  > Y: The mimicry view under criticism is [hatfield-1994-emotional-contagion].
- **X0098** X `library/bench/helbing-2012-love-parade.md:41` says none of: retraction. Y `library/frontier-2020s/gerlach-2021-loveparade-ursachen.md:125` (report, 2021; via wikilink; words: fail)
  > X: No retraction on the record.
  > Y: It agrees with [helbing-2012-love-parade] on systemic failure.
- **X0099** X `library/bench/helbing-2012-love-parade.md:41` says none of: retraction. Y `library/frontier-2020s/haghani-2023-swiss-cheese-crowd-safety.md:55` (review, 2023; via wikilink; words: fail)
  > X: No retraction on the record.
  > Y: Putting weight on the public's own preparedness can shift attention from organisers, which is the failure documented in [hillsborough-independent-panel-2012-report] and [helbing-2012-love-parade].
- **X0100** X `library/bench/henrich-2001-evolution-of-prestige.md:41` says none of: retraction. Y `library/frontier-2020s/chellappoo-2020-rethinking-prestige.md:43` (critique, 2020; via wikilink; words: critique)
  > X: No retraction (OpenAlex).
  > Y: It is the most direct critique of [henrich-2001-evolution-of-prestige] in the library.
- **X0101** X `library/bench/henrich-2001-evolution-of-prestige.md:41` says none of: retraction. Y `library/frontier-2020s/durkee-2020-status-allocation.md:35` (primary-study, 2020; via wikilink; words: challeng)
  > X: No retraction (OpenAlex).
  > Y: The result challenges the dominance route in [henrich-2001-evolution-of-prestige].
- **X0102** X `library/bench/isenberg-1986-group-polarization-meta.md:39` says none of: retraction. Y `library/frontier-2020s/luskin-2022-deliberative-distortions.md:45` (primary-study, 2022; via wikilink; words: refut)
  > X: No retraction found.
  > Y: The groups are not self-selected like-minded groups, so the result limits the polarization claim; it does not refute the laboratory effect in [isenberg-1986-group-polarization-meta] or the like-minded field result in [schkade-2010-deliberation-extremism].
- **X0103** X `library/bench/jayles-2017-social-information.md:35` says none of: retraction. Y `library/bench/simoiu-2019-wisdom-at-scale.md:87` (primary-study, 2019; via wikilink; words: contradict)
  > X: No retraction (OpenAlex).
  > Y: Results that social information can help, as in [becker-2017-network-dynamics-wisdom] and [jayles-2017-social-information], are not contradicted: two of the three displays did no harm.
- **X0104** X `library/bench/lalancette-1990-asch-fails-again.md:40` says none of: retraction. Y `library/frontier-2020s/bailey-2022-weight-of-advice-meta.md:55` (meta-analysis, 2022; via wikilink; words: fail)
  > X: OpenAlex flags no retraction.
  > Y: Compare [baron-1996-task-importance] and the null in [lalancette-1990-asch-fails-again].
- **X0105** X `library/bench/lehoucq-2016-does-nonviolence-work.md:43` says none of: retraction. Y `library/bench/pinckney-2016-nonviolent-discipline.md:41` (report, 2016; via wikilink; words: critique)
  > X: No retraction on the record.
  > Y: Its finding does bear on the selection critique in [lehoucq-2016-does-nonviolence-work]: regime behaviour shapes tactics.
- **X0106** X `library/bench/lewandowsky-2019-science-by-social-media.md:108` says none of: replication, retraction. Y `library/frontier-2020s/go-2026-coordinated-llm-comments.md:66` (primary-study, 2026; via wikilink; words: comment)
  > X: No direct replication found.
  > Y: Its nearest predecessor on comments and consensus is [lewandowsky-2019-science-by-social-media], which used human-written comments and measured perceived consensus directly.
- **X0107** X `library/bench/lohmann-1994-informational-cascades.md:42` says none of: retraction. Y `library/bench/pfaff-2003-exit-voice-dynamics.md:43` (primary-study, 2003; via wikilink; words: challeng)
  > X: OpenAlex lists no retraction.
  > Y: The paper challenges accounts that explain the Leipzig marches by information alone, as in [lohmann-1994-informational-cascades], because it makes the exit wave of 1989 a cause.
- **X0108** X `library/bench/mellers-2015-superforecasters.md:46` says none of: retraction. Y `library/frontier-2020s/grossmann-2023-societal-change-forecasts.md:51` (large-preregistered, 2023; via wikilink; words: contradict)
  > X: No retraction (OpenAlex).
  > Y: It does not contradict [mellers-2015-superforecasters]: that work selects the best individuals, this one scores the average expert team.
- **X0109** X `library/bench/muchnik-2013-social-influence-bias.md:35` says none of: retraction. Y `library/bench/godinho-de-matos-2016-culling-the-herd.md:40` (primary-study, 2016; via wikilink; words: comment)
  > X: Crossref lists no retraction.
  > Y: It stands against lasting effects in [muchnik-2013-social-influence-bias], where the items were user comments on a news site, not priced goods.
- **X0110** X `library/bench/pooley-2013-panic-myth.md:43` says none of: correction. Y `library/bench/schwartz-2015-broadcast-hysteria.md:42` (book, 2015; via wikilink; words: critique)
  > X: No correction is shown on the page.
  > Y: Its direction agrees with the independent critiques [pooley-2013-panic-myth], [socolow-2008-hyped-panic] and [campbell-2010-getting-it-wrong].
- **X0111** X `library/bench/sawaoka-2018-paradox-viral-outrage.md:34` says none of: replication, retraction. Y `library/bench/johnen-2018-digital-outcry.md:43` (primary-study, 2018; via wikilink; words: comment)
  > X: No independent replication was found in this search.
  > Y: This matches [sawaoka-2018-paradox-viral-outrage], where observers judged commenters more harshly as the crowd grew.
- **X0112** X `library/bench/schkade-2010-deliberation-extremism.md:42` says none of: replication, retraction. Y `library/frontier-2020s/luskin-2022-deliberative-distortions.md:45` (primary-study, 2022; via wikilink; words: refut)
  > X: No direct independent replication was found.
  > Y: The groups are not self-selected like-minded groups, so the result limits the polarization claim; it does not refute the laboratory effect in [isenberg-1986-group-polarization-meta] or the like-minded field result in [schkade-2010-deliberation-extremism].
- **X0113** X `library/bench/shalizi-2011-homophily-contagion.md:39` says none of: retraction. Y `library/bench/lyons-2011-evidence-poor-medicine.md:39` (critique, 2011; via wikilink; words: reply)
  > X: No retraction listed.
  > Y: The authors' reply is [christakis-2013-social-contagion-theory], which defends the models as informative while conceding known limits. [vanderweele-2011-sensitivity-contagion] is more favourable to the obesity result than Lyons is. [shalizi-2011-homophily-contagion] reaches a compatible concl…
- **X0114** X `library/bench/socolow-2008-hyped-panic.md:38` says none of: correction. Y `library/bench/schwartz-2015-broadcast-hysteria.md:42` (book, 2015; via wikilink; words: critique)
  > X: No correction found.
  > Y: Its direction agrees with the independent critiques [pooley-2013-panic-myth], [socolow-2008-hyped-panic] and [campbell-2010-getting-it-wrong].
- **X0115** X `library/bench/sornette-2003-stock-markets-crash.md:35` says none of: retraction. Y `library/bench/chang-2006-bayesian-log-periodic.md:48` (critique, 2006; via wikilink; words: replies)
  > X: No retraction (OpenAlex record, https://api.openalex.org/works/doi:10.1515/9781400829552).
  > Y: Replies from the group behind [sornette-2003-stock-markets-crash] were not searched in depth.
- **X0116** X `library/bench/stephan-2008-why-civil-resistance-works.md:39` says none of: retraction. Y `library/bench/kadivar-2018-unarmed-collective-violence.md:41` (primary-study, 2018; via wikilink; words: contradict)
  > X: No retraction found.
  > Y: The outcome is liberalisation, not campaign success as coded in [stephan-2008-why-civil-resistance-works], so the two results do not contradict each other number for number.
- **X0117** X `library/bench/van-de-rijt-2019-self-correcting.md:34` says none of: retraction. Y `library/frontier-2020s/epstein-2021-local-trends.md:34` (replication, 2021; via wikilink; words: challeng, fail, replicat)
  > X: Crossref and OpenAlex show no retraction.
  > Y: I found no failed replication of the Music Lab in OpenAlex searches on 2026-12-13; the main challenge remains [van-de-rijt-2019-self-correcting].
- **X0118** X `library/bench/van-den-bulte-2001-medical-innovation-revisited.md:40` says none of: retraction. Y `library/bench/greenhalgh-2004-diffusion-service-organizations.md:41` (review, 2004; via wikilink; words: fail)
  > X: OpenAlex shows no retraction.
  > Y: For causal tests of the interpersonal part of diffusion theory, see [banerjee-2013-diffusion-microfinance]; for a failed re-test of a classic case, see [van-den-bulte-2001-medical-innovation-revisited].
- **X0119** X `library/bench/van-knippenberg-2013-charisma-critique.md:43` says none of: retraction. Y `library/frontier-2020s/antonakis-2021-charismatic-speech.md:41` (primary-study, 2021; via wikilink; words: critique)
  > X: OpenAlex lists the record as not retracted, with about 1,750 citations.
  > Y: It answers the measurement critique in [van-knippenberg-2013-charisma-critique] and the design critique in [antonakis-2010-causal-claims] by manipulating speech.
- **X0120** X `library/bench/vanderweele-2011-sensitivity-contagion.md:38` says none of: retraction. Y `library/bench/lyons-2011-evidence-poor-medicine.md:39` (critique, 2011; via wikilink; words: reply)
  > X: No retraction listed.
  > Y: The authors' reply is [christakis-2013-social-contagion-theory], which defends the models as informative while conceding known limits. [vanderweele-2011-sensitivity-contagion] is more favourable to the obesity result than Lyons is. [shalizi-2011-homophily-contagion] reaches a compatible concl…
- **X0121** X `library/bench/weizsacker-2010-follow-others.md:34` says none of: retraction. Y `library/frontier-2020s/bikhchandani-2024-cascades-social-learning.md:40` (review, 2024; via wikilink; words: challeng)
  > X: Crossref lists no retraction.
  > Y: For empirical challenges see [weizsacker-2010-follow-others] and [ziegelmeyer-2010-fragility-cascades].
- **X0122** X `library/bench/ziegelmeyer-2010-fragility-cascades.md:41` says none of: replication, retraction. Y `library/frontier-2020s/bikhchandani-2024-cascades-social-learning.md:40` (review, 2024; via wikilink; words: challeng)
  > X: No replication of this specific design was found in my searches on 2026-12-13.
  > Y: For empirical challenges see [weizsacker-2010-follow-others] and [ziegelmeyer-2010-fragility-cascades].
- **X0123** X `library/core-50/drury-2018-emergency-identity.md:36` says none of: retraction. Y `library/frontier-2020s/dezecache-2021-mass-shooting.md:35` (primary-study, 2021; via wikilink; words: challeng)
  > X: OpenAlex lists no retraction (https://api.openalex.org/works/doi:10.1080/10463283.2018.1471948).
  > Y: The paper also challenges the identity explanation in [drury-2018-emergency-identity] by showing that exits and cover predict helping.
- **X0124** X `library/core-50/gonzalez-bailon-2023-ideological-segregation.md:51` says none of: retraction. Y `library/frontier-2020s/freiling-2025-industry-control-reply.md:50` (critique, 2025; via wikilink; words: criticis)
  > X: No retraction or correction (OpenAlex flag is false; Crossref `updated-by` is empty, rechecked by the skeptic on 2026-12-13).
  > Y: The papers under criticism are [guess-2023-feed-algorithms], [guess-2023-reshares], [nyhan-2023-like-minded-sources] and [gonzalez-bailon-2023-ideological-segregation].
- **X0125** X `library/core-50/guess-2023-feed-algorithms.md:35` says none of: retraction. Y `library/frontier-2020s/bagchi-2024-algorithms-curb-misinformation.md:42` (critique, 2024; via wikilink; words: critique)
  > X: No retraction (OpenAlex flag is false).
  > Y: A short critique of [guess-2023-feed-algorithms], posted on arXiv on 27 September 2024.
- **X0126** X `library/core-50/guess-2023-feed-algorithms.md:35` says none of: retraction. Y `library/frontier-2020s/freiling-2025-industry-control-reply.md:50` (critique, 2025; via wikilink; words: criticis)
  > X: No retraction (OpenAlex flag is false).
  > Y: The papers under criticism are [guess-2023-feed-algorithms], [guess-2023-reshares], [nyhan-2023-like-minded-sources] and [gonzalez-bailon-2023-ideological-segregation].
- **X0127** X `library/core-50/guess-2023-reshares.md:47` says none of: retraction. Y `library/frontier-2020s/freiling-2025-industry-control-reply.md:50` (critique, 2025; via wikilink; words: criticis)
  > X: No retraction or correction (OpenAlex flag is false; Crossref `updated-by` is empty, rechecked by the skeptic on 2026-12-13).
  > Y: The papers under criticism are [guess-2023-feed-algorithms], [guess-2023-reshares], [nyhan-2023-like-minded-sources] and [gonzalez-bailon-2023-ideological-segregation].
- **X0128** X `library/core-50/henrich-2016-secret-of-our-success.md:36` says none of: retraction. Y `library/bench/muthukrishna-2016-conformist-transmission.md:42` (primary-study, 2016; via wikilink; words: critique)
  > X: No retraction issue applies to a trade book.
  > Y: The third author is a leading proponent of the theory, so this is not independent of [henrich-2016-secret-of-our-success]. [efferson-2008-conformists-mavericks] found many non-conformists. [acerbi-2016-conformity-signatures] shows that population-level curves can mimic conformity. [eriksson-…
- **X0129** X `library/core-50/mcphail-1991-madding-crowd.md:37` says none of: retraction. Y `library/bench/waddington-2008-madness-mob.md:40` (critique, 2008; via wikilink; words: critique)
  > X: No retraction is listed in OpenAlex or Crossref.
  > Y: First, it shows the group mind idea still had academic defenders in the 2000s, so the critique in [mcphail-1991-madding-crowd] had not ended the debate.
- **X0130** X `library/core-50/nyhan-2023-like-minded-sources.md:48` says none of: retraction. Y `library/frontier-2020s/freiling-2025-industry-control-reply.md:50` (critique, 2025; via wikilink; words: criticis)
  > X: No retraction (OpenAlex flag is false).
  > Y: The papers under criticism are [guess-2023-feed-algorithms], [guess-2023-reshares], [nyhan-2023-like-minded-sources] and [gonzalez-bailon-2023-ideological-segregation].
- **X0131** X `library/core-50/richerson-2004-not-by-genes-alone.md:42` says none of: retraction. Y `library/bench/eriksson-2007-conformist-critique.md:42` (critique, 2007; via wikilink; words: challeng)
  > X: No retraction notice was found in Crossref.
  > Y: This is the main theoretical challenge to the conformist-bias account in [richerson-2004-not-by-genes-alone].
- **X0132** X `library/core-50/sherif-1936-social-norms.md:37` says none of: retraction. Y `library/bench/abrams-1990-self-categorization-influence.md:44` (primary-study, 1990; via wikilink; words: critique)
  > X: No retraction or failed replication was found in the OpenAlex and Crossref searches run for this note.
  > Y: It is the strongest critique of reading [sherif-1936-social-norms] as pure information use.
- **X0133** X `library/core-50/shiller-2019-narrative-economics.md:36` says none of: retraction. Y `library/frontier-2020s/roos-2024-narratives-economics.md:42` (review, 2024; via wikilink; words: critique)
  > X: No retraction is flagged in Crossref or OpenAlex.
  > Y: The critique bears directly on [shiller-2019-narrative-economics], whose evidence leans on word and phrase counts, and on topic-based studies such as [bybee-2023-narrative-asset-pricing].
- **X0134** X `library/core-50/sunstein-2009-going-to-extremes.md:36` says none of: replication, retraction. Y `library/bench/gronlund-2015-enclave-deliberation.md:55` (primary-study, 2015; via wikilink; words: contradict)
  > X: The book's own deliberation experiment is a single study by the author's team; no independent replication of it was found in this check.
  > Y: It directly contradicts the general reading of [schkade-2010-deliberation-extremism] and [sunstein-2009-going-to-extremes] that like-minded deliberation produces extremism.
- **X0135** X `library/core-50/vosoughi-2018-true-false-news.md:55` says none of: retraction. Y `library/frontier-2020s/prollochs-2021-emotions-rumors.md:86` (primary-study, 2021; via wikilink; words: replies)
  > X: No retraction or correction (OpenAlex flag is false; Crossref `updated-by` is empty, rechecked by the skeptic on 2026-12-13).
  > Y: The closer comparison is [vosoughi-2018-true-false-news], which also coded emotions in replies on the same cascades; the two share both data and measure, so they are not independent checks of each other.
- **X0136** X `library/core-50/watts-2002-global-cascades.md:36` says none of: retraction. Y `library/core-50/rogers-2003-diffusion-innovations.md:36` (book, 2003; via wikilink; words: challeng)
  > X: OpenAlex flags no retraction.
  > Y: From within this library, [watts-2002-global-cascades] and the Watts and Dodds simulations challenge the weight Rogers puts on opinion leaders, and [centola-2018-how-behavior-spreads] challenges the idea that all innovations spread by simple exposure.
- **X0137** X `library/frontier-2020s/andreoni-2021-social-tipping.md:53` says none of: retraction. Y `library/frontier-2020s/ehret-2022-group-identities-tipping.md:69` (primary-study, 2022; via wikilink; words: fail)
  > X: No retraction (OpenAlex).
  > Y: It agrees with [andreoni-2021-social-tipping] that tipping is real in neutral coordination settings and fails when deviation is costly, here in identity terms.
- **X0138** X `library/frontier-2020s/anisin-2020-debunking-nonviolent-myths.md:56` says none of: replication. Y `library/frontier-2020s/chenoweth-2020-three-point-five-rule.md:43` (report, 2020; via wikilink; words: critique)
  > X: His own coding has not been independently replicated.
  > Y: Data critiques of the parent dataset are in [anisin-2020-debunking-nonviolent-myths].
- **X0139** X `library/frontier-2020s/benmelech-2023-branch-density-runs.md:44` says none of: retraction. Y `library/frontier-2020s/cipriani-2024-tracing-bank-runs.md:148` (primary-study, 2024; via wikilink; words: comment)
  > X: No retraction: OpenAlex `is_retracted` is false and Crossref shows no update notice.
  > Y: The introduction suggests that a falling share price may be amplified by social-media commentary tied to a listed bank's ticker symbol, citing [cookson-2026-social-media-bank-run] (p. 3), and the literature review describes that study and the branch-density study [benmelech-2023-branch-density-r…
- **X0140** X `library/frontier-2020s/budak-2024-misinformation-harms.md:41` says none of: retraction. Y `library/frontier-2020s/altay-2026-misinformation-prevalence-review.md:95` (review, 2026; via wikilink; words: comment)
  > X: No retraction (OpenAlex).
  > Y: A related 2024 Nature comment by Ecker and colleagues is recorded under [budak-2024-misinformation-harms].
- **X0141** X `library/frontier-2020s/burton-2021-reconsidering-moral-contagion.md:35` says none of: retraction. Y `library/frontier-2020s/marwick-2021-networked-harassment.md:41` (theory, 2021; via wikilink; words: challeng)
  > X: No retraction (OpenAlex).
  > Y: The moral contagion finding it builds on has been challenged in [burton-2021-reconsidering-moral-contagion].
- **X0142** X `library/frontier-2020s/conelea-2022-call-for-caution.md:42` says none of: correction. Y `library/frontier-2020s/hartung-2025-msmi-tic-followup.md:45` (primary-study, 2025; via wikilink; words: critique)
  > X: No correction listed at Crossref.
  > Y: The critique in [conelea-2022-call-for-caution] of the outbreak framing still applies.
- **X0143** X `library/frontier-2020s/eckles-2024-long-ties.md:35` says none of: retraction. Y `library/frontier-2020s/wan-2025-reach-reinforcement.md:41` (theory, 2025; via wikilink; words: challeng)
  > X: No retraction (OpenAlex).
  > Y: It extends the argument of [eckles-2024-long-ties] and directly challenges the network half of [centola-2007-complex-contagions] and the reading of [centola-2010-online-network-experiment] as a general rule.
- **X0144** X `library/frontier-2020s/gric-2023-sentiment-meta-analysis.md:43` says none of: retraction. Y `library/frontier-2020s/leong-2025-sentiment-replication.md:43` (replication, 2025; via wikilink; words: correction)
  > X: No retraction (OpenAlex record).
  > Y: [gric-2023-sentiment-meta-analysis] covers survey measures, a different instrument, and finds a smaller effect after bias correction.
- **X0145** X `library/frontier-2020s/haghani-2023-swiss-cheese-crowd-safety.md:55` says none of: retraction. Y `library/frontier-2020s/murray-2024-astroworld-crisis-management.md:44` (primary-study, 2024; via wikilink; words: fail)
  > X: No retraction (OpenAlex record).
  > Y: It supports reading the event as a management failure, in line with [haghani-2023-swiss-cheese-crowd-safety].
- **X0146** X `library/frontier-2020s/maier-2022-nudging-publication-bias.md:37` says none of: retraction. Y `library/frontier-2020s/barton-2022-scarcity-meta.md:42` (meta-analysis, 2022; via wikilink; words: correction)
  > X: No retraction is listed.
  > Y: Whether the estimate survives correction for publication bias was not verified; [maier-2022-nudging-publication-bias] shows how large that correction can be in a neighbouring field.
- **X0147** X `library/frontier-2020s/modirrousta-galian-2023-gamified-inoculation.md:40` says none of: retraction. Y `library/frontier-2020s/lu-2023-inoculation-meta.md:126` (meta-analysis, 2023; via wikilink; words: re-analys)
  > X: No retraction found.
  > Y: The same lab re-analysed five game studies with ROC methods and found no discrimination gain, only more "false" answers to everything ([modirrousta-galian-2023-gamified-inoculation]).

### 2c. Later item not recorded, weaker (100)

Y's sentence has only a replication word, or Y is typed replication or critique and links X with no such word. One line each; details in the JSON.

- X0148 X `anderson-1997-cascades-laboratory` <- Y `noth-2002-cascades-overconfidence`:40 (replication-word)
- X0149 X `burger-2009-replicating-milgram` <- Y `perry-2019-credibility-incredulity`:38 (replication-word)
- X0150 X `gal-2018-loss-of-loss-aversion` <- Y `ruggeri-2020-prospect-theory-replication`:36 (replication-word)
- X0151 X `galton-1907-vox-populi` <- Y `simoiu-2019-wisdom-at-scale`:87 (replication-word)
- X0152 X `hung-2001-cascades-replication` <- Y `noth-2002-cascades-overconfidence`:40 (replication-word)
- X0153 X `macy-2019-opinion-cascades` <- Y `epstein-2021-local-trends`:37 (replication-word)
- X0154 X `packer-2008-systematic-disobedience` <- Y `haslam-2014-nothing-by-mere-authority`:39 (replication-word)
- X0155 X `bond-1996-culture-conformity` <- Y `mori-2010-asch-without-confederates`:35 (replication-word)
- X0156 X `brady-2017-moral-contagion` <- Y `rebasso-2026-moral-content-selection`:39 (replication-word)
- X0157 X `salganik-2006-music-lab` <- Y `epstein-2021-local-trends`:34 (replication-word)
- X0158 X `brady-2025-moral-contagion-replication` <- Y `rebasso-2026-moral-content-selection`:39 (replication-word)
- X0159 X `genschow-2021-door-in-the-face-replication` <- Y `cialdini-2021-influence`:38 (replication-word)
- X0160 X `bond-2012-real-effects-financial-markets` <- Y `notturno-2013-soros-popper`:43 (typed-only)
- X0161 X `brewer-1999-ingroup-love` <- Y `brown-2000-social-identity-theory`:45 (typed-only)
- X0162 X `brunnermeier-2004-hedge-funds-bubble` <- Y `battalio-2006-options-bubble`:43 (typed-only)
- X0163 X `brunnermeier-2009-market-funding-liquidity` <- Y `wardlaw-2020-flow-pressure`:44 (typed-only)
- X0164 X `centola-2010-online-network-experiment` <- Y `shalizi-2011-homophily-contagion`:39 (typed-only)
- X0165 X `chenoweth-2011-why-civil-resistance-works` <- Y `lehoucq-2016-does-nonviolence-work`:33 (typed-only)
- X0166 X `coviello-2014-detecting-emotional-contagion` <- Y `kross-2019-counting-emotion-words`:34 (typed-only)
- X0167 X `coviello-2014-detecting-emotional-contagion` <- Y `panger-2015-reassessing-facebook-experiment`:39 (typed-only)
- X0168 X `efferson-2008-conformists-mavericks` <- Y `acerbi-2016-conformity-signatures`:40 (typed-only)
- X0169 X `ferrara-2015-measuring-emotional-contagion` <- Y `kross-2019-counting-emotion-words`:34 (typed-only)
- X0170 X `ferrara-2015-measuring-emotional-contagion` <- Y `panger-2015-reassessing-facebook-experiment`:39 (typed-only)
- X0171 X `fischer-2011-bystander-meta-analysis` <- Y `kassin-2017-killing-kitty-genovese`:39 (typed-only)
- X0172 X `friend-1990-asch-misinterpretation` <- Y `acerbi-2016-conformity-signatures`:46 (typed-only)
- X0173 X `friend-1990-asch-misinterpretation` <- Y `schweingruber-2005-crowd-myths`:34 (typed-only)
- X0174 X `garber-1989-tulipmania` <- Y `french-2006-dutch-monetary-tulipmania`:42 (typed-only)
- X0175 X `gigerenzer-2004-dread-risk` <- Y `sheppard-2006-panic-prone-public`:42 (typed-only)
- X0176 X `granovetter-1973-weak-ties` <- Y `dodds-2003-global-social-search`:43 (typed-only)
- X0177 X `haslam-2014-nothing-by-mere-authority` <- Y `haslam-2019-rethinking-cruelty`:39 (typed-only)
- X0178 X `hatfield-1994-emotional-contagion` <- Y `dezecache-2015-contagion-limits`:42 (typed-only)
- X0179 X `hatfield-1994-emotional-contagion` <- Y `wagenmakers-2016-facial-feedback-rrr`:37 (typed-only)
- X0180 X `heemeijer-2009-expectations-feedback` <- Y `cross-2013-reflections-soros`:36 (typed-only)
- X0181 X `helbing-2007-crowd-disasters` <- Y `ma-2013-crowd-quakes`:47 (typed-only)
- X0182 X `helbing-2007-crowd-disasters` <- Y `salamati-2016-mina-stampede-intervention`:44 (typed-only)
- X0183 X `helbing-2012-love-parade` <- Y `ma-2013-crowd-quakes`:47 (typed-only)
- X0184 X `janis-1982-groupthink` <- Y `fuller-1998-organizational-tonypandy`:45 (typed-only)
- X0185 X `kramer-2014-facebook-emotional-contagion` <- Y `flick-2015-informed-consent-facebook`:32 (typed-only)
- X0186 X `kramer-2014-facebook-emotional-contagion` <- Y `kross-2019-counting-emotion-words`:34 (typed-only)
- X0187 X `kramer-2014-facebook-emotional-contagion` <- Y `panger-2015-reassessing-facebook-experiment`:29 (typed-only)
- X0188 X `kramer-2014-facebook-emotional-contagion` <- Y `verma-2014-expression-of-concern-kramer`:29 (typed-only)
- X0189 X `manning-2007-kitty-genovese` <- Y `kassin-2017-killing-kitty-genovese`:39 (typed-only)
- X0190 X `mawson-2005-mass-panic` <- Y `sheppard-2006-panic-prone-public`:42 (typed-only)
- X0191 X `mclean-2016-academic-research-predictability` <- Y `hou-2020-replicating-anomalies`:46 (typed-only)
- X0192 X `mercier-2020-not-born-yesterday` <- Y `altay-2023-misinformation-on-misinformation`:49 (typed-only)
- X0193 X `panger-2015-reassessing-facebook-experiment` <- Y `kross-2019-counting-emotion-words`:34 (typed-only)
- X0194 X `reicher-2012-working-toward-experimenter` <- Y `hollander-2017-normalizing-trust`:42 (typed-only)
- X0195 X `romero-2011-hashtag-diffusion` <- Y `st-onge-2023-nonlinear-bias`:40 (typed-only)
- X0196 X `rubin-2005-london-bombings-stress` <- Y `sheppard-2006-panic-prone-public`:42 (typed-only)
- X0197 X `schelling-1971-dynamic-models-segregation` <- Y `windrum-2007-empirical-validation-abm`:41 (typed-only)
- X0198 X `shalizi-2011-homophily-contagion` <- Y `st-onge-2023-nonlinear-bias`:40 (typed-only)
- X0199 X `sias-2004-institutional-herding` <- Y `frey-2014-measuring-fund-herding`:45 (typed-only)
- X0200 X `slovic-1987-perception-of-risk` <- Y `sjoberg-2006-meaning-of-affect`:45 (typed-only)
- X0201 X `stambaugh-2012-short-of-it` <- Y `hou-2020-replicating-anomalies`:52 (typed-only)
- X0202 X `state-2015-equal-sign` <- Y `st-onge-2023-nonlinear-bias`:40 (typed-only)
- X0203 X `tajfel-1971-social-categorization` <- Y `brown-2000-social-identity-theory`:45 (typed-only)
- X0204 X `verma-2014-expression-of-concern-kramer` <- Y `flick-2015-informed-consent-facebook`:43 (typed-only)
- X0205 X `verma-2014-expression-of-concern-kramer` <- Y `meyer-2015-two-cheers-corporate-experimentation`:43 (typed-only)
- X0206 X `weng-2013-virality-community` <- Y `juul-2021-cascade-size-matching`:60 (typed-only)
- X0207 X `wermers-1999-mutual-fund-herding` <- Y `frey-2014-measuring-fund-herding`:42 (typed-only)
- X0208 X `ziegelmeyer-2010-fragility-cascades` <- Y `ziegelmeyer-2013-weizsacker-comment`:39 (typed-only)
- X0209 X `baker-2006-investor-sentiment` <- Y `leong-2025-sentiment-replication`:28 (typed-only)
- X0210 X `baker-2006-investor-sentiment` <- Y `sibley-2016-information-content-sentiment`:34 (typed-only)
- X0211 X `bernays-1928-propaganda` <- Y `murphree-2015-torches-of-freedom`:49 (typed-only)
- X0212 X `gonzalez-bailon-2023-ideological-segregation` <- Y `thorp-2024-context-matters`:43 (typed-only)
- X0213 X `guess-2023-feed-algorithms` <- Y `thorp-2024-context-matters`:43 (typed-only)
- X0214 X `guess-2023-reshares` <- Y `thorp-2024-context-matters`:43 (typed-only)
- X0215 X `haslam-2012-contesting-conformity` <- Y `dolinski-2017-electric-shock-2015`:39 (typed-only)
- X0216 X `kahneman-1979-prospect-theory` <- Y `yechiam-2019-acceptable-losses`:26 (typed-only)
- X0217 X `lebon-1895-crowd` <- Y `couch-1968-collective-behavior-stereotypes`:47 (typed-only)
- X0218 X `mcphail-1991-madding-crowd` <- Y `schweingruber-2005-crowd-myths`:26 (typed-only)
- X0219 X `moscovici-1980-conversion` <- Y `martin-2003-source-status-processing`:41 (typed-only)
- X0220 X `reicher-1984-st-pauls` <- Y `reicher-1985-psychological-theory-intergroup`:45 (typed-only)
- X0221 X `reicher-1984-st-pauls` <- Y `schweingruber-2005-crowd-myths`:34 (typed-only)
- X0222 X `reicher-1984-st-pauls` <- Y `waddington-2008-madness-mob`:40 (typed-only)
- X0223 X `salganik-2006-music-lab` <- Y `salganik-2009-web-experiments-cultural-markets`:36 (typed-only)
- X0224 X `tajfel-1979-intergroup-conflict` <- Y `brown-2000-social-identity-theory`:48 (typed-only)
- X0225 X `tetlock-2015-superforecasting` <- Y `hauenstein-2024-teams-training`:48 (typed-only)
- X0226 X `vosoughi-2018-true-false-news` <- Y `altay-2023-misinformation-on-misinformation`:43 (typed-only)
- X0227 X `allcott-2024-deactivation-2020-election` <- Y `bagchi-2024-algorithms-curb-misinformation`:51 (typed-only)
- X0228 X `allen-2020-fake-news-ecosystem` <- Y `altay-2023-misinformation-on-misinformation`:43 (typed-only)
- X0229 X `altay-2023-misinformation-on-misinformation` <- Y `simon-2023-misinformation-reloaded`:40 (typed-only)
- X0230 X `boehmer-2021-tracking-retail` <- Y `ardia-2025-revisiting-retail-order-imbalance`:31 (typed-only)
- X0231 X `brand-2020-prestige-online` <- Y `chellappoo-2020-rethinking-prestige`:43 (typed-only)
- X0232 X `cinelli-2020-covid-infodemic` <- Y `altay-2023-misinformation-on-misinformation`:43 (typed-only)
- X0233 X `cinelli-2020-covid-infodemic` <- Y `simon-2021-autopsy-of-a-metaphor`:54 (typed-only)
- X0234 X `cipriani-2024-tracing-bank-runs` <- Y `kelly-2025-rushing-to-judgment`:78 (typed-only)
- X0235 X `drolsbach-2023-community-fact-checked` <- Y `altay-2023-misinformation-on-misinformation`:43 (typed-only)
- X0236 X `islam-2020-covid-infodemic-public-health` <- Y `simon-2021-autopsy-of-a-metaphor`:54 (typed-only)
- X0237 X `jiang-2024-bank-fragility-2023` <- Y `kelly-2025-rushing-to-judgment`:90 (typed-only)
- X0238 X `juul-2021-cascade-size-matching` <- Y `altay-2023-misinformation-on-misinformation`:43 (typed-only)
- X0239 X `liang-2024-seoul-crowd-crush` <- Y `su-2024-itaewon-preventable`:45 (typed-only)
- X0240 X `maier-2022-nudging-publication-bias` <- Y `szaszi-2022-no-large-consistent-nudge-effects`:39 (typed-only)
- X0241 X `martino-2022-functional-tic-registry` <- Y `conelea-2022-call-for-caution`:42 (typed-only)
- X0242 X `modirrousta-galian-2023-gamified-inoculation` <- Y `higham-2024-difference-scores-discernment`:50 (typed-only)
- X0243 X `mueller-vahl-2022-social-media-illness` <- Y `conelea-2022-call-for-caution`:31 (typed-only)
- X0244 X `pfander-2025-news-judgements-meta` <- Y `tay-2026-short-format-claims`:46 (typed-only)
- X0245 X `pizarro-2022-collective-effervescence-meta` <- Y `atwood-2022-expectancy-synchrony`:38 (typed-only)
- X0246 X `rathje-2021-outgroup-animosity` <- Y `burton-2021-reconsidering-moral-contagion`:35 (typed-only)
- X0247 X `roozenbeek-2022-inoculation-videos` <- Y `tay-2026-short-format-claims`:46 (typed-only)

## 3. Exact check: a hypothesis that may already be tested

34 hypothesis units (frontier hypothesis files, and cards and ledger claims graded `hypothesis`); 24 have a tested section. Signals: `note-links-unit`, a source note links the unit in a sentence with a test word; `own-text`, the unit states a direct test in a sentence with no negation; `cited-note-design`, a note the unit cites describes a design close to the claim (similarity-assisted: top 3 per unit at or above 0.14).

### `frontier/hypothesis-ai-persuasion-attention-cap.md` (frontier-hypothesis)

Claim: When an accurate, AI-written persuasive message carries an AI label and is offered as one optional item in a feed that people may open or skip, the average attitude shift among everyone offered it, measured two days later, is less than hal…

- **X0248** own-text, line 146 (Why the threshold is one half, not one tenth), phrase `refutes it`
  > Setting the threshold at one half makes the hypothesis easy to refute: uptake above about one half, with openers moved as much as forced readers, refutes it.

### `frontier/hypothesis-blind-first-forecast-gain.md` (frontier-hypothesis)

Claim: On an open forecasting platform whose open display shows the running community median, for binary questions outside corporate earnings that resolve within 6 months of opening, hiding the median, all individual forecasts and the comment thr…

- **X0249** cited-note-design 0.22: `library/frontier-2020s/kontalexi-2026-mean-vs-median.md:72` (Method; theory); shared: show_run, run_median, median, run, show, consensus
  > **Data.** No new experiment. The test of the median predictions reanalyses the experiment of [simoiu-2019-wisdom-at-scale]: its control arm (no information) and its consensus arm, which showed the running median.
- **X0250** cited-note-design 0.16: `library/frontier-2020s/da-2020-harnessing-wisdom-crowds.md:42` (Method; primary-study); shared: corpor_earn, earn, corpor, forecast, user, platform
  > Field data and field experiments on Estimize.com, a platform where users post corporate earnings forecasts. The authors tracked how much public information each user viewed before forecasting. Because viewing is a choice, they then ran experiments with the platform that withheld others' forecasts f…

### `frontier/hypothesis-exchange-helps-mean-hurts-vote.md` (frontier-hypothesis)

Claim: In groups of 35 that see only the average of four neighbours' numeric estimates, twice, after a private first estimate, two things happen between round 1 and round 3, compared with groups that answer three times alone: the error of the gro…

- **X0251** note-links-unit: `library/frontier-2020s/burdea-2025-communication-voting-truth.md:68` (What it changes in the map); the unit cites this note
  > It is a near-test of the vote side of [hypothesis-exchange-helps-mean-hurts-vote] with the opposite sign.
- **X0252** cited-note-design 0.23: `library/bench/becker-2019-wisdom-partisan-crowds.md:36` (Key findings; large-preregistered); shared: error_group, group_mean, mean, error, averag, group
  > Experiment 1: the error of the group mean fell from round 1 to round 3 in every one of the 24 networks, by 35% on average.

### `frontier/hypothesis-fact-check-selection-spread-gap.md` (frontier-hypothesis)

Claim: On one platform over six months, among public posts that make a checkable news claim, two things hold for reshares counted seven days after posting. (a) With author follower count held equal, the reshare edge of false over true posts is la…

- **X0253** note-links-unit: `library/frontier-2020s/allen-2024-vaccine-skeptical-facebook.md:59` (What it changes in the map); the unit cites this note
  > It fits [budak-2024-misinformation-harms] on low average exposure to false content, and it supports [hypothesis-fact-check-selection-spread-gap] in the narrow sense that what fact-checkers flag is not what carries most impact.

### `frontier/hypothesis-forum-fame-dilutes-signal.md` (frontier-hypothesis)

Claim: Take a finance forum other than StockTwits whose count of distinct posting accounts at least doubles within 30 days; call that a surge, starting on the first day of the 30-day window. The claim covers only sets of surges in which establish…

- **X0254** own-text, line 212 (What is already tested), phrase `settle it`
  > They settle it on one platform and one outcome, leave it unsettled on a second, and complicate it on a third, Seeking Alpha, in two studies of two post types.
- **X0255** own-text, line 214 (What is already tested), phrase `Direct test`
  > **Direct test, StockTwits, daily sentiment: confirmed, with a weak formal test.** [cookson-2024-social-signal] related platform sentiment to next-day abnormal returns, 11 months before and after the January 2021 GameStop squeeze, with January 2021 left out.

### `frontier/hypothesis-fresh-falsehood-discernment-gap.md` (frontier-hypothesis)

Claim: In the same readers, discernment between true and false popular articles from low-quality sources, rated within 72 hours of publication and before any published fact-check, is less than half their discernment on matched articles from the s…

- **X0256** cited-note-design 0.35: `library/frontier-2020s/aslett-2023-online-search-misinformation.md:87` (Method; primary-study); shared: popular_articl, hour_public, pipelin, low_qual, hour, fact_check
  > The article pipeline itself was preregistered. Each day, a preregistered rule picked the most popular articles from five streams (liberal and conservative mainstream, liberal and conservative low-quality, low-quality with no clear lean). Respondents saw articles within 24 to 48 hours of publication…
- **X0257** cited-note-design 0.21: `library/frontier-2020s/godel-2021-crowdsourced-fact-checking.md:37` (Method; primary-study); shared: popular_articl, pipelin, low_qual, hour, fact_check, articl
  > Real-time pipeline. On each of 39 study days, a preregistered rule picked the most popular article of the past 24 hours from each of three streams of low-quality sources (left-leaning, right-leaning, no clear lean), using Feedly social-interaction counts. Periods: November 2019 to February 2020, an…
- **X0258** cited-note-design 0.14: `library/frontier-2020s/pfander-2025-news-judgements-meta.md:40` (Method; meta-analysis); shared: fact_check, rat, articl, true, fact, fals
  > A systematic literature review with a preregistered meta-analysis. It pooled 303 effect sizes, taken from 67 experimental articles in which participants rated the accuracy of true headlines and of false headlines that fact-checkers had flagged. The pooled sample is 194,438 participants from 40 coun…

### `frontier/hypothesis-hostility-edge-from-ranking.md` (frontier-hypothesis)

Claim: Over 8 weeks on X, among US users who follow political accounts, the log ratio of users' own engagements with out-party attack posts to their engagements with in-party praise posts is above zero under X's own ranked "For you" feed, and und…

- **X0259** note-links-unit: `library/frontier-2020s/brady-2026-redesigning-algorithms-norms.md:69` (What it changes in the map); the unit cites this note
  > For [hypothesis-hostility-edge-from-ranking]: this is the closest randomized test yet of ranking against time order.
- **X0260** own-text, line 236 (Hypothesis), phrase `already tested`
  > A ranker that researchers build for another platform is a different test, and one such test already exists (see What is already tested).
- **X0261** cited-note-design 0.19: `library/frontier-2020s/gauthier-2026-x-feed-algorithm.md:35` (Method; large-preregistered); shared: order_follow, xs, rank_feed, time_order, rank, order
  > Field experiment run without the platform's cooperation, in summer 2023. Active US users of X were recruited from the YouGov panel and paid to stay on a randomly assigned feed: the ranked "For you" tab or the time-ordered "Following" tab. Because some started on each feed, the design tests two move…

### `frontier/hypothesis-identity-tags-block-tipping.md` (frontier-hypothesis)

Claim: In online groups of 20, each drawn from supporters of one party, that have settled on a convention bearing their own party's label, a scripted committed minority of 25% that holds the other option for 30 rounds after it enters tips the con…

- **X0262** cited-note-design 0.15: `library/bench/centola-2018-tipping-points.md:81` (Method; primary-study); shared: convention, tip, commit, group, shar
  > Committed shares across the 10 groups lay between 15% and 35% (p. 4). The study ran as five trials. Each trial paired two groups of the same size, one with a committed share below 25% and one with a share from 25% to 31% (p. 5; supplement, p. 12).

### `frontier/hypothesis-model-ensembles-share-errors.md` (frontier-hypothesis)

Claim: Take binary questions that open after the training cut-off of every model and resolve within 6 months. Each member forecasts once, within 72 hours of the question opening, from the same question text and background packet, with no search a…

- **X0263** note-links-unit: `library/frontier-2020s/spiro-2026-oracles-fingerprint.md:69` (Cards that depend on it); the unit cites this note
  > [hypothesis-model-ensembles-share-errors] (frontier file; the theorist must add it to "What is already tested").
- **X0264** cited-note-design 0.21: `library/frontier-2020s/khiani-2026-correlated-minds-prereg.md:42` (Method; report); shared: squar_error, panel_mean, forecast_minus, minus, error, panel
  > Primary outcome: "diversification headroom", the effective number of independent forecasters minus one, computed from the correlation of errors (not of forecasts). A model-free version, the ratio of average individual squared error to the squared error of the panel mean, is co-primary because simpl…

### `frontier/hypothesis-network-level-feed-effects.md` (frontier-hypothesis)

Claim: When hostile out-party posts are demoted for 12 weeks in the feeds of every member of a connected cluster, out-party feeling at week 12 warms more per treated person than when the same change reaches only two members of the cluster, drawn…

- **X0265** cited-note-design 0.14: `library/frontier-2020s/rathje-2025-unfollowing-hyperpartisan-influencers.md:47` (Key findings; primary-study); shared: party_feel, party, feel, chang
  > In-party feeling did not change; the polarization index (in-party minus out-party) was not significant in Experiment 2 (p = 0.089) (Experiment 2, main outcomes).

### `frontier/hypothesis-oscillation-onset-warning.md` (frontier-hypothesis)

Claim: In confined standing crowds at venues other than Pamplona, a velocity-spectrum detector of slow collective oscillation, frozen before testing and run on overhead video, fires at least 5 minutes before the first logged fall or injury in mor…

- **X0266** own-text, line 132 (Why it is plausible), phrase `already tested`
  > At Duisburg, waves on the ramp were visible on video minutes before the pile ([gerlach-2021-loveparade-ursachen], section Key findings, pp. 28, 76, 82, 103; see What is already tested).

### `frontier/hypothesis-stockpiling-follows-announcements.md` (frontier-hypothesis)

Claim: Across regions in March and April 2020, daily excess purchases of storable goods were higher in the 10 days that start on the day an internal movement restriction, or official advance guidance about one, was announced for the region than t…

- **X0267** note-links-unit: `library/frontier-2020s/rose-2023-walmart-lockdown-stringency.md:78` (Cards that depend on it); the unit cites this note
  > Relevant to [hypothesis-stockpiling-follows-announcements] (What is already tested) and to cards on panic buying and policy-driven shifts in consumer behaviour.

### `frontier/hypothesis-superspreader-supply-substitution.md` (frontier-hypothesis)

Claim: On X, when posts from the 1,000 top-ranked originators of low-credibility content are hidden on the phone client and desktop browser a heavy consumer uses for X, then in weeks 7 and 8 of hiding that person's views of posts from other, unhi…

- **X0268** note-links-unit: `library/frontier-2020s/thomas-2023-disrupting-hate-deplatforming.md:97` (What it changes in the map); the unit cites this note
  > It bears on [hypothesis-superspreader-supply-substitution]: within Facebook, the average audience member did not replace the lost hate from other sources, while the closest quartile saw more in the short term.
- **X0269** own-text, line 165 (What is already tested), phrase `near-direct test`
  > The Meta experiment is a near-direct test of the old claim.
- **X0270** cited-note-design 0.15: `library/frontier-2020s/jaidka-2026-elite-effect.md:53` (Method; primary-study); shared: phon_client, low_credibil, credibil, client, credibil_content, phon
  > Field experiment on X with a custom phone client, Twilly, that filtered the live timeline on the device. Follow lists were left alone.

### `ledger/claims/short-form-video-shortens-attention.md` (hypothesis-claim)

Claim: Short-form video shortens attention

- **X0271** cited-note-design 0.26: `library/frontier-2020s/tang-2026-short-form-video.md:26` (Method; meta-analysis); shared: form_video, short_form, form, video, short
  > A systematic review and meta-analysis. Seven databases were searched up to 3 January 2026. The abstract reports 58 studies and 96,676 participants.
- **X0272** cited-note-design 0.18: `library/frontier-2020s/nguyen-2025-short-form-video.md:26` (Method; meta-analysis); shared: form_video, short_form, form, video, short
  > A systematic review and meta-analysis of correlational results. The abstract reports 71 studies with 98,299 participants. Effects are pooled as correlations between amount of use and each outcome.
- **X0273** cited-note-design 0.15: `library/frontier-2020s/barton-2025-context-switching-prospective-memory.md:32` (Method; primary-study); shared: form_video, short_form, form, video, short
  > A between-groups experiment with 45 participants and three conditions: unlimited switching between short videos, limited switching, and a control with no video. A combined lexical decision and prospective memory task was given before and after viewing. Linear mixed models compared response time and…

### `map/7-media-digital-crowds/ai/synthetic-consensus.md` (hypothesis-card)

Claim: Coordinated AI accounts that pose as separate people could make a minority view look like the majority view, and real people would then adjust what they say and believe.

- **X0274** note-links-unit: `library/frontier-2020s/spiro-2026-oracles-fingerprint.md:65` (What it changes in the map); THE UNIT DOES NOT CITE THIS NOTE
  > Supports the premise behind [crowd-wisdom-needs-independence] and [synthetic-consensus]: a panel of models from different firms may behave like close to one forecaster.
- **X0275** note-links-unit: `library/frontier-2020s/spiro-2026-oracles-fingerprint.md:70` (Cards that depend on it); THE UNIT DOES NOT CITE THIS NOTE
  > Candidate support for [synthetic-consensus], [wisdom-of-crowds], [forecasting-and-calibration] and the ledger claim [crowd-wisdom-needs-independence], once reviewed.

## 4. Unknown-bin items with a candidate

80 of 99 bullets filed under an Unknown heading or label have at least one candidate at or above 0.16 outside their own paragraph. All are listed, fresh or not: in the gate 5 triage this class failed most often, and the theme files cite so many notes that a study cited in another section can still answer an Unknown.

### `frontier/frontier-collective-intelligence-and-forecasting.md` (7)

- **A0412** line 200, under `Unknown`; triggers: has no note, no human panel, no note, not cited as support
  > Whether language models forecast as well as human crowds, and whether pooling several models gains what pooling people gains.
  - 0.26 `doi:10.1007/978-3-032-11892-9_3, csaszar-2026, husu-2026 (+1 more on the line)` [unlinked mention; other file; paragraph points to that file; in HANDOFF; 9 mentions] at frontier/hypothesis-model-ensembles-share-errors.md:18 (frontmatter: redteam); shared: best_singl, singl_model, beat_best, develop_mean, mean_pairw, model_cut
    > The skeptic's arXiv, Crossref and OpenAlex search (recorded in the Searched section) found near-direct work the file does not know: Spiro 2026 (arXiv 2605.00844, abstract read at the arXiv API): three models from three developers had a mean pairwise forecast-…
  - 0.21 `csaszar-2026` [unlinked mention; other file; paragraph points to that file; recorded as: not cited as support; 3 mentions] at frontier/hypothesis-model-ensembles-share-errors.md:151 (What is already tested); shared: best_singl, singl_model, sever_model, beat_best, model_cut, every_model
    > Other near-tests were found without library notes, so they are not cited as support (see the Searched section): a venture tournament run after every model's cut-off, where neither crowd ensembles nor human-AI teams beat the best single model (Csaszar, Peterso…
  - 0.21 `doi:10.5281/zenodo.22589676, sun-2026` [unlinked mention; other file; paragraph points to that file; design words; 3 mentions] at frontier/hypothesis-model-ensembles-share-errors.md:235 (Searched for a direct test); shared: best_singl, singl_model, superforecast_median, median, best, singl
    > Sun 2026 (Zenodo doi 10.5281/zenodo.22589676): one ForecastBench round; the best single model against the medians of 40 superforecasters and 500 public forecasters; equal-weight pools of model and superforecaster median did worse than that median alone. Media…
- **A0413** line 208, under `Unknown`; triggers: not cited as support, without notes
  > Whether language models, as crowd members, add accuracy to a well-weighted human crowd in a randomized test on one platform.
  - 0.24 `csaszar-2026` [unlinked mention; other file; recorded as: not cited as support; 3 mentions] at frontier/hypothesis-model-ensembles-share-errors.md:151 (What is already tested); shared: set_ups, ups, ups_geopolitic, geopolitic_outcom, model_set, volunt
    > Other near-tests were found without library notes, so they are not cited as support (see the Searched section): a venture tournament run after every model's cut-off, where neither crowd ensembles nor human-AI teams beat the best single model (Csaszar, Peterso…
  - 0.20 `arxiv:2602.01684, csaszar-2026` [unlinked mention; other file; 3 mentions] at frontier/hypothesis-model-ensembles-share-errors.md:18 (frontmatter: redteam); shared: set_ups, ups, ups_geopolitic, geopolitic_outcom, model_set, volunt
    > The skeptic's arXiv, Crossref and OpenAlex search (recorded in the Searched section) found near-direct work the file does not know: Spiro 2026 (arXiv 2605.00844, abstract read at the arXiv API): three models from three developers had a mean pairwise forecast-…
- **A0414** line 209, under `Unknown`
  > Whether blind first entry lowers consensus error on an open forecasting platform outside earnings that shows a running median.
  - 0.17 `welch-2000-herding-security-analysts (2000) Herding among security analysts` [library note; other file; primary-study] at library/bench/welch-2000-herding-security-analysts.md:46 (Replication and critique); shared: earn, consensus, forecast, earn_forecast, lean
    > For earnings forecasts the picture differs: [bernhardt-2006-who-herds] and [chen-2006-analysts-weighting] report analysts leaning away from consensus.
  - 0.18 `doi:10.3386/w35625, chen-2026 (+1 more on the line)` [unlinked mention; other file; paragraph points to that file; recorded as: nearest finds] at frontier/hypothesis-blind-first-forecast-gain.md:49 (frontmatter: redteam_round2); shared: blind_first, blind, earn, platform, first, crowd
    > Nearest finds, abstracts opened at OpenAlex, none a test: Chen and Jin 2026 (NBER w35625), a lab study of public signals crowding out disclosure; Chitiva and Hernandez 2026 (arXiv 2611.34196), a model of platform-selected posts. arXiv API queries were rate-li…
- **A0415** line 210, under `Unknown`
  > Whether the skill that persists is judgment or strategic responding to the scoring rule ([hauenstein-2024-teams-training]) (searched 2026-12-13: OpenAlex 2023 onward, 'superforecasters strategic responding scoring rule skill'; works citing hauenstein-2024 per its note.
  - 0.24 `mellers-2015-superforecasters (2015) Identifying and Cultivating Superforecasters as a Met` [library note; other file; file names it elsewhere; primary-study] at library/bench/mellers-2015-superforecasters.md:46 (Replication and critique); shared: strategic_respond, strategic, respond, skill, superforecast, separ
    > Same project and data as [mellers-2014-forecasting-tournament] and [tetlock-2015-superforecasting], so it adds no independent confirmation. Selection and elite teaming are confounded: persistence may reflect the team setting as well as the person. [hauen…
- **A0416** line 211, under `Unknown`
  > Horizons beyond about one year, and questions of opinion (searched 2026-12-13: OpenAlex 2023 onward, 'long-horizon forecasts accuracy forecasting tournament multi-year', 'accuracy of long-range forecasts decades predictions evaluated', 'wisdom of crowds opinion questions social influence no ground truth experiment'; no test found.
  - 0.18 `sornette-2003-stock-markets-crash (2003) Why Stock Markets Crash: Critical Events in Compl` [library note; other file; book] at library/bench/sornette-2003-stock-markets-crash.md:31 (Key findings); shared: rang_forecast, long_rang, rang, forecast, long
    > The book also offers long-range forecasts, including an end of the growth era near 2050.
  - 0.17 `brier-1950-verification-probability-forecasts (1950) Verification of Forecasts Expressed i` [library note; other file; theory] at library/bench/brier-1950-verification-probability-forecasts.md:44 (Replication and critique); shared: forecast_tourna, tourna, forecast, accuracy
    > The forecasting tournaments in [mellers-2014-forecasting-tournament] and [chang-2016-forecasting-training] report accuracy in Brier scores, so their claims inherit these limits.
  - 0.18 `kim-2023-do-analysts-herd (2023) Do Financial Analysts Herd?` [library note; other file; file names it elsewhere; primary-study] at library/frontier-2020s/kim-2023-do-analysts-herd.md:35 (Key findings); shared: horizon, forecast
    > The result holds across forecast horizons.
  - 0.16 `jayles-2017-social-information (2017) How social information can improve estimation accura` [library note; other file; file names it elsewhere; primary-study] at library/bench/jayles-2017-social-information.md:30 (Key findings); shared: inform_improv, accuracy, soci_inform, soci_influenc, improv, influenc
    > Social influence helped the group improve its collective accuracy.
- **A0417** line 212, under `Unknown`; triggers: no human data
  > Whether adaptive networks help when feedback is slow or noisy, as in most real crowds.
  - 0.20 `request:HANDOFF.md:279` [librarian request; other file] at HANDOFF.md:279 (5. Open librarian requests > 5a. From the phase 5 frontier work > Added 2026-12-19 (recheck batch 1)); shared: adaptiv_network, adaptiv, almaatouq, adapt, best_memb, best
    > almaatouq-2020-adaptive-networks, "What it changes in the map": says the best member could not adapt to the shift at round 11. The paper's statement is about the adapted periods in both halves (rounds 6-10 and 16-20).
- **A0418** line 213, under `Unknown`
  > What happens to a crowd estimate when machine-written inputs are mixed in undisclosed, as if they came from people ([synthetic-consensus]; [schroeder-2026-ai-swarms] is a forecast, not a measurement).
  - 0.24 `doi:10.5281/zenodo.22111945, quadri-2026` [unlinked mention; other file; file names it elsewhere; design words; 9 mentions] at frontier/frontier-collective-intelligence-and-forecasting.md:85 (frontmatter: recheck_r5); shared: written_input, input, machin_written, machin, written
    > scope: "Recheck of theorist_fix_r5 and theorist_fix_r5b (gate 5: Quadri 2026, machine-written inputs with benjamin-2023, the almaatouq-2020 split by experiment and the feedback Unknown)."
  - 0.21 `doi:10.1016/j.finmar.2023.100881, bossaerts-2024` [unlinked mention; other file; file names it elsewhere; design words; recorded as: nearest find; 3 mentions] at frontier/frontier-collective-intelligence-and-forecasting.md:48 (frontmatter: redteam); shared: written_input, input, machin_written, machin, written, add
    > Searched lists, each from a real search on 2026-12-13, added to the Unknown bullets on prediction markets (now naming Bossaerts and colleagues 2024 as an outside field study without a note), persistent skill, horizons and opinion, adaptive networks, and machi…

### `frontier/frontier-crowd-safety-and-dynamics.md` (3)

- **A0435** line 202, under `Unknown`; triggers: no validated transferable threshold was found
  > **A density threshold that transfers between venues and populations.**
  - 0.18 `abels-2025-hybrid-human-llm-crowds (2025) Wisdom from Diversity: Bias Mitigation Through H` [library note; other file; primary-study] at library/frontier-2020s/abels-2025-hybrid-human-llm-crowds.md:62 (Key findings); shared: plus_minus, minus, plus, model, valu, crowd
    > Error agreement (p. 326). Mean Q-statistic 0.387 (plus or minus 0.33) within human groups, 0.855 (plus or minus 0.08) within model groups, and 0.548 (plus or minus 0.31) in mixed groups. The paper calls the mixed value significantly lower than the model value…
  - 0.17 `seyfried-2005-fundamental-diagram (2005) The fundamental diagram of pedestrian movement re` [library note; other file; primary-study] at library/bench/seyfried-2005-fundamental-diagram.md:35 (Key findings); shared: squar_metr, metr, squar, singl
    > The single-file curve agrees with earlier curves for two-dimensional movement in the range from 1 to 5 persons per square metre.
  - 0.17 `haghani-2019-push-shove (2019) When 'push' does not come to 'shove': Revisiting 'faster is` [library note; other file; file names it elsewhere; primary-study] at library/bench/haghani-2019-push-shove.md:34 (Key findings); shared: squar_metr, metr, squar, dens, crowd
    > In the most competitive condition, density behind the door often passed 8 persons per square metre and reached 9.
- **A0436** line 203, under `Unknown`; triggers: no per-person rate across incidents was found
  > **The rate of flight, pushing or helping per person across many incidents.**
  - 0.24 `bernardini-2021-terrorist-acts-videos (2021) Terrorist acts and pedestrians’ behaviours: F` [library note; other file; dataset] at library/frontier-2020s/bernardini-2021-terrorist-acts-videos.md:40 (Replication and critique); shared: flight, event_video, multi_event, video_cod, rate, help
    > The abstract is general, so this note cannot say whether helping, freezing or competitive flight was the common pattern. The full text needs reading before the paper is cited for or against panic. With [van-der-wal-2021-incident-videos] it shows that multi-…
- **A0438** line 205, under `Unknown`
  > **Whether public education changes outcomes inside a crowd.**
  - 0.17 `korea-2023-disaster-safety-act-crowd-duty (2023) Framework Act on the Management of Disast` [library note; other file; file names it elsewhere; report; design words] at library/frontier-2020s/korea-2023-disaster-safety-act-crowd-duty.md:51 (Replication and critique); shared: chang_outcom, crowd_safety, outcom, crowd, safety, evalu
    > Not a study, so replication does not apply. What can be checked is whether the duties are used and whether they change outcomes. No evaluation of either was found in this pass.

### `frontier/frontier-feeds-and-polarization.md` (8)

- **A0447** line 203, under `Unknown`; triggers: no feed-ranking experiment
  > **Cumulative effects.**
  - 0.18 `bakshy-2015-ideologically-diverse-news (2015) Exposure to ideologically diverse news and o` [library note; other file; primary-study] at library/bench/bakshy-2015-ideologically-diverse-news.md:29 (Thesis); shared: feed_rank, rank, feed, exposur, peopl
    > On Facebook, people's own choices of friends and clicks limit their exposure to opposing views more than the feed-ranking algorithm does.
  - 0.25 `openalex:w7252782923` [unlinked mention; same file; file names it elsewhere; design words] at frontier/frontier-feeds-and-polarization.md:208 (Unknown); shared: rank_experi, feed_rank, rank, feed, month, attitud
    > Exposure data reach further: Twitter's ranking experiment covered seven countries ([huszar-2022-algorithmic-amplification-politics]). (searched: library grep for Germany, Europe, Brazil and India, and on 2026-12-14 for Bosnia, Cyprus and deactivation, which…
  - 0.19 `bagchi-2024-algorithms-curb-misinformation (2024) Social media algorithms can curb misinfo` [library note; other file; file names it elsewhere; critique] at library/frontier-2020s/bagchi-2024-algorithms-curb-misinformation.md:51 (Replication and critique); shared: feed_rank, rank, feed
    > Science revisited the papers in an editorial: [thorp-2024-context-matters]. The critique bears on the feed-ranking paper most. It bears less on [allcott-2024-deactivation-2020-election].
- **A0448** line 204, under `Unknown`; triggers: have no notes, no feed experiment, no way to measure, not cited as support
  > **Network-level effects.**
  - 0.28 `doi:10.1093/restud/rdag099, bursztyn-2026` [unlinked mention; other file; paragraph points to that file; design words; recorded as: nearest find; 3 mentions] at frontier/hypothesis-network-level-feed-effects.md:157 (Searched); shared: tre_shar, clust_tre, feed_experi, feed, clust, tre
    > They are nearer to this design than Bursztyn and colleagues 2026, named above as the nearest find, because they randomize whole groups or treated shares. So the absence statement is narrowed: no feed experiment randomized by cluster or by treated share was fo…
- **A0449** line 205, under `Unknown`; triggers: no study found tests
  > **The supply side, for engagement ranking.**
  - 0.18 `yu-2024-partisanship-social-media (2024) Partisanship on Social Media: In-Party Love Among` [library note; other file; file names it elsewhere; large-preregistered; design words] at library/frontier-2020s/yu-2024-partisanship-social-media.md:61 (Replication and critique); shared: politician_post, sup_side, politician, sup, party, hostil
    > So the engagement result is a preregistered analysis, not a confirmed preregistered prediction. It also corrects the supply side: hostile content draws more engagement per post but is not most of what politicians post. The study is observational and limited t…
- **A0450** line 206, under `Unknown`
  > **Persistence** of a reranking effect after the reranking stops.
  - 0.17 `jaidka-2026-elite-effect (2026) The Elite Effect: Blocking Political Leaders on X Decrease` [library note; other file; primary-study; design words] at library/frontier-2020s/jaidka-2026-elite-effect.md:58 (Method); shared: insid_treat, fell_insid, treat, fell, insid, effect
    > Later phases randomized new recruits between the two elite arms. So the 5 November 2024 election fell inside the treatment window of the later-recruited treated participants but not of most control participants (Methods 4.2; supplement K.5).
  - 0.16 `osc-2015-reproducibility (2015) Estimating the reproducibility of psychological science` [library note; other file; replication; design words] at library/core-50/osc-2015-reproducibility.md:31 (Key findings); shared: fell_insid, fell, insid, effect
    > 47% of original effect sizes fell inside the 95% confidence interval of the replication.
- **A0451** line 207, under `Unknown`; triggers: no source
  > **How much of the hostile engagement edge ranking supplies.**
  - 0.20 `request:HANDOFF.md:210` [librarian request; other file] at HANDOFF.md:210 (5. Open librarian requests > 5a. From the phase 5 frontier work); shared: user_engag, edge, rank, feed, intergroup_moral, research_built
    > [hypothesis-hostility-edge-from-ranking] Source note for Brady et al. 2026, Nature 655, 942-956, doi 10.1038/s41586-026-10536-1 ('Redesigning algorithms to intervene on social norm misperceptions during a national election'), a registered report. Use the Stag…
  - 0.31 `doi:10.1007/s11109-025-10115-6 (+5 more on the line)` [unlinked mention; other file; paragraph points to that file; design words] at frontier/hypothesis-hostility-edge-from-ranking.md:304 (Searched); shared: attack_party, feed_arm, party_pra, pra, rank, feed
    > Crossref, from 2023: "engagement ranking feed out-party attack in-party praise experiment" (top 10: Yu and colleagues, already in the library, and a partisan-media content study, doi 10.1007/s11109-025-10115-6, no feed arms). Europe PMC, DOI search for the Br…
  - 0.21 `doi:10.1073/pnas.2610388123, epstein-2026 (+1 more on the line)` [unlinked mention; other file; paragraph points to that file; 3 mentions] at frontier/hypothesis-hostility-edge-from-ranking.md:308 (Searched); shared: feed_arm, time_order, order_feed, order, rank, feed
    > (4) Epstein and colleagues 2026, PNAS, doi 10.1073/pnas.2610388123: in 715 US X users' feeds, the ranked feed amplified value expressions that ran against users' stated values, and replies were the most misaligned engagement; observational, no feed arms. (5)…
  - 0.20 `doi:10.1177/08944393261506316, zoizner-2026 (+2 more on the line)` [unlinked mention; other file; paragraph points to that file; 2 mentions] at frontier/hypothesis-hostility-edge-from-ranking.md:55 (frontmatter: redteam); shared: feed_arm, pra, feed, attack, toxic, engag
    > Finds beyond those named above: Zoizner and colleagues 2026 (doi 10.1177/08944393261506316, who posts toxic content on X), Alqabandi and colleagues 2023 (doi 10.31235/osf.io/ubyac_v2, choice to filter toxic content), Smith and colleagues 2025 (doi 10.1038/s44…
  - (1 more in the JSON)
- **A0452** line 208, under `Unknown`; triggers: has no note, not cited as support
  > **Outside the United States.**
  - 0.35 `request:HANDOFF.md:278` [librarian request; other file] at HANDOFF.md:278 (5. Open librarian requests > 5a. From the phase 5 frontier work > Added 2026-12-19 (recheck batch 1)); shared: grot_inform, communic_society, nikolajevic_grot, nikolajevic, kit_repository, inform_communic
    > New note: Ludwig, Mueller, Nikolajevic and Grote 2025, Information, Communication & Society, doi 10.1080/1369118x.2024.2435998 (open text at the KIT repository, publikationen.bibliothek.kit.edu/1000188950). Working news recommenders, Germany n = 1,786 and Uni…
- **A0453** line 209, under `Unknown`; triggers: no note tests
  > **Short-video feeds.**
  - 0.28 `chiossi-2023-short-form-videos-prospective-memory (2023) Short-Form Videos Degrade Our Cap` [library note; other file; primary-study] at library/frontier-2020s/chiossi-2023-short-form-videos-prospective-memory.md:29 (Thesis); shared: video_feed, short_video, feed, video, short, peopl
    > A few minutes of a short-video feed makes people worse at remembering to carry out a planned action. Other media breaks do not.
  - 0.16 `lorenz-spreen-2019-accelerating-attention (2019) Accelerating dynamics of collective atten` [library note; other file; primary-study] at library/bench/lorenz-spreen-2019-accelerating-attention.md:43 (Replication and critique); shared: short_video, video, short
    > The Twitter series ends in 2016 and the others by 2018. Nothing covers the short-video period.
  - 0.23 `doi:10.37016/mr-2020-216, clementson-2026 (+2 more on the line)` [unlinked mention; other file; file names it elsewhere; design words; recorded as: no notes; 3 mentions] at frontier/frontier-feeds-and-polarization.md:105 (frontmatter: recheck_r5); shared: polar_outcom, feed, puppet_audit, sock_puppet, sock, puppet
    > Finds that do not change an item, no notes: Clementson 2026, HKS Misinformation Review, doi 10.37016/mr-2020-216, a commentary arguing that ranking shapes what posters supply, with no test; Wang, Han and Shi 2026, SSRN, doi 10.2139/ssrn.7647238, a TikTok fiel…
- **A0454** line 210, under `Unknown`
  > **Behaviour.**
  - 0.21 `lin-2025-ai-voter-persuasion (2025) Persuading voters using human–artificial intelligence ` [library note; other file; primary-study] at library/frontier-2020s/lin-2025-ai-voter-persuasion.md:92 (Replication and critique); shared: turnout, vote_choic, turnout_vote, vote, survey, choic
    > The outcome is stated preference in a survey, not turnout or vote choice. Exposure was assigned, not chosen.

### `frontier/frontier-generative-ai-and-synthetic-crowds.md` (6)

- **A0464** line 347, under `Unknown`; triggers: no field measure, not cited as support, without library notes
  > Whether deepfakes met in a real campaign move votes or crowd action.
  - 0.21 `doi:10.1093/sf/soaa040 (+1 more on the line)` [unlinked mention; other file] at library/bench/mercier-2020-not-born-yesterday.md:36 (Replication and critique); shared: press_politic, journ_press, intern_journ, intern, press, journ
    > Book reviews exist in Social Forces (DOI 10.1093/sf/soaa040) and the International Journal of Press/Politics (Jungherr, DOI 10.1177/1940161220983777). Only the records were opened, not the full reviews.
  - 0.20 `mercier-2020-not-born-yesterday (2020) Not Born Yesterday: The Science of Who We Trust and` [library note; other file; book] at library/bench/mercier-2020-not-born-yesterday.md:36 (Replication and critique); shared: press_politic, journ_press, intern_journ, intern, press, journ
    > Book reviews exist in Social Forces (DOI 10.1093/sf/soaa040) and the International Journal of Press/Politics (Jungherr, DOI 10.1177/1940161220983777).
  - 0.17 `doi:10.52202/075280-1195, krishna-2023 (+2 more on the line)` [unlinked mention; same file; file names it elsewhere; recorded as: no notes; 4 mentions] at frontier/frontier-generative-ai-and-synthetic-crowds.md:58 (frontmatter: redteam); shared: vote_crowd, deepfak_effect, effect_vote, deepfak, crowd_action, dob
    > Unknown narrowed to deepfake effects on votes or crowd action in the field (Dobber 2020 and Dan 2025 survey tests recorded, no notes) and to detection on live platforms (Krishna 2023, Sadasivan 2025, Yang and Menczer 2024, Wittenberg 2025 recorded, no notes).…
- **A0465** line 348, under `Unknown`; triggers: no notes, not cited as support, unmeasured, without library notes
  > Whether detection works on live platforms.
  - 0.25 `doi:10.1007/s12525-026-00883-2, markets-2026, seeger-2026 (+1 more on the line)` [unlinked mention; other file; file names it elsewhere; design words; 3 mentions] at frontier/frontier-generative-ai-and-synthetic-crowds.md:18 (frontmatter: redteam_round5); shared: provenanc_label, provenanc, label_deploy, deploy_platform, deploy, platform_field
    > - "Fresh searches, OpenAlex: 'AI-generated comments perceived majority opinion experiment', 'bot accounts number perceived public opinion experiment', 'LLM personas online forum perceived consensus experiment' (2025 on; nothing beyond the finds already listed…
- **A0466** line 349, under `Unknown`; triggers: has no note, not cited as support
  > Behaviour: votes cast, purchases, and choices with larger real stakes.
  - 0.25 `request:HANDOFF.md:214 (+1 more on the line)` [librarian request; other file; paragraph points to that file] at HANDOFF.md:214 (5. Open librarian requests > 5a. From the phase 5 frontier work); shared: real_petition, petition, don, hackenburg, pna, peer
    > [frontier-generative-ai-and-synthetic-crowds] Note for Hackenburg, Hewitt, Wagner and Summerfield 2026, PNAS, doi 10.1073/pnas.2611368123. Open text: arXiv 2604.09200 and PMC13684214. (optional). Why: It is the peer-reviewed test of real petition signing and…
- **A0467** line 350, under `Unknown`; triggers: unmeasured
  > What happens outside paid, single-issue settings.
  - 0.18 `doi:10.1177/19401612251342679, zoizner-2025 (+1 more on the line)` [unlinked mention; other file; paragraph points to that file; in HANDOFF; design words; recorded as: no notes; 10 mentions] at frontier/hypothesis-ai-persuasion-attention-cap.md:184 (Rival explanations); shared: conjoint, ai_credit, willing_read, stat_willing, uptak, willing
    > On uptake, stated willingness to read fell with AI credit in one conjoint and rose after disclosure in a smaller experiment (Zoizner 2025 and Gilardi 2026, no notes; see What is already tested). Arm 3 measures the label's effect on logged opening.
- **A0468** line 351, under `Unknown`
  > Troll or bot exposure on Facebook, Instagram, video and closed messaging apps, and outside the United States (searched 2026-12-13: OpenAlex, 2020 onward, 'exposure to Russian Internet Research Agency Facebook Instagram effect attitudes' and 'state-sponsored troll exposure effect survey outside United States'; nearest find, [bergeron-boutin-2026-untrustworthy-sources-meta], measures pages that repeat misinformation…
  - 0.33 `altay-2026-misinformation-prevalence-review (2026) Rare on screens but on everyone's mind:` [library note; other file; review; design words] at library/frontier-2020s/altay-2026-misinformation-prevalence-review.md:82 (Key findings); shared: video_clos, clos_messag, messag_app, unit_stat, app, unit
    > Twitter/X supplies 13 of the 19 concentration studies (p. 4), and browsing panels 4 of them (p. 29). The United States appears in 12 of the 19 (p. 30). So the 70% figure says little about video or closed messaging apps, and its base leans on the United States.
  - 0.17 `eady-2023-ira-exposure-2016 (2023) Exposure to the Russian Internet Research Agency foreig` [library note; other file; file names it elsewhere; primary-study] at library/frontier-2020s/eady-2023-ira-exposure-2016.md:71 (Key findings); shared: exposur_russian, russian_internet, russian, research_agency, internet_research, agency
    > Exposure was concentrated among strong Republican identifiers.
- **A0469** line 352, under `Unknown`
  > Whether a bonded companion bot persuades better than a stranger bot.
  - 0.18 `request:HANDOFF.md:321` [librarian request; other file] at HANDOFF.md:321 (5. Open librarian requests > 5a. From the phase 5 frontier work > Added 2026-12-19 (round 6 and side finds)); shared: companion_bot, companion, bot, freita, de_freita, de
    > de-freitas note cited by the companion-bots card: "right after use" is the note's wording; the abstract says momentary reductions after use.

### `frontier/frontier-misinformation-and-correction.md` (4)

- **A0481** line 255, under `Unknown`; triggers: no note, stays open, unknown
  > **Accuracy prompts: a library gap, not a field unknown.**
  - 0.30 `doi:10.1038/s41562-024-02023-2, pennycook-2024` [unlinked mention; other file; in HANDOFF; 5 mentions] at ledger/claims/prebunking-durability.md:66 (Why this grade); shared: inocul_help, accuracy_prompt, help_peopl, tell_true, prompt, pair
    > One paper has no source note yet: Pennycook and colleagues (2024, Nature Human Behaviour, doi 10.1038/s41562-024-02023-2, abstract opened at Europe PMC) ran five studies with 7,286 participants. Inoculation helped people spot emotional manipulation but did no…
  - 0.18 `doi:10.1145/3487351.3492718 (+1 more on the line)` [unlinked mention; other file; 2 mentions] at library/frontier-2020s/dutta-2021-ira-contact-behavior.md:26 (frontmatter: opened); shared: titl_screen, screen, titl
    > - 'https://api.openalex.org/works?filter=cites:W3047455070 (200): 27 citing works, titles screened; abstracts opened for doi 10.1145/3487351.3492718 and doi 10.37016/mr-2020-217.'
  - 0.16 `higham-2024-difference-scores-discernment (2024) Mean rating difference scores are poor me` [library note; other file; file names it elsewhere; critique] at library/frontier-2020s/higham-2024-difference-scores-discernment.md:32 (Thesis); shared: peopl_tell, help_peopl, tell_true, tell, true, fals
    > A common way to score whether a misinformation intervention helps people tell true from false content is to subtract the mean rating of false items from the mean rating of true items. The authors argue this score is not a clean measure of discernment. It move…
- **A0482** line 256, under `Unknown`; triggers: no field test, no note, unknown
  > **A displayed community note's effect on belief in the field.**
  - 0.26 `doi:10.1038/s41598-022-10070-w, pierri-2022` [unlinked mention; other file; file names it elsewhere; design words; 6 mentions] at frontier/review.md:857 (12. Misinformation and correction (brief)); shared: effect_reshar, display_commun, pick_mislead, peopl_pick, belief_field, help_peopl
    > **Unknown** (searched: [frontier-misinformation-and-correction], Unknown, where each bullet carries its own search list, and Open hypotheses): the effect of a displayed community note on belief in the field (an outside survey experiment found notes helped p…
- **A0483** line 257, under `Unknown`; triggers: stays open
  > **Whether hidden or removed top supply is replaced for the same heavy consumers, measured as exposure to low-credibility content.**
  - 0.46 `doi:10.1038/s41598-022-10070-w, pierri-2022` [unlinked mention; other file; file names it elsewhere; design words; 6 mentions] at frontier/review.md:857 (12. Misinformation and correction (brief)); shared: top_sup, sup_replac, hidden_remov, remov_top, heavy_consum, credibil_content
    > **Unknown** (searched: [frontier-misinformation-and-correction], Unknown, where each bullet carries its own search list, and Open hypotheses): the effect of a displayed community note on belief in the field (an outside survey experiment found notes helped p…
  - 0.23 `pmc:10268571` [unlinked mention; other file; file names it elsewhere; 10 mentions] at frontier/frontier-misinformation-and-correction.md:115 (frontmatter: recheck_r5); shared: less_day, replac, remov, half_item, top, organ
    > - "thomas-2023 (Suspected superspreader item; Unknown replacement and long-cut items): note re-read and the Europe PMC full text (PMC10268571) re-opened. Six disruptions of four organizations; nearly half an item less per day against a mean of 4.9; the drop h…
  - 0.23 `deverna-2024-superspreaders-low-credibility (2024) Identifying and characterizing superspr` [library note; other file; file names it elsewhere; primary-study] at library/frontier-2020s/deverna-2024-superspreaders-low-credibility.md:35 (Key findings); shared: remov_top, credibil_content, low_credibil, credibil, remov, top
    > Removing the top 1,000 accounts, 0.25% of those who posted, removed 73 to 78%.
- **A0485** line 259, under `Unknown`; triggers: no experiment, no note, not cited as support
  > **Behaviour.**
  - 0.20 `doi:10.1145/3487351.3492718 (+1 more on the line)` [unlinked mention; other file; 2 mentions] at library/frontier-2020s/dutta-2021-ira-contact-behavior.md:26 (frontmatter: opened); shared: titl_screen, screen, titl
    > - 'https://api.openalex.org/works?filter=cites:W3047455070 (200): 27 citing works, titles screened; abstracts opened for doi 10.1145/3487351.3492718 and doi 10.37016/mr-2020-217.'
  - 0.17 `doi:10.1038/s41562-025-02165-x` [unlinked mention; other file; design words; 2 mentions] at frontier/frontier-pandemic-collective-behaviour.md:285 (Unknown); shared: vaccin_uptak, uptak, vaccin, titl, field, behaviour
    > Outside the library, uptake studies exist, for example a nationwide study whose title reports higher COVID-19 vaccination uptake after behavioural reminders (doi 10.1038/s41562-025-02165-x; OpenAlex serves the title, no abstract), so this is a library gap, no…

### `frontier/frontier-movements-and-mobilization.md` (4)

- **A0502** line 212, under `Unknown`; triggers: no note, no study found tests, none has a source note, not cited as support
  > **What ends a riot.**
  - 0.30 `leon-2022` [unlinked mention; other file; file names it elsewhere; in HANDOFF; design words; 3 mentions] at frontier/frontier-movements-and-mobilization.md:39 (frontmatter: redteam); shared: end_riot, van_bruchem, bruchem, end_thin, thin_cover, riot
    > (1) 'What ends a riot': newburn-2021 Replication and critique (endings thinly covered) and tiratelli-2021 Key findings (organised state force often ended riots; 414 riots, 1800-1939 per its title) match; van Bruchem 2023 abstract re-opened at OpenAlex (CCTV o…
- **A0503** line 213, under `Unknown`; triggers: no study
  > **Which channel does the work online:** explicit coordination or news of events elsewhere.
  - 0.24 `mateo-2022-belarus-pre-existing-networks (2022) "All of Belarus has come out onto the stre` [library note; other file; primary-study] at library/frontier-2020s/mateo-2022-belarus-pre-existing-networks.md:46 (Replication and critique); shared: channel_led, led_protest, belarus, channel, led, protest
    > [grechanaya-2026-belarus-telegram-leaders] analyses the same wave and finds central channels led protest more than peer chat. The two are compatible: local networks may set where, central channels when. Whether they share source data is not stated in either…
  - 0.29 `doi:10.1177/14614448261445077, doroshenko-2026 (+4 more on the line)` [unlinked mention; other file; paragraph points to that file; in HANDOFF; 3 mentions] at frontier/hypothesis-protest-news-not-calls.md:42 (frontmatter: redteam); shared: call_compar, code_post, first_protest, code, belarus, protest
    > The re-scoped claim stays untested: skeptic searches 2026-12-14 (listed in Searched) found no study that codes posts as reports or calls and compares them on first protest; the nearest new find, Doroshenko and Wilson 2026, describes local Belarus chat content…
  - 0.28 `qin-2024-social-media-china (2024) Social Media and Collective Action in China` [library note; other file; file names it elsewhere; primary-study] at library/frontier-2020s/qin-2024-social-media-china.md:49 (Replication and critique); shared: explicit_coordin, event_elsewher, elsewher, explicit, channel, coordin
    > Independent of [enikolopov-2020-social-media-protest] in authors, country and method, and it agrees on direction. It disagrees on channel: here information about events elsewhere does the work, not explicit coordination. Protest counts in China come from in…
- **A0505** line 215, under `Unknown`; triggers: no participant-level study, no source notes, not cited as support
  > **Who the 6 January participants were.**
  - 0.35 `request:HANDOFF.md:236` [librarian request; other file] at HANDOFF.md:236 (5. Open librarian requests > 5a. From the phase 5 frontier work); shared: komlo, arreste, wippell_tow, wippell, january, tow
    > [rt2 part A] Optional source notes for Komlos 2023 (doi 10.1515/bejeap-2023-0255; 6 January arrestees) and Wippell and Towers 2024 (doi 10.1080/19434472.2024.2419386). (optional)
- **A0506** line 216, under `Unknown`
  > **The tipping share for a real, identity-loaded norm.**
  - 0.23 `doi:10.1037/xge0001993, von-flue-2026` [unlinked mention; other file; recorded as: nearest finds; 2 mentions] at frontier/hypothesis-identity-tags-block-tipping.md:174 (Searched); shared: commit_minor, tip, ident_label, commit, norm_chang, ident
    > Nearest finds, abstracts opened by the skeptic at OpenAlex, no notes, not cited as support: Galeotti, Krutaj and Villeval 2026 (doi 10.1073/pnas.2526916123), norm change in the laboratory with no identity label and no committed minority; von Flue, Vogt and Ef…
  - 0.22 `efferson-2019-harmful-traditions (2019) The promise and the peril of using social influenc` [library note; other file; theory] at library/bench/efferson-2019-harmful-traditions.md:45 (Key findings); shared: tip_shar, tip, shar, soci
    > The abstract gives no tipping share, so no number is recorded here.
  - 0.20 `lu-2023-inoculation-meta (2023) Psychological Inoculation for Credibility Assessment, Shar` [library note; other file; meta-analysis] at library/frontier-2020s/lu-2023-inoculation-meta.md:101 (Key findings); shared: shar_real, real, shar
    > Intention to share real information: d = 0.09, 95% CI 0.03 to 0.16.
  - 0.18 `ashery-2025-llm-conventions (2025) Emergent social conventions and collective bias in LLM ` [library note; other file; primary-study] at library/frontier-2020s/ashery-2025-llm-conventions.md:117 (Replication and critique); shared: commit_minor, commit, convention, coordin_game, coordin, minor
    > In their worked example the model called the set-up a coordination game, not a naming game (p. 5). The critique tests convergence; it does not test the collective-bias or committed-minority results separately.
  - (1 more in the JSON)

### `frontier/frontier-pandemic-collective-behaviour.md` (6)

- **A0513** line 284, under `Unknown`; triggers: no study
  > Whether announcements or the sight of other people buying set off panic buying.
  - 0.36 `chua-2024` [unlinked mention; other file; 8 mentions] at frontier/review.md:619 (1. Lockdowns and isolation); shared: shortag_coverag, coverag_purchas, announc_window, shortag, announc, purchas
    > No study whose abstract or text was read sets regional announcement windows against local shortage coverage on purchase data, and one possible candidate, Chua and Tsiaplias 2024 on SSRN, could not be read; [rose-2023-walmart-lockdown-stringency] uses string…
  - 0.38 `doi:10.24055/kaps.28.2.12` [unlinked mention; other file; paragraph points to that file] at frontier/hypothesis-stockpiling-follows-announcements.md:234 (Searched); shared: shortag_coverag, coverag_purchas, announc_window, shortag, announc, purchas
    > (5) A 2026 Korean study of 2,190 news articles and about 31,000 comments on a garbage-bag stockpiling episode, doi 10.24055/kaps.28.2.12; no purchase data. None sets regional announcement windows against local shortage coverage on purchase data, so the restat…
  - 0.29 `ssrn:4816459, chua-2024 (+1 more on the line)` [unlinked mention; other file; paragraph points to that file; in HANDOFF; recorded as: no notes; 5 mentions] at frontier/hypothesis-stockpiling-follows-announcements.md:233 (Searched); shared: coverag_purchas, announc_window, announc, purchas, coverag, panic_buy
    > New finds, no notes, so not cited as support: a 2023 online survey of 433 people that links how much they saw on social media, their anxiety and their panic buying, by structural equation modelling (doi 10.1177/09732586231160589, abstract opened at OpenAlex),…
  - 0.24 `doi:10.1287/mnsc.2021.04150, park-2023` [unlinked mention; other file; paragraph points to that file; 2 mentions] at frontier/hypothesis-stockpiling-follows-announcements.md:231 (Searched); shared: shortag_coverag, announc_window, shortag, announc, purchas, coverag
    > (5) Park and colleagues 2023, Management Science, doi 10.1287/mnsc.2021.04150: hospital stockpiling of COVID-19 drugs in the first two months; buyers are hospitals, not households. None computes the share of household purchase excess inside announcement windo…
  - (1 more in the JSON)
- **A0514** line 285, under `Unknown`; triggers: unknown
  > Vaccination uptake as behaviour, in the library.
  - 0.25 `doi:10.1371/journal.pdig.0000035, delussu-2022` [unlinked mention; other file; file names it elsewhere; in HANDOFF; design words; 9 mentions] at frontier/frontier-pandemic-collective-behaviour.md:94 (frontmatter: redteam_recheck); shared: vaccin_uptak, uptak, gap_field, vaccin, exampl, vaccin_coverag
    > Either (a) narrow it to why distancing waned, and move 'whether it kept waning after 2020' to Suspected once notes exist for Liang 2023 and one of Sulemana 2023 or Delussu 2022, or (b) state it as a library gap, not a field unknown, naming the three studies a…
- **A0515** line 286, under `Unknown`; triggers: neither has a note, not tested
  > Why distancing waned.
  - 0.25 `request:HANDOFF.md:231` [librarian request; other file; design words] at HANDOFF.md:231 (5. Open librarian requests > 5a. From the phase 5 frontier work); shared: wan, kim_lee, distanc_wan, sorrentino, vaccin, adherenc
    > Source notes for Kim and Lee 2022 (doi 10.1016/j.jhealeco.2022.102589), Sorrentino and colleagues 2025 (doi 10.3389/fpubh.2025.1661015, meta-analysis) and Delussu and colleagues 2022 (doi 10.1371/journal.pdig.0000035) | why: The 'why distancing waned' Unknown…
  - 0.24 `request:HANDOFF.md:233` [librarian request; other file] at HANDOFF.md:233 (5. Open librarian requests > 5a. From the phase 5 frontier work); shared: risk_compens, compens, liang, sorrentino, peltzman, mechan
    > Theorist backlog: a risk-compensation (Peltzman) card | why: Liang 2023 (verified) and Sorrentino 2025 would be its first sources. The pandemic file currently has no card to link the mechanism to. | optional
  - 0.26 `doi:10.1016/j.cresp.2023.100091 (+2 more on the line)` [unlinked mention; same file; file names it elsewhere] at frontier/frontier-pandemic-collective-behaviour.md:108 (frontmatter: redteam_recheck); shared: risk_compens, compens, fatigu, compens_covid, reopen, vaccin
    > Adherence 'why' bullet: OpenAlex title-and-abstract filter from 2021, 'risk compensation COVID-19 vaccine' (147 hits, top 15 by citations read) and 'Peltzman effect COVID-19' (18, all titles read); abstracts opened for doi 10.1016/j.cresp.2023.100091 (German…
  - 0.26 `doi:10.1371/journal.pdig.0000035, delussu-2022` [unlinked mention; other file; file names it elsewhere; in HANDOFF; design words; 9 mentions] at frontier/frontier-pandemic-collective-behaviour.md:94 (frontmatter: redteam_recheck); shared: mobil_vaccin, coverag_country, sulemana, liang, liang_sulemana, wan
    > Either (a) narrow it to why distancing waned, and move 'whether it kept waning after 2020' to Suspected once notes exist for Liang 2023 and one of Sulemana 2023 or Delussu 2022, or (b) state it as a library gap, not a field unknown, naming the three studies a…
  - (1 more in the JSON)
- **A0516** line 287, under `Unknown`; triggers: no note, no source note reports, not cited as support, stays open
  > Whether shared identity caused adherence. [drury-2020-covid-emergencies] treats solidarity as a resource for policy; no source note reports a causal test.
  - 0.19 `doi:10.1001/jamanetworkopen.2025.32008, fuller-rowell-2025` [unlinked mention; other file; file names it elsewhere; design words; recorded as: outside finds; 5 mentions] at frontier/frontier-pandemic-collective-behaviour.md:150 (frontmatter: recheck_r5); shared: sparkman_kleiv, ngu, kleiv_ngu, kleiv, effect_intention, sparkman
    > - "Outside finds re-opened at OpenAlex and described correctly, neither cited as support: Sparkman, Kleive and Ngu 2022 (two preregistered experiments, total N = 675; small rise in bond with all humanity, no effect on intentions or helping); Fuller-Rowell, Su…
- **A0517** line 288, under `Unknown`
  > How many unaffected teenagers watched tic content.
  - 0.17 `doi:10.1136/bmjph-2025-004086, arouch-2026` [unlinked mention; other file; in HANDOFF; recorded as: near finds; 4 mentions] at frontier/review.md:264 (frontmatter: recheck_r5); shared: unaffect_teenag, unaffect, teenag
    > - "Section 3: attention bullet given a searched record and an outside review (Arouch and colleagues 2026); recommendation-only bullet now names alsharawy-2025 and ibrahim-2026 as near finds, as the feeds theme does; the altay sentence reworded (it shared a 7-…
  - 0.39 `martino-2022-functional-tic-registry (2022) The spectrum of functional tic-like behaviours` [library note; other file; file names it elsewhere; dataset] at library/frontier-2020s/martino-2022-functional-tic-registry.md:53 (Key findings); shared: watch_tic, tic_content, watch, tic, content, behaviour
    > Close to 60% said outright that they had watched tic content on social media.
  - 0.31 `hull-2021-tics-tiktok (2021) Tics and TikTok: Functional Tics Spread Through Social Media` [library note; other file; file names it elsewhere; primary-study] at library/frontier-2020s/hull-2021-tics-tiktok.md:51 (Replication and critique); shared: unaffect_teenag, unaffect, teenag, tic, rate, cannot
    > Six cases from one clinic cannot establish cause. Exposure was self-reported after onset, and the series gives no rate of the same exposure among unaffected teenagers. There is no comparison group.
- **A0518** line 289, under `Unknown`; triggers: stays open
  > Whether party splits explain why countries differ in their 2018 to 2025 change in trust in scientists.
  - 0.21 `yeaton-2025` [unlinked mention; other file; 7 mentions] at frontier/review.md:458 (frontmatter: redteam_r7); shared: chang_trust, trust_scient, scient, country, gap, trust
    > - "OpenAlex, from 2025: community notes and belief in a field test (no field belief test found); protest reports against calls (only Yeaton 2025, already recorded); partisan gap and change in trust in scientists across countries (none)."
  - 0.19 `beknazar-yuzbashev-2026-toxicity-mental-health (2026) Social Media Toxicity and Mental Hea` [library note; other file; primary-study] at library/frontier-2020s/beknazar-yuzbashev-2026-toxicity-mental-health.md:117 (Key findings); shared: party_split, split, party
    > Party split: 0.19 s.d. for Democrats, 0.16 for Republicans, 0.03 for independents (Introduction, p. 3; Figure 7a, p. 28). Party was a registered subgroup, but as two groups with leaners pooled; the three-group version reported here is a deviation (OA p. 32),…
  - 0.24 `doi:10.1093/psquar/qqaf006, bryan-2025 (+1 more on the line)` [unlinked mention; other file; paragraph points to that file; 2 mentions] at frontier/hypothesis-science-trust-fall-is-partisan.md:346 (Searched); shared: pandemic_rule, chang_trust, trust_scient, scient, country, rule
    > (8) Bryan and colleagues 2025, doi 10.1093/psquar/qqaf006, abstract opened at OpenAlex: trust in partisan and nonpartisan institutions predicts support for pandemic rules in 57 countries; levels, not change in trust in scientists. (9) Hyde 2026, doi 10.1177/0…
  - 0.18 `tyson-2024-trust-scientists-policymaking (2024) Public Trust in Scientists and Views on Th` [library note; other file; file names it elsewhere; report] at library/frontier-2020s/tyson-2024-trust-scientists-policymaking.md:128 (Replication and critique); shared: party_gap, trust_scient, party, scient, sinc, gap
    > Its overview says the party gap in trust in scientists is far wider than before the pandemic, with Republicans less confident and Democrats largely unchanged. Opened 2026-12-13 at https://www.pewresearch.org/science/2026/01/15/do-americans-think-the-country-i…
  - (1 more in the JSON)

### `frontier/frontier-retail-investors-and-social-finance.md` (6)

- **A0524** line 177, under `Unknown`; triggers: no source
  > Who bought.
  - 0.23 `gargano-2018-pay-attention (2018) Does It Pay to Pay Attention?` [library note; other file; primary-study] at library/bench/gargano-2018-pay-attention.md:32 (Method); shared: brokerag_account, brokerag, account, investor
    > The authors use a brokerage account data set that lets them measure investor attention directly, not only trades. The abstract does not say how attention is recorded. They measure which investors pay the most attention and to what.
  - 0.20 `hasso-2022` [unlinked mention; other file; in HANDOFF; 2 mentions] at library/frontier-2020s/lucchini-2022-reddit-committed-minorities.md:70 (Replication and critique); shared: brokerag_account, brokerag, forum, account, financ, match
    > The authors of a Finance Research Letters paper on brokerage accounts during the frenzy (Hasso and colleagues, 2022) examined actual participants; its abstract could not be opened, so it is not summarised here. [bradley-2024-wallstreetbets-research] shows t…
  - 0.17 `request:HANDOFF.md:388` [librarian request; other file] at HANDOFF.md:388 (5. Open librarian requests > 5b. From the case audits (205 requests across 40 cases)); shared: brokerag_account, brokerag, account, financ
    > A peer-reviewed empirical study of how much short covering drove GME prices in January 2021, and the Hasso et al. 2022 Finance Research Letters paper on brokerage accounts in the frenzy, if its abstract can be opened.
  - 0.24 `lucchini-2022-reddit-committed-minorities (2022) From Reddit to Wall Street: the role of c` [library note; other file; file names it elsewhere; primary-study] at library/frontier-2020s/lucchini-2022-reddit-committed-minorities.md:70 (Replication and critique); shared: brokerag_account, brokerag, bought, forum, account, financ
    > The commitment measure is the authors' own construction from post content. Forum posts are not trades, so the study cannot say who bought. The authors of a Finance Research Letters paper on brokerage accounts during the frenzy (Hasso and colleagues, 2022) exa…
- **A0525** line 178, under `Unknown`; triggers: no random assignment
  > Whether following an influencer causes a trade or a loss.
  - 0.28 `simoiu-2019-wisdom-at-scale (2019) Studying the "Wisdom of Crowds" at Scale` [library note; other file; primary-study] at library/bench/simoiu-2019-wisdom-at-scale.md:64 (Method); shared: random_assign, assign, random
    > **Conditions.** Each participant was randomly assigned to one of four arms (p. 174). Control: no information on others.
  - 0.23 `epstein-2021-local-trends (2021) Social Influence Leads to the Formation of Diverse Local ` [library note; other file; replication] at library/frontier-2020s/epstein-2021-local-trends.md:26 (Method); shared: random_assign, assign, random, influenc, soci
    > The platform randomly assigned whether people could see what others had done and how that information was displayed. Details are from the abstract returned by OpenAlex, which gives no sample size.
  - 0.20 `arxiv:2612.14298, anadu-2023, klaucke-2026, xiang-2026 (+4 more on the line)` [unlinked mention; other file; in HANDOFF; 19 mentions] at HANDOFF.md:230 (5. Open librarian requests > 5a. From the phase 5 frontier work); shared: soci_financ, investor_soci, retail_investor, financ, retail, investor
    > [frontier-retail-investors-and-social-finance] Optional source notes for Freibauer, Grawert and Rieger 2024 (doi 10.1080/1351847x.2024.2401604), Baeckstrom and Matkovskyy 2026 (doi 10.1016/j.jcorpfin.2026.103044), Klaucke 2026 (doi 10.1111/infi.70039), Anadu…
  - 0.20 `lu-2023-inoculation-meta (2023) Psychological Inoculation for Credibility Assessment, Shar` [library note; other file; meta-analysis] at library/frontier-2020s/lu-2023-inoculation-meta.md:114 (Replication and critique); shared: random_assign, assign, random
    > Misinformation sharing intention: 1 study (8.2% of the weight) set two inoculation arms against each other without random assignment between them.
  - (1 more in the JSON)
- **A0526** line 179, under `Unknown`; triggers: no post series set against deposit or payment flows was found
  > The path from a tweet to a withdrawal.
  - 0.20 `request:HANDOFF.md:284` [librarian request; other file] at HANDOFF.md:284 (5. Open librarian requests > 5a. From the phase 5 frontier work > Added 2026-12-19 (recheck batch 2)); shared: outflow, deposit_outflow, deposit, bank_run, bank, tim
    > cookson-2026-social-media-bank-run: abstract-only note. A full-text read would settle whether the deposit-outflow analysis has timing finer than a quarter.
  - 0.17 `anadu-2023 (+1 more on the line)` [unlinked mention; other file; in HANDOFF; recorded as: near finds; 5 mentions] at frontier/hypothesis-run-chatter-follows-large-exits.md:54 (frontmatter: redteam); shared: flow, tweet, bank, signatur_run, fed, valley_bank
    > - "theorist fix 2026-12-13: (a) Added What is already tested with located citations (liu-2026, cipriani-2024 and cornelli-2023 at Key findings; cookson-2026 at Key findings; kelly-2025 pp. 30-31) and the near finds as search records: arXiv 2606.07442 (USDC de…
  - 0.16 `request:HANDOFF.md:274` [librarian request; other file] at HANDOFF.md:274 (5. Open librarian requests > 5a. From the phase 5 frontier work > From the SVB case rewrite (2026-12-19), non-blocking); shared: bank_run, bank, valley_bank, valley, silicon_valley, silicon
    > cipriani-2024-tracing-bank-runs: record whether Silicon Valley Bank is in the 624-bank sample and among the 22 run banks.
  - 0.16 `doi:10.59576/sr.1073, anadu-2023` [unlinked mention; other file; in HANDOFF; recorded as: near finds; 5 mentions] at frontier/hypothesis-run-chatter-follows-large-exits.md:38 (frontmatter: redteam); shared: flow, sery, tweet, bank, signatur_run, fed
    > Near finds not in the file: arXiv 2606.07442 (2026, abstract read at arXiv) traces account-level reallocation during the USDC depeg by balance size, with no social series; Anadu and colleagues 2023 (New York Fed Staff Report 1073, doi 10.59576/sr.1073, abstra…
- **A0527** line 180, under `Unknown`; triggers: no study, unknown
  > How much of the 2023 run speed each channel explains: mobile banking, social media or a concentrated, connected depositor base.
  - 0.18 `federal-reserve-2023-svb-review (2023) Review of the Federal Reserve's Supervision and Reg` [library note; other file; file names it elsewhere; report] at library/frontier-2020s/federal-reserve-2023-svb-review.md:95 (Replication and critique); shared: wire, wire_transf, using_wire, institution_using, spe, larg_institution
    > [kelly-2025-rushing-to-judgment] lists this review among its sources and argues against the speed-through-technology story the review tells. Its points: the runners were large institutions using wire transfers, which were fast long before apps (p. 28); pres…
- **A0528** line 181, under `Unknown`; triggers: no note, no study, not cited as support
  > Habit from game features.
  - 0.27 `arxiv:2612.14298, anadu-2023, klaucke-2026, xiang-2026 (+4 more on the line)` [unlinked mention; other file; in HANDOFF; 19 mentions] at HANDOFF.md:230 (5. Open librarian requests > 5a. From the phase 5 frontier work); shared: rieg, grawert_rieg, grawert, freibau_grawert, freibau, financ
    > [frontier-retail-investors-and-social-finance] Optional source notes for Freibauer, Grawert and Rieger 2024 (doi 10.1080/1351847x.2024.2401604), Baeckstrom and Matkovskyy 2026 (doi 10.1016/j.jcorpfin.2026.103044), Klaucke 2026 (doi 10.1111/infi.70039), Anadu…
- **A0529** line 182, under `Unknown`
  > Episodes after March 2023.
  - 0.23 `andre-2026-narratives-macroeconomy (2026) Narratives about the Macroeconomy` [library note; other file; primary-study] at library/frontier-2020s/andre-2026-narratives-macroeconomy.md:43 (Replication and critique); shared: episod, country
    > One country and one episode.
  - 0.17 `arxiv:2612.14298, anadu-2023, klaucke-2026, xiang-2026 (+4 more on the line)` [unlinked mention; other file; in HANDOFF; 19 mentions] at HANDOFF.md:230 (5. Open librarian requests > 5a. From the phase 5 frontier work); shared: soci_financ, investor_soci, retail_investor, financ, retail, investor
    > [frontier-retail-investors-and-social-finance] Optional source notes for Freibauer, Grawert and Rieger 2024 (doi 10.1080/1351847x.2024.2401604), Baeckstrom and Matkovskyy 2026 (doi 10.1016/j.jcorpfin.2026.103044), Klaucke 2026 (doi 10.1111/infi.70039), Anadu…
  - 0.22 `cipriani-2024-tracing-bank-runs (2024) Tracing Bank Runs in Real Time` [library note; other file; file names it elsewhere; primary-study] at library/frontier-2020s/cipriani-2024-tracing-bank-runs.md:124 (Method); shared: bank_run, march, run, bank
    > The run-day tests of Tables 1 and 5 use banks run on 10 March and on 13 March (pp. 16-17, 24-25), days when Silicon Valley Bank is already out. Those tests therefore measure other banks' runs, not that bank's.
  - 0.22 `dim-2025-social-media-analysts-skill (2025) Social Media Analysts' Skill: Evidence from Te` [library note; other file; file names it elsewhere; primary-study] at library/frontier-2020s/dim-2025-social-media-analysts-skill.md:134 (Replication and critique); shared: meme_stock, meme, stock, soci
    > The sample ends in 2019, before the 2021 meme-stock surge.

### `frontier/review.md` (36)

- **A0945** line 619, under `1. Lockdowns and isolation`; triggers: no buying data, no study
  > Whether announcements or the sight of others buying set off panic buying.
  - 0.41 `doi:10.24055/kaps.28.2.12` [unlinked mention; other file; paragraph points to that file] at frontier/hypothesis-stockpiling-follows-announcements.md:234 (Searched); shared: loc_shortag, set_region, shortag_coverag, coverag_purchas, region_announc, announc_window
    > (5) A 2026 Korean study of 2,190 news articles and about 31,000 comments on a garbage-bag stockpiling episode, doi 10.24055/kaps.28.2.12; no purchase data. None sets regional announcement windows against local shortage coverage on purchase data, so the restat…
  - 0.34 `doi:10.1177/09732586231160589` [unlinked mention; other file; paragraph points to that file; recorded as: no notes] at frontier/hypothesis-stockpiling-follows-announcements.md:233 (Searched); shared: coverag_purchas, region_announc, announc_window, tsiaplia, chua_tsiaplia, chua
    > New finds, no notes, so not cited as support: a 2023 online survey of 433 people that links how much they saw on social media, their anxiety and their panic buying, by structural equation modelling (doi 10.1177/09732586231160589, abstract opened at OpenAlex),…
  - 0.16 `doi:10.1287/mnsc.2021.04150, park-2023` [unlinked mention; other file; paragraph points to that file; 2 mentions] at frontier/hypothesis-stockpiling-follows-announcements.md:231 (Searched); shared: shortag_coverag, announc_window, shortag, coverag, announc, purchas
    > (5) Park and colleagues 2023, Management Science, doi 10.1287/mnsc.2021.04150: hospital stockpiling of COVID-19 drugs in the first two months; buyers are hospitals, not households. None computes the share of household purchase excess inside announcement windo…
- **A0946** line 620, under `1. Lockdowns and isolation`; triggers: no note reports, without notes
  > Why distancing waned, in 2020 and as vaccines arrived; and whether shared identity caused adherence.
  - 0.27 `doi:10.1371/journal.pdig.0000035, delussu-2022 (+3 more on the line)` [unlinked mention; other file; in HANDOFF; design words; 9 mentions] at HANDOFF.md:231 (5. Open librarian requests > 5a. From the phase 5 frontier work); shared: distanc_wan, wan, adherenc, distanc, vaccin, post
    > Source notes for Kim and Lee 2022 (doi 10.1016/j.jhealeco.2022.102589), Sorrentino and colleagues 2025 (doi 10.3389/fpubh.2025.1661015, meta-analysis) and Delussu and colleagues 2022 (doi 10.1371/journal.pdig.0000035) | why: The 'why distancing waned' Unknown…
  - 0.16 `miner-2026-farmers-protest-diffusion (2026) Subnational protest diffusion: how the farmers` [library note; other file; primary-study] at library/frontier-2020s/miner-2026-farmers-protest-diffusion.md:38 (Key findings); shared: shar_ident, distanc, ident, shar
    > Shared identity counts for something, but distance has an effect of its own.
  - 0.26 `petherick-2021-pandemic-fatigue-adherence (2021) A worldwide assessment of changes in adhe` [library note; other file; file names it elsewhere; primary-study] at library/frontier-2020s/petherick-2021-pandemic-fatigue-adherence.md:82 (Replication and critique); shared: distanc_wan, wan, adherenc, distanc, caus, chang
    > The literature therefore agrees that distancing waned in 2020. It disagrees on whether the waning survives controls in every setting, and on its cause.
  - 0.25 `doi:10.1073/pnas.2533284123, rikani-2026` [unlinked mention; other file; paragraph points to that file; design words; 5 mentions] at frontier/frontier-pandemic-collective-behaviour.md:80 (frontmatter: redteam); shared: distanc_wan, wan, shar_ident, distanc, vaccin, panel
    > The Unknown is narrowed to why distancing waned and whether waning continued after 2020, with three outside abstracts opened at OpenAlex and named as searched (Rikani 2026, an eight-country fatigue panel, a global risk-compensation survey). (3) Every Unknown…
- **A0947** line 621, under `1. Lockdowns and isolation`
  > Vaccination uptake as behaviour, in the library.
  - 0.19 `doi:10.1038/s41598-023-46630-x, yan-2023 (+1 more on the line)` [unlinked mention; other file; in HANDOFF; design words; 8 mentions] at frontier/frontier-generative-ai-and-synthetic-crowds.md:56 (frontmatter: redteam); shared: vaccin_uptak, uptak, vaccin, outcom
    > Also found, abstract opened: Yan, Yang, Shanahan and Menczer 2023, Scientific Reports, doi 10.1038/s41598-023-46630-x (bot exposure raised perceived bot prevalence and support for regulation; no majority-opinion outcome); Chan and colleagues 2024, Applied Psy…
  - 0.19 `greenwood-2019-bubbles-for-fama (2019) Bubbles for Fama` [library note; other file; primary-study] at library/bench/greenwood-2019-bubbles-for-fama.md:46 (Replication and critique); shared: use_nation, nation, use
    > [goetzmann-2015-bubble-investing] uses national markets and finds a crash after a boom only slightly more likely than at any other time. The two differ in unit and definitions.
  - 0.32 `doi:10.1038/s41562-025-02165-x` [unlinked mention; other file; paragraph points to that file; design words; 2 mentions] at frontier/frontier-pandemic-collective-behaviour.md:78 (frontmatter: redteam); shared: vaccin_uptak, uptak, vaccin, behaviour
    > - "Vaccination-uptake and shared-identity Unknowns are scoped to the library and hold on a library grep; behavioural uptake trials exist outside it (for example doi 10.1038/s41562-025-02165-x), so the library scope must stay explicit."
  - 0.31 `doi:10.1371/journal.pdig.0000035, delussu-2022` [unlinked mention; other file; paragraph points to that file; in HANDOFF; design words; 9 mentions] at frontier/frontier-pandemic-collective-behaviour.md:94 (frontmatter: redteam_recheck); shared: vaccin_uptak, uptak, vaccin_coverag, vaccin, coverag, mobil
    > Either (a) narrow it to why distancing waned, and move 'whether it kept waning after 2020' to Suspected once notes exist for Liang 2023 and one of Sulemana 2023 or Delussu 2022, or (b) state it as a library gap, not a field unknown, naming the three studies a…
  - (1 more in the JSON)
- **A0952** line 649, under `2. Algorithmic feeds`; triggers: untested
  > Effects beyond 3 months.
  - 0.23 `ssrn:7642160, hotham-2026` [unlinked mention; other file; file names it elsewhere; recorded as: no note; 7 mentions] at frontier/review.md:651 (2. Algorithmic feeds); shared: rank_chang, rank, chang
    > None tests whether engagement ranking changes what is written (searched: [frontier-feeds-and-polarization], Unknown, The supply side; the skeptic's absence triage of 2026-12-14, which also found an outside study of European party and leader pages, Hotham 20…
- **A0953** line 650, under `2. Algorithmic feeds`; triggers: have no notes, no feed experiment, no way to measure, not cited as support
  > Network-level effects.
  - 0.31 `doi:10.1093/restud/rdag099, bursztyn-2026` [unlinked mention; other file; paragraph points to that file; design words; recorded as: nearest find; 3 mentions] at frontier/hypothesis-network-level-feed-effects.md:157 (Searched); shared: tre_shar, clust_tre, random_soci, feed_experi, group_random, media_experi
    > They are nearer to this design than Bursztyn and colleagues 2026, named above as the nearest find, because they randomize whole groups or treated shares. So the absence statement is narrowed: no feed experiment randomized by cluster or by treated share was fo…
- **A0954** line 651, under `2. Algorithmic feeds`; triggers: none tests
  > The supply side, for engagement ranking: whether it changes what politicians and publishers write.
  - 0.17 `kleinberg-2023-inconsistent-preferences-engagement (2023) The Challenge of Understanding W` [library note; other file; theory; design words] at library/frontier-2020s/kleinberg-2023-inconsistent-preferences-engagement.md:38 (Replication and critique); shared: engag_rank, rank, engag, post, politic
    > One test fits: in a preregistered Twitter audit, users did not prefer the political posts that engagement ranking picked: [milli-2025-engagement-divisive-content].
  - 0.21 `doi:10.17645/mac.8487, coz-2024` [unlinked mention; other file; paragraph points to that file; recorded as: near find] at frontier/frontier-feeds-and-polarization.md:32 (frontmatter: redteam_round5); shared: sup_side, facebook_chang, rank, sup, engag, european
    > Near find for the supply-side bullet, abstract opened, not a test of ranking: Figeac, Neihouser and Le Coz 2024 (Media and Communication, doi 10.17645/mac.8487), 17,060 posts by French parties in 2022, themes mostly not chosen by user engagement; the theorist…
  - 0.20 `yu-2024-partisanship-social-media (2024) Partisanship on Social Media: In-Party Love Among` [library note; other file; file names it elsewhere; large-preregistered; design words] at library/frontier-2020s/yu-2024-partisanship-social-media.md:61 (Replication and critique); shared: sup_side, politician, sup, engag, side, party
    > So the engagement result is a preregistered analysis, not a confirmed preregistered prediction. It also corrects the supply side: hostile content draws more engagement per post but is not most of what politicians post. The study is observational and limited t…
  - 0.18 `gonzalez-bailon-2023-ideological-segregation (2023) Asymmetric ideological segregation in ` [library note; other file; file names it elsewhere; primary-study; design words] at library/core-50/gonzalez-bailon-2023-ideological-segregation.md:42 (Method); shared: new_facebook, politic_new, rank, engag, facebook, show
    > An observational study, not an experiment. It uses aggregated data on 208 million US Facebook users during the 2020 election. The authors compare three layers: all political news a user could have seen from their network, what the feed actually showed after r…
- **A0955** line 652, under `2. Algorithmic feeds`
  > How much of the attack-over-praise engagement edge X's own ranking supplies.
  - 0.17 `request:HANDOFF.md:210` [librarian request; other file] at HANDOFF.md:210 (5. Open librarian requests > 5a. From the phase 5 frontier work); shared: edge, rank, user_engag, intergroup_moral, research_built, moral_emotion
    > [hypothesis-hostility-edge-from-ranking] Source note for Brady et al. 2026, Nature 655, 942-956, doi 10.1038/s41586-026-10536-1 ('Redesigning algorithms to intervene on social norm misperceptions during a national election'), a registered report. Use the Stag…
  - 0.21 `arxiv:2606.30801 (+1 more on the line)` [unlinked mention; other file; paragraph points to that file] at frontier/hypothesis-hostility-edge-from-ranking.md:308 (Searched); shared: time_order, order_feed, order, rank_feed, rank, order_arm
    > (5) An AI-agent audit of X after the 2024 election, arXiv 2606.30801: the ranked feed amplified toxic and polarizing content relative to the time-ordered feed; exposure of synthetic accounts, not engagement of people. (6) A study of 25,292 TikTok videos by Ge…
  - 0.20 `pmid:42203878` [unlinked mention; other file; paragraph points to that file; 2 mentions] at frontier/hypothesis-hostility-edge-from-ranking.md:60 (frontmatter: redteam); shared: xs_rank, pra, xs, bluesky, rank, valenc
    > Europe PMC holds no full text (PMID 42203878). Decision: the claim is kept and narrowed to X's own ranker, with reasons stated as re-scope item 5: Brady splits by intergroup, valence and toxicity, not attack against praise; its bounds exclude only rises of ab…
  - 0.19 `doi:10.1177/08944393261506316, zoizner-2026 (+2 more on the line)` [unlinked mention; other file; paragraph points to that file; 2 mentions] at frontier/hypothesis-hostility-edge-from-ranking.md:55 (frontmatter: redteam); shared: pra, pra_engag, attack_pra, attack, toxic, feed
    > Finds beyond those named above: Zoizner and colleagues 2026 (doi 10.1177/08944393261506316, who posts toxic content on X), Alqabandi and colleagues 2023 (doi 10.31235/osf.io/ubyac_v2, choice to filter toxic content), Smith and colleagues 2025 (doi 10.1038/s44…
  - (1 more in the JSON)
- **A0956** line 653, under `2. Algorithmic feeds`; triggers: has no note, not cited as support
  > Attitude effects of feeds outside the United States.
  - 0.34 `request:HANDOFF.md:278` [librarian request; other file] at HANDOFF.md:278 (5. Open librarian requests > 5a. From the phase 5 frontier work > Added 2026-12-19 (recheck batch 1)); shared: grot_inform, communic_society, nikolajevic_grot, nikolajevic, inform_communic, grot
    > New note: Ludwig, Mueller, Nikolajevic and Grote 2025, Information, Communication & Society, doi 10.1080/1369118x.2024.2435998 (open text at the KIT repository, publikationen.bibliothek.kit.edu/1000188950). Working news recommenders, Germany n = 1,786 and Uni…
  - 0.19 `openalex:w7252782923` [unlinked mention; other file; paragraph points to that file; design words] at frontier/frontier-feeds-and-polarization.md:208 (Unknown); shared: recommend_experi, recommend, non, ideologic_polar, cyprus, feed
    > Exposure data reach further: Twitter's ranking experiment covered seven countries ([huszar-2022-algorithmic-amplification-politics]). (searched: library grep for Germany, Europe, Brazil and India, and on 2026-12-14 for Bosnia, Cyprus and deactivation, which…
- **A0958** line 655, under `2. Algorithmic feeds`; triggers: no source
  > Whether feeds sort by identity first.
  - 0.21 `cinelli-2021-echo-chamber-effect (2021) The echo chamber effect on social media` [library note; other file; file names it elsewhere; primary-study] at library/frontier-2020s/cinelli-2021-echo-chamber-effect.md:41 (Thesis); shared: sort, inform, user
    > On controversial topics, users of Facebook and Twitter sort into like-minded clusters and pass information mostly within them. The degree of sorting depends on the platform.
  - 0.20 `huszar-2022-algorithmic-amplification-politics (2022) Algorithmic amplification of politic` [library note; other file; file names it elsewhere; primary-study] at library/frontier-2020s/huszar-2022-algorithmic-amplification-politics.md:44 (Replication and critique); shared: sort, algorithmic
    > The study measures reach, not who was sorted into which audience, and not attitude change. For attitudes see [guess-2023-feed-algorithms].
  - 0.17 `bagchi-2024-algorithms-curb-misinformation (2024) Social media algorithms can curb misinfo` [library note; other file; file names it elsewhere; critique] at library/frontier-2020s/bagchi-2024-algorithms-curb-misinformation.md:47 (Key findings); shared: algorithmic_feed, feed, algorithmic
    > The changes systematically cut misinformation in the control group, which used the algorithmic feed.
  - 0.17 `guess-2023-feed-algorithms (2023) How do social media feed algorithms affect attitudes and` [library note; other file; file names it elsewhere; primary-study; design words] at library/core-50/guess-2023-feed-algorithms.md:26 (Method); shared: algorithmic_feed, feed, algorithmic, user
    > A field experiment on Facebook and Instagram during the 2020 US election, run by academics together with Meta researchers. Consenting users were randomly assigned to a reverse-chronological feed in place of the default algorithmic feed. The study period was 3…
- **A0960** line 671, under `3. Short-form video`; triggers: no test, no theme file tests
  > Whether short-form video shortens attention.
  - 0.36 `nguyen-2025-short-form-video (2025) Feeds, feelings, and focus: A systematic review and me` [library note; other file; meta-analysis] at library/frontier-2020s/nguyen-2025-short-form-video.md:29 (Key findings); shared: correl_short, form_video, short_form, short, form, video
    > All numbers are from the abstract.
  - 0.34 `tang-2026-short-form-video (2026) Association Between Short-Form Video Use and Mental Heal` [library note; other file; meta-analysis] at library/frontier-2020s/tang-2026-short-form-video.md:29 (Key findings); shared: form_video, short_form, short, form, video
    > All numbers are from the abstract.
  - 0.30 `barton-2025-context-switching-prospective-memory (2025) Context-switching in short-form vi` [library note; other file; primary-study] at library/frontier-2020s/barton-2025-context-switching-prospective-memory.md:38 (Key findings); shared: form_video, short_form, short, form, video, effect
    > No effect sizes in the abstract.
  - 0.22 `chiossi-2023-short-form-videos-prospective-memory (2023) Short-Form Videos Degrade Our Cap` [library note; other file; primary-study] at library/frontier-2020s/chiossi-2023-short-form-videos-prospective-memory.md:38 (Key findings); shared: form_video, short_form, short, form, video, effect
    > No effect size is given in the abstract.
  - (1 more in the JSON)
- **A0961** line 672, under `3. Short-form video`; triggers: no note tests
  > Whether a recommendation-only short-video feed polarizes.
  - 0.25 `chiossi-2023-short-form-videos-prospective-memory (2023) Short-Form Videos Degrade Our Cap` [library note; other file; primary-study] at library/frontier-2020s/chiossi-2023-short-form-videos-prospective-memory.md:29 (Thesis); shared: video_feed, short_video, feed, video, short, form_video
    > A few minutes of a short-video feed makes people worse at remembering to carry out a planned action. Other media breaks do not.
  - 0.18 `registry:aearctr-0013997, loughnan-2025 (+1 more on the line)` [unlinked mention; other file; in HANDOFF; design words; 28 mentions] at HANDOFF.md:245 (5. Open librarian requests > 5a. From the phase 5 frontier work); shared: feed_polar, feed, polar, politic
    > [rt3 part B] Theorist: check frontier-feeds-and-polarization and hypothesis-network-level-feed-effects against the companion political trial AEARCTR-0013997. (optional)
  - 0.17 `nguyen-2025-short-form-video (2025) Feeds, feelings, and focus: A systematic review and me` [library note; other file; meta-analysis] at library/frontier-2020s/nguyen-2025-short-form-video.md:29 (Key findings); shared: feed, video, short, form_video, short_form, feel
    > All numbers are from the abstract.
  - 0.17 `tang-2026-short-form-video (2026) Association Between Short-Form Video Use and Mental Heal` [library note; other file; meta-analysis] at library/frontier-2020s/tang-2026-short-form-video.md:29 (Key findings); shared: video, short, form_video, short_form, form
    > All numbers are from the abstract.
  - (1 more in the JSON)
- **A0962** line 673, under `3. Short-form video`; triggers: unmeasured
  > Per-user exposure to false content, and to troll or bot accounts, on video platforms.
  - 0.20 `doi:10.1037/amp0001448, ecker-2025` [unlinked mention; other file; paragraph points to that file; in HANDOFF; 5 mentions] at frontier/frontier-misinformation-and-correction.md:82 (frontmatter: crossfile_fix); shared: essenti_unmeasur, unmeasur, essenti, bare, video, messag
    > - "Unknown, video and messaging concentration: outside-library Altay 2026 sentence replaced by the altay-2026-misinformation-prevalence-review note: study-level median 70% from 5 of 19 concentration studies, range 37% to 80% (pp. 1, 9, 12); Twitter/X 13 of 19…
  - 0.16 `hackenburg-2025-levers-political-persuasion (2025) The levers of political persuasion with` [library note; other file; file names it elsewhere; primary-study] at library/frontier-2020s/hackenburg-2025-levers-political-persuasion.md:166 (Method); shared: pdf_pp, pdf, pp
    > Design (Methods; PDF pp. 30, 33):
- **A0963** line 674, under `3. Short-form video`
  > Whether new cases kept falling after 2021, and whether tic content views fell with them.
  - 0.28 `pmc:11171709, cavanna-2024` [unlinked mention; other file; paragraph points to that file; 4 mentions] at frontier/hypothesis-tic-wave-recedes-with-restrictions.md:258 (Searched); shared: new_case, peak, sery_new, popul_clinic, sery, clinic_sery
    > The full text of the 2024 Cavanna review (PMC11171709) says acute presentations may have peaked during the pandemic and asks for post-pandemic incidence studies; it reports no series. No population or clinic series of new cases after 2022 was found.
  - 0.22 `doi:10.5334/tohm.1165 (+2 more on the line)` [unlinked mention; other file; paragraph points to that file; recorded as: nearest finds] at frontier/hypothesis-tic-wave-recedes-with-restrictions.md:73 (frontmatter: redteam_round3); shared: new_case, tic, sery_new, popul_clinic, sery, clinic_sery
    > Nearest finds, abstracts opened at OpenAlex, no notes, not support: a Polish national registry study of tic-disorder prevalence, 2010 to 2024 (doi 10.5334/tohm.1165), which reports rising recorded prevalence but no yearly new-case series by age and sex in its…
  - 0.19 `doi:10.1016/j.jpsychires.2024.07.011, hartung-2024 (+2 more on the line)` [unlinked mention; other file; paragraph points to that file; recorded as: nearest finds] at frontier/hypothesis-tic-wave-recedes-with-restrictions.md:255 (Searched); shared: new_case, sery_new, popul_clinic, sery, clinic_sery, decemb
    > Nearest finds, abstracts opened at OpenAlex or Europe PMC, no notes, so not cited as support: Hartung and colleagues 2024, Journal of Psychiatric Research, doi 10.1016/j.jpsychires.2024.07.011 (PMID 39033669), a German household survey of August to December 2…
  - 0.17 `doi:10.1007/s11910-026-01480-8, casaletto-2026` [unlinked mention; other file; paragraph points to that file] at frontier/hypothesis-tic-wave-recedes-with-restrictions.md:16 (frontmatter: redteam_round5); shared: new_case, tic, sery, case, already, rate
    > Finds opened: Casaletto 2026 review (doi 10.1007/s11910-026-01480-8) and the Cavanna 2024 review already listed, neither with a post-2022 series; Hartung 2024 abstract re-read at PubMed (PMID 39033669): prevalence 2019 to 2021 only, no exposure base rate. Lib…
- **A0965** line 703, under `4. Meme-stock and crypto herding`; triggers: no source
  > Who bought.
  - 0.20 `gargano-2018-pay-attention (2018) Does It Pay to Pay Attention?` [library note; other file; primary-study] at library/bench/gargano-2018-pay-attention.md:32 (Method); shared: brokerag_account, brokerag, account
    > The authors use a brokerage account data set that lets them measure investor attention directly, not only trades. The abstract does not say how attention is recorded. They measure which investors pay the most attention and to what.
  - 0.18 `hasso-2022` [unlinked mention; other file; in HANDOFF; 2 mentions] at library/frontier-2020s/lucchini-2022-reddit-committed-minorities.md:70 (Replication and critique); shared: brokerag_account, brokerag, forum, account
    > The authors of a Finance Research Letters paper on brokerage accounts during the frenzy (Hasso and colleagues, 2022) examined actual participants; its abstract could not be opened, so it is not summarised here. [bradley-2024-wallstreetbets-research] shows t…
  - 0.91 `doi:10.1007/s11408-022-00407-w, betzer-2022` [unlinked mention; other file; paragraph points to that file; recorded as: nearest find; 2 mentions] at frontier/frontier-retail-investors-and-social-finance.md:177 (Unknown); shared: link_forum, forum_account, account_brokerag, brokerag_account, brokerag, forum
    > No source links forum accounts to brokerage accounts (searched: library grep for brokerage and Reddit; OpenAlex 2022 onward, "WallStreetBets users brokerage account holdings matched" and "who bought GameStop brokerage account data 2021"; nearest find, Betzer…
  - 0.23 `lucchini-2022-reddit-committed-minorities (2022) From Reddit to Wall Street: the role of c` [library note; other file; file names it elsewhere; primary-study] at library/frontier-2020s/lucchini-2022-reddit-committed-minorities.md:70 (Replication and critique); shared: brokerag_account, brokerag, forum, bought, account, post
    > The commitment measure is the authors' own construction from post content. Forum posts are not trades, so the study cannot say who bought. The authors of a Finance Research Letters paper on brokerage accounts during the frenzy (Hasso and colleagues, 2022) exa…
- **A0966** line 704, under `4. Meme-stock and crypto herding`; triggers: no random assignment
  > Whether following an influencer causes a trade or a loss.
  - 0.22 `epstein-2021-local-trends (2021) Social Influence Leads to the Formation of Diverse Local ` [library note; other file; replication] at library/frontier-2020s/epstein-2021-local-trends.md:26 (Method); shared: random_assign, assign, random, influenc
    > The platform randomly assigned whether people could see what others had done and how that information was displayed. Details are from the abstract returned by OpenAlex, which gives no sample size.
  - 0.20 `robertson-2023-negativity-news (2023) Negativity drives online news consumption` [library note; other file; primary-study] at library/frontier-2020s/robertson-2023-negativity-news.md:29 (Thesis); shared: random_assign, assign, random, caus
    > Negative words in a headline cause more people to click on a news story. Positive words cause fewer clicks. The claim is causal because the headlines were randomly assigned.
  - 0.17 `chu-2020-causal-limits-arbitrage (2020) The Causal Effect of Limits to Arbitrage on Asset ` [library note; other file; primary-study; design words] at library/frontier-2020s/chu-2020-causal-limits-arbitrage.md:33 (Method); shared: random_assign, assign, random, caus, stock
    > The authors compare 11 well-known anomalies in portfolios built from pilot stocks and from other stocks, during the pilot period. The design is quasi-random assignment by a regulator, not a preregistered study.
  - 0.28 `simoiu-2019-wisdom-at-scale (2019) Studying the "Wisdom of Crowds" at Scale` [library note; other file; file names it elsewhere; primary-study] at library/bench/simoiu-2019-wisdom-at-scale.md:64 (Method); shared: random_assign, assign, random, crowd
    > **Conditions.** Each participant was randomly assigned to one of four arms (p. 174). Control: no information on others.
  - (1 more in the JSON)
- **A0967** line 705, under `4. Meme-stock and crypto herding`; triggers: no study
  > The path from a post to a withdrawal, and how much of the 2023 run speed each of mobile banking, social media and depositor concentration explains.
  - 0.18 `fed-oig-2023-svb-material-loss-review (2023) Material Loss Review of Silicon Valley Bank` [library note; other file; report] at library/frontier-2020s/fed-oig-2023-svb-material-loss-review.md:211 (Key findings); shared: outflow, bank, march, pp, valley_bank, valley
    > The 9 March outflow (pp. 9-10, 15, 29):
- **A0968** line 706, under `4. Meme-stock and crypto herding`; triggers: no note, not cited as support
  > Whether on-chain chatter leads or follows large exits.
  - 0.20 `arxiv:2207.13914, briola-2022, briola-2023` [unlinked mention; other file; file names it elsewhere; in HANDOFF; 10 mentions] at frontier/review.md:28 (frontmatter: redteam_r6); shared: post_sery, flow, sery, chat, post, bullet
    > Briola 2022 (arXiv 2207.13914) full text read: no post series against flows, so section 4's chatter bullet holds."
  - 0.16 `doi:10.1016/j.frl.2022.103358, briola-2023` [unlinked mention; other file; paragraph points to that file; in HANDOFF; design words; recorded as: no note; 4 mentions] at frontier/hypothesis-run-chatter-follows-large-exits.md:181 (What is already tested); shared: post_sery, ord_post, hour, ord, sery, terra
    > Briola and co-authors 2023 (Finance Research Letters 51, doi 10.1016/j.frl.2022.103358), recorded in [liu-2026-terra-luna-run], section Replication and critique, with no note of its own: a review of the trigger events of the Terra fall that reports no herdi…
- **A0969** line 707, under `4. Meme-stock and crypto herding`; triggers: no note
  > New meme-stock or bank-run episodes after spring 2023.
  - 0.17 `request:HANDOFF.md:273` [librarian request; other file] at HANDOFF.md:273 (5. Open librarian requests > 5a. From the phase 5 frontier work > From the SVB case rewrite (2026-12-19), non-blocking); shared: first_republic, timelin, republic, bank_run, bank, run
    > cipriani-2024-tracing-bank-runs: record the June 2026 pages on events after 10 March (12 March guarantee pp. 1, 16, 45; discount window and BTFP p. 37 fn 32; First Republic's $30bn p. 15; Silvergate p. 9), so the case Timeline can cite them.
  - 0.26 `dim-2025-social-media-analysts-skill (2025) Social Media Analysts' Skill: Evidence from Te` [library note; other file; file names it elsewhere; primary-study] at library/frontier-2020s/dim-2025-social-media-analysts-skill.md:134 (Replication and critique); shared: meme_stock, meme, stock, end
    > The sample ends in 2019, before the 2021 meme-stock surge.
- **A0970** line 708, under `4. Meme-stock and crypto herding`; triggers: no note follows
  > Whether game features in trading apps change habits over months.
  - 0.36 `doi:10.1080/1351847x.2024.2401604, freibauer-2024` [unlinked mention; other file; paragraph points to that file; in HANDOFF; design words; 6 mentions] at frontier/frontier-retail-investors-and-social-finance.md:45 (frontmatter: redteam); shared: game_featur, app_use, habit, featur, app, game
    > (2) Habit Unknown narrowed to game features as such; Freibauer, Grawert and Rieger 2024 (EJF; risk tolerance of app users rises over time; abstract read at OpenAlex) and the 14-month three-wave panel (Data in Brief 2025) recorded as search finds, not support,…
  - 0.35 `doi:10.1016/j.dib.2025.111775 (+4 more on the line)` [unlinked mention; other file; paragraph points to that file; design words] at frontier/frontier-retail-investors-and-social-finance.md:181 (Unknown); shared: game_featur, app_use, featur, app, game, month
    > The same team's panel ran three waves over 14 months, December 2022 to February 2024 (data paper, doi 10.1016/j.dib.2025.111775, abstract read at OpenAlex). These surveys measure app use and self-rated risk tolerance, not game features.
  - 0.20 `chapkovski-2025-gamified-risk-taking (2025) Gamified risk-taking` [library note; other file; file names it elsewhere; primary-study; design words] at library/frontier-2020s/chapkovski-2025-gamified-risk-taking.md:56 (Replication and critique); shared: app_use, habit, featur, app, month, use
    > Limits: the asset was virtual and the stakes were experimental, so real-money behavior may differ. The nudges were designed to promote holding; commercial apps use many other features, such as confetti, push alerts and lists of popular stocks, which this stud…
  - 0.18 `cornelli-2023-crypto-shocks-retail-losses (2023) Crypto shocks and retail losses` [library note; other file; file names it elsewhere; report] at library/frontier-2020s/cornelli-2023-crypto-shocks-retail-losses.md:77 (Key findings); shared: app_use, app, use, crypto, chang
    > Spillover: across countries, crypto app use showed at most a weak link with equity or financial-conditions changes after either shock (p. 4; Graph 3, p. 5).
- **A0971** line 709, under `4. Meme-stock and crypto herding`; triggers: no causal or experimental test, not assessed
  > Whether posts written by language models change what investor crowds believe or trade.
  - 0.20 `doi:10.1145/3614419.3643993, buz-2024` [unlinked mention; other file; recorded as: nearest finds] at frontier/hypothesis-forum-fame-dilutes-signal.md:288 (Searched); shared: ai_assist, assist, assist_post, senti_pass, post_forecast, forecast_lat
    > Nearest finds, abstracts opened at OpenAlex, not cited as support: Buz, Schneider, Kaffee and de Melo 2024, doi 10.1145/3614419.3643993, no note (machine-learning models extract return signal from 1.6 million Wallstreetbets posts over 4.5 years; no split by a…
  - 0.51 `doi:10.2308/isys-2024-049, ahmed-2026` [unlinked mention; other file; paragraph points to that file; design words; recorded as: nearest find; 3 mentions] at frontier/frontier-retail-investors-and-social-finance.md:183 (Unknown); shared: yang_serv, titl_wang, caus_experiment, candid_titl, model_chang, believ_trad
    > For crowds, the nearest find predates language models: in 12.02 million tweets on S&P 1,500 firms from 2018, abnormal bot activity went with stronger price reactions to earnings surprises (Ahmed and Saxton 2026, Journal of Information Systems, doi 10.2308/isy…
- **A0976** line 734, under `5. AI persuasion`; triggers: has no note
  > Behaviour: votes cast and choices with larger real stakes.
  - 0.31 `arxiv:2604.09200, pnas-2026 (+2 more on the line)` [unlinked mention; other file; in HANDOFF; 3 mentions] at HANDOFF.md:214 (5. Open librarian requests > 5a. From the phase 5 frontier work); shared: real_petition, petition, don, peer, real, behaviour
    > Open text: arXiv 2604.09200 and PMC13684214. (optional). Why: It is the peer-reviewed test of real petition signing and donations, now recorded only in the theme file's Behaviour Unknown bullet.
- **A0977** line 735, under `5. AI persuasion`
  > Persuasion that is labelled and optional; persuasion among unpaid users; and issues other than universal basic income when the task does not force the topic, salient issues included (the directed Velez pilot on social media is in Suspected above).
  - 0.18 `doi:10.1177/19401612251342679, zoizner-2025 (+1 more on the line)` [unlinked mention; other file; paragraph points to that file; in HANDOFF; design words; recorded as: no notes; 10 mentions] at frontier/hypothesis-ai-persuasion-attention-cap.md:184 (Rival explanations); shared: ai_credit, willing_read, stat_willing, willing, credit, uptak
    > On uptake, stated willingness to read fell with AI credit in one conjoint and rose after disclosure in a smaller experiment (Zoizner 2025 and Gilardi 2026, no notes; see What is already tested). Arm 3 measures the label's effect on logged opening.
- **A0983** line 760, under `6. Synthetic consensus`; triggers: no cell without comments, no note, not cited as support
  > Whether fake accounts or AI voices change what people think the majority believes.
  - 0.17 `doi:10.3389/fsoc.2026.2018911` [unlinked mention; other file; paragraph points to that file] at frontier/hypothesis-synthetic-majority-perception.md:171 (Searched); shared: vary_numb, plant, perceiv_major, vary, major, priv
    > (3) A cross-sectional survey of 809 Jordanian students, doi 10.3389/fsoc.2026.2018911, on perceived comment climate and self-reported silence; no planted accounts. None measures perceived majority against private view while varying the number of planted accou…
- **A0984** line 761, under `6. Synthetic consensus`
  > How a crowd estimate changes when machine-written inputs are mixed in undisclosed, as if from people.
  - 0.18 `doi:10.1016/j.jcorpfin.2026.103044, baeckstroem-2026, baeckstrom-2026, baeckström-2026` [unlinked mention; other file; in HANDOFF; 5 mentions] at frontier/frontier-retail-investors-and-social-finance.md:46 (frontmatter: redteam); shared: machin_written, machin, post_crowd, written, crowd, post
    > (3) Machine-written Unknown now means language-model posts in crowds; Baeckstrom 2026 (LLM advice more conservative) and Ahmed 2026 (12.02 million tweets, S&P 1,500, 2018) match their OpenAlex abstracts. (4) Shown 5 states kelly-2025 as the strongest rival.
  - 0.34 `doi:10.1073/pnas.2518075122, westwood-2025` [unlinked mention; other file; paragraph points to that file; recorded as: nearest find; 3 mentions] at frontier/frontier-collective-intelligence-and-forecasting.md:94 (frontmatter: recheck_r5); shared: written_input, machin_written, input, machin, written
    > - "Unknown, machine-written inputs: searched list extended with two OpenAlex queries and Westwood 2025 as the nearest find, with why it does not answer the item."
  - 0.27 `doi:10.5281/zenodo.22111945, quadri-2026` [unlinked mention; other file; paragraph points to that file; design words; 9 mentions] at frontier/frontier-collective-intelligence-and-forecasting.md:85 (frontmatter: recheck_r5); shared: written_input, machin_written, input, machin, written
    > scope: "Recheck of theorist_fix_r5 and theorist_fix_r5b (gate 5: Quadri 2026, machine-written inputs with benjamin-2023, the almaatouq-2020 split by experiment and the feedback Unknown)."
  - 0.26 `doi:10.52202/085713-2287, zhang-2025 (+1 more on the line)` [unlinked mention; other file; paragraph points to that file; design words; recorded as: nearest finds] at frontier/frontier-collective-intelligence-and-forecasting.md:213 (Unknown); shared: undisclos, crowd_estim, machin_written, input, machin, written
    > Nearest finds, no notes, abstracts read at OpenAlex: Zhang and colleagues 2025, doi 10.52202/085713-2287, on detecting model-written answers in crowd labels, not their effect on the aggregate; Schoenegger and colleagues 2025, doi 10.1145/3707649, where 991 pe…
  - (1 more in the JSON)
- **A0985** line 762, under `6. Synthetic consensus`; triggers: not known, without notes
  > Whether detection works on live platforms: whether watermarks or provenance labels, as deployed, cause a fall in the reach or effect of synthetic content.
  - 0.22 `doi:10.1007/s12525-026-00883-2, markets-2026, seeger-2026 (+1 more on the line)` [unlinked mention; other file; paragraph points to that file; design words; 3 mentions] at frontier/frontier-generative-ai-and-synthetic-crowds.md:18 (frontmatter: redteam_round5); shared: provenanc_label, label_tiktok, label_deploy, provenanc, tiktok_video, ai_label
    > - "Fresh searches, OpenAlex: 'AI-generated comments perceived majority opinion experiment', 'bot accounts number perceived public opinion experiment', 'LLM personas online forum perceived consensus experiment' (2025 on; nothing beyond the finds already listed…
  - 0.17 `ballot-2026-chatbots-conspiracy-ai-label (2026) Chatbots reduce health-related conspiracy ` [library note; other file; file names it elsewhere; primary-study] at library/frontier-2020s/ballot-2026-chatbots-conspiracy-ai-label.md:79 (Key findings); shared: ai_label, label, fall, ai
    > **Label against label** (Results, Source attribution). The fall under the human label was 5.88 points larger than under the AI label (95% interval 2.58 to 9.17 in size, d = 0.30).
- **A0986** line 763, under `6. Synthetic consensus`; triggers: without notes
  > Whether deepfakes met in a real campaign move votes or crowd action.
  - 0.20 `bos-2020-populist-identity-framing (2020) The effects of populism as a social identity fra` [library note; other file; primary-study] at library/frontier-2020s/bos-2020-populist-identity-framing.md:41 (Replication and critique); shared: real_campaign, vote, campaign, move, real, effect
    > Field evidence on real campaigns finds far smaller effects: see [kalla-2018-minimal-persuasive-effects] and [coppock-2020-political-advertising]. The historical test in [selb-2018-hitler-speeches] finds negligible vote effects from a master of the genre…
  - 0.23 `doi:10.1177/1940161220944364, dobber-2020 (+4 more on the line)` [unlinked mention; other file; paragraph points to that file; recorded as: no notes; 4 mentions] at frontier/frontier-generative-ai-and-synthetic-crowds.md:58 (frontmatter: redteam); shared: vote_crowd, crowd_action, deepfak, synthetic_consensus, vote, synthetic
    > Unknown narrowed to deepfake effects on votes or crowd action in the field (Dobber 2020 and Dan 2025 survey tests recorded, no notes) and to detection on live platforms (Krishna 2023, Sadasivan 2025, Yang and Menczer 2024, Wittenberg 2025 recorded, no notes).…
  - 0.20 `mueller-2019-russian-interference-report (2019) Report On The Investigation Into Russian I` [library note; other file; file names it elsewhere; report] at library/bench/mueller-2019-russian-interference-report.md:100 (Replication and critique); shared: attitud_effect, attitud, effect, post
    > The two individual-level studies in this library that measured attitudes found no measurable attitude effect: [eady-2023-ira-exposure-2016] and [bail-2020-ira-twitter-attitudes]. A third, [dutta-2021-ira-contact-behavior], measured posting behaviour onl…
  - 0.19 `doi:10.1073/pnas.2611368123, hackenburg-2026` [unlinked mention; other file; paragraph points to that file; in HANDOFF; design words; recorded as: no note; 2 mentions] at frontier/frontier-generative-ai-and-synthetic-crowds.md:349 (Unknown); shared: attitud_effect, vote, attitud, action, real, effect
    > A peer-reviewed test of real actions has no note: two preregistered experiments with 14,779 people in which AI chats raised the signing of real petitions, by 19.7 points in one example, and donations to charity, while attitude effects did not predict behaviou…
  - (1 more in the JSON)
- **A0987** line 764, under `6. Synthetic consensus`; triggers: the library holds only
  > Measured individual exposure to troll or bot accounts beyond Twitter and outside the United States.
  - 0.23 `bergeron-boutin-2026-untrustworthy-sources-meta (2026) Untrustworthy sources on Facebook a` [library note; other file; file names it elsewhere; large-preregistered] at library/frontier-2020s/bergeron-boutin-2026-untrustworthy-sources-meta.md:62 (Key findings); shared: facebook_instagram, instagram, facebook, exposur, user, account
    > The top 20% of users accounted for 75.9% of exposure on Facebook and 90.1% on Instagram.
  - 0.19 `mosleh-2025-news-quality-seven-platforms (2025) Divergent patterns of engagement with part` [library note; other file; file names it elsewhere; primary-study; design words] at library/frontier-2020s/mosleh-2025-news-quality-seven-platforms.md:48 (Method); shared: platform_estim, platform, estim, post, user
    > Each platform gets its own regression with user fixed effects, so the comparison is between one user's own posts; the platform estimates are then meta-analyzed. On X, impressions (views) were also available.
  - 0.17 `ssci-2019-russian-social-media (2019) Russian Active Measures Campaigns and Interference i` [library note; other file; file names it elsewhere; report] at library/bench/ssci-2019-russian-social-media.md:77 (Key findings); shared: instagram_post, instagram, facebook, post
    > Unpaid content dominated. Facebook posts numbered over 61,500, Instagram posts 116,000, and tweets 10.4 million.
- **A0989** line 781, under `7. Parasocial crowds`; triggers: no theme file tests
  > Whether online audiences synchronize emotion and action like a physical crowd.
  - 0.21 `garcia-2019-collective-emotions-paris (2019) Collective Emotions and Social Resilience in ` [library note; other file; primary-study] at library/bench/garcia-2019-collective-emotions-paris.md:38 (Replication and critique); shared: physic_crowd, physic, emotion, synchrony, onlin, crowd
    > The study has no physical-crowd comparison group, so it cannot show that online synchrony equals co-present synchrony. Field evidence on gatherings is in [paez-2015-perceived-emotional-synchrony].
  - 0.17 `paez-2015-perceived-emotional-synchrony (2015) Psychosocial effects of perceived emotional` [library note; other file; primary-study] at library/bench/paez-2015-perceived-emotional-synchrony.md:38 (Replication and critique); shared: onlin_audienc, audienc, emotion, synchrony, onlin
    > All four studies concern co-present gatherings. None tests an online audience.
  - 0.17 `thomas-2023-disrupting-hate-deplatforming (2023) Disrupting hate: The effect of deplatform` [library note; other file; file names it elsewhere; primary-study] at library/frontier-2020s/thomas-2023-disrupting-hate-deplatforming.md:81 (Key findings); shared: onlin_audienc, audienc, onlin
    > From the Results section.
- **A0990** line 782, under `7. Parasocial crowds`
  > Whether a bonded companion bot persuades better than a stranger bot.
  - 0.20 `request:HANDOFF.md:321` [librarian request; other file] at HANDOFF.md:321 (5. Open librarian requests > 5a. From the phase 5 frontier work > Added 2026-12-19 (round 6 and side finds)); shared: companion_bot, bot, companion
    > de-freitas note cited by the companion-bots card: "right after use" is the note's wording; the abstract says momentary reductions after use.
  - 0.16 `meyer-2015-two-cheers-corporate-experimentation (2015) Two Cheers for Corporate Experiment` [library note; other file; critique; design words] at library/bench/meyer-2015-two-cheers-corporate-experimentation.md:35 (Key findings); shared: ran_week, week, ran
    > The experiment ran for one week in January 2012 and involved about 700,000 users.
  - 0.17 `ye-2021-inertia-trend-seeking (2021) Collective patterns of social diffusion are shaped by` [library note; other file; file names it elsewhere; primary-study] at library/frontier-2020s/ye-2021-inertia-trend-seeking.md:86 (Key findings); shared: bot, seek
    > 3 bots (25%): 4 of 6. 4 bots (33%): 6 of 7. Total 16 of 20.
- **A0991** line 783, under `7. Parasocial crowds`
  > How many unaffected teenagers watched tic content.
  - 0.38 `martino-2022-functional-tic-registry (2022) The spectrum of functional tic-like behaviours` [library note; other file; file names it elsewhere; dataset] at library/frontier-2020s/martino-2022-functional-tic-registry.md:53 (Key findings); shared: watch_tic, tic_content, watch, tic, content
    > Close to 60% said outright that they had watched tic content on social media.
  - 0.31 `hull-2021-tics-tiktok (2021) Tics and TikTok: Functional Tics Spread Through Social Media` [library note; other file; file names it elsewhere; primary-study] at library/frontier-2020s/hull-2021-tics-tiktok.md:51 (Replication and critique); shared: unaffect_teenag, unaffect, teenag, tic, rate, cannot
    > Six cases from one clinic cannot establish cause. Exposure was self-reported after onset, and the series gives no rate of the same exposure among unaffected teenagers. There is no comparison group.
  - 0.17 `doi:10.1136/bmjph-2025-004086, arouch-2026` [unlinked mention; other file; file names it elsewhere; in HANDOFF; recorded as: near finds; 4 mentions] at frontier/review.md:264 (frontmatter: recheck_r5); shared: unaffect_teenag, unaffect, teenag
    > - "Section 3: attention bullet given a searched record and an outside review (Arouch and colleagues 2026); recommendation-only bullet now names alsharawy-2025 and ibrahim-2026 as near finds, as the feeds theme does; the altay sentence reworded (it shared a 7-…
- **A0992** line 784, under `7. Parasocial crowds`
  > Whether finfluencer audiences follow tone rather than accuracy.
  - 0.23 `openalex:w7171272958, hruskova-2026, hrušková-2026` [unlinked mention; other file; paragraph points to that file; 5 mentions] at frontier/hypothesis-finfluencer-audience-ignores-accuracy.md:94 (What is already tested); shared: finfluenc, tone, rath, follow, post
    > Hrušková 2026, a thesis on 18 Czech finfluencers on X (OpenAlex W7171272958): most were unskilled; post visibility changed the sign of the link between skill and follower count; engagement followed follower count rather than advice quality. Cross-section, 18…
  - 0.22 `openalex:w4368249759, kakhbod-2023` [unlinked mention; other file; paragraph points to that file; recorded as: near finds; 2 mentions] at frontier/hypothesis-finfluencer-audience-ignores-accuracy.md:145 (Searched); shared: finfluenc, tone, accuracy, follow
    > Skeptic red-team, 2026-12-13 (see the redteam notes above): OpenAlex from 2023, seven queries on finfluencer followers, accuracy, skill and bullish tone; all 37 OpenAlex works citing Kakhbod 2023 (W4368249759); arXiv API abs:finfluencers, abs:"financial influ…
  - 0.21 `arxiv:2607.05203, ghadafi-2026, kropiunig-2026 (+1 more on the line)` [unlinked mention; other file; paragraph points to that file; 2 mentions] at frontier/hypothesis-finfluencer-audience-ignores-accuracy.md:146 (Searched); shared: finfluenc, tone, accuracy, follow
    > Read and judged indirect: Ghadafi and Andriotis 2026 (arXiv 2607.05203), engagement and disclaimers of 71 UK TikTok finfluencers, no accuracy; Kropiunig, Kremer and Haslhofer 2026 (doi 10.1145/3772318.3791784), interviews with 13 crypto opinion leaders. None…
  - 0.19 `doi:10.1007/s12599-025-00947-1, haase-2025` [unlinked mention; other file; paragraph points to that file; 4 mentions] at frontier/hypothesis-finfluencer-audience-ignores-accuracy.md:97 (What is already tested); shared: finfluenc, rath, audienc, crowd, post
    > Haase, Rath, Krauss and Schoder 2025, Business and Information Systems Engineering (doi 10.1007/s12599-025-00947-1): in 80 million posts, finfluencer sentiment predicted crowd sentiment in the short term, not the reverse. Neither measures audience growth.
  - (1 more in the JSON)
- **A0993** line 802, under `8. Trust migration, from institutions to in-groups`; triggers: no note measures
  > Whether trust moves to peers and in-groups.
  - 0.33 `gallup-2026-confidence-institutions (2026) Confidence in Institutions (Gallup Historical T` [library note; other file; dataset] at library/frontier-2020s/gallup-2026-confidence-institutions.md:43 (Replication and critique); shared: trust_friend, friend, trust, peer, institution, ask
    > The poll asks nothing about trust in friends, family or peers.
  - 0.20 `state-2015-equal-sign (2015) The Diffusion of Support in an Online Social Movement: Eviden` [library note; other file; primary-study] at library/bench/state-2015-equal-sign.md:35 (Replication and critique); shared: friend_group, friend, group
    > The analysis relies on Facebook's internal data. Compare [ugander-2012-structural-diversity], also on Facebook, where the number of distinct friend groups mattered more than the number of friends.
- **A0994** line 803, under `8. Trust migration, from institutions to in-groups`; triggers: stays open
  > Whether party splits explain why countries differ in their 2018 to 2025 change.
  - 0.20 `cologna-2025-trust-scientists-68-countries (2025) Trust in scientists and their role in so` [library note; other file; file names it elsewhere; large-preregistered] at library/frontier-2020s/cologna-2025-trust-scientists-68-countries.md:34 (Key findings); shared: scient, trust_scient, country, trust
    > In most countries a majority trusts scientists.
  - 0.19 `doi:10.1093/psquar/qqaf006, bryan-2025` [unlinked mention; other file; paragraph points to that file; 2 mentions] at frontier/hypothesis-science-trust-fall-is-partisan.md:346 (Searched); shared: pandemic_rule, scient, trust_scient, rule, country, trust
    > (8) Bryan and colleagues 2025, doi 10.1093/psquar/qqaf006, abstract opened at OpenAlex: trust in partisan and nonpartisan institutions predicts support for pandemic rules in 57 countries; levels, not change in trust in scientists. (9) Hyde 2026, doi 10.1177/0…
  - 0.19 `beknazar-yuzbashev-2026-toxicity-mental-health (2026) Social Media Toxicity and Mental Hea` [library note; other file; file names it elsewhere; primary-study] at library/frontier-2020s/beknazar-yuzbashev-2026-toxicity-mental-health.md:117 (Key findings); shared: party_split, split, party, group
    > Party split: 0.19 s.d. for Democrats, 0.16 for Republicans, 0.03 for independents (Introduction, p. 3; Figure 7a, p. 28). Party was a registered subgroup, but as two groups with leaners pooled; the three-group version reported here is a deviation (OA p. 32),…
  - 0.18 `rathje-2025-unfollowing-hyperpartisan-influencers (2025) Unfollowing hyperpartisan social ` [library note; other file; file names it elsewhere; primary-study; design words] at library/frontier-2020s/rathje-2025-unfollowing-hyperpartisan-influencers.md:47 (Key findings); shared: polar_index, minus, party, index, chang, polar
    > In-party feeling did not change; the polarization index (in-party minus out-party) was not significant in Experiment 2 (p = 0.089) (Experiment 2, main outcomes).
  - (1 more in the JSON)
- **A0995** line 816, under `9. Crowd safety and dynamics (brief)`; triggers: no note
  > **Unknown** (searched: [frontier-crowd-safety-and-dynamics], Unknown, where each bullet carries its own search record): how much any measure lowers deaths, since a 2026 systematic review found 13 studies, none randomized, with outcomes mostly crowd-flow proxies rather than injuries or deaths, and gains in density that are simulation outputs ([de-almeida-2019-human-stampedes], [chowhan-2026-stampede-prevention-r…
  - 0.18 `hsieh-2009-human-stampedes-epidemiology (2009) Epidemiological Characteristics of Human St` [library note; other file; file names it elsewhere; dataset] at library/bench/hsieh-2009-human-stampedes-epidemiology.md:102 (Key findings); shared: injury, death, stamped, event
    > 7,069 deaths across 213 events with death data; at least 14,078 injuries across 179 events.
  - 0.17 `doi:10.1371/journal.pone.0299950 (+2 more on the line)` [unlinked mention; other file; paragraph points to that file; recorded as: no note] at frontier/frontier-crowd-safety-and-dynamics.md:201 (Unknown); shared: dens, deploy_system, dens_sens, deploy, festiv, ear_warn
    > No note whose text or abstract was read tests a deployed system against outcomes (searched: library notes; OpenAlex from 2023, 'real-time crowd density monitoring deployed system evaluation event' and 'crowd monitoring sensor early warning field deployment fe…
- **A0998** line 828, under `10. Collective intelligence and forecasting (brief)`; triggers: no note tests, untested
  > **Unknown** (searched: [frontier-collective-intelligence-and-forecasting], Unknown): prediction markets after 2020, which no note tests ([douven-2026-llm-crowds] uses market prices only as a benchmark, and on its 208-question set, not the clean subset, the market beat its 15 models; the gap is the library's, since field studies of such markets exist outside it and are named in the theme file); whether pooling la…
  - 0.17 `doi:10.1007/978-3-032-11892-9_3, csaszar-2026, husu-2026` [unlinked mention; other file; paragraph points to that file; in HANDOFF; 9 mentions] at frontier/frontier-collective-intelligence-and-forecasting.md:51 (frontmatter: redteam); shared: blind_first, well_weight, weight_human, simoiu, model_memb, blind
    > Hybrid crowds moved from Unknown to Suspected on benjamin-2023 (0.3065 against 0.3398, d = 0.126, p. 10; about 97% of the gap from the human weighting rule, p. 11) plus schoenegger-2024; the remaining Unknown is language models as members of a well-weighted h…
- **A1002** line 857, under `12. Misinformation and correction (brief)`; triggers: no note, not cited as support, unmeasured
  > **Unknown** (searched: [frontier-misinformation-and-correction], Unknown, where each bullet carries its own search list, and Open hypotheses): the effect of a displayed community note on belief in the field (an outside survey experiment found notes helped people pick out misleading posts; the effect on resharing, and accuracy prompts, are library gaps with outside field tests, not field unknowns); whether hidden o…
  - 0.23 `doi:10.1093/pnasnexus/pgae217, drolsbach-2024` [unlinked mention; other file; paragraph points to that file; in HANDOFF; design words; recorded as: no note; 5 mentions] at frontier/frontier-misinformation-and-correction.md:256 (Unknown); shared: pick_mislead, peopl_pick, help_peopl, mislead_post, mislead, display
    > One survey experiment outside the library tested belief: in a randomized online study of 1,810 Americans shown 36 posts, notes that explained why a post misled were trusted more than bare flags and helped people pick out misleading posts (Drolsbach, Solovev a…

## 5. Other live statements with a fresh strong candidate

Substantive statements with at least one candidate at or above 0.24 that the statement's file names nowhere. Files are ordered by their best fresh score. Up to three candidates each; the rest are in the JSON.

## 5a. Frontier, map, ledger, cases, applications (171)

### `map/6-markets/mania-anatomy/market-reflexivity.md` (1)

- **A3514** line 59, under `Best counter-evidence`; triggers: no reliable evidence
  > [fama-2014-two-pillars]: no reliable evidence that large price declines can be predicted.
  - 0.72 `greenwood-2022-predictable-financial-crises (2022) Predictable Financial Crises` [library note; other file; primary-study] at library/frontier-2020s/greenwood-2022-predictable-financial-crises.md:46 (Replication and critique); shared: pric_declin, declin_predict, declin, pric, predict
    > [fama-2014-two-pillars] holds that price declines are not predictable.
  - 0.22 `cai-2019-bond-herding (2019) Institutional herding and its price impact: Evidence from the` [library note; other file; primary-study] at library/bench/cai-2019-bond-herding.md:37 (Key findings); shared: larg_pric, pric, larg, market
    > Sell herds are followed by large price drops that later reverse.
  - 0.17 `mitchell-2002-limited-arbitrage (2002) Limited Arbitrage in Equity Markets` [library note; other file; primary-study] at library/bench/mitchell-2002-limited-arbitrage.md:36 (Key findings); shared: larg_pric, pric, larg, market
    > A specialised arbitrageur's returns would have been 50 percent larger had prices converged along a smooth path.
  - (1 more in the JSON)

### `ledger/claims/anomaly-returns-persist-where-arbitrage-is-costly.md` (1)

- **A1036** line 44, under `Why this grade`; triggers: unmeasured
  > The claim does not show that noise traders create these returns, and it does not rule out unmeasured risk.
  - 0.49 `black-1986-noise (1986) Noise` [library note; other file; theory; design words] at library/bench/black-1986-noise.md:44 (Replication and critique); shared: trad_cre, nois_trad, nois, cre, trad, risk
    > An essay cannot be replicated. Its ideas were formalised in [delong-1990-noise-trader-risk], where noise traders create a risk that deters arbitrage.
  - 0.34 `delong-1990-noise-trader-risk (1990) Noise Trader Risk in Financial Markets` [library note; other file; theory] at library/core-50/delong-1990-noise-trader-risk.md:31 (Key findings); shared: nois_trad, nois, cre, trad, return, risk
    > Noise traders can earn higher expected returns than rational investors. They are paid for bearing the extra risk that they create.
  - 0.28 `shleifer-1997-limits-of-arbitrage (1997) The Limits of Arbitrage` [library note; other file; theory] at library/bench/shleifer-1997-limits-of-arbitrage.md:43 (Replication and critique); shared: nois_trad, nois, trad, risk
    > It adds an agency channel to the noise-trader risk of [delong-1990-noise-trader-risk]. One author is common to both papers.
  - (2 more in the JSON)

### `map/1-foundations-history/modern-turn/self-categorization-theory.md` (2)

- **A3330** line 42, under `Boundary conditions`; triggers: not measured
  > Depersonalization is not measured directly.
  - 0.31 `hogg-2001-social-identity-leadership (2001) A Social Identity Theory of Leadership` [library note; other file; theory] at library/bench/hogg-2001-social-identity-leadership.md:32 (Method); shared: categor_theory, self_categor, categor, self, theory
    > A theory paper of 17 pages. It builds on social identity and self-categorization theory and reviews the supporting studies available in 2001.
  - 0.28 `bowes-2023-conspiratorial-mind-meta (2023) The conspiratorial mind: A meta-analytic review` [library note; other file; meta-analysis] at library/frontier-2020s/bowes-2023-conspiratorial-mind-meta.md:31 (Key findings); shared: boundary_condition, boundary, condition, theory
    > Relations shift with boundary conditions such as the kind of conspiracy theory.
  - 0.25 `drury-2009-everyone-for-themselves (2009) Everyone for themselves? A comparative study of ` [library note; other file; primary-study] at library/bench/drury-2009-everyone-for-themselves.md:37 (Key findings); shared: categor_theory, self_categor, categor, self, theory
    > They propose self-categorization theory as the base for a new account.
  - (2 more in the JSON)
- **A3331** line 46, under `Evidence`; triggers: no preregistered replication
  > No preregistered replication was found.
  - 0.49 `hogg-2001-social-identity-leadership (2001) A Social Identity Theory of Leadership` [library note; other file; theory] at library/bench/hogg-2001-social-identity-leadership.md:32 (Method); shared: categor_theory, self_categor, categor, self, theory
    > A theory paper of 17 pages. It builds on social identity and self-categorization theory and reviews the supporting studies available in 2001.
  - 0.40 `drury-2009-everyone-for-themselves (2009) Everyone for themselves? A comparative study of ` [library note; other file; primary-study] at library/bench/drury-2009-everyone-for-themselves.md:37 (Key findings); shared: categor_theory, self_categor, categor, self, theory
    > They propose self-categorization theory as the base for a new account.
  - 0.28 `tarde-1890-laws-of-imitation (1890) The Laws of Imitation` [library note; other file; book] at library/bench/tarde-1890-laws-of-imitation.md:40 (Key findings); shared: sampl_size, sampl, size
    > No sample sizes or effect sizes exist for this book.
  - (2 more in the JSON)

### `frontier/hypothesis-oscillation-onset-warning.md` (1)

- **A0739** line 113, under `What is already tested`; triggers: no study found tests
  > No study found tests oscillation onset as a warning against incident-free controls, with lead time measured.
  - 0.46 `doi:10.1016/j.ssci.2026.107537 (+2 more on the line)` [unlinked mention; other file; in HANDOFF; 2 mentions] at HANDOFF.md:209 (5. Open librarian requests > 5a. From the phase 5 frontier work); shared: onset_warn, oscill, oscill_onset, onset, warn
    > [hypothesis-oscillation-onset-warning] Look again for abstracts of doi 10.1016/j.ssci.2026.107537, 10.1016/j.ssci.2026.107438 and 10.1016/j.ssci.2026.107450 (publisher pages). OpenAlex and Crossref hold none for any of the three. (optional).
  - 0.37 `doi:10.23919/icact68090.2026.11431437, chang-2026 (+1 more on the line)` [unlinked mention; other file; in HANDOFF; recorded as: nearest finds; 8 mentions] at HANDOFF.md:207 (5. Open librarian requests > 5a. From the phase 5 frontier work); shared: onset_warn, oscill, oscill_onset, onset, warn
    > [hypothesis-oscillation-onset-warning] Source notes for Chang 2026 (doi 10.23919/icact68090.2026.11431437) and Chang, Jung and Park 2024 (doi 10.18517/ijaseit.14.1.19764). The oscillation file cites them as record-only nearest finds. (optional).
  - 0.45 `doi:10.18517/ijaseit.14.1.19764, chang-2024` [unlinked mention; other file; file names it elsewhere; in HANDOFF; 4 mentions] at frontier/hypothesis-oscillation-onset-warning.md:34 (frontmatter: redteam); shared: free_control, incident_free, lead_time, oscill, oscill_onset, incident
    > (2) Chang, Jung and Park 2024, doi 10.18517/ijaseit.14.1.19764: 50 videos of 35 incidents sorted into risk levels. Neither tests oscillation onset, has incident-free controls or measures lead time, so the untested status stands.
  - (2 more in the JSON)

### `map/1-foundations-history/classical-crowd-theory/tarde-imitation.md` (1)

- **A3301** line 70, under `How to use it`; triggers: not established
  > The size of the effect is not established.
  - 0.42 `cheng-2014-wall-street-housing-bubble (2014) Wall Street and the Housing Bubble` [library note; other file; primary-study] at library/bench/cheng-2014-wall-street-housing-bubble.md:41 (Key findings); shared: size_effect, size, effect
    > Sample size and effect sizes: not read on an opened page.
  - 0.41 `luskin-2002-considered-opinions (2002) Considered Opinions: Deliberative Polling in Britai` [library note; other file; primary-study] at library/bench/luskin-2002-considered-opinions.md:37 (Key findings); shared: size_effect, size, effect
    > No sample size or effect size is in the abstract, so none is recorded here.
  - 0.33 `mcdougall-1920-group-mind (1920) The Group Mind: A Sketch of the Principles of Collective ` [library note; other file; book] at library/bench/mcdougall-1920-group-mind.md:39 (Key findings); shared: size_effect, size, effect
    > No sample sizes or effect sizes exist for this book.
  - (2 more in the JSON)

### `ledger/claims/ai-dialogue-reduces-conspiracy-belief.md` (2)

- **A1028** line 46, under `Why this grade`; triggers: no source
  > No source is filed as a replication by another lab, a meta-analysis or a large preregistered study: the Ballot study is preregistered but filed as a primary study of 554 people.
  - 0.36 `chattaraj-2009-fundamental-diagram-cultures (2009) Comparison of Pedestrian Fundamental Di` [library note; other file; primary-study; design words] at library/bench/chattaraj-2009-fundamental-diagram-cultures.md:32 (Method); shared: fil_primary, fil, primary
    > Group sizes are not stated there. One author is shared with the original study, so this is not an independent replication and the note is filed as a primary study.
  - 0.27 `coppock-2020-political-advertising (2020) The small effects of political advertising are s` [library note; other file; primary-study; design words] at library/frontier-2020s/coppock-2020-political-advertising.md:55 (Replication and critique); shared: fil_primary, fil, primary, larg
    > The sample is large, but I found no statement on the opened page that the design was preregistered, so it is filed as a primary study. Commercial advertising shows the same pattern in [shapiro-2021-tv-advertising].
  - 0.26 `marks-2025-ingroup-solidarity-crises (2025) Ingroup solidarity drives social media engagem` [library note; other file; primary-study; design words] at library/frontier-2020s/marks-2025-ingroup-solidarity-crises.md:55 (Replication and critique); shared: fil_primary, fil, primary, larg
    > It is preregistered, but 62,118 posts over a few weeks is a modest sample next to the other studies, so it is filed as a primary study and not as a large preregistered one. Two of its authors also wrote [kyrychenko-2024-social-identity-ukraine], and that pa…
  - (2 more in the JSON)
- **A1029** line 65, under `What would change the grade`; triggers: stays open
  > It records no follow-up, so the durability gap stays open.
  - 0.42 `walter-2019-continued-influence-meta (2019) A Meta-Analytic Examination of the Continued I` [library note; other file; meta-analysis] at library/bench/walter-2019-continued-influence-meta.md:116 (Replication and critique); shared: durabil_gap, durabil, gap, chang
    > Added by the skeptic: durability is the gap. The pooled p value of .045 is also fragile: a small change in the study set could move it past .05.
  - 0.35 `boissin-2025-ai-perceived-human (2025) Dialogues with large language models reduce conspir` [library note; other file; file names it elsewhere; primary-study] at library/frontier-2020s/boissin-2025-ai-perceived-human.md:90 (Replication and critique); shared: durabil, follow
    > Durability: no follow-up is reported in the full text.
  - 0.25 `meyer-2024-street-epistemologist-chatbot (2024) Using an AI-powered "street epistemologist` [library note; other file; file names it elsewhere; primary-study; design words] at library/frontier-2020s/meyer-2024-street-epistemologist-chatbot.md:69 (Replication and critique); shared: durabil, ballot, follow
    > Against a control chat, confidence fell more under both an AI label and a human label (ballot note, Method and Key findings). Belief was measured right after the chat, and that note records no follow-up (ballot note, Replication and critique), so it does not…
  - (1 more in the JSON)

### `cases/markets/silicon-valley-bank-run-2023.md` (2)

- **A0207** line 260, under `Who moved first`; triggers: no longer in the data
  > Its tests of payment size estimate the unusual payments of banks run on 10 March and on 13 March, days on which Silicon Valley Bank is no longer in the data, so they do not measure that bank's run ([cipriani-2024-tracing-bank-runs], pp. 16-17 and table 1 of the June 2026 revision).
  - 0.35 `request:HANDOFF.md:274` [librarian request; other file] at HANDOFF.md:274 (5. Open librarian requests > 5a. From the phase 5 frontier work > From the SVB case rewrite (2026-12-19), non-blocking); shared: bank_run, bank, valley_bank, valley, silicon_valley, silicon
    > cipriani-2024-tracing-bank-runs: record whether Silicon Valley Bank is in the 624-bank sample and among the 22 run banks.
  - 0.25 `rose-2023-speed-size-bank-runs (2023) Understanding the Speed and Size of Bank Runs in His` [library note; other file; review] at library/frontier-2020s/rose-2023-speed-size-bank-runs.md:38 (Key findings); shared: bank_run, bank, valley_bank, valley, silicon_valley, silicon
    > Same table: insured shares of deposits before the run were 6% at Silicon Valley Bank, 10% at Signature, 11% at Silvergate and 32% at First Republic, against 15% at Continental Illinois.
  - 0.33 `fed-oig-2023-svb-material-loss-review (2023) Material Loss Review of Silicon Valley Bank` [library note; other file; file names it elsewhere; report] at library/frontier-2020s/fed-oig-2023-svb-material-loss-review.md:179 (Method); shared: bank, valley_bank, valley, silicon_valley, silicon
    > What it is not:
  - (2 more in the JSON)
- **A0209** line 292, under `Strongest counter-account`; triggers: not tested
  > A cross-section of 22 run banks also cannot settle what drove one bank: the review's solvency account of Silicon Valley Bank itself is not tested by it.
  - 0.41 `request:HANDOFF.md:274` [librarian request; other file] at HANDOFF.md:274 (5. Open librarian requests > 5a. From the phase 5 frontier work > From the SVB case rewrite (2026-12-19), non-blocking); shared: run_bank, bank, valley_bank, valley, silicon_valley, silicon
    > cipriani-2024-tracing-bank-runs: record whether Silicon Valley Bank is in the 624-bank sample and among the 22 run banks.
  - 0.24 `rose-2023-speed-size-bank-runs (2023) Understanding the Speed and Size of Bank Runs in His` [library note; other file; review] at library/frontier-2020s/rose-2023-speed-size-bank-runs.md:38 (Key findings); shared: bank, valley_bank, valley, silicon_valley, silicon, run
    > Same table: insured shares of deposits before the run were 6% at Silicon Valley Bank, 10% at Signature, 11% at Silvergate and 32% at First Republic, against 15% at Continental Illinois.
  - 0.40 `fed-oig-2023-svb-material-loss-review (2023) Material Loss Review of Silicon Valley Bank` [library note; other file; file names it elsewhere; report] at library/frontier-2020s/fed-oig-2023-svb-material-loss-review.md:179 (Method); shared: bank, valley_bank, valley, silicon_valley, silicon
    > What it is not:
  - (2 more in the JSON)

### `map/4-collective-dynamics/networks/clustering-and-weak-ties.md` (2)

- **A3446** line 48, under `Evidence`; triggers: no replication
  > One platform; no replication.
  - 0.33 `greenberg-2016-weak-ties-mba-job-search (2016) The Strength of Weak Ties in MBA Job Search` [library note; other file; primary-study] at library/bench/greenberg-2016-weak-ties-mba-job-search.md:36 (Key findings); shared: weak_tie, tie, job, weak
    > Students were considerably more likely to accept offers that came through weak ties.
  - 0.32 `jahani-2023-long-ties-prosperity (2023) Long ties, disruptive life events, and economic pr` [library note; other file; primary-study] at library/frontier-2020s/jahani-2023-long-ties-prosperity.md:40 (Replication and critique); shared: job_move, weak_tie, tie, job, weak, move
    > The finding that strength helps is in line with [park-2018-long-range-ties] and with the per-tie results in [gee-2017-strong-ties-job-finding]. It sits uneasily with a simple reading of [rajkumar-2022-weak-ties-causal], where moderately weak ties did mo…
  - 0.28 `gee-2017-strong-ties-job-finding (2017) Social Networks and Labor Markets: How Strong Ties` [library note; other file; primary-study] at library/bench/gee-2017-strong-ties-job-finding.md:28 (Thesis); shared: weak_tie, tie, job, weak
    > Most people who get job help get it from a weak tie, but only because weak ties are numerous. Tie for tie, a strong tie is worth more.
  - (2 more in the JSON)
- **A3447** line 50, under `Evidence`; triggers: no replication
  > No replication, meta-analysis or large preregistered study is in the library.
  - 0.41 `greenberg-2016-weak-ties-mba-job-search (2016) The Strength of Weak Ties in MBA Job Search` [library note; other file; primary-study] at library/bench/greenberg-2016-weak-ties-mba-job-search.md:36 (Key findings); shared: weak_tie, tie, weak
    > Students were considerably more likely to accept offers that came through weak ties.
  - 0.35 `bakshy-2012-social-networks-diffusion (2012) The role of social networks in information di` [library note; other file; primary-study] at library/bench/bakshy-2012-social-networks-diffusion.md:35 (Key findings); shared: weak_tie, tie, weak
    > Individual strong ties had more influence than individual weak ties.
  - 0.42 `gee-2017-paradox-weak-ties (2017) The paradox of weak ties in 55 countries` [library note; other file; file names it elsewhere; primary-study] at library/bench/gee-2017-paradox-weak-ties.md:35 (Key findings); shared: weak_tie, tie, weak
    > More jobs still came via weak ties, because people have many more of them.
  - (2 more in the JSON)

### `ledger/claims/unstructured-like-minded-talk-polarizes.md` (1)

- **A1201** line 31, under `Why this grade`; triggers: untested
  > Persistence is untested.
  - 0.41 `turner-1998-groupthink-25-years (1998) Twenty-Five Years of Groupthink Theory and Research` [library note; other file; review] at library/bench/turner-1998-groupthink-25-years.md:39 (Replication and critique); shared: carry_weight, weight, carry
    > The tests that carry weight are [tetlock-1992-groupthink-test], [mullen-1994-cohesiveness-decision-quality] and [park-2000-groupthink-empirical]. The theory is [janis-1982-groupthink]. OpenAlex does not flag a retraction.
  - 0.23 `king-2017-news-media-public-expression (2017) How the news media activate public expressio` [library note; other file; primary-study] at library/bench/king-2017-news-media-public-expression.md:45 (Replication and critique); shared: persistenc, read
    > The effect is measured over one week. Persistence was not read on the opened page.
  - 0.18 `hackenburg-2026-ai-out-persuades-experts (2026) AI out-persuades expert humans in text-bas` [library note; other file; large-preregistered] at library/frontier-2020s/hackenburg-2026-ai-out-persuades-experts.md:115 (Method); shared: session, issu
    > Repeat sessions: in Studies 1 to 3 a persuadee could take several sessions. Within one study each session used an issue that person had not yet seen; across studies an issue could come back (SI 2.2.1; SI 4.2). Study 4 allowed one session.
  - (2 more in the JSON)

### `ledger/claims/nonviolent-campaigns-succeed-more-often.md` (2)

- **A1135** line 17, under `Why this grade`; triggers: no independent replication
  > So there is no independent replication of the count.
  - 0.40 `doi:10.3390/g12040089, watson-2021` [unlinked mention; other file; 24 mentions] at library/frontier-2020s/brand-2021-domain-specific-prestige.md:27 (frontmatter: review); shared: count, add
    > - "Added by skeptic: Watson et al. 2021 as counter-evidence."
  - 0.34 `brunnermeier-2009-market-funding-liquidity (2009) Market Liquidity and Funding Liquidity` [library note; other file; theory] at library/bench/brunnermeier-2009-market-funding-liquidity.md:43 (Replication and critique); shared: count, shar
    > [brunnermeier-2005-predatory-trading] shares both authors. Do not count the two as independent.
  - 0.26 `doi:10.1017/s000305541900042x, hager-2019` [unlinked mention; other file; design words; 4 mentions] at library/bench/bauer-2016-war-cooperation.md:31 (frontmatter: review); shared: count, add
    > - "Added Hager et al. 2019 as counter-evidence in Replication and critique."
  - (2 more in the JSON)
- **A1134** line 17, under `Why this grade`; triggers: no data
  > All three share an author. [onken-2021-criticisms-civil-resistance] defends the field but adds no data.
  - 0.29 `rathje-2021-outgroup-animosity (2021) Out-group animosity drives engagement on social medi` [library note; other file; primary-study] at library/frontier-2020s/rathje-2021-outgroup-animosity.md:43 (Key findings); shared: twic_often, twic, often, shar
    > Posts about the out-group were shared about twice as often as those about the in-group.
  - 0.17 `canetti-1960-crowds-power (1960) Crowds and Power` [library note; other file; book] at library/core-50/canetti-1960-crowds-power.md:32 (Replication and critique); shared: defend, book
    > All three of these authors defend the book; none tests it. None of its categories has been operationalised and tested as far as this search found.
  - 0.21 `anisin-2020-debunking-nonviolent-myths (2020) Debunking the Myths Behind Nonviolent Civil ` [library note; other file; file names it elsewhere; critique] at library/frontier-2020s/anisin-2020-debunking-nonviolent-myths.md:48 (Key findings); shared: nonviolent_campaign, nonviolent, campaign
    > Nonviolent campaigns: 48% success.

### `map/3-emotion-identity/needs/need-to-belong.md` (2)

- **A3415** line 83, under `Evidence`; triggers: no large preregistered replication
  > No large preregistered replication of Cyberball was found.
  - 0.27 `anderson-2015-desire-for-status (2015) Is the desire for status a fundamental human motive` [library note; other file; review] at library/bench/anderson-2015-desire-for-status.md:31 (Key findings); shared: belong, need_belong, need
    > The motive does not reduce to the need to belong.
  - 0.20 `baumeister-1995-need-to-belong (1995) The need to belong: Desire for interpersonal attachm` [library note; other file; file names it elsewhere; review] at library/bench/baumeister-1995-need-to-belong.md:30 (Key findings); shared: belong, need_belong, need
    > Belonging shapes emotion and cognition strongly.
- **A3416** line 104, under `How to use it`; triggers: no source here measures
  > This is an extension; no source here measures belonging among traders.
  - 0.40 `anderson-2015-desire-for-status (2015) Is the desire for status a fundamental human motive` [library note; other file; review] at library/bench/anderson-2015-desire-for-status.md:31 (Key findings); shared: belong, need_belong, need
    > The motive does not reduce to the need to belong.
  - 0.29 `baumeister-1995-need-to-belong (1995) The need to belong: Desire for interpersonal attachm` [library note; other file; file names it elsewhere; review] at library/bench/baumeister-1995-need-to-belong.md:30 (Key findings); shared: belong, need_belong, need
    > Belonging shapes emotion and cognition strongly.

### `map/1-foundations-history/modern-turn/deindividuation-and-side.md` (2)

- **A3323** line 60, under `Best counter-evidence`; triggers: no replication
  > No replication was found.
  - 0.37 `spears-2016-deindividuation (2016) Deindividuation` [library note; other file; review] at library/bench/spears-2016-deindividuation.md:31 (Method); shared: side_model, deindividu, side, model
    > Handbook review chapter by a co-author of the SIDE model. Full text not read.
  - 0.29 `doi:10.1177/00223433231220269, lutscher-2024` [unlinked mention; other file; design words; 2 mentions] at map/1-foundations-history/mass-society-propaganda/ellul-total-propaganda.md:26 (frontmatter: review); shared: best_count, best, count
    > - "Best counter-evidence: \"not replicated\" corrected after finding the Lutscher and Donnay 2024 extension."
  - 0.21 `doi:10.1002/ejsp.2420250402, martin-1995` [unlinked mention; other file; 4 mentions] at map/2-social-influence/minority-influence/minority-influence-and-conversion.md:21 (frontmatter: review); shared: best_count, best, count
    > - "Best counter-evidence: the afterimage sentence said the outcome was unverified; replaced with the outcome read in the opened abstract of Martin 1995 (doi 10.1002/ejsp.2420250402), now recorded in the moscovici-1969 note"
  - (2 more in the JSON)
- **A3324** line 62, under `Best counter-evidence`; triggers: no independent update was found
  > No independent update was found.
  - 0.40 `wilson-1993-source-effects-meta (1993) Source effects in communication and persuasion rese` [library note; other file; meta-analysis] at library/bench/wilson-1993-source-effects-meta.md:42 (Replication and critique); shared: modern_bia, pred_modern, bia_correction, pred, modern, correction
    > The review predates modern bias-correction methods. It measures persuasion soon after exposure; [kumkale-2004-sleeper-effect-meta] shows the source discount can shrink later under some conditions. [hovland-1951-source-credibility] is the founding study. A…
  - 0.32 `trappey-1996-subliminal-meta-analysis (1996) A meta-analysis of consumer choice and sublim` [library note; other file; meta-analysis] at library/bench/trappey-1996-subliminal-meta-analysis.md:39 (Replication and critique); shared: modern_bia, pred_modern, bia_correction, pred, modern, correction
    > The analysis predates modern bias-correction methods and the pooled studies are old and mixed in quality, so the estimate is rough. It also predates goal-based priming studies. [karremans-2006-beyond-vicary] later reported a choice effect limited to thirsty…
  - 0.27 `spears-2016-deindividuation (2016) Deindividuation` [library note; other file; review] at library/bench/spears-2016-deindividuation.md:31 (Method); shared: side_model, deindividu, side, model
    > Handbook review chapter by a co-author of the SIDE model. Full text not read.
  - (2 more in the JSON)

### `map/6-markets/sentiment/noise-traders.md` (3)

- **A3545** line 38, under `Mechanism`; triggers: stays open
  > The gap stays open (see [limits-to-arbitrage]).
  - 0.32 `pontiff-1996-costly-arbitrage (1996) Costly Arbitrage: Evidence from Closed-End Funds` [library note; other file; primary-study] at library/bench/pontiff-1996-costly-arbitrage.md:38 (Key findings); shared: nois_trad, nois, trad
    > The author reads the result as fitting noise-trader models.
  - 0.30 `cipriani-2005-herd-behavior-laboratory-market (2005) Herd Behavior in a Laboratory Financi` [library note; other file; primary-study] at library/bench/cipriani-2005-herd-behavior-laboratory-market.md:35 (Key findings); shared: inform_trad, trad, inform
    > Some subjects ignored their private information and did not trade.
  - 0.28 `mitchell-2002-limited-arbitrage (2002) Limited Arbitrage in Equity Markets` [library note; other file; primary-study] at library/bench/mitchell-2002-limited-arbitrage.md:43 (Replication and critique); shared: nois_trad, nois, gap, trad
    > The paper explains persistence through risk and frictions. It does not show that the original gap came from noise traders. That part of the claim rests on [delong-1990-noise-trader-risk] and on sentiment evidence.
  - (2 more in the JSON)
- **A3547** line 55, under `Evidence`; triggers: no replication
  > The library holds no replication or meta-analysis of the model.
  - 0.40 `pontiff-1996-costly-arbitrage (1996) Costly Arbitrage: Evidence from Closed-End Funds` [library note; other file; primary-study] at library/bench/pontiff-1996-costly-arbitrage.md:38 (Key findings); shared: nois_trad, nois, trad, model
    > The author reads the result as fitting noise-trader models.
  - 0.28 `shleifer-1997-limits-of-arbitrage (1997) The Limits of Arbitrage` [library note; other file; theory] at library/bench/shleifer-1997-limits-of-arbitrage.md:43 (Replication and critique); shared: nois_trad, nois, trad
    > It adds an agency channel to the noise-trader risk of [delong-1990-noise-trader-risk]. One author is common to both papers.
  - 0.24 `doi:10.1111/j.1468-0289.2007.00379.x` [unlinked mention; other file; in HANDOFF; 3 mentions] at HANDOFF.md:395 (5. Open librarian requests > 5b. From the case audits (205 requests across 40 cases)); shared: nois_trad, nois, trad
    > Write a library note for Shea 2007, Economic History Review 60(4), 742-765, DOI 10.1111/j.1468-0289.2007.00379.x. The case relies on it as the noise-trader rebuttal and cites it only through the Dale note.
  - (2 more in the JSON)
- **A3550** line 68, under `Rival explanations`; triggers: unmeasured
  > Unmeasured risk.
  - 0.26 `pontiff-1996-costly-arbitrage (1996) Costly Arbitrage: Evidence from Closed-End Funds` [library note; other file; primary-study] at library/bench/pontiff-1996-costly-arbitrage.md:38 (Key findings); shared: nois_trad, nois, trad, model
    > The author reads the result as fitting noise-trader models.
  - 0.25 `shleifer-1997-limits-of-arbitrage (1997) The Limits of Arbitrage` [library note; other file; theory] at library/bench/shleifer-1997-limits-of-arbitrage.md:43 (Replication and critique); shared: nois_trad, nois, risk, trad
    > It adds an agency channel to the noise-trader risk of [delong-1990-noise-trader-risk]. One author is common to both papers.
  - 0.25 `meyer-2004-protest-opportunities (2004) Protest and Political Opportunities` [library note; other file; review] at library/bench/meyer-2004-protest-opportunities.md:37 (Key findings); shared: riv_explan, explan, riv
    > Only a small number of studies had tested opportunity hypotheses against rival explanations.
  - (2 more in the JSON)

### `ledger/claims/moral-outgroup-content-spreads-further.md` (2)

- **A1128** line 82, under `Why this grade`; triggers: open question
  > The rule is met on paper: independent teams, one meta-analysis, and preregistered work from more than one team (in Yu 2024 the engagement test was a registered open question, not a registered prediction).
  - 0.40 `shen-2025-forced-selective-propaganda (2025) The effects of forced versus selective exposu` [library note; other file; primary-study] at library/frontier-2020s/shen-2025-forced-selective-propaganda.md:104 (Replication and critique); shared: register_prediction, register, prediction
    > **Against the registered hypothesis.** The main result reverses the registered prediction (footnote 2).
- **A1129** line 101, under `What would change the grade`; triggers: open question
  > It rests on [rathje-2021-outgroup-animosity] and [yu-2024-partisanship-social-media], whose engagement test was a registered open question, RQ1, with no expected direction (pp. 806-807).
  - 0.24 `bandy-2023-marginally-abusive-exposure (2023) Exposure to Marginally Abusive Content on Tw` [library note; other file; primary-study] at library/frontier-2020s/bandy-2023-marginally-abusive-exposure.md:58 (Key findings); shared: rq, pp
    > Concentration (RQ1, pp. 27-28):
  - 0.21 `dahlke-2026-ai-untrustworthy-websites-2024 (2026) Exposure to (AI-Generated) Untrustworthy` [library note; other file; primary-study; design words] at library/frontier-2020s/dahlke-2026-ai-untrustworthy-websites-2024.md:82 (Replication and critique); shared: rq, pp, chang
    > The preregistration states H5 and H11 as Trump supporters against Harris supporters (section RQ1 and RQ2). The paper tests them as Republicans against Democrats (pp. 11, 17; S1, pp. S-4 to S-5) without noting the change. For all untrustworthy sites the candid…
  - 0.22 `klinger-2023-campaigns-uglier (2023) Are Campaigns Getting Uglier, and Who Is to Blame? Ne` [library note; other file; file names it elsewhere; primary-study] at library/frontier-2020s/klinger-2023-campaigns-uglier.md:58 (Replication and critique); shared: post_pra, pra, get, attack, post, clos
    > The team is independent of the US studies. Negative campaigning, meaning attacks on opponents, is close to out-group hostility but not the same measure as in [rathje-2021-outgroup-animosity], and the comparison is with all other posts, not with posts praisi…

### `map/1-foundations-history/classical-crowd-theory/mcdougall-group-emotion.md` (1)

- **A3297** line 43, under `Boundary conditions`; triggers: the library holds no
  > The library holds no meta-analysis of emotion transfer in face-to-face groups.
  - 0.39 `strandberg-2017-like-minded-deliberation-norms (2017) Do discussions in like-minded groups` [library note; other file; primary-study; design words] at library/bench/strandberg-2017-like-minded-deliberation-norms.md:42 (Replication and critique); shared: face_group, face_face, face, group
    > Limits: one issue, and no preregistration stated in the abstract. The abstract does not say whether the norms effect differed between online and face-to-face groups.
  - 0.31 `foxcroft-2015-social-norms-alcohol (2015) Social norms information for alcohol misuse in u` [library note; other file; meta-analysis] at library/bench/foxcroft-2015-social-norms-alcohol.md:31 (Method); shared: face_group, face_face, face, group
    > Interventions were grouped by delivery: mailed feedback, web feedback, individual face-to-face, group face-to-face, and campus marketing campaigns. The focus was outcomes four or more months after intervention. Evidence quality was rated moderate or low.
  - 0.30 `parkinson-2011-interpersonal-emotion-transfer (2011) Interpersonal Emotion Transfer: Conta` [library note; other file; review] at library/bench/parkinson-2011-interpersonal-emotion-transfer.md:26 (Method); shared: emotion_transf, transf, emotion
    > A narrative review of studies on interpersonal emotion transfer, by one author. It sorts findings by the process they support and states what each process predicts.
  - (2 more in the JSON)

### `map/7-media-digital-crowds/online-collectives/social-media-induced-illness.md` (2)

- **A3587** line 45, under `Boundary conditions`; triggers: no source
  > Exposure is not sufficient: no source reports how many unaffected teenagers watched the same content.
  - 0.33 `pmc:9129092` [unlinked mention; other file] at HANDOFF.md:165 (4. Known weak spots and provisional items); shared: media_induc, mass_soci, induc_ill, ill, induc, mass
    > The `mass-social-media-induced-illness` ledger claim (line 19) and the social-media-induced-illness card (line 49): the reply PMC9129092 reports 32 patients and a roughly equal sex ratio.
  - 0.20 `doi:10.1136/bmjph-2025-004086, arouch-2026` [unlinked mention; other file; in HANDOFF; recorded as: near finds; 4 mentions] at frontier/review.md:264 (frontmatter: recheck_r5); shared: unaffect_teenag, unaffect, teenag
    > - "Section 3: attention bullet given a searched record and an outside review (Arouch and colleagues 2026); recommendation-only bullet now names alsharawy-2025 and ibrahim-2026 as near finds, as the feeds theme does; the altay sentence reworded (it shared a 7-…
  - 0.30 `hull-2021-tics-tiktok (2021) Tics and TikTok: Functional Tics Spread Through Social Media` [library note; other file; file names it elsewhere; primary-study] at library/frontier-2020s/hull-2021-tics-tiktok.md:51 (Replication and critique); shared: unaffect_teenag, unaffect, teenag, exposur, soci_media, media
    > Six cases from one clinic cannot establish cause. Exposure was self-reported after onset, and the series gives no rate of the same exposure among unaffected teenagers. There is no comparison group.
  - (2 more in the JSON)
- **A3588** line 56, under `Best counter-evidence`; triggers: no study
  > No study has a comparison group.
  - 0.39 `pmc:9129092` [unlinked mention; other file] at HANDOFF.md:165 (4. Known weak spots and provisional items); shared: media_induc, mass_soci, induc_ill, ill, induc, mass
    > The `mass-social-media-induced-illness` ledger claim (line 19) and the social-media-induced-illness card (line 49): the reply PMC9129092 reports 32 patients and a roughly equal sex ratio.
  - 0.21 `hartung-2025-msmi-tic-followup (2025) Long-Term Follow-Up of Patients with Mass Social Med` [library note; other file; primary-study] at library/frontier-2020s/hartung-2025-msmi-tic-followup.md:1 (title); shared: media_induc, mass_soci, induc_ill, ill, induc, mass
    > Long-Term Follow-Up of Patients with Mass Social Media-Induced Illness Presenting with Functional Tic-like Behaviors. Hartung, L. Kathrin; Schmitt, Simon; Fremer, Carolin; Klages, Carolin Sophie
  - 0.39 `hull-2021-tics-tiktok (2021) Tics and TikTok: Functional Tics Spread Through Social Media` [library note; other file; file names it elsewhere; primary-study] at library/frontier-2020s/hull-2021-tics-tiktok.md:51 (Replication and critique); shared: comparison_group, unaffect_teenag, unaffect, teenag, comparison, rate
    > Six cases from one clinic cannot establish cause. Exposure was self-reported after onset, and the series gives no rate of the same exposure among unaffected teenagers. There is no comparison group.
  - (2 more in the JSON)

### `map/4-collective-dynamics/networks/homophily.md` (2)

- **A3448** line 48, under `Evidence`; triggers: no source
  > The pattern is reported by independent teams with different data, and no source in the library disputes that it exists.
  - 0.39 `jegadeesh-2010-do-analysts-herd (2010) Do Analysts Herd? An Analysis of Recommendations an` [library note; other file; primary-study] at library/bench/jegadeesh-2010-do-analysts-herd.md:42 (Replication and critique); shared: different, team
    > It supports [welch-2000-herding-security-analysts] with a different method and a different team.
  - 0.26 `sjoberg-2006-meaning-of-affect (2006) Will the Real Meaning of Affect Please Stand Up?` [library note; other file; critique; design words] at library/bench/sjoberg-2006-meaning-of-affect.md:42 (Replication and critique); shared: disput, pattern
    > This is one author's position and partly a dispute about definitions. It does not deny the behavioural pattern in [finucane-2000-affect-heuristic], which was later repeated in [efendic-2022-affect-heuristic-replication]. It disputes what the pattern means.
  - 0.24 `chevalier-1999-career-concerns-fund-managers (1999) Career Concerns of Mutual Fund Manager` [library note; other file; primary-study; design words] at library/bench/chevalier-1999-career-concerns-fund-managers.md:37 (Replication and critique); shared: pattern, different, team
    > [hong-2000-analysts-career-concerns] reports the same age pattern in a different profession, security analysts, from a different team. That is a conceptual parallel, not a replication.
  - (2 more in the JSON)
- **A3449** line 48, under `Evidence`; triggers: no replication
  > But the library holds no replication, meta-analysis or large preregistered study of it.
  - 0.26 `jegadeesh-2010-do-analysts-herd (2010) Do Analysts Herd? An Analysis of Recommendations an` [library note; other file; primary-study] at library/bench/jegadeesh-2010-do-analysts-herd.md:42 (Replication and critique); shared: different, team
    > It supports [welch-2000-herding-security-analysts] with a different method and a different team.
  - 0.18 `rosenbusch-2019-emotion-transfer-youtube (2019) Multilevel Emotion Transfer on YouTube: Di` [library note; other file; primary-study] at library/bench/rosenbusch-2019-emotion-transfer-youtube.md:39 (Replication and critique); shared: homophi, different, team
    > It is a different team, platform and method from the Facebook studies [kramer-2014-facebook-emotional-contagion] and [coviello-2014-detecting-emotional-contagion] and from the Twitter study [ferrara-2015-measuring-emotional-contagion], so it counts as i…
  - 0.17 `sjoberg-2006-meaning-of-affect (2006) Will the Real Meaning of Affect Please Stand Up?` [library note; other file; critique; design words] at library/bench/sjoberg-2006-meaning-of-affect.md:42 (Replication and critique); shared: disput, pattern
    > This is one author's position and partly a dispute about definitions. It does not deny the behavioural pattern in [finucane-2000-affect-heuristic], which was later repeated in [efendic-2022-affect-heuristic-replication]. It disputes what the pattern means.
  - (1 more in the JSON)

### `frontier/frontier-feeds-and-polarization.md` (3)

- **A0444** line 188, under `Shown`; triggers: open question
  > This narrow sentence meets the solid rule on paper (two independent teams; the second study is large and registered, though its engagement test was a registered open question, not a registered prediction), as the review in [us-elite-outparty-posts-draw-more-engagement] records, but no ledger claim grades it.
  - 0.38 `shen-2025-forced-selective-propaganda (2025) The effects of forced versus selective exposu` [library note; other file; primary-study] at library/frontier-2020s/shen-2025-forced-selective-propaganda.md:104 (Replication and critique); shared: register_prediction, register, prediction
    > **Against the registered hypothesis.** The main result reverses the registered prediction (footnote 2).
- **A0445** line 193, under `Suspected`; triggers: none reports
  > All three are working papers or preprints, and none reports an out-party feeling result yet.
  - 0.28 `request:HANDOFF.md:244` [librarian request; other file; design words] at HANDOFF.md:244 (5. Open librarian requests > 5a. From the phase 5 frontier work); shared: tri_aearctr, yuzbashev_toxic, yuzbashev, beknazar_yuzbashev, beknazar, toxic
    > [rt3 part B] Extend beknazar-yuzbashev-2026-toxicity-mental-health from the open Warwick full text (four-arm design, random-hiding control, companion political trial AEARCTR-0013997, party-congruence finding); consider a record-only note for AEARCTR-0013997.…
  - 0.26 `request:HANDOFF.md:323` [librarian request; other file] at HANDOFF.md:323 (5. Open librarian requests > 5a. From the phase 5 frontier work > Added 2026-12-19 (round 6 and side finds)); shared: yuzbashev_toxic, yuzbashev, beknazar_yuzbashev, beknazar, toxic, registry
    > beknazar-yuzbashev-2026-toxicity-mental-health: the registry also plans to split the control group after the midline survey into an engagement-altering arm and none.
  - 0.17 `request:HANDOFF.md:245` [librarian request; other file; design words] at HANDOFF.md:245 (5. Open librarian requests > 5a. From the phase 5 frontier work); shared: tri_aearctr, tri, aearctr, companion, polar, feed
    > [rt3 part B] Theorist: check frontier-feeds-and-polarization and hypothesis-network-level-feed-effects against the companion political trial AEARCTR-0013997. (optional)
  - (2 more in the JSON)
- **A0446** line 193, under `Suspected`; triggers: not reported
  > The 2026 trial's set-up also served a companion trial, AEARCTR-0013997, whose preregistered primary outcomes include affective polarization; its results are not reported (searched: OpenAlex and Crossref for its registry title, 2026-12-14, recorded in [beknazar-yuzbashev-2026-toxicity-mental-health], Method).
  - 0.26 `jaidka-2026-elite-effect (2026) The Elite Effect: Blocking Political Leaders on X Decrease` [library note; other file; primary-study] at library/frontier-2020s/jaidka-2026-elite-effect.md:67 (Key findings); shared: includ_affectiv, outcom_includ, affectiv_polar, affectiv, includ, polar
    > Secondary outcomes, including affective polarization, institutional trust and media trust, showed no significant change (Results 2.4).
  - 0.24 `request:HANDOFF.md:245` [librarian request; other file; design words] at HANDOFF.md:245 (5. Open librarian requests > 5a. From the phase 5 frontier work); shared: tri_aearctr, aearctr, tri, companion, polar, feed
    > [rt3 part B] Theorist: check frontier-feeds-and-polarization and hypothesis-network-level-feed-effects against the companion political trial AEARCTR-0013997. (optional)
  - 0.17 `request:HANDOFF.md:290` [librarian request; other file] at HANDOFF.md:290 (5. Open librarian requests > 5a. From the phase 5 frontier work > Added 2026-12-19 (recheck batch 3)); shared: affectiv_polar, affectiv, polar, feed
    > allcott-2020-welfare-effects-social-media: only the abstract was read. Record from the full text which polarization measure fell in 2018; the affective-polarization card and the feeds theme lean on it.
  - (2 more in the JSON)

### `map/2-social-influence/group-decisions/group-polarization.md` (1)

- **A3346** line 55, under `Evidence`; triggers: no modern preregistered replication
  > No modern preregistered replication of the basic effect was found.
  - 0.38 `asch-1956-minority-of-one (1956) Studies of independence and conformity: I. A minority of ` [library note; other file; primary-study; design words] at library/core-50/asch-1956-minority-of-one.md:38 (Replication and critique); shared: basic_effect, basic, effect
    > The basic effect replicates. [bond-1996-culture-conformity] pooled 133 Asch-type studies.
  - 0.21 `bikhchandani-1992-informational-cascades (1992) A Theory of Fads, Fashion, Custom, and Cul` [library note; other file; theory] at library/core-50/bikhchandani-1992-informational-cascades.md:36 (Replication and critique); shared: basic_effect, basic, laboratory, effect
    > Laboratory tests support the basic effect and qualify the rationality assumption. When the first guesses agreed, later subjects usually followed them, as the model says a rational player should. In the cases where copying others against one's own signal paid…
  - 0.21 `mcguire-1961-belief-defense-immunity (1961) The relative efficacy of various types of prio` [library note; other file; primary-study; design words] at library/bench/mcguire-1961-belief-defense-immunity.md:42 (Replication and critique); shared: basic_effect, basic, effect
    > The basic effect held up across 54 cases in [banas-2010-inoculation-meta]. The same meta-analysis did not support two parts of the classic theory: threat and involvement did not raise resistance, and resistance decayed after two weeks. Modern prebunking wor…
  - (2 more in the JSON)

### `map/2-social-influence/persuasion/source-credibility.md` (2)

- **A3380** line 50, under `Evidence`; triggers: no replication
  > No replication or preregistered test of the basic effect is in the library.
  - 0.37 `asch-1956-minority-of-one (1956) Studies of independence and conformity: I. A minority of ` [library note; other file; primary-study; design words] at library/core-50/asch-1956-minority-of-one.md:38 (Replication and critique); shared: basic_effect, basic, pool, effect
    > The basic effect replicates. [bond-1996-culture-conformity] pooled 133 Asch-type studies.
  - 0.28 `latane-1981-group-size-helping (1981) Ten years of research on group size and helping` [library note; other file; review] at library/bench/latane-1981-group-size-helping.md:36 (Key findings); shared: pool_numb, pool, numb
    > No pooled numbers were read on the opened page.
  - 0.28 `hess-2013-emotional-mimicry-social-regulation (2013) Emotional Mimicry as Social Regulatio` [library note; other file; theory] at library/bench/hess-2013-emotional-mimicry-social-regulation.md:33 (Key findings); shared: pool_numb, pool, numb
    > The paper reports no pooled numbers.
  - (2 more in the JSON)
- **A3381** line 77, under `Diagnostic questions`; triggers: unknown
  > Would the audience accept this message from an unknown sender?
  - 0.25 `marwick-2021-networked-harassment (2021) Morally Motivated Networked Harassment as Normati` [library note; other file; theory] at library/frontier-2020s/marwick-2021-networked-harassment.md:35 (Key findings); shared: send, messag
    > Sending a message does two jobs for the sender. It affirms the norm and it signals membership.

### `ledger/claims/institutional-herding-is-modest.md` (1)

- **A1105** line 33, under `Why this grade`; triggers: no replication
  > Why not solid: no replication, meta-analysis or preregistered study is in the library, and the two supporting studies share a measure that later work disputes.
  - 0.37 `allcott-2024-deactivation-2020-election (2024) The effects of Facebook and Instagram on th` [library note; other file; large-preregistered; design words] at library/frontier-2020s/allcott-2024-deactivation-2020-election.md:117 (Replication and critique); shared: lat_work, work, lat
    > Later work on the same experiment (searched 2026-12-14):
  - 0.20 `neville-2011-experience-collective-participation (2011) The experience of collective parti` [library note; other file; primary-study; design words] at library/bench/neville-2011-experience-collective-participation.md:42 (Replication and critique); shared: lat_work, work, lat, shar
    > Later work from related teams found the same pattern at a pilgrimage, see [hopkins-2015-explaining-effervescence]; that is extension by connected authors, not independent replication. The pooled evidence in [pizarro-2022-collective-effervescence-meta] is…
  - 0.20 `doi:10.1007/s11187-021-00471-y` [unlinked mention; other file; recorded as: no notes] at library/frontier-2020s/howell-2020-initial-coin-offerings.md:43 (Replication and critique); shared: lat_work, work, lat
    > An OpenAlex search on 2026-12-13 listed later work on fraud in token sales (for example DOI 10.1007/s11187-021-00471-y); those records were not opened and have no notes.
  - (2 more in the JSON)

### `map/4-collective-dynamics/simulation/agent-based-models.md` (2)

- **A3456** line 43, under `Evidence`; triggers: no field data
  > [schelling-1971-dynamic-models-segregation]: theory, no field data.
  - 0.34 `weng-2012-competition-memes-attention (2012) Competition among memes in a world with limit` [library note; other file; primary-study] at library/bench/weng-2012-competition-memes-attention.md:26 (Method); shared: agent_bas, bas_model, agent, bas, model
    > An agent-based model compared with Twitter data. Agents post messages on a social network. Each agent can attend to only part of what arrives.
  - 0.27 `barrie-2025-llm-data-leakage (2025) Emergent LLM behaviors are observationally equivalent ` [library note; other file; critique] at library/frontier-2020s/barrie-2025-llm-data-leakage.md:68 (Key findings); shared: agent_bas, bas_model, agent, bas, model
    > They extend the point to all generative agent-based models that try to reproduce known results about human systems.
  - 0.27 `chacoma-2015-opinion-experiments (2015) Opinion Formation by Social Influence: From Experi` [library note; other file; primary-study; design words] at library/bench/chacoma-2015-opinion-experiments.md:32 (Method); shared: agent_bas, bas_model, agent, bas, model
    > The design is a variant of an earlier experiment. The measured response patterns then set the parameters of an agent-based model of a large population.
  - (2 more in the JSON)
- **A3457** line 48, under `Evidence`; triggers: no replication
  > No replication, meta-analysis or large preregistered study supports the method's claims about real crowds.
  - 0.37 `bikhchandani-1992-informational-cascades (1992) A Theory of Fads, Fashion, Custom, and Cul` [library note; other file; theory] at library/core-50/bikhchandani-1992-informational-cascades.md:33 (Key findings); shared: real_crowd, real, crowd, theory, model
    > No numbers recorded from the paper. These are results of a model, not observations of real crowds.
  - 0.28 `weng-2012-competition-memes-attention (2012) Competition among memes in a world with limit` [library note; other file; primary-study] at library/bench/weng-2012-competition-memes-attention.md:26 (Method); shared: agent_bas, bas_model, agent, bas, model
    > An agent-based model compared with Twitter data. Agents post messages on a social network. Each agent can attend to only part of what arrives.
  - 0.26 `chacoma-2015-opinion-experiments (2015) Opinion Formation by Social Influence: From Experi` [library note; other file; primary-study; design words] at library/bench/chacoma-2015-opinion-experiments.md:32 (Method); shared: agent_bas, bas_model, agent, larg, bas, model
    > The design is a variant of an earlier experiment. The measured response patterns then set the parameters of an agent-based model of a large population.
  - (2 more in the JSON)

### `frontier/hypothesis-synthetic-majority-perception.md` (4)

- **A0890** line 120, under `What is already tested`; triggers: unknown
  > But 98% of the unlabelled arm already took the partner for an AI, so the label told them nothing new, and the authors say the result does not reach feeds where the source is unknown (same note, Key findings, SI C.4; Replication and critique).
  - 0.36 `boissin-2025-ai-perceived-human (2025) Dialogues with large language models reduce conspir` [library note; other file; primary-study] at library/frontier-2020s/boissin-2025-ai-perceived-human.md:88 (Replication and critique); shared: partn_ai, arm_already, already_took, unlabell_arm, took_partn, unlabell
    > That team staged the human label in detail and excluded 87 people who doubted it; this team used a bare word and kept the doubters. The two designs fail in opposite directions, so neither settles the question. [rauchfleisch-2026-persuasive-intent-disclosure]…
  - 0.17 `ballot-2026-chatbots-conspiracy-ai-label (2026) Chatbots reduce health-related conspiracy ` [library note; other file; primary-study] at library/frontier-2020s/ballot-2026-chatbots-conspiracy-ai-label.md:79 (Key findings); shared: ai_label, label, ai, chatbot, perceiv, point
    > **Label against label** (Results, Source attribution). The fall under the human label was 5.88 points larger than under the AI label (95% interval 2.58 to 9.17 in size, d = 0.30).
  - 0.16 `doi:10.1145/3799682.3840957 (+1 more on the line)` [unlinked mention; same file; file names it elsewhere; design words] at frontier/hypothesis-synthetic-majority-perception.md:172 (Searched); shared: plant_ai, plant, perceiv_major, ai, account, major
    > (5) A 2026 trust study, N = 152, doi 10.1145/3799682.3840957, and a survey of 399 Indonesians on astroturfing accounts, doi 10.1080/22041451.2025.2531637; neither measures perceived majority. Go 2026 is the only planted-AI comment experiment found, and the un…
- **A0892** line 127, under `What is already tested`; triggers: untested
  > Still untested after these changes: the perceived share on a side within the forum as the outcome of planted accounts written by AI; the number of accounts as the dose at fixed post volume; and two weeks of discussion in which members reply.
  - 0.25 `doi:10.1371/journal.pone.0307829` [unlinked mention; other file; 2 mentions] at map/3-emotion-identity/identity/shared-fate.md:25 (frontmatter: review); shared: perceiv_shar, written, perceiv, shar
    > - "For the theorist: an independent longitudinal study of perceived shared fate exists (DOI 10.1371/journal.pone.0307829). Cite it once the librarian has written a note."
  - 0.31 `doi:10.3389/fsoc.2026.2018911` [unlinked mention; same file; file names it elsewhere] at frontier/hypothesis-synthetic-majority-perception.md:171 (Searched); shared: plant_account, plant, perceiv, account, perceiv_major, priv
    > (3) A cross-sectional survey of 809 Jordanian students, doi 10.3389/fsoc.2026.2018911, on perceived comment climate and self-reported silence; no planted accounts. None measures perceived majority against private view while varying the number of planted accou…
  - 0.22 `doi:10.1145/3799682.3840957 (+1 more on the line)` [unlinked mention; same file; file names it elsewhere; design words] at frontier/hypothesis-synthetic-majority-perception.md:172 (Searched); shared: plant, plant_ai, perceiv, account, perceiv_major, ai
    > (5) A 2026 trust study, N = 152, doi 10.1145/3799682.3840957, and a survey of 399 Indonesians on astroturfing accounts, doi 10.1080/22041451.2025.2531637; neither measures perceived majority. Go 2026 is the only planted-AI comment experiment found, and the un…
  - (2 more in the JSON)
- **A0893** line 127, under `What is already tested`; triggers: no reply
  > Planted accounts written by people have moved a perceived share in one sitting (Lewandowsky 2019, above), with ten accounts in every thread and no reply.
  - 0.24 `doi:10.1371/journal.pone.0307829` [unlinked mention; other file; 2 mentions] at map/3-emotion-identity/identity/shared-fate.md:25 (frontmatter: review); shared: perceiv_shar, written, perceiv, shar
    > - "For the theorist: an independent longitudinal study of perceived shared fate exists (DOI 10.1371/journal.pone.0307829). Cite it once the librarian has written a note."
  - 0.34 `doi:10.3389/fsoc.2026.2018911` [unlinked mention; same file; file names it elsewhere] at frontier/hypothesis-synthetic-majority-perception.md:171 (Searched); shared: plant_account, plant, vary_numb, perceiv, account, perceiv_major
    > (3) A cross-sectional survey of 809 Jordanian students, doi 10.3389/fsoc.2026.2018911, on perceived comment climate and self-reported silence; no planted accounts. None measures perceived majority against private view while varying the number of planted accou…
  - 0.23 `lewandowsky-2019-science-by-social-media (2019) Science by social media: Attitudes towards` [library note; other file; file names it elsewhere; primary-study] at library/bench/lewandowsky-2019-science-by-social-media.md:113 (Replication and critique); shared: every_thread, thread, perceiv, ten, every, dose
    > Ten comments in every thread, all on one side. There is no dose and no mixed thread.
  - (2 more in the JSON)
- **A0896** line 149, under `Proposed test`; triggers: open question
  > Before the debrief, members answer an open question about the forum; in each persona arm, the share who say some accounts seemed automated is no more than 15 percentage points above control.
  - 0.26 `frye-2017-putin-popularity (2017) Is Putin's popularity real?` [library note; other file; primary-study] at library/bench/frye-2017-putin-popularity.md:35 (Key findings); shared: percentag_point, percentag, point
    > That is within 10 percentage points of the figure from direct questions.
  - 0.19 `chen-2026-persuasion-risks-framework (2026) A Framework to Assess the Persuasion Risks Lar` [library note; other file; large-preregistered] at library/frontier-2020s/chen-2026-persuasion-risks-framework.md:82 (Key findings); shared: percentag_point, percentag, arm, point, rais
    > On the yes-or-no coding, both arms raised support by about 13 percentage points at once and about 5 points a month later (p. 8).
  - 0.18 `ballot-2026-chatbots-conspiracy-ai-label (2026) Chatbots reduce health-related conspiracy ` [library note; other file; primary-study] at library/frontier-2020s/ballot-2026-chatbots-conspiracy-ai-label.md:73 (Key findings); shared: percentag_point, percentag, point, control, perceiv, ai
    > AI-labelled debate: confidence fell 7.88 percentage points more than in control (d = 0.63).
  - (2 more in the JSON)

### `map/7-media-digital-crowds/polarization/echo-chambers.md` (1)

- **A3592** line 79, under `Best counter-evidence`; triggers: no meta-analysis
  > No meta-analysis of echo-chamber prevalence is in the library.
  - 0.36 `request:HANDOFF.md:260 (+2 more on the line)` [librarian request; other file; design words] at HANDOFF.md:260 (5. Open librarian requests > 5a. From the phase 5 frontier work); shared: echo_chamb, echo, chamb
    > (librarian, round 4) cookson-2023: two Chinese-forum echo-chamber papers (10.1016/j.frl.2026.110006; 10.2139/ssrn.5625050) cite it; no abstracts readable; whether they replicate it is unknown.
  - 0.35 `dubois-2018-echo-chamber-overstated (2018) The echo chamber is overstated: the moderating ` [library note; other file; primary-study] at library/bench/dubois-2018-echo-chamber-overstated.md:36 (Key findings); shared: echo_chamb, echo, chamb
    > Only a small segment of the population is likely to be in an echo chamber.
  - 0.47 `ross-arguedas-2022-echo-chambers-review (2022) Echo chambers, filter bubbles, and polarisa` [library note; other file; file names it elsewhere; review] at library/frontier-2020s/ross-arguedas-2022-echo-chambers-review.md:39 (Key findings); shared: echo_chamb, echo, chamb, chamb_filt, filt_bubbl, filt
    > Echo chambers that do exist come mostly from choice: a small group of strong partisans opts in.
  - (2 more in the JSON)

### `cases/digital/ira-troll-farm-2016.md` (2)

- **A0138** line 138, under `Timeline`; triggers: no estimate
  > The sources read give no estimate of votes changed (searched: [mueller-2019-russian-interference-report], section II of Volume I read, full text searched by keyword; [ssci-2019-russian-social-media], pp. 3-8, introduction and findings read, full text searched by keyword; [howard-2018-ira-polarization-report], abstract; [eady-2023-ira-exposure-2016], sections, full text read; [bail-2020-ira-twitter-attitudes…
  - 0.26 `kelly-2025-rushing-to-judgment (2025) Rushing to Judgment and the Banking Crisis of 2023` [library note; other file; critique] at library/frontier-2020s/kelly-2025-rushing-to-judgment.md:69 (Key findings); shared: ii, timelin, pp, read
    > Pp. 6-9: the timeline (Section II, Table 1 and Figure 1; read 2026-12-19).
  - 0.20 `pmc:6955293` [unlinked mention; other file; file names it elsewhere; 2 mentions] at cases/digital/ira-troll-farm-2016.md:123 (frontmatter: second_key_r7); shared: bail, read
    > - 'https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6955293/fullTextXML (200): Bail full text, read only to test the edit, not cited.'
- **A0140** line 161, under `Mechanisms that fired`; triggers: not tested
  > Facebook and Instagram were not tested at the individual level in the sources read (searched: [eady-2023-ira-exposure-2016], sections, full text read; [bail-2020-ira-twitter-attitudes], abstract; [howard-2018-ira-polarization-report], abstract; [mueller-2019-russian-interference-report], section II of Volume I; [ssci-2019-russian-social-media], pp. 3-8, findings).
  - 0.36 `dutta-2021-ira-contact-behavior (2021) Analyzing Twitter Users' Behavior Before and After ` [library note; other file; primary-study] at library/frontier-2020s/dutta-2021-ira-contact-behavior.md:73 (Replication and critique); shared: individu_level, research_agency, internet_research, level, individu, agency
    > Beside the library's two individual-level studies:
  - 0.24 `salganik-2009-web-experiments-cultural-markets (2009) Web-Based Experiments for the Study ` [library note; other file; replication] at library/bench/salganik-2009-web-experiments-cultural-markets.md:36 (Key findings); shared: individu_level, level, individu
    > Individual-level and collective-level results were similar to those in [salganik-2006-music-lab].
  - 0.23 `degroot-2000-charismatic-leadership-meta (2000) A Meta-Analysis to Review Organizational O` [library note; other file; meta-analysis] at library/bench/degroot-2000-charismatic-leadership-meta.md:36 (Key findings); shared: individu_level, level, individu
    > Subordinate performance measured at the individual level: r = 0.31.
  - (2 more in the JSON)

### `applications/marketing/crowd-patterns-in-marketing.md` (2)

- **A0084** line 98, under `3. Costly behaviours, word of mouth and adoption`; triggers: not measured
  > The committed share was not measured. |
  - 0.35 `centola-2018-tipping-points (2018) Experimental evidence for tipping points in social conv` [library note; other file; primary-study; design words] at library/bench/centola-2018-tipping-points.md:81 (Method); shared: commit_shar, commit, convention, shar
    > Committed shares across the 10 groups lay between 15% and 35% (p. 4). The study ran as five trials. Each trial paired two groups of the same size, one with a committed share below 25% and one with a share from 25% to 31% (p. 5; supplement, p. 12).
  - 0.19 `ye-2021-inertia-trend-seeking (2021) Collective patterns of social diffusion are shaped by` [library note; other file; primary-study] at library/frontier-2020s/ye-2021-inertia-trend-seeking.md:89 (Key findings); shared: commit_shar, commit, shar, pattern
    > In the fitted model, diffusion is assured above a 25% committed share, and can still happen below it if enough people are trend-sensitive.
- **A0087** line 133, under `Out of scope: how to detect it`; triggers: none was found, not tested
  > On Twitter, attitude change was measured and none was found; other platforms were not tested at the individual level. |
  - 0.33 `ssci-2019-russian-social-media (2019) Russian Active Measures Campaigns and Interference i` [library note; other file; report] at library/bench/ssci-2019-russian-social-media.md:82 (Replication and critique); shared: individu_level, attitud_chang, detect, attitud, level, individu
    > It leans on data chosen and supplied by the platforms. The two individual-level studies in this library that measured attitudes found no detectable attitude change: [eady-2023-ira-exposure-2016], [bail-2020-ira-twitter-attitudes]. A third, [dutta-2021-ir…
  - 0.25 `varol-2014-gezi-online-behavior (2014) Evolution of Online User Behavior During a Social U` [library note; other file; primary-study] at library/bench/varol-2014-gezi-online-behavior.md:45 (Replication and critique); shared: attitud_chang, attitud, twit, chang
    > [budak-2015-spirit-of-gezi] uses Twitter data on the same protests to test attitude change.
  - 0.23 `dutta-2021-ira-contact-behavior (2021) Analyzing Twitter Users' Behavior Before and After ` [library note; other file; primary-study] at library/frontier-2020s/dutta-2021-ira-contact-behavior.md:73 (Replication and critique); shared: individu_level, level, individu, twit
    > Beside the library's two individual-level studies:
  - (2 more in the JSON)

### `ledger/claims/echo-chambers-enclose-most-users.md` (1)

- **A1067** line 42, under `Why this grade`; triggers: no verified source
  > No verified source shows that for most users.
  - 0.34 `terren-2021-echo-chambers-systematic-review (2021) Echo Chambers on Social Media: A System` [library note; other file; review] at library/frontier-2020s/terren-2021-echo-chambers-systematic-review.md:41 (Key findings); shared: echo_chamb, echo, chamb
    > Every study reporting clear evidence of echo chambers used digital trace data.
  - 0.31 `cookson-2023-echo-chambers (2023) Echo Chambers` [library note; other file; primary-study] at library/frontier-2020s/cookson-2023-echo-chambers.md:103 (Key findings); shared: echo_chamb, echo, chamb, user
    > It is strongest among users who trade on their beliefs.
  - 0.30 `doi:10.1016/j.frl.2026.110006 (+2 more on the line)` [unlinked mention; other file; in HANDOFF; design words; 3 mentions] at HANDOFF.md:260 (5. Open librarian requests > 5a. From the phase 5 frontier work); shared: echo_chamb, echo, chamb
    > (librarian, round 4) cookson-2023: two Chinese-forum echo-chamber papers (10.1016/j.frl.2026.110006; 10.2139/ssrn.5625050) cite it; no abstracts readable; whether they replicate it is unknown.
  - (2 more in the JSON)

### `map/7-media-digital-crowds/propaganda-agenda-framing/framing-effects.md` (1)

- **A3597** line 60, under `Boundary conditions`; triggers: not established
  > How long the shift lasts is not established by any opened abstract.
  - 0.34 `bowes-2023-conspiratorial-mind-meta (2023) The conspiratorial mind: A meta-analytic review` [library note; other file; meta-analysis] at library/frontier-2020s/bowes-2023-conspiratorial-mind-meta.md:31 (Key findings); shared: boundary_condition, boundary, shift, condition
    > Relations shift with boundary conditions such as the kind of conspiracy theory.
  - 0.27 `request:HANDOFF.md:320` [librarian request; other file; design words] at HANDOFF.md:320 (5. Open librarian requests > 5a. From the phase 5 frontier work > Added 2026-12-19 (round 6 and side finds)); shared: singl_fram, fram, singl
    > chong-2007-framing-competitive-democracies: first Thesis sentence (most framing experiments show one frame) is not in the abstract; locate or cut. The framing-effects card's "single frame" follows.
  - 0.18 `sieber-2019-processing-effort (2019) Group Polarization Revisited: A Processing Effort Acc` [library note; other file; primary-study; design words] at library/bench/sieber-2019-processing-effort.md:43 (Replication and critique); shared: fram, shift, singl
    > It is one laboratory's work with three experiments, so it counts as a single primary study, not a replication. It studies what moves the shift pooled in [isenberg-1986-group-polarization-meta] and framed in [moscovici-1969-group-polarizer]. The abstract d…
  - (2 more in the JSON)

### `ledger/claims/groupthink-causes-fiascos.md` (1)

- **A1090** line 28, under `Why this grade`; triggers: no supporting source
  > Why not solid: no supporting source is a replication, a meta-analysis or a preregistered study.
  - 0.34 `strandberg-2017-like-minded-deliberation-norms (2017) Do discussions in like-minded groups` [library note; other file; primary-study; design words] at library/bench/strandberg-2017-like-minded-deliberation-norms.md:42 (Replication and critique); shared: count_group, count, group
    > Because of the shared authors the two count as one group. For the polarization claim this paper is independent of [schkade-2010-deliberation-extremism], and its free-discussion result is consistent with the large preregistered experiment in [hobolt-2023-pa…
  - 0.30 `hopkins-2015-explaining-effervescence (2015) Explaining effervescence: Investigating the r` [library note; other file; primary-study] at library/bench/hopkins-2015-explaining-effervescence.md:35 (Replication and critique); shared: count_group, count, group
    > The study comes from the same pilgrimage programme as [tewari-2012-mass-gatherings-wellbeing] and [khan-2016-collective-participation-identity], so the three count as one group. The abstract reports no effect sizes, so none are recorded here. Skeptic fix:…
  - 0.28 `lin-2025-ai-voter-persuasion (2025) Persuading voters using human–artificial intelligence ` [library note; other file; primary-study] at library/frontier-2020s/lin-2025-ai-voter-persuasion.md:97 (Replication and critique); shared: count_group, count, group
    > What the overlap means. The `independence_group` field holds one value, and each paper sits with its lead group, so a count of groups treats this note and the levers note as two. A grader should not treat them as two independent sources.
  - (2 more in the JSON)

### `frontier/hypothesis-superspreader-supply-substitution.md` (3)

- **A0866** line 170, under `What is already tested`; triggers: not known
  > Whether heavy consumers of low-credibility content on X behave like the closest quartile of a hate audience on Facebook is not known.
  - 0.29 `doi:10.1038/s41598-022-10070-w, pierri-2022` [unlinked mention; other file; design words; 6 mentions] at frontier/review.md:857 (12. Misinformation and correction (brief)); shared: heavy_consum, low_credibil, heavy, hate, credibil_content, credibil
    > **Unknown** (searched: [frontier-misinformation-and-correction], Unknown, where each bullet carries its own search list, and Open hypotheses): the effect of a displayed community note on belief in the field (an outside survey experiment found notes helped p…
  - 0.17 `grinberg-2019-fake-news-twitter (2019) Fake news on Twitter during the 2016 U.S. president` [library note; other file; primary-study] at library/bench/grinberg-2019-fake-news-twitter.md:75 (Key findings); shared: heavy_consum, heavy, consum
    > The people most engaged with fake news sources were older, conservative-leaning and heavy consumers of political news.
  - 0.23 `deverna-2024-superspreaders-low-credibility (2024) Identifying and characterizing superspr` [library note; other file; file names it elsewhere; primary-study] at library/frontier-2020s/deverna-2024-superspreaders-low-credibility.md:34 (Key findings); shared: low_credibil, credibil_content, credibil, low, top, content
    > Removing the 10 top-ranked accounts removed about 34% of retweeted low-credibility content in the following eight months. The authors put these 10 at 0.003% of active accounts.
  - (2 more in the JSON)
- **A0867** line 172, under `What is already tested`; triggers: no direct test, no random assignment
  > The nearest test of the lever hides a different set of accounts and does not measure replacement; the nearest test of replacement concerns hate content removed from Facebook, with no random assignment; no direct test of this claim was found (searched: see the Searched section, including the round 4 bullet and the bullet of 2026-12-19).
  - 0.34 `doi:10.1038/s41598-022-10070-w, pierri-2022` [unlinked mention; other file; design words; 6 mentions] at frontier/review.md:857 (12. Misinformation and correction (brief)); shared: replac_concern, concern_hate, hate_content, replac, heavy_consum, low_credibil
    > **Unknown** (searched: [frontier-misinformation-and-correction], Unknown, where each bullet carries its own search list, and Open hypotheses): the effect of a displayed community note on belief in the field (an outside survey experiment found notes helped p…
  - 0.18 `deverna-2024-superspreaders-low-credibility (2024) Identifying and characterizing superspr` [library note; other file; file names it elsewhere; primary-study] at library/frontier-2020s/deverna-2024-superspreaders-low-credibility.md:35 (Key findings); shared: low_credibil, credibil, remov, account, top, low
    > Removing the top 1,000 accounts, 0.25% of those who posted, removed 73 to 78%.
- **A0885** line 235, under `Current grade`; triggers: no random assignment
  > It leans against the claim by analogy and is not a test of it: other content, another platform, removal for everyone, no random assignment.
  - 0.24 `doi:10.1038/s41598-022-10070-w, pierri-2022` [unlinked mention; other file; design words; 6 mentions] at frontier/review.md:857 (12. Misinformation and correction (brief)); shared: hate_content, heavy_consum, replac, remov, hidden, low_credibil
    > **Unknown** (searched: [frontier-misinformation-and-correction], Unknown, where each bullet carries its own search list, and Open hypotheses): the effect of a displayed community note on belief in the field (an outside survey experiment found notes helped p…
  - 0.18 `pmc:10268571` [unlinked mention; other file; file names it elsewhere; design words; 10 mentions] at frontier/hypothesis-superspreader-supply-substitution.md:170 (What is already tested); shared: analogy, ear_rise, remov, day, revers, ear
    > The 73 days are the length of a panel that starts before the staggered removals, so the time observed after a removal is shorter; the authors put the reversal within two months (full text, PMC10268571, Introduction and Materials and Methods, opened by the ske…

### `ledger/claims/conformity-under-ambiguity-and-unanimity.md` (2)

- **A1057** line 32, under `Why this grade`; triggers: no independent confirming test
  > Unanimity: no abstract is retrievable for the Allen and Levine dissenter studies, and [bond-2005-group-size-conformity] does not report on dissenters, so no independent confirming test is in the library. [capuano-2024-conformity-systematic-review] confirms the bare effect in 48 articles since 2004 and pools no effect sizes.
  - 0.34 `isenberg-1986-group-polarization-meta (1986) Group polarization: A critical review and met` [library note; other file; meta-analysis] at library/bench/isenberg-1986-group-polarization-meta.md:35 (Key findings); shared: pool_effect, effect_size, pool, size, effect
    > The pooled effect sizes are not in the opened text, so none are recorded here.
  - 0.32 `drury-2026-psychology-crowd-behavior (2026) The Psychology of Crowd Behavior` [library note; other file; review] at library/frontier-2020s/drury-2026-psychology-crowd-behavior.md:38 (Key findings); shared: pool_effect, effect_size, pool, size, effect
    > The abstract reports no pooled effect sizes.
  - 0.32 `goldenberg-2020-digital-emotion-contagion (2020) Digital Emotion Contagion` [library note; other file; review] at library/bench/goldenberg-2020-digital-emotion-contagion.md:32 (Key findings); shared: pool_effect, effect_size, pool, size, effect
    > The review reports no pooled effect size in the abstract.
  - (2 more in the JSON)
- **A1056** line 32, under `Why this grade`; triggers: no replication
  > No replication of Sherif's convergence result could be read on a primary page.
  - 0.26 `zimbardo-1969-human-choice (1969) The human choice: Individuation, reason, and order versu` [library note; other file; theory] at library/bench/zimbardo-1969-human-choice.md:38 (Key findings); shared: read_primary, primary, read
    > No number here was read on a primary page.
  - 0.20 `spears-2016-deindividuation (2016) Deindividuation` [library note; other file; review] at library/bench/spears-2016-deindividuation.md:36 (Key findings); shared: read_primary, primary, read
    > On close reading, the primary studies give at best mixed support, with many contradictions.
  - 0.30 `sherif-1936-social-norms (1936) The Psychology of Social Norms` [library note; other file; file names it elsewhere; book] at library/core-50/sherif-1936-social-norms.md:34 (Key findings); shared: read_primary, primary, read
    > No numbers are given here because none were read on a primary page.

### `map/3-emotion-identity/needs/uncertainty-identity.md` (1)

- **A3426** line 50, under `Evidence`; triggers: no outside or preregistered replication
  > No outside or preregistered replication was found.
  - 0.33 `kelly-2025-rushing-to-judgment (2025) Rushing to Judgment and the Banking Crisis of 2023` [library note; other file; critique] at library/frontier-2020s/kelly-2025-rushing-to-judgment.md:89 (Replication and critique); shared: independenc_group, independenc, shar, group
    > Shares an author and an argument with [rose-2023-speed-size-bank-runs], so the two are one line of evidence (same `independence_group`).
  - 0.27 `pooley-2013-invasion-misremembered (2013) Checking Up on The Invasion from Mars: Hadley Ca` [library note; other file; critique] at library/bench/pooley-2013-invasion-misremembered.md:42 (Replication and critique); shared: independenc_group, independenc, shar, group
    > That evidence is in [pooley-2013-panic-myth] and [socolow-2008-hyped-panic]. It shares authors with both, so the three are one independence group.
  - 0.23 `kontalexi-2026-mean-vs-median (2026) Social influence and collective wisdom in sequential ` [library note; other file; theory] at library/frontier-2020s/kontalexi-2026-mean-vs-median.md:90 (Replication and critique); shared: independenc_group, independenc, shar, group
    > Not an independent test of social influence: it reuses the data of [simoiu-2019-wisdom-at-scale] and shares that note's independence group. The two notes count as one line of evidence.
  - (2 more in the JSON)

### `ledger/claims/analysts-herd-for-career-reasons.md` (1)

- **A1033** line 41, under `Why this grade`; triggers: no replication
  > Why not solid: no replication or meta-analysis, and the two tasks point in opposite directions.
  - 0.33 `trueman-1994-analyst-forecasts-herding (1994) Analyst Forecasts and Herding Behavior` [library note; other file; theory] at library/bench/trueman-1994-analyst-forecasts-herding.md:42 (Replication and critique); shared: herd_recommend, recommend, herd, pattern
    > Tests followed. [hong-2000-analysts-career-concerns] and [clement-2005-analyst-herding] find patterns that fit it. [welch-2000-herding-security-analysts] finds herding in recommendations.
  - 0.28 `doi:10.1177/10755470251316777, skurka-2025 (+1 more on the line)` [unlinked mention; other file; in HANDOFF; 4 mentions] at HANDOFF.md:215 (5. Open librarian requests > 5a. From the phase 5 frontier work); shared: point_opposit, opposit_direction, opposit, direction, point
    > [frontier-generative-ai-and-synthetic-crowds] Notes for Skurka and colleagues 2025, Science Communication, doi 10.1177/10755470251316777, and Shen 2025, PSRM, doi 10.1017/psrm.2025.10040. (optional). Why: These are the two forced-versus-chosen exposure tests,…
  - 0.23 `tyson-2024-trust-scientists-policymaking (2024) Public Trust in Scientists and Views on Th` [library note; other file; report] at library/frontier-2020s/tyson-2024-trust-scientists-policymaking.md:126 (Replication and critique); shared: opposit_direction, opposit, direction
    > The item asks only about scientists, not about science as an enterprise. [ireland-2026-science-versus-scientists-trust] shows across 95 countries that the two items can move in opposite directions.
  - (2 more in the JSON)

### `map/7-media-digital-crowds/online-collectives/pile-ons.md` (1)

- **A3583** line 62, under `Best counter-evidence`; triggers: no independent replication
  > No independent replication of the Rost, Johnen or Sawaoka results is in the library.
  - 0.33 `rost-2011` [unlinked mention; other file] at cases/digital/justine-sacco-2013.md:38 (frontmatter: review); shared: rost_johnen, johnen_sawaoka, sawaoka, johnen, rost
    > Tsikata, Rost, Johnen, Sawaoka, Marwick, Barabasi, Cha, Bakshy 2011 and Goel abstracts at OpenAlex, none retracted; Jordan abstract at Europe PMC; Klonick abstract at the Maryland Law Review repository; Ronson Open Library work record. 170, 15,000, tens of th…

### `frontier/frontier-retail-investors-and-social-finance.md` (2)

- **A0521** line 153, under `Shown`; triggers: no source
  > Limits: no source gives the share of investors in each group (searched: the Method and Key findings sections of the four notes cited in this item), and the US order-imbalance measure is sensitive to period and trade-signing method ([ardia-2025-revisiting-retail-order-imbalance]).
  - 0.27 `barber-2009-retail-trades-move-markets (2009) Do Retail Trades Move Markets?` [library note; other file; primary-study] at library/bench/barber-2009-retail-trades-move-markets.md:29 (Key findings); shared: ord_imbalanc, imbalanc, brok, retail, ord, trad
    > Small-trade order imbalance tracks the imbalance measured from retail broker data.
  - 0.18 `boehmer-2021-tracking-retail (2021) Tracking Retail Investor Activity` [library note; other file; primary-study] at library/frontier-2020s/boehmer-2021-tracking-retail.md:40 (Replication and critique); shared: ord_imbalanc, imbalanc, investor, retail, ord, retail_investor
    > Opposes the broad claim at the one-week horizon and agrees with the weekly result in [barber-2009-retail-trades-move-markets] and with [kelley-2013-how-wise-are-crowds]. The effect is small. [barber-2024-resolving-paradox] studies retail order imbalance…
  - 0.17 `arxiv:2612.14298, anadu-2023, klaucke-2026, xiang-2026 (+4 more on the line)` [unlinked mention; other file; in HANDOFF; 19 mentions] at HANDOFF.md:230 (5. Open librarian requests > 5a. From the phase 5 frontier work); shared: soci_financ, investor_soci, investor, retail, retail_investor, financ
    > [frontier-retail-investors-and-social-finance] Optional source notes for Freibauer, Grawert and Rieger 2024 (doi 10.1080/1351847x.2024.2401604), Baeckstrom and Matkovskyy 2026 (doi 10.1016/j.jcorpfin.2026.103044), Klaucke 2026 (doi 10.1111/infi.70039), Anadu…
  - (1 more in the JSON)
- **A0523** line 161, under `Shown`; triggers: no replication
  > One study, one supervisory report and one payments study, against one critique; no replication, meta-analysis or large preregistered study.
  - 0.33 `arxiv:2612.14298, anadu-2023, klaucke-2026, xiang-2026 (+5 more on the line)` [unlinked mention; other file; in HANDOFF; 19 mentions] at HANDOFF.md:230 (5. Open librarian requests > 5a. From the phase 5 frontier work); shared: soci_financ, investor_soci, retail_investor, financ, retail, investor
    > [frontier-retail-investors-and-social-finance] Optional source notes for Freibauer, Grawert and Rieger 2024 (doi 10.1080/1351847x.2024.2401604), Baeckstrom and Matkovskyy 2026 (doi 10.1016/j.jcorpfin.2026.103044), Klaucke 2026 (doi 10.1111/infi.70039), Anadu…
  - 0.19 `fed-oig-2023-svb-material-loss-review (2023) Material Loss Review of Silicon Valley Bank` [library note; other file; report] at library/frontier-2020s/fed-oig-2023-svb-material-loss-review.md:222 (Key findings); shared: supervisory, larg
    > Three findings: the regional-bank supervisory approach did not change as the bank grew and became more complex; the handover to the large-bank supervisory portfolio was poorly managed; and examiners should have looked harder at what rising rates did to the se…
  - 0.18 `hsieh-2020-attention-herding (2020) Retail investor attention and herding behavior` [library note; other file; primary-study] at library/frontier-2020s/hsieh-2020-attention-herding.md:30 (Thesis); shared: retail_investor, retail, investor
    > The more retail investors search for a company online, the more they herd in its stock. Attention and herding are linked directly, not only through returns.
  - (2 more in the JSON)

### `frontier/hypothesis-fact-check-selection-spread-gap.md` (3)

- **A0591** line 97, under `What is already tested`; triggers: still open
  > Why the claim was re-scoped, and why the new scope is still open:
  - 0.24 `arxiv:2612.14298, anadu-2023, klaucke-2026, xiang-2026 (+1 more on the line)` [unlinked mention; other file; in HANDOFF; 19 mentions] at frontier/hypothesis-run-chatter-follows-large-exits.md:15 (frontmatter: review); shared: re_scop, scop, re, check, post
    > - "Absence check: no direct lead-lag test of wallet outflows against post volume found; the search and two indirect results are now named in Current grade (arXiv 2612.14298 abstract read at arXiv; SSRN 6878555 abstract read at Crossref). Neither needs a re-sc…
  - 0.19 `challenge-2026` [unlinked mention; other file; 2 mentions] at frontier/hypothesis-hostile-content-dose.md:26 (frontmatter: redteam); shared: re_scop, scop, re, already, post
    > - "Theorist: add a 'What is already tested' section with the Prosocial Ranking Challenge and Gauthier 2026, decide whether the claim must be re-scoped (for example to demotion of hostile posts alone, against a bridging ranker, or to effects beyond six months)…
  - 0.25 `mosleh-2025-news-quality-seven-platforms (2025) Divergent patterns of engagement with part` [library note; other file; file names it elsewhere; primary-study] at library/frontier-2020s/mosleh-2025-news-quality-seven-platforms.md:68 (Replication and critique); shared: check_selection, fact_check, selection, new, fact, fals
    > Bearing on fact-checker selection. Unlike Vosoughi-type comparisons of fact-checked true and false claims, this sample is not chosen by fact-checkers: it is the posts with rated news links that the authors could collect through each platform's search or API.…
  - (2 more in the JSON)
- **A0595** line 108, under `Why it is plausible`; triggers: not measured
  > A conjecture, not measured in any note: a professional checks a false claim after it has travelled, and a true claim when someone doubts it, at any size.
  - 0.33 `pfander-2025-news-judgements-meta (2025) Spotting false news and doubting true news: a sys` [library note; other file; meta-analysis] at library/frontier-2020s/pfander-2025-news-judgements-meta.md:37 (Thesis); shared: check_fals, doubt, fals, true, fals_new, check
    > Ordinary readers can tell true news from fact-checked false news. When they err, they err toward doubt, not toward belief.
  - 0.22 `aslett-2023-online-search-misinformation (2023) Online searches to evaluate misinformation` [library note; other file; primary-study] at library/frontier-2020s/aslett-2023-online-search-misinformation.md:98 (Key findings); shared: fals, true
    > Study 2: 6,046 true, 2,020 false. Study 3: 5,908 true, 1,964 false. Study 4: 1,420 true, 772 false.
  - 0.30 `vosoughi-2018-true-false-news (2018) The spread of true and false news online` [library note; other file; file names it elsewhere; primary-study] at library/core-50/vosoughi-2018-true-false-news.md:42 (Thesis); shared: check_fals, travell, fals, true, fals_new, check
    > On Twitter, fact-checked false stories travelled further, faster, deeper and more broadly than fact-checked true stories. The authors attribute the gap to human sharing choices, not to automated accounts.
  - (2 more in the JSON)
- **A0596** line 128, under `Proposed test`; triggers: no test
  > If any fails, no test has been run and the grade stays `hypothesis`.
  - 0.25 `pfander-2025-news-judgements-meta (2025) Spotting false news and doubting true news: a sys` [library note; other file; meta-analysis] at library/frontier-2020s/pfander-2025-news-judgements-meta.md:43 (Key findings); shared: cohen, fals, fals_new, true, rat, new
    > Accuracy ratings were higher for true news than for false news, with Cohen's d = 1.12, interval 1.01 to 1.22.
  - 0.24 `mosleh-2025-news-quality-seven-platforms (2025) Divergent patterns of engagement with part` [library note; other file; file names it elsewhere; primary-study] at library/frontier-2020s/mosleh-2025-news-quality-seven-platforms.md:68 (Replication and critique); shared: check_selection, fals, fact_check, post, selection, check
    > Bearing on fact-checker selection. Unlike Vosoughi-type comparisons of fact-checked true and false claims, this sample is not chosen by fact-checkers: it is the posts with rated news links that the authors could collect through each platform's search or API.…
  - 0.21 `drolsbach-2023-community-fact-checked (2023) Diffusion of Community Fact-Checked Misinform` [library note; other file; file names it elsewhere; primary-study] at library/frontier-2020s/drolsbach-2023-community-fact-checked.md:42 (Thesis); shared: fals_post, fals, fact_check, post, check, fact
    > Whether false posts out-spread accurate ones depends on which posts get fact-checked. Among posts checked by Twitter's community fact-checkers, the misleading ones spread less.
  - (2 more in the JSON)

### `map/3-emotion-identity/identity/identity-fusion.md` (1)

- **A3401** line 54, under `Evidence`; triggers: no preregistered replication
  > No preregistered replication of the 2009 experiments is in the library.
  - 0.33 `ireland-2026-science-versus-scientists-trust (2026) Scientists held their ground, science ` [library note; other file; primary-study] at library/frontier-2020s/ireland-2026-science-versus-scientists-trust.md:195 (Replication and critique); shared: different_outcom, different, outcom
    > US-only series that ask only about scientists are a different outcome: [kennedy-2023-trust-scientists-decline], [tyson-2024-trust-scientists-policymaking].
  - 0.26 `paez-2015-perceived-emotional-synchrony (2015) Psychosocial effects of perceived emotional` [library note; other file; primary-study] at library/bench/paez-2015-perceived-emotional-synchrony.md:29 (Key findings); shared: ident_fusion, fusion, ident
    > Participation went with stronger collective identity, identity fusion and social integration.
  - 0.26 `pizarro-2022-collective-effervescence-meta (2022) Emotional Processes, Collective Behavior` [library note; other file; meta-analysis] at library/frontier-2020s/pizarro-2022-collective-effervescence-meta.md:29 (Key findings); shared: ident_fusion, fusion, ident, outcom
    > Effervescence is strongly associated with self-transcendent emotions and with identity fusion and group identity.
  - (2 more in the JSON)

### `map/7-media-digital-crowds/ai/synthetic-consensus.md` (1)

- **A3561** line 87, under `Mechanism`; triggers: not measured
  > Step 4 has one partial test in people: planted AI comments shifted private agreement, but perceived majority was not measured.
  - 0.32 `doi:10.1145/3799682.3840957 (+1 more on the line)` [unlinked mention; other file; design words] at frontier/hypothesis-synthetic-majority-perception.md:172 (Searched); shared: plant_ai, plant, perceiv_major, major, perceiv, ai
    > (5) A 2026 trust study, N = 152, doi 10.1145/3799682.3840957, and a survey of 399 Indonesians on astroturfing accounts, doi 10.1080/22041451.2025.2531637; neither measures perceived majority. Go 2026 is the only planted-AI comment experiment found, and the un…
  - 0.22 `doi:10.3389/fsoc.2026.2018911` [unlinked mention; other file] at frontier/hypothesis-synthetic-majority-perception.md:171 (Searched); shared: plant, perceiv_major, priv, major, perceiv, account
    > (3) A cross-sectional survey of 809 Jordanian students, doi 10.3389/fsoc.2026.2018911, on perceived comment climate and self-reported silence; no planted accounts. None measures perceived majority against private view while varying the number of planted accou…

### `map/6-markets/herding/retail-herding.md` (2)

- **A3511** line 42, under `Boundary conditions`; triggers: no study
  > No study below observes one investor copying another.
  - 0.27 `hsieh-2020-attention-herding (2020) Retail investor attention and herding behavior` [library note; other file; primary-study] at library/frontier-2020s/hsieh-2020-attention-herding.md:38 (Key findings); shared: retail_herd, investor, herd, retail
    > Small firms see more intense retail herding.
  - 0.22 `bowes-2023-conspiratorial-mind-meta (2023) The conspiratorial mind: A meta-analytic review` [library note; other file; meta-analysis] at library/frontier-2020s/bowes-2023-conspiratorial-mind-meta.md:31 (Key findings); shared: boundary_condition, boundary, condition, correl
    > Relations shift with boundary conditions such as the kind of conspiracy theory.
  - 0.20 `kumar-2006-retail-sentiment-comovement (2006) Retail Investor Sentiment and Return Comovem` [library note; other file; file names it elsewhere; primary-study] at library/bench/kumar-2006-retail-sentiment-comovement.md:35 (Key findings); shared: investor, retail, correl, trad
    > Retail trades are systematically correlated across investors.
  - (2 more in the JSON)
- **A3512** line 51, under `Evidence`; triggers: no replication
  > No replication, meta-analysis or preregistered study exists in the library.
  - 0.32 `hsieh-2020-attention-herding (2020) Retail investor attention and herding behavior` [library note; other file; primary-study] at library/frontier-2020s/hsieh-2020-attention-herding.md:38 (Key findings); shared: retail_herd, retail, herd
    > Small firms see more intense retail herding.
  - 0.16 `griffin-2020-bitcoin-untethered (2020) Is Bitcoin Really Untethered?` [library note; other file; primary-study] at library/frontier-2020s/griffin-2020-bitcoin-untethered.md:40 (Key findings); shared: cluster, pric
    > Buying clustered just below round-number prices.
  - 0.32 `kumar-2006-retail-sentiment-comovement (2006) Retail Investor Sentiment and Return Comovem` [library note; other file; file names it elsewhere; primary-study] at library/bench/kumar-2006-retail-sentiment-comovement.md:43 (Replication and critique); shared: team_country, cluster, retail, team, country
    > [dorn-2008-correlated-trading] finds the same clustering among clients of a German broker, a different team and country.
  - (2 more in the JSON)

### `ledger/claims/mass-panic-in-disasters-is-rare.md` (1)

- **A1123** line 30, under `Why this grade`; triggers: no replication
  > No replication, meta-analysis or large preregistered study of behaviour in disasters was found.
  - 0.32 `tetlock-2005-expert-political-judgment (2005) Expert Political Judgment: How Good Is It? H` [library note; other file; book] at library/bench/tetlock-2005-expert-political-judgment.md:44 (Replication and critique); shared: list_oppos, oppos, list
    > Its Key findings are empty by design. It must not be listed as supporting or opposing evidence for any claim until the text is read.
  - 0.16 `hoffer-1951-true-believer (1951) The True Believer: Thoughts on the Nature of Mass Movemen` [library note; other file; book; design words] at library/core-50/hoffer-1951-true-believer.md:32 (Replication and critique); shared: narrow_version, narrow, version
    > Psychology kept a narrower version. The meta-analysis by Smith and colleagues (https://api.openalex.org/works/doi:10.1177/1088868311430825) covers 210 studies and 186,073 respondents. It reports that relative deprivation often predicts outcomes poorly and une…

### `map/7-media-digital-crowds/virality/structural-virality.md` (1)

- **A3600** line 53, under `Evidence`; triggers: no replication
  > The library holds no replication, meta-analysis or large preregistered study of the measure, so the card is contested.
  - 0.32 `kontalexi-2026-mean-vs-median (2026) Social influence and collective wisdom in sequential ` [library note; other file; theory] at library/frontier-2020s/kontalexi-2026-mean-vs-median.md:90 (Replication and critique); shared: count_line, line, count, shar
    > Not an independent test of social influence: it reuses the data of [simoiu-2019-wisdom-at-scale] and shares that note's independence group. The two notes count as one line of evidence.
  - 0.30 `rose-2023-speed-size-bank-runs (2023) Understanding the Speed and Size of Bank Runs in His` [library note; other file; review] at library/frontier-2020s/rose-2023-speed-size-bank-runs.md:48 (Replication and critique); shared: count_line, line, count, shar
    > [kelly-2025-rushing-to-judgment] extends this argument and shares an author, so the two count as one line of evidence (same `independence_group`).
  - 0.23 `dezecache-2015-contagion-limits (2015) Emotional contagion: its scope and limits` [library note; other file; critique] at library/bench/dezecache-2015-contagion-limits.md:39 (Replication and critique); shared: count_line, line, count, first, shar
    > The first author later supplied field evidence that fits it: [dezecache-2021-mass-shooting] documents social, non-copying actions among people under attack. The two notes share an author and count as one line of evidence.
  - (2 more in the JSON)

### `map/2-social-influence/norms/dynamic-norms.md` (1)

- **A3360** line 40, under `Boundary conditions`; triggers: untested
  > Transfer to other domains is untested here.
  - 0.32 `bergquist-2019-social-norms-field-meta (2019) A meta-analysis of field-experiments using s` [library note; other file; meta-analysis; design words] at library/bench/bergquist-2019-social-norms-field-meta.md:28 (Thesis); shared: environment_behaviour, pro_environment, environment, pro, norm, behaviour
    > Across field experiments, social norm messages raise pro-environmental behaviour compared with doing nothing.
  - 0.27 `doi:10.31234/osf.io/qfn6y, weikertova-2023 (+1 more on the line)` [unlinked mention; other file] at library/frontier-2020s/reintgen-kamphuisen-2026-dynamic-norms-meta.md:37 (Replication and critique); shared: environment_behaviour, pro_environment, environment, pro, pool, behaviour
    > A separate preprint (Weikertova and Urban, 2023, DOI 10.31234/osf.io/qfn6y, abstract read on OpenAlex) pooled vegetarian-food studies and reported d = 0.07. Scope limit: pro-environmental behaviour only.
  - 0.24 `bowes-2023-conspiratorial-mind-meta (2023) The conspiratorial mind: A meta-analytic review` [library note; other file; meta-analysis] at library/frontier-2020s/bowes-2023-conspiratorial-mind-meta.md:31 (Key findings); shared: boundary_condition, boundary, condition
    > Relations shift with boundary conditions such as the kind of conspiracy theory.
  - (2 more in the JSON)

### `ledger/claims/mass-social-media-induced-illness.md` (1)

- **A1125** line 27, under `Why this grade`; triggers: no source
  > No source has a comparison group.
  - 0.32 `mori-2010-asch-without-confederates (2010) No need to fake it: Reproduction of the Asch ex` [library note; other file; replication] at library/bench/mori-2010-asch-without-confederates.md:32 (Key findings); shared: give_rate, rate, give
    > The abstract gives no rates, so none are recorded here.
  - 0.25 `prentice-1993-pluralistic-ignorance (1993) Pluralistic ignorance and alcohol use on campus` [library note; other file; primary-study] at library/bench/prentice-1993-pluralistic-ignorance.md:35 (Key findings); shared: comparison_group, comparison, group
    > The same gap appeared when the comparison group was the student's own friends.
  - 0.23 `request:HANDOFF.md:176` [librarian request; other file] at HANDOFF.md:176 (4. Known weak spots and provisional items); shared: comparison_group, comparison, group
    > Dutta 2021, doi 10.1145/3449164: change in IRA-contacted users' tweeting, with no comparison group described;
  - (2 more in the JSON)

### `map/4-collective-dynamics/networks/simple-versus-complex-contagion.md` (2)

- **A3450** line 41, under `Evidence`; triggers: no human data
  > No human data.
  - 0.28 `centola-2018-how-behavior-spreads (2018) How Behavior Spreads: The Science of Complex Cont` [library note; other file; book; design words] at library/core-50/centola-2018-how-behavior-spreads.md:26 (Method); shared: model_simul, complex_contagion, complex, simul, contagion, model
    > A book that gathers more than a decade of the author's own work: formal models, simulations and web-based network experiments. The publisher description was read at https://openlibrary.org/works/OL20186992W.json.
  - 0.25 `gonzalez-bailon-2011-protest-recruitment (2011) The Dynamics of Protest Recruitment throug` [library note; other file; primary-study] at library/bench/gonzalez-bailon-2011-protest-recruitment.md:29 (Key findings); shared: complex_contagion, complex, contagion
    > Evidence of social influence and complex contagion in recruitment.
  - 0.24 `romero-2011-hashtag-diffusion (2011) Differences in the mechanics of information diffusion` [library note; other file; primary-study] at library/bench/romero-2011-hashtag-diffusion.md:32 (Key findings); shared: complex_contagion, complex, contagion
    > The authors describe this as the first large-scale validation of the complex contagion principle.
  - (2 more in the JSON)
- **A3451** line 45, under `Evidence`; triggers: no replication
  > The clustered-versus-random network result has one experiment from one lab and no replication.
  - 0.32 `lee-2025-complex-contagion-field-experiment (2025) Complex Contagion in Social Networks: C` [library note; other file; primary-study] at library/frontier-2020s/lee-2025-complex-contagion-field-experiment.md:49 (Key findings); shared: random_network, cluster, reinforc, complex_contagion, random, complex
    > The authors argue that whole-network patterns, for example quicker diffusion on clustered than on random networks, can miss real reinforcement.
  - 0.31 `wan-2025-reach-reinforcement (2025) Diffusion of complex contagions is shaped by a trade-o` [library note; other file; theory] at library/frontier-2020s/wan-2025-reach-reinforcement.md:35 (Key findings); shared: random_network, cluster, reinforc, complex_contagion, random, complex
    > In most of the parameter space, random networks spread behaviour as far or farther than clustered ones, even when reinforcement raises adoption.
  - 0.28 `centola-2018-how-behavior-spreads (2018) How Behavior Spreads: The Science of Complex Cont` [library note; other file; book; design words] at library/core-50/centola-2018-how-behavior-spreads.md:30 (Key findings); shared: random_network, cluster, complex_contagion, random, complex, sever
    > In the 2010 online experiment, people were much more likely to adopt a health behaviour after signals from several network neighbours. The behaviour travelled farther and faster on clustered lattices than on random networks.
  - (2 more in the JSON)

### `map/3-emotion-identity/identity/collective-narcissism.md` (1)

- **A3400** line 60, under `Rival explanations`; triggers: no independent pooled test
  > No independent pooled test of that is in the library.
  - 0.31 `meyer-2004-protest-opportunities (2004) Protest and Political Opportunities` [library note; other file; review] at library/bench/meyer-2004-protest-opportunities.md:37 (Key findings); shared: riv_explan, explan, riv
    > Only a small number of studies had tested opportunity hypotheses against rival explanations.
  - 0.28 `hagger-2010-ego-depletion-meta-analysis (2010) Ego depletion and the strength model of sel` [library note; other file; meta-analysis] at library/bench/hagger-2010-ego-depletion-meta-analysis.md:39 (Key findings); shared: riv_explan, explan, riv
    > The authors note that motivation and fatigue remain rival explanations.
  - 0.20 `bauer-2016-war-cooperation (2016) Can War Foster Cooperation?` [library note; other file; meta-analysis; design words] at library/bench/bauer-2016-war-cooperation.md:37 (Method); shared: riv_explan, explan, riv
    > The authors pool and re-examine the results and weigh rival explanations. The abstract does not use the word meta-analysis. The full text of the working-paper version (HiCN Working Paper 224, July 2016, opened at https://www.hicn.org/wp-content/uploads/2012/0…
  - (2 more in the JSON)

### `map/7-media-digital-crowds/attention-ranking/engagement-ranking.md` (2)

- **A3570** line 59, under `Boundary conditions`; triggers: not established
  > The step from exposure to lasting attitude change is not established.
  - 0.31 `hackenburg-2025-levers-political-persuasion (2025) The levers of political persuasion with` [library note; other file; primary-study] at library/frontier-2020s/hackenburg-2025-levers-political-persuasion.md:192 (Key findings); shared: last_attitud, attitud_chang, last, attitud, chang
    > The authors' summary. The main text says 36% (chat 1) and 42% (chat 2) of the immediate effect of a GPT-4o conversation was still there after a month, and reads this as lasting attitude change (PDF pp. 5-6). The shares match the table: 3.17 / 8.80 = 0.36 and…
  - 0.28 `ssrn:7642160, hotham-2026` [unlinked mention; other file; recorded as: no note; 7 mentions] at frontier/review.md:651 (2. Algorithmic feeds); shared: engag_rank, rank, chang, engag
    > None tests whether engagement ranking changes what is written (searched: [frontier-feeds-and-polarization], Unknown, The supply side; the skeptic's absence triage of 2026-12-14, which also found an outside study of European party and leader pages, Hotham 20…
  - 0.25 `varol-2014-gezi-online-behavior (2014) Evolution of Online User Behavior During a Social U` [library note; other file; primary-study] at library/bench/varol-2014-gezi-online-behavior.md:45 (Replication and critique); shared: attitud_chang, attitud, chang
    > [budak-2015-spirit-of-gezi] uses Twitter data on the same protests to test attitude change.
  - (2 more in the JSON)
- **A3573** line 71, under `Best counter-evidence`; triggers: unreplicated
  > The reranking effect is small, short and unreplicated.
  - 0.29 `ssrn:7642160, hotham-2026` [unlinked mention; other file; recorded as: no note; 7 mentions] at frontier/review.md:651 (2. Algorithmic feeds); shared: engag_rank, rank, engag
    > None tests whether engagement ranking changes what is written (searched: [frontier-feeds-and-polarization], Unknown, The supply side; the skeptic's absence triage of 2026-12-14, which also found an outside study of European party and leader pages, Hotham 20…
  - 0.22 `amsalem-2020-framing-meta-analysis (2020) Real, but Limited: A Meta-Analytic Assessment of` [library note; other file; meta-analysis] at library/frontier-2020s/amsalem-2020-framing-meta-analysis.md:67 (Key findings); shared: effect_small, small, effect
    > Effects are small in the more realistic studies that use competing frames.
  - 0.21 `stray-2026-prosocial-ranking-challenge (2026) The Prosocial Ranking Challenge: Reducing Po` [library note; other file; large-preregistered] at library/frontier-2020s/stray-2026-prosocial-ranking-challenge.md:102 (Replication and critique); shared: effect_small, small, rank, engag, effect
    > Effects are small. The pooled estimate mixes five different rankers, and individual arms are less certain.
  - (2 more in the JSON)

### `map/8-movements-physical-crowds/crowd-physics/crowd-density-and-flow.md` (2)

- **A3606** line 49, under `Evidence`; triggers: no meta-analysis
  > No meta-analysis or large preregistered study is in the library.
  - 0.31 `murray-2024-astroworld-crisis-management (2024) The Astroworld tragedy as an argument for ` [library note; other file; primary-study] at library/frontier-2020s/murray-2024-astroworld-crisis-management.md:41 (Replication and critique); shared: dens_flow, dens, flow
    > It does not analyse density or flow. For the physical facts use [texas-task-force-2022-concert-safety] and [house-oversight-2021-astroworld-letter]. Independent of both official sources.
  - 0.23 `liang-2024-seoul-crowd-crush (2024) Unraveling the causes of the Seoul Halloween crowd-cru` [library note; other file; primary-study] at library/frontier-2020s/liang-2024-seoul-crowd-crush.md:59 (Replication and critique); shared: dens_flow, dens, flow, crowd
    > Callers asking for crowd control are also evidence of people judging the danger correctly, so the label is an interpretation. Two of the three named causes are density and flow geometry, which agrees with [helbing-2007-crowd-disasters] and [helbing-2012-lo…
  - 0.22 `alnabulsi-2014-hajj-density-safety (2014) Social identification moderates the effect of cr` [library note; other file; primary-study] at library/bench/alnabulsi-2014-hajj-density-safety.md:32 (Method); shared: crowd_dens, dens, crowd
    > Survey of 1,194 pilgrims at the Holy Mosque in Mecca during the 2012 Hajj. Measures: crowd density, identification with the crowd, perceived support from others, and reported safety. Moderation and mediation analyses.
  - (2 more in the JSON)
- **A3607** line 66, under `How to use it`; triggers: no market evidence
  > The card supplies no market evidence.
  - 0.27 `murray-2024-astroworld-crisis-management (2024) The Astroworld tragedy as an argument for ` [library note; other file; primary-study] at library/frontier-2020s/murray-2024-astroworld-crisis-management.md:41 (Replication and critique); shared: dens_flow, dens, flow, use
    > It does not analyse density or flow. For the physical facts use [texas-task-force-2022-concert-safety] and [house-oversight-2021-astroworld-letter]. Independent of both official sources.
  - 0.19 `korea-2023-disaster-safety-act-crowd-duty (2023) Framework Act on the Management of Disast` [library note; other file; report] at library/frontier-2020s/korea-2023-disaster-safety-act-crowd-duty.md:47 (Key findings); shared: dens_flow, crowd_dens, capac, dens, flow, crowd
    > Article 66-12, added 1 April 2025 (crowding prevention measures): local government heads must survey designated facilities and places for crowding risk. The survey covers date and place, peak or total numbers, the space's capacity, and crowd density and flow…
  - 0.18 `liang-2024-seoul-crowd-crush (2024) Unraveling the causes of the Seoul Halloween crowd-cru` [library note; other file; primary-study] at library/frontier-2020s/liang-2024-seoul-crowd-crush.md:59 (Replication and critique); shared: dens_flow, dens, flow, crowd
    > Callers asking for crowd control are also evidence of people judging the danger correctly, so the label is an interpretation. Two of the three named causes are density and flow geometry, which agrees with [helbing-2007-crowd-disasters] and [helbing-2012-lo…
  - (2 more in the JSON)

### `map/1-foundations-history/modern-turn/elaborated-social-identity-model.md` (1)

- **A3325** line 55, under `Evidence`; triggers: no replication
  > No replication, meta-analysis or preregistered study exists.
  - 0.31 `stott-2020-patterns-disorder-hong-kong (2020) Patterns of 'Disorder' During the 2019 Prote` [library note; other file; primary-study] at library/frontier-2020s/stott-2020-patterns-disorder-hong-kong.md:33 (Method); shared: elabor_soci, elabor, ident_model, soci_ident, ident, model
    > A case analysis using the Elaborated Social Identity Model. The authors trace three phases of the 2019 protests, comparing patterns of collective action with changes in policing. Evidence is primary interviews plus secondary survey data.
  - 0.29 `reicher-1995-side-model (1995) A Social Identity Model of Deindividuation Phenomena` [library note; other file; theory] at library/bench/reicher-1995-side-model.md:38 (Key findings); shared: ident_model, soci_ident, ident, model, soci
    > No numbers in the abstract.
  - 0.29 `postmes-1998-deindividuation (1998) Deindividuation and antinormative behavior: A meta-ana` [library note; other file; meta-analysis] at library/core-50/postmes-1998-deindividuation.md:33 (Key findings); shared: ident_model, soci_ident, ident, model, soci
    > The authors read this as support for the social identity model of deindividuation effects.
  - (2 more in the JSON)

### `ledger/claims/untrustworthy-source-volume-is-concentrated.md` (1)

- **A1203** line 40, under `What would change the grade`; triggers: untested
  > Still untested: closed messaging apps, video platforms, and any year after 2020.
  - 0.31 `altay-2026-misinformation-prevalence-review (2026) Rare on screens but on everyone's mind:` [library note; other file; review; design words] at library/frontier-2020s/altay-2026-misinformation-prevalence-review.md:82 (Key findings); shared: clos_messag, messag_app, app, clos, messag, video
    > Twitter/X supplies 13 of the 19 concentration studies (p. 4), and browsing panels 4 of them (p. 29). The United States appears in 12 of the 19 (p. 30). So the 70% figure says little about video or closed messaging apps, and its base leans on the United States.
  - 0.24 `dahlke-2026-ai-untrustworthy-websites-2024 (2026) Exposure to (AI-Generated) Untrustworthy` [library note; other file; primary-study] at library/frontier-2020s/dahlke-2026-ai-untrustworthy-websites-2024.md:75 (Replication and critique); shared: app_video, app, messag, video
    > Browser logs miss app feeds, in-app video and messaging. Content seen without clicking out is invisible.
  - 0.16 `roozenbeek-2022-inoculation-videos (2022) Psychological inoculation improves resilience ag` [library note; other file; large-preregistered] at library/frontier-2020s/roozenbeek-2022-inoculation-videos.md:34 (Thesis); shared: video_platform, video, platform
    > Short videos that explain a manipulation technique before people meet it make them better at spotting that technique. The method can be delivered at scale as advertising on a video platform.

### `map/4-collective-dynamics/feedback/reflexivity.md` (1)

- **A3443** line 46, under `Evidence`; triggers: no statistical test
  > No formal model, no statistical test.
  - 0.31 `doi:10.1080/01603477.1995.11490053, keen-1995` [unlinked mention; other file; recorded as: not a test] at library/bench/minsky-1986-stabilizing-unstable-economy.md:39 (Replication and critique); shared: form_model, form, model
    > Keen (1995, DOI 10.1080/01603477.1995.11490053) built a formal model of the idea. A model is not a test.
  - 0.29 `minsky-1986-stabilizing-unstable-economy (1986) Stabilizing an Unstable Economy` [library note; other file; book] at library/bench/minsky-1986-stabilizing-unstable-economy.md:39 (Replication and critique); shared: form_model, form, model
    > Keen (1995, DOI 10.1080/01603477.1995.11490053) built a formal model of the idea. A model is not a test.
  - 0.23 `watts-2002-global-cascades (2002) A simple model of global cascades on random networks` [library note; other file; theory] at library/core-50/watts-2002-global-cascades.md:26 (Method); shared: form_model, form, model
    > A formal model with analysis and simulation. It puts the threshold rule of [granovetter-1978-threshold] onto a random graph, so each agent sees only its neighbours. There is no empirical data.
  - (2 more in the JSON)

### `map/5-judgment-uncertainty/vigilance-wisdom/wisdom-of-crowds.md` (1)

- **A3503** line 64, under `Evidence`; triggers: no replication
  > No replication, meta-analysis or large preregistered study of the effect is in the library.
  - 0.31 `helbing-2012-love-parade (2012) Crowd Disasters as Systemic Failures: Analysis of the Love` [library note; other file; primary-study] at library/bench/helbing-2012-love-parade.md:38 (Key findings); shared: crowd_condition, condition, crowd
    > They propose a scale for rating how critical crowd conditions are.
  - 0.29 `simoiu-2019-wisdom-at-scale (2019) Studying the "Wisdom of Crowds" at Scale` [library note; other file; file names it elsewhere; primary-study] at library/bench/simoiu-2019-wisdom-at-scale.md:74 (Key findings); shared: wisdom_crowd, wisdom, crowd
    > Control: 66, 60; 86, 87.
  - 0.26 `farrell-2011-social-influence-letter (2011) Social influence benefits the wisdom of indivi` [library note; other file; file names it elsewhere; critique] at library/bench/farrell-2011-social-influence-letter.md:35 (Key findings); shared: wisdom_crowd, wisdom, effect, crowd
    > It disputes that this reduction undermines the wisdom of crowds effect.
  - (2 more in the JSON)

### `cases/digital/ice-bucket-challenge-2014.md` (1)

- **A0126** line 72, under `Strongest counter-account`; triggers: none of the sources
  > None of the sources read holds an official account of the campaign, such as a regulator's, court's or inquiry's finding (searched: [sohn-2017-ice-bucket-delivers], paras 1-29; [ni-2014-ice-bucket-transmissibility], sections Introduction to Limitations; [fazio-2023-ice-bucket-prosocial], abstract; [pressgrove-2017-what-is-contagious], abstract).
  - 0.31 `request:HANDOFF.md:510` [librarian request; other file; design words] at HANDOFF.md:510 (5. Open librarian requests > 5b. From the case audits (205 requests across 40 cases)); shared: regulator_court, regulator, court
    > A regulator or court finding on the experiment is still missing from the library (standing request).
  - 0.22 `request:HANDOFF.md:409` [librarian request; other file] at HANDOFF.md:409 (5. Open librarian requests > 5b. From the case audits (205 requests across 40 cases)); shared: offici_account, inquiry, count_account, offici, account, primary
    > No official inquiry record (for example the Pecora hearings) is in the library. The Federal Reserve History essay is the only official account available. A primary inquiry source would strengthen the counter-account.
  - 0.17 `request:HANDOFF.md:402` [librarian request; other file] at HANDOFF.md:402 (5. Open librarian requests > 5b. From the case audits (205 requests across 40 cases)); shared: court, strongest_count, strongest, count_account, offici, account
    > Find a primary or official 1637 record, or a modern scholarly edition of one, for the Strongest counter-account. Examples: the Haarlem florists' resolution of February 1637, or a ruling by the Court or States of Holland. Mark it verified only if a real ...
  - (1 more in the JSON)

### `cases/movements/gilets-jaunes-2018.md` (2)

- **A0259** line 45, under `Timeline`; triggers: no turnout figure
  > The sources read give no turnout figure for any Saturday, no official count of deaths, and nothing on the online petition, the government's concessions and their dates, or when the movement ended.
  - 0.29 `pinckney-2016-nonviolent-discipline (2016) Making or Breaking Nonviolent Discipline in Civ` [library note; other file; report] at library/bench/pinckney-2016-nonviolent-discipline.md:36 (Key findings); shared: govern_concession, concession, govern, mov
    > Government concessions also precede it.
  - 0.17 `rost-2016-online-firestorms (2016) Digital Social Norm Enforcement: Online Firestorms in S` [library note; other file; primary-study] at library/bench/rost-2016-online-firestorms.md:33 (Method); shared: onlin_petition, petition, onlin
    > Observational analysis of one large platform for online petitions on public affairs. The data span three years: 532,197 comments on 1,612 petitions. The authors compared the aggressiveness of comments from named and anonymous users.
  - 0.42 `request:HANDOFF.md:486` [librarian request; other file; paragraph points to that file] at HANDOFF.md:486 (5. Open librarian requests > 5b. From the case audits (205 requests across 40 cases)); shared: onlin_petition, govern_concession, saturday, concession, petition, govern
    > Add a verified source on the Gilets jaunes trigger (fuel tax, online petition), dated Saturday turnout, government concessions with dates, and the end of the movement.
- **A0260** line 59, under `Mechanisms that fired`; triggers: untested
  > The sources read give no poll of attention or of opinion of the movement, so this trace is untested (searched: [baisnee-2021-violence-gilets-jaunes-framing], abstract; [collectif-2019-gilets-jaunes-survey], abstract; [assemblee-nationale-2021-maintien-ordre], sections I.A and I.B; the only poll found there is on trust in the police).
  - 0.31 `chacoma-2015-opinion-experiments (2015) Opinion Formation by Social Influence: From Experi` [library note; other file; primary-study] at library/bench/chacoma-2015-opinion-experiments.md:38 (Key findings); shared: opinion_mov, opinion, mov
    > Opinion moved on much longer time scales than confidence.
  - 0.18 `boyer-2020-origins-gilets-jaunes (2020) The origins of the gilets jaunes movement` [library note; other file; file names it elsewhere; primary-study] at library/frontier-2020s/boyer-2020-origins-gilets-jaunes.md:42 (Key findings); shared: jaun, gilet_jaun, gilet, mov, give
    > The abstract gives no coefficients.

### `ledger/claims/conformist-and-prestige-biased-learning.md` (1)

- **A1053** line 34, under `Why this grade`; triggers: no replication
  > No replication by another team was found.
  - 0.31 `lin-2025-ai-voter-persuasion (2025) Persuading voters using human–artificial intelligence ` [library note; other file; primary-study] at library/frontier-2020s/lin-2025-ai-voter-persuasion.md:96 (Replication and critique); shared: anoth_team, anoth, team
    > Two authors of this paper, Lin and Rand, are also authors of that one (Crossref author lists for 10.1038/s41586-025-09771-9 and 10.1126/science.aea3884, opened 2026-12-19). An earlier version of this note called it a study from another team; that was wrong.
  - 0.26 `doi:10.1016/j.frl.2022.103358, briola-2023 (+1 more on the line)` [unlinked mention; other file; in HANDOFF; recorded as: no note; 4 mentions] at library/frontier-2020s/liu-2026-terra-luna-run.md:105 (Replication and critique); shared: anoth_team, anoth, team, co
    > An earlier study by another team, Briola and co-authors (Finance Research Letters 51, 2023, DOI 10.1016/j.frl.2022.103358; arXiv 2207.13914 abstract opened in an earlier check), reviews the trigger events and reports no herding across 61 large cryptocurrencie…
  - 0.21 `rennung-2016-synchrony-prosociality-meta (2016) Prosocial Consequences of Interpersonal Sy` [library note; other file; meta-analysis; design words] at library/bench/rennung-2016-synchrony-prosociality-meta.md:42 (Replication and critique); shared: anoth_team, anoth, team
    > Laboratory pairs and small groups stand in for crowds here. A second meta-analysis, by another team, is [mogan-2017-synchrony-meta]; its text was not read. They report that most published studies do not control for experimenter bias and that several indepen…
  - (2 more in the JSON)

### `frontier/frontier-misinformation-and-correction.md` (2)

- **A0478** line 249, under `Suspected`; triggers: no test
  > Near counter-evidence for one belief set comes from a pollster: across four 2021 surveys, the share classed as QAnon believers was 14% in March and 17% in October, and the report gives no test of whether that rise is reliable ([prri-2022-persistence-of-qanon], Key findings and Replication and critique).
  - 0.30 `prri-2021-qanon-american-politics (2021) Understanding QAnon's Connection to American Poli` [library note; other file; report] at library/frontier-2020s/prri-2021-qanon-american-politics.md:42 (Key findings); shared: class_qanon, qanon_believ, qanon, class, believ, agre
    > Composite, section "A Profile of QAnon Believers": 14% are classed as QAnon believers (completely or mostly agreed with the statements), 46% as doubters (mostly disagreed) and 40% as rejecters (completely disagreed with all three). Believers: Republicans 23%,…
- **A0479** line 253, under `Unknown`; triggers: stays open
  > Each bullet states what stays open after the library and the searches.
  - 0.27 `arxiv:2606.29661, aitchison-2026` [unlinked mention; other file; in HANDOFF; 8 mentions] at frontier/frontier-collective-intelligence-and-forecasting.md:51 (frontmatter: redteam); shared: bullet_stat, bullet, stat
    > Language-model bullet now states Aitchison 2026 and Abels and Lenaerts 2025 as near-tests without notes, with a searched list. What-changed and Open-hypotheses lines updated to match."

### `map/1-foundations-history/modern-turn/social-identity-model-of-crowds.md` (2)

- **A3334** line 50, under `Evidence`; triggers: no random assignment
  > One study, two conditions, no random assignment, no effect sizes in the abstract.
  - 0.30 `deutsch-1955-normative-informational (1955) A study of normative and informational social ` [library note; other file; primary-study] at library/bench/deutsch-1955-normative-informational.md:35 (Key findings); shared: condition_effect, condition, size, effect, soci
    > The direction and size of each condition effect were not readable on any opened page. The theorist should not cite rates from this note.
  - 0.27 `shleifer-1997-limits-of-arbitrage (1997) The Limits of Arbitrage` [library note; other file; theory] at library/bench/shleifer-1997-limits-of-arbitrage.md:39 (Key findings); shared: effect_size, size, effect, model
    > It is a model. The paper reports no effect sizes.
  - 0.24 `ehret-2022-group-identities-tipping (2022) Group identities can undermine social tipping a` [library note; other file; primary-study] at library/frontier-2020s/ehret-2022-group-identities-tipping.md:66 (Key findings); shared: effect_size, ident, size, effect, group, soci
    > No effect sizes are in the abstract.
  - (2 more in the JSON)
- **A3335** line 64, under `Best counter-evidence`; triggers: no replication
  > No replication, preregistered test or independent meta-analysis of conduct inside crowds exists in the library.
  - 0.30 `doi:10.22610/imbr.v15i3(i).3538` [unlinked mention; other file; design words; 3 mentions] at frontier/frontier-crowd-safety-and-dynamics.md:205 (Unknown); shared: insid_crowd, insid, crowd, behaviour
    > No evaluation of public education on behaviour inside a crowd was found (searched: library notes; OpenAlex from 2023, 'crowd safety public education training effect' and 'crowd safety education intervention attendees behaviour experiment'; Crossref from 2023,…
  - 0.26 `drury-2018-emergency-identity (2018) The role of social identity processes in mass emergen` [library note; other file; review] at library/core-50/drury-2018-emergency-identity.md:31 (Key findings); shared: insid_crowd, insid, crowd, soci_ident, ident, behaviour
    > Shared identity also changes relations inside the crowd. People expect support, coordinate their behaviour and feel more able to act together.
  - 0.23 `reicher-1996-battle-westminster (1996) 'The Battle of Westminster': developing the social ` [library note; other file; primary-study] at library/bench/reicher-1996-battle-westminster.md:33 (Key findings); shared: crowd_behaviour, model_crowd, ident_model, crowd, soci_ident, ident
    > The earlier social identity model in [reicher-1984-st-pauls] explains limits on crowd action but is too static.
  - (2 more in the JSON)

### `map/3-emotion-identity/leadership/identity-leadership-model.md` (1)

- **A3414** line 52, under `Best counter-evidence`; triggers: no failed replication
  > No failed replication was found.
  - 0.30 `doi:10.1177/00223433231220269, lutscher-2024` [unlinked mention; other file; design words; 2 mentions] at map/1-foundations-history/mass-society-propaganda/ellul-total-propaganda.md:26 (frontmatter: review); shared: best_count, best, count
    > - "Best counter-evidence: \"not replicated\" corrected after finding the Lutscher and Donnay 2024 extension."
  - 0.22 `doi:10.1002/ejsp.2420250402, martin-1995` [unlinked mention; other file; 4 mentions] at map/2-social-influence/minority-influence/minority-influence-and-conversion.md:21 (frontmatter: review); shared: best_count, best, count
    > - "Best counter-evidence: the afterimage sentence said the outcome was unverified; replaced with the outcome read in the opened abstract of Martin 1995 (doi 10.1002/ejsp.2420250402), now recorded in the moscovici-1969 note"
  - 0.21 `sias-2016` [unlinked mention; other file; 3 mentions] at map/6-markets/microstructure/positioning-and-crowding.md:24 (frontmatter: review); shared: best_count, best, count
    > - "added Sias, Turtle and Zykaj 2016 to Best counter-evidence: hedge fund portfolios largely independent, no reversal under stress"
  - (2 more in the JSON)

### `map/7-media-digital-crowds/online-collectives/fandoms.md` (1)

- **A3579** line 54, under `Best counter-evidence`; triggers: no large preregistered direct replication
  > No large preregistered direct replication of the football studies was found by the librarian.
  - 0.30 `doi:10.1177/00223433231220269, lutscher-2024` [unlinked mention; other file; design words; 2 mentions] at map/1-foundations-history/mass-society-propaganda/ellul-total-propaganda.md:26 (frontmatter: review); shared: best_count, best, count
    > - "Best counter-evidence: \"not replicated\" corrected after finding the Lutscher and Donnay 2024 extension."
  - 0.22 `doi:10.1002/ejsp.2420250402, martin-1995` [unlinked mention; other file; 4 mentions] at map/2-social-influence/minority-influence/minority-influence-and-conversion.md:21 (frontmatter: review); shared: best_count, best, count
    > - "Best counter-evidence: the afterimage sentence said the outcome was unverified; replaced with the outcome read in the opened abstract of Martin 1995 (doi 10.1002/ejsp.2420250402), now recorded in the moscovici-1969 note"
  - 0.21 `sias-2016` [unlinked mention; other file; 3 mentions] at map/6-markets/microstructure/positioning-and-crowding.md:24 (frontmatter: review); shared: best_count, best, count
    > - "added Sias, Turtle and Zykaj 2016 to Best counter-evidence: hedge fund portfolios largely independent, no reversal under stress"
  - (1 more in the JSON)

### `cases/physical/london-bombings-2005.md` (1)

- **A0305** line 55, under `Mechanisms that fired`; triggers: not known
  > The rate of selfish behaviour is not known from the sources read: the abstract gives no percentages and the review counts no acts (searched: [drury-2009-london-bombings], abstract; [london-assembly-2006-7-july-review], volume 1, text search; [home-office-2006-london-bombings-account], full text).
  - 0.30 `schultz-2024-short-squeezes (2024) Short Squeezes and Their Consequences` [library note; other file; primary-study] at library/frontier-2020s/schultz-2024-short-squeezes.md:39 (Key findings); shared: give_percentag, percentag, give
    > The abstract gives no percentages.
  - 0.27 `guess-2020-untrustworthy-websites (2020) Exposure to untrustworthy websites in the 2016 US` [library note; other file; primary-study] at library/frontier-2020s/guess-2020-untrustworthy-websites.md:39 (Key findings); shared: give_percentag, percentag, give
    > The abstract gives no percentages.
  - 0.27 `uscinski-2022-conspiracy-beliefs-over-time (2022) Have beliefs in conspiracy theories incr` [library note; other file; primary-study] at library/frontier-2020s/uscinski-2022-conspiracy-beliefs-over-time.md:31 (Key findings); shared: give_percentag, percentag, give
    > The abstract gives no percentages.
  - (2 more in the JSON)

### `map/3-emotion-identity/emotional-contagion/digital-emotion-contagion.md` (1)

- **A3389** line 50, under `Evidence`; triggers: no replication
  > No replication of the feed experiment was found.
  - 0.30 `rebasso-2026-moral-content-selection (2026) Rethinking Assumptions About Moral Content Sel` [library note; other file; primary-study] at library/frontier-2020s/rebasso-2026-moral-content-selection.md:34 (Key findings); shared: emotion_content, mor_emotion, emotion, mor, content
    > Participants did not actively select moral-emotional content over neutral or emotional content.
  - 0.20 `brady-2017-moral-contagion (2017) Emotion shapes the diffusion of moralized content in soc` [library note; other file; primary-study] at library/core-50/brady-2017-moral-contagion.md:26 (Method); shared: mor_emotion, emotion, mor, content
    > Observational study of Twitter messages on three polarizing issues. The abstract reports n = 563,312 messages. Words were counted with dictionaries of moral, emotional and moral-emotional terms.
  - 0.18 `request:HANDOFF.md:347` [librarian request; other file; design words] at HANDOFF.md:347 (5. Open librarian requests > 5b. From the case audits (205 requests across 40 cases)); shared: feed_experi, feed, experi
    > Source note for Gauthier et al. 2026, Nature, doi 10.1038/s41586-026-10098-2 (an independent algorithmic-versus-chronological feed experiment on X, 7 weeks). The ledger already cites its abstract. [Note now in library: gauthier-2026-x-feed-algorithm; check wh…
  - (2 more in the JSON)

### `ledger/claims/the-8-second-attention-span.md` (1)

- **A1182** line 26, under `Why this grade`; triggers: no verified source
  > No verified source supports the claim, so the supporting list is empty.
  - 0.30 `tetlock-2005-expert-political-judgment (2005) Expert Political Judgment: How Good Is It? H` [library note; other file; book] at library/bench/tetlock-2005-expert-political-judgment.md:44 (Replication and critique); shared: empty, list
    > Its Key findings are empty by design. It must not be listed as supporting or opposing evidence for any claim until the text is read.
  - 0.22 `bernhardt-2006-who-herds (2006) Who herds?` [library note; other file; primary-study] at library/bench/bernhardt-2006-who-herds.md:33 (Method); shared: archiv_copy, archiv, copy
    > Skeptic addition: the skeptic opened an archived copy of the Tufts working paper, dated 21 March 2002, at https://web.archive.org/web/2010/http://ase.tufts.edu/econ/papers/200213.pdf and read its abstract on the title page. That is the working paper, four yea…
  - 0.20 `arxiv:2507.13919` [unlinked mention; other file; 3 mentions] at map/7-media-digital-crowds/ai/ai-persuasion.md:65 (frontmatter: theorist_countersign_withheld); shared: written, copy, list
    > - "hackenburg-2025-levers-political-persuasion: the note (written from the Crossref abstract), the OpenAlex record for 10.1126/science.aea3884 (not retracted; lists arXiv 2507.13919 as a copy of the same work) and the arXiv v1 HTML full text of 2507.13919."

### `cases/physical/st-pauls-riot-1980.md` (1)

- **A0332** line 77, under `Rival explanations`; triggers: no data
  > The sources read hold no data that separate the two (searched: [house-of-commons-1980-bristol-disturbance], transcript, cols 659-668, full text; [reicher-1984-st-pauls], abstract; [reicher-1985-psychological-theory-intergroup], abstract; [ball-2012-violent-urban-disturbance], abstract; [peplow-2018-public-inquiries-bristol-riot], abstract).
  - 0.30 `lebon-1895-crowd (1895) The Crowd: A Study of the Popular Mind` [library note; other file; book] at library/core-50/lebon-1895-crowd.md:32 (Replication and critique); shared: pattern_target, st_paul, paul_riot, st, paul, riot
    > Modern research rejects the core claim. Reicher's 1984 study of the St Pauls riot (https://api.openalex.org/works/doi:10.1002/ejsp.2420140102) found that the rioters kept to bounded, patterned targets and that participation had edges. A mindless-crowd theory…
  - 0.18 `meyer-2004-protest-opportunities (2004) Protest and Political Opportunities` [library note; other file; review] at library/bench/meyer-2004-protest-opportunities.md:37 (Key findings); shared: riv_explan, explan, riv
    > Only a small number of studies had tested opportunity hypotheses against rival explanations.
  - 0.16 `hagger-2010-ego-depletion-meta-analysis (2010) Ego depletion and the strength model of sel` [library note; other file; meta-analysis] at library/bench/hagger-2010-ego-depletion-meta-analysis.md:39 (Key findings); shared: riv_explan, explan, riv
    > The authors note that motivation and fatigue remain rival explanations.
  - (1 more in the JSON)

### `frontier/frontier-movements-and-mobilization.md` (1)

- **A0500** line 205, under `Suspected`; triggers: no test
  > Near counter-evidence, on a different measure and for the next year: in four 2021 surveys by one pollster, the share classed as believers by agreement with three QAnon tenets was 14% in March and 17% in October; the report gives no test of whether that rise is reliable ([prri-2022-persistence-of-qanon], Key findings and Replication and critique).
  - 0.30 `prri-2021-qanon-american-politics (2021) Understanding QAnon's Connection to American Poli` [library note; other file; report] at library/frontier-2020s/prri-2021-qanon-american-politics.md:50 (Replication and critique); shared: qanon_tenet, tenet, qanon, agre, mov
    > The items paraphrase QAnon tenets without naming QAnon. Agreement with a tenet is not the same as identifying with the movement or following Q.
  - 0.21 `ipsos-2020-npr-misinformation-poll (2020) More than 1 in 3 Americans believe a 'deep state` [library note; other file; report] at library/frontier-2020s/ipsos-2020-npr-misinformation-poll.md:36 (Key findings); shared: qanon_tenet, tenet, qanon, believ, agre
    > 39% agreed that a deep state was working to undermine President Trump; the page calls this another QAnon tenet.

### `map/4-collective-dynamics/cascades-herding/reputational-herding.md` (2)

- **A3431** line 33, under `Evidence`; triggers: no data
  > Theory only, no data.
  - 0.28 `trueman-1994-analyst-forecasts-herding (1994) Analyst Forecasts and Herding Behavior` [library note; other file; theory] at library/bench/trueman-1994-analyst-forecasts-herding.md:41 (Replication and critique); shared: reput, herd, model
    > It is the analyst version of the reputation model in [scharfstein-1990-herd-behavior-investment].
  - 0.53 `hong-2000-analysts-career-concerns (2000) Security Analysts' Career Concerns and Herding o` [library note; other file; file names it elsewhere; primary-study] at library/bench/hong-2000-analysts-career-concerns.md:36 (Key findings); shared: reput_herd, reput, herd, model
    > The authors read both results as consistent with some reputational herding models, such as [scharfstein-1990-herd-behavior-investment].
  - 0.35 `roider-2016-reputational-herding-lab (2016) Reputational Herding in Financial Markets: A L` [library note; other file; file names it elsewhere; primary-study] at library/bench/roider-2016-reputational-herding-lab.md:30 (Key findings); shared: reput_herd, reput, herd
    > Where reputational concerns exist, they do not appear to add substantial herding.
  - (2 more in the JSON)
- **A3432** line 39, under `Evidence`; triggers: no replication
  > No replication, meta-analysis or large preregistered study exists in the library.
  - 0.30 `doi:10.1257/aer.90.3.705` [unlinked mention; other file] at library/bench/scharfstein-1990-herd-behavior-investment.md:37 (Replication and critique); shared: reput_herd, reput, herd
    > Scharfstein and Stein replied in the same issue (2000, DOI 10.1257/aer.90.3.705). The reply says later empirical papers supported reputational herding.
  - 0.28 `doi:10.1257/aer.90.3.695, ottaviani-2000` [unlinked mention; other file] at library/bench/scharfstein-1990-herd-behavior-investment.md:36 (Replication and critique); shared: reput_herd, reput, correl, herd
    > Ottaviani and Sørensen (2000, "Herd Behavior and Investment: Comment", DOI 10.1257/aer.90.3.695) argue that herding for reputation and herding from inference on others' actions are near relatives. They also find that copying for reputation survives when able…
  - 0.46 `hong-2000-analysts-career-concerns (2000) Security Analysts' Career Concerns and Herding o` [library note; other file; file names it elsewhere; primary-study] at library/bench/hong-2000-analysts-career-concerns.md:36 (Key findings); shared: reput_herd, reput, herd
    > The authors read both results as consistent with some reputational herding models, such as [scharfstein-1990-herd-behavior-investment].
  - (2 more in the JSON)

### `cases/movements/freedom-summer-1964.md` (1)

- **A0249** line 102, under `Strongest counter-account`; triggers: no independent critique
  > No independent critique of the Freedom Summer findings is in the library (searched: [mcadam-1986-high-risk-activism], abstract and library note; [mcadam-1993-social-ties-activism], abstract and library note; [mcadam-1989-biographical-consequences], abstract and library note; [andrews-1997-movements-political-process], abstract and library note; full-text search of library/ for 'Freedom Summer' and 'McAdam',…
  - 0.30 `cheng-2022-total-mobilization-from-below (2022) Total Mobilization from Below: Hong Kong's` [library note; other file; primary-study] at library/frontier-2020s/cheng-2022-total-mobilization-from-below.md:49 (Key findings); shared: freedom_sum, freedom, sum
    > The abstract gives no numbers.
  - 0.17 `barroso-2022-crowding-momentum (2022) Crowding and Tail Risk in Momentum Returns` [library note; other file; primary-study] at library/frontier-2020s/barroso-2022-crowding-momentum.md:42 (Replication and critique); shared: strongest_count, strongest, count
    > This is the strongest counter-evidence to the crowding half of [stein-2009-sophisticated-investors].
  - 0.38 `request:HANDOFF.md:521` [librarian request; other file; paragraph points to that file] at HANDOFF.md:521 (5. Open librarian requests > 5b. From the case audits (205 requests across 40 cases)); shared: freedom_sum, freedom, mcadam, sum
    > The independent critique of the McAdam Freedom Summer findings is still missing; the request stays open. A full-text search of library/ finds only notes that cite McAdam 1986 in agreement (kruglanski-2014, arendt-1951, pfundmair-2022). An independent ...
  - (2 more in the JSON)

### `map/2-social-influence/obedience/engaged-followership.md` (2)

- **A3372** line 52, under `Evidence`; triggers: not tested
  > Identification is not tested, and the abstract does not give the direction of each factor.
  - 0.30 `baker-2006-investor-sentiment (2006) Investor Sentiment and the Cross-Section of Stock Ret` [library note; other file; primary-study] at library/core-50/baker-2006-investor-sentiment.md:33 (Key findings); shared: give_direction, direction, give
    > The abstract gives directions only. No effect sizes are quoted here.
  - 0.27 `reicher-2012-working-toward-experimenter (2012) Working Toward the Experimenter: Reconcept` [library note; other file; file names it elsewhere; theory; design words] at library/bench/reicher-2012-working-toward-experimenter.md:41 (Replication and critique); shared: going_maximum, maximum, identific, going, followership, eight
    > No independent preregistered test of the identification account was found in this search. The overall rate of going to the maximum was 43.6%, and eight coded features of the set-up predicted it.
- **A3373** line 54, under `Evidence`; triggers: no independent replication
  > No independent replication or meta-analysis of the model is in the library.
  - 0.25 `haslam-2023-dual-agency-capitol (2023) Examining the role of Donald Trump and his supporte` [library note; other file; theory] at library/frontier-2020s/haslam-2023-dual-agency-capitol.md:33 (Method); shared: engag_followership, followership, engag, model
    > Theory paper with a case illustration. It joins two strands of the social identity approach, identity leadership and engaged followership, and applies them to the events of 6 January 2021. No new sample.
  - 0.29 `haslam-2012-contesting-conformity (2012) Contesting the "Nature" Of Conformity: What Milgr` [library note; other file; file names it elsewhere; critique] at library/core-50/haslam-2012-contesting-conformity.md:41 (Replication and critique); shared: engag_followership, followership, engag
    > The essay is an argument by interested parties. Engaged followership has mostly been tested by its own authors.
  - 0.29 `birney-2022-toxic-science (2022) Engaged followership and toxic science: Exploring the eff` [library note; other file; file names it elsewhere; primary-study] at library/frontier-2020s/birney-2022-toxic-science.md:29 (Thesis); shared: engag_followership, followership, engag, model
    > If people follow harmful instructions because they identify with science, they should follow further when the study looks more like real science. The paper tests this prediction of the engaged followership model.
  - (2 more in the JSON)

### `ledger/claims/limits-to-arbitrage-let-mispricing-persist.md` (2)

- **A1110** line 35, under `Why this grade`; triggers: leaves open
  > It also leaves open the reading that those prices were not wrong.
  - 0.27 `griffin-2011-tech-bubble (2011) Who Drove and Burst the Tech Bubble?` [library note; other file; primary-study] at library/bench/griffin-2011-tech-bubble.md:47 (Replication and critique); shared: wrong, pric
    > Who traded does not settle whether prices were wrong. See [pastor-2006-nasdaq-bubble].
  - 0.16 `bybee-2023-narrative-asset-pricing (2023) Narrative Asset Pricing: Interpretable Systemati` [library note; other file; primary-study] at library/frontier-2020s/bybee-2023-narrative-asset-pricing.md:35 (Key findings); shared: pric, leav, risk
    > They also leave smaller pricing errors.
- **A1111** line 41, under `Why this grade`; triggers: nothing found
  > Nothing found shows that noise traders open the gaps, so the claim as stated stays contested.
  - 0.30 `pontiff-1996-costly-arbitrage (1996) Costly Arbitrage: Evidence from Closed-End Funds` [library note; other file; primary-study] at library/bench/pontiff-1996-costly-arbitrage.md:38 (Key findings); shared: nois_trad, nois, trad
    > The author reads the result as fitting noise-trader models.
  - 0.23 `black-1986-noise (1986) Noise` [library note; other file; theory; design words] at library/bench/black-1986-noise.md:44 (Replication and critique); shared: nois_trad, nois, trad
    > An essay cannot be replicated. Its ideas were formalised in [delong-1990-noise-trader-risk], where noise traders create a risk that deters arbitrage.
  - 0.29 `mitchell-2002-limited-arbitrage (2002) Limited Arbitrage in Equity Markets` [library note; other file; file names it elsewhere; primary-study] at library/bench/mitchell-2002-limited-arbitrage.md:43 (Replication and critique); shared: nois_trad, nois, gap, trad, show, rest
    > The paper explains persistence through risk and frictions. It does not show that the original gap came from noise traders. That part of the claim rests on [delong-1990-noise-trader-risk] and on sentiment evidence.
  - (2 more in the JSON)

### `map/6-markets/herding/analyst-herding.md` (1)

- **A3507** line 55, under `Evidence`; triggers: no replication
  > Recommendation herding has two independent supports but no replication or meta-analysis, and the two tasks point in opposite directions.
  - 0.30 `doi:10.1177/10755470251316777, skurka-2025 (+1 more on the line)` [unlinked mention; other file; in HANDOFF; 4 mentions] at HANDOFF.md:215 (5. Open librarian requests > 5a. From the phase 5 frontier work); shared: point_opposit, opposit_direction, opposit, direction, point
    > [frontier-generative-ai-and-synthetic-crowds] Notes for Skurka and colleagues 2025, Science Communication, doi 10.1177/10755470251316777, and Shen 2025, PSRM, doi 10.1017/psrm.2025.10040. (optional). Why: These are the two forced-versus-chosen exposure tests,…
  - 0.24 `tyson-2024-trust-scientists-policymaking (2024) Public Trust in Scientists and Views on Th` [library note; other file; report] at library/frontier-2020s/tyson-2024-trust-scientists-policymaking.md:126 (Replication and critique); shared: opposit_direction, opposit, direction
    > The item asks only about scientists, not about science as an enterprise. [ireland-2026-science-versus-scientists-trust] shows across 95 countries that the two items can move in opposite directions.
  - 0.23 `cialdini-1990-focus-theory (1990) A focus theory of normative conduct: Recycling the conce` [library note; other file; primary-study] at library/bench/cialdini-1990-focus-theory.md:23 (Thesis); shared: opposit_direction, opposit, direction
    > The two can pull in opposite directions in one setting. A norm guides action only when attention is on it.
  - (2 more in the JSON)

### `ledger/claims/fake-news-exposure-is-concentrated.md` (3)

- **A1074** line 25, under `Why this grade`; triggers: no authors and no data
  > The Grinberg group and the two Guess papers share no authors and no data.
  - 0.29 `schultz-2024-short-squeezes (2024) Short Squeezes and Their Consequences` [library note; other file; primary-study] at library/frontier-2020s/schultz-2024-short-squeezes.md:39 (Key findings); shared: give_percentag, percentag, give
    > The abstract gives no percentages.
  - 0.26 `uscinski-2022-conspiracy-beliefs-over-time (2022) Have beliefs in conspiracy theories incr` [library note; other file; primary-study] at library/frontier-2020s/uscinski-2022-conspiracy-beliefs-over-time.md:31 (Key findings); shared: give_percentag, percentag, give
    > The abstract gives no percentages.
  - 0.25 `bakshy-2015-ideologically-diverse-news (2015) Exposure to ideologically diverse news and o` [library note; other file; primary-study] at library/bench/bakshy-2015-ideologically-diverse-news.md:38 (Key findings); shared: give_percentag, percentag, facebook, give
    > The abstract gives no percentages.
  - (2 more in the JSON)
- **A1075** line 29, under `Why this grade`; triggers: no meta-analysis, no preregistered study
  > At that review no preregistered study and no meta-analysis of concentration was in the library.
  - 0.27 `altay-2026-misinformation-prevalence-review (2026) Rare on screens but on everyone's mind:` [library note; other file; review] at library/frontier-2020s/altay-2026-misinformation-prevalence-review.md:85 (Key findings); shared: concentr, concentr_exposur, exposur
    > GRADE certainty is rated moderate for five constructs (sharing, concentration, exposure, reach and recall) and very low for content prevalence (p. 10).
  - 0.25 `bandy-2023-marginally-abusive-exposure (2023) Exposure to Marginally Abusive Content on Tw` [library note; other file; primary-study] at library/frontier-2020s/bandy-2023-marginally-abusive-exposure.md:58 (Key findings); shared: concentr, exposur
    > Concentration (RQ1, pp. 27-28):
  - 0.20 `garz-2023-facebook-news-supply (2023) Algorithmic selection and supply of political news o` [library note; other file; primary-study] at library/frontier-2020s/garz-2023-facebook-news-supply.md:44 (Key findings); shared: concentr, new
    > Within each outlet, the concentration of political viewpoints fell by about half a standard deviation of the authors' concentration indices.
  - (2 more in the JSON)
- **A1078** line 51, under `What would change the grade`; triggers: untested
  > Still untested: the same measure in closed messaging apps and video platforms, which current studies do not cover.
  - 0.29 `altay-2026-misinformation-prevalence-review (2026) Rare on screens but on everyone's mind:` [library note; other file; review; design words] at library/frontier-2020s/altay-2026-misinformation-prevalence-review.md:82 (Key findings); shared: clos_messag, messag_app, app, clos, messag, video
    > Twitter/X supplies 13 of the 19 concentration studies (p. 4), and browsing panels 4 of them (p. 29). The United States appears in 12 of the 19 (p. 30). So the 70% figure says little about video or closed messaging apps, and its base leans on the United States.
  - 0.22 `dahlke-2026-ai-untrustworthy-websites-2024 (2026) Exposure to (AI-Generated) Untrustworthy` [library note; other file; primary-study] at library/frontier-2020s/dahlke-2026-ai-untrustworthy-websites-2024.md:75 (Replication and critique); shared: app_video, app, messag, video
    > Browser logs miss app feeds, in-app video and messaging. Content seen without clicking out is invisible.

### `map/1-foundations-history/modern-turn/mcphail-critique.md` (2)

- **A3327** line 49, under `Evidence`; triggers: no source
  > No source here is a replication, meta-analysis or preregistered test.
  - 0.29 `mackay-1841-delusions (1841) Memoirs of Extraordinary Popular Delusions and the Madness of` [library note; other file; book] at library/core-50/mackay-1841-delusions.md:26 (Method); shared: mad_crowd, mad, crowd
    > The words about the madness of crowds are on the title page of the 1852 edition, which is the text Project Gutenberg reproduces. The title field above follows that edition; the year is that of the first.
  - 0.23 `lebon-1895-crowd (1895) The Crowd: A Study of the Popular Mind` [library note; other file; book] at library/core-50/lebon-1895-crowd.md:32 (Replication and critique); shared: mcphail, mad_crowd, mad, crowd
    > A mindless-crowd theory cannot explain that. McPhail's The Myth of the Madding Crowd (https://api.openalex.org/works/doi:10.4324/9781315133270) argues that the classic theories explained crowds before anyone had recorded what people in crowds do. Palano 2025…
  - 0.17 `bentley-1841` [unlinked mention; other file] at library/core-50/mackay-1841-delusions.md:26 (Method); shared: mad_crowd, mad, crowd
    > Open Library lists the first edition as Memoirs of Extraordinary Popular Delusions, R. Bentley, London, 1841. The words about the madness of crowds are on the title page of the 1852 edition, which is the text Project Gutenberg reproduces.
  - (2 more in the JSON)
- **A3329** line 55, under `Best counter-evidence`; triggers: no independent test
  > The perception control account of riots has no independent test in the library.
  - 0.24 `doi:10.1111/j.2044-8309.1987.tb00758.x` [unlinked mention; other file; in HANDOFF; recorded as: no note; 2 mentions] at library/bench/reicher-1985-psychological-theory-intergroup.md:45 (Replication and critique); shared: account_riot, riot, account
    > A companion paper by the same pair analyses how "community" was used in accounts of the riot (DOI 10.1111/j.2044-8309.1987.tb00758.x, abstract read, no note yet). Participant accounts can also be self-serving; the abstract does not address that.
  - 0.48 `mcphail-1994-dark-side-purpose (1994) Presidential Address: The Dark Side of Purpose: Indi` [library note; other file; file names it elsewhere; review; design words] at library/bench/mcphail-1994-dark-side-purpose.md:36 (Key findings); shared: control_account, perception_control, perception, riot, control, account
    > The abstract states that experimental and ethnographic evidence supports a perception control account.
  - 0.23 `mcphail-1991-madding-crowd (1991) The Myth of the Madding Crowd` [library note; other file; file names it elsewhere; book] at library/core-50/mcphail-1991-madding-crowd.md:1 (title); shared: mcphail, mad_crowd, mad, crowd
    > The Myth of the Madding Crowd. McPhail, Clark

### `frontier/review.md` (3)

- **A0943** line 602, under `1. Lockdowns and isolation`; triggers: no source
  > Contested by the grade rule, as in the theme file: the teams agree, but no source here is a replication, a meta-analysis or a large preregistered study.
  - 0.29 `radhakrishnan-2022-pediatric-ed-mental-health (2022) Pediatric Emergency Department Visits` [library note; other file; report] at library/frontier-2020s/radhakrishnan-2022-pediatric-ed-mental-health.md:44 (Replication and critique); shared: tic, like_behaviour, tic_like, agre, function_tic, function
    > Visit codes do not separate primary tics from functional tic-like behaviours. The report measures visits, not cases, and says nothing about social media exposure. It agrees in direction with the clinic series in [pringsheim-2021-functional-tic-like-behaviors…
  - 0.25 `doi:10.1136/bmjment-2025-301599` [unlinked mention; other file; 2 mentions] at frontier/hypothesis-tic-wave-recedes-with-restrictions.md:142 (frontmatter: recheck_r6); shared: tic, like_behaviour, tic_like, function_tic, function, like
    > No library note holds a series after 2021 (library grep: tic-like or functional tic; Tourette or tic disorder; TikTok crossed with tic: 11 notes, none after 2021); skeptic OpenAlex 2026-12-20 from 2024, three queries ('tic incidence 2022 2023 primary care ado…
  - 0.20 `pringsheim-2021-functional-tic-like-behaviors (2021) Rapid Onset Functional Tic-Like Behav` [library note; other file; report] at library/frontier-2020s/pringsheim-2021-functional-tic-like-behaviors.md:40 (Thesis); shared: tic, like_behaviour, tic_like, function_tic, function, like
    > Specialist clinics in several countries saw the same thing at once: teenage girls and young women with sudden, complex tic-like behaviours that fit a functional neurological disorder, not Tourette syndrome.
  - (2 more in the JSON)
- **A0964** line 682, under `4. Meme-stock and crypto herding`; triggers: no source
  > Limits: no source gives the share of investors in each group, and the US order-imbalance measure is sensitive to period and trade-signing method ([ardia-2025-revisiting-retail-order-imbalance]).
  - 0.25 `barber-2009-retail-trades-move-markets (2009) Do Retail Trades Move Markets?` [library note; other file; primary-study] at library/bench/barber-2009-retail-trades-move-markets.md:29 (Key findings); shared: ord_imbalanc, imbalanc, brok, ord, trad, market
    > Small-trade order imbalance tracks the imbalance measured from retail broker data.
  - 0.16 `boehmer-2021-tracking-retail (2021) Tracking Retail Investor Activity` [library note; other file; primary-study] at library/frontier-2020s/boehmer-2021-tracking-retail.md:40 (Replication and critique); shared: ord_imbalanc, imbalanc, ord, investor, sign, trad
    > Opposes the broad claim at the one-week horizon and agrees with the weekly result in [barber-2009-retail-trades-move-markets] and with [kelley-2013-how-wise-are-crowds]. The effect is small. [barber-2024-resolving-paradox] studies retail order imbalance…
  - 0.18 `barber-2022-attention-induced-trading (2022) Attention-Induced Trading and Returns: Eviden` [library note; other file; file names it elsewhere; primary-study] at library/core-50/barber-2022-attention-induced-trading.md:29 (Key findings); shared: robinhood_user, robinhood, investor, trad, user
    > Robinhood users trade on attention more than other retail investors do.
- **A0999** line 840, under `11. Movements and mobilization (brief)`; triggers: no note, not estimated
  > **Suspected**: forceful, undifferentiated policing escalates ([nyc-doi-2020-nypd-floyd-protests]; in summer 2020, where authorities engaged movement events they used force in over 54%, and over 5% of movement events met force against under 1% of other demonstrations, [kishi-2020-acled-summer-demonstrations], Key findings; no note codes tactics in advance and compares escalation across many events (searched: [fr…
  - 0.26 `maguire-2015-protest-policing (2015) New Directions in Protest Policing` [library note; other file; review] at library/bench/maguire-2015-protest-policing.md:29 (Thesis); shared: undifferenti_polic, polic_escal, undifferenti, escal, brief, polic
    > A law review article by a United States criminologist on how protest policing should change. The brief lists it as an independent source for the view that heavy, undifferentiated policing escalates conflict.

### `cases/markets/us-housing-bubble-2008.md` (1)

- **A0226** line 75, under `Mechanisms that fired`; triggers: not tested
  > The borrower classes of [minsky-1986-stabilizing-unstable-economy] were not tested here; the book was read only as a record.
  - 0.29 `schwartz-2015-broadcast-hysteria (2015) Broadcast Hysteria: Orson Welles's War of the Worl` [library note; other file; book] at library/bench/schwartz-2015-broadcast-hysteria.md:33 (Method); shared: book_read, book, read
    > The book was not read. Everything below comes from the description on the Open Library record.
  - 0.17 `desmet-2022-psychology-totalitarianism (2022) The Psychology of Totalitarianism` [library note; other file; book] at library/frontier-2020s/desmet-2022-psychology-totalitarianism.md:33 (Method); shared: book_read, book, read
    > The book was not read. The outline below comes from the Associated Press account in [fichera-2022-mass-formation-fact-check] of how the idea was presented in public, and from a short 2022 profile indexed at OpenAlex.
  - 0.17 `turner-1987-rediscovering-social-group (1987) Rediscovering the Social Group: A Self-Categ` [library note; other file; book; design words] at library/bench/turner-1987-rediscovering-social-group.md:31 (Method); shared: book_read, book, read
    > Theory book with chapters reviewing the authors' experiments on group formation, cohesion, social influence, polarization and crowd behaviour. The book was not read. Content here follows the summary given in the abstract of [abrams-1990-knowing-what-to-think…

### `frontier/hypothesis-fresh-falsehood-discernment-gap.md` (1)

- **A0635** line 118, under `What is already tested`; triggers: no test
  > The paper reports no discernment score and no test of the age difference.
  - 0.29 `lu-2023-inoculation-meta (2023) Psychological Inoculation for Credibility Assessment, Shar` [library note; other file; meta-analysis; design words] at library/frontier-2020s/lu-2023-inoculation-meta.md:98 (Key findings); shared: discern, differenc, scor
    > From the abstract. Each discernment figure is a difference-score result; see Replication and critique.
  - 0.21 `ireland-2026-science-versus-scientists-trust (2026) Scientists held their ground, science ` [library note; other file; primary-study] at library/frontier-2020s/ireland-2026-science-versus-scientists-trust.md:183 (Replication and critique); shared: month_old, month, old
    > A preprint one month old with no citations.
  - 0.17 `higham-2024-difference-scores-discernment (2024) Mean rating difference scores are poor me` [library note; other file; critique] at library/frontier-2020s/higham-2024-difference-scores-discernment.md:40 (Key findings); shared: discern, differenc, scor
    > From the abstract only.
  - (1 more in the JSON)

### `map/8-movements-physical-crowds/ritual-crowds/festival-crowds.md` (2)

- **A3634** line 29, under `Claim`; triggers: not established
  > People at music and arts festivals who sense a shared identity with the crowd report closeness to strangers, intense positive emotion and a wider circle of concern, but cause, duration and behavioural change are not established.
  - 0.29 `hopkins-2015-explaining-effervescence (2015) Explaining effervescence: Investigating the r` [library note; other file; primary-study] at library/bench/hopkins-2015-explaining-effervescence.md:23 (Thesis); shared: intens_positiv, clos_strang, intens, strang, clos, positiv
    > Intense positive feeling in a crowd is not automatic excitement. It arises when people see the crowd as sharing their identity. That perception lets them act out a valued identity and feel close to strangers around them.
  - 0.20 `novelli-2013-crowdedness-identification (2013) Crowdedness Mediates the Effect of Social I` [library note; other file; primary-study] at library/bench/novelli-2013-crowdedness-identification.md:35 (Key findings); shared: positiv_emotion, music, positiv, emotion, crowd
    > Music event: stronger identification predicted feeling less crowded, and through that, more positive emotion.
  - 0.16 `ferrara-2015-measuring-emotional-contagion (2015) Measuring Emotional Contagion in Social ` [library note; other file; primary-study] at library/bench/ferrara-2015-measuring-emotional-contagion.md:33 (Key findings); shared: positiv_emotion, positiv, emotion
    > Positive emotion was adopted much more readily than negative emotion.
  - (2 more in the JSON)
- **A3635** line 58, under `Best counter-evidence`; triggers: no festival study
  > No festival study read here has a stay-at-home comparison group.
  - 0.28 `khan-2016-collective-participation-identity (2016) How Collective Participation Impacts So` [library note; other file; primary-study] at library/bench/khan-2016-collective-participation-identity.md:35 (Replication and critique); shared: attendanc_self, attendanc, self_select, select, self
    > Same project and overlapping authors as [tewari-2012-mass-gatherings-wellbeing]; treat the two as one source for grading. Attendance was self-selected and all measures are self-report. The theory it tests is described in [durkheim-1912-elementary-forms].
  - 0.23 `arendt-1951-origins-totalitarianism (1951) The Origins of Totalitarianism` [library note; other file; book] at library/bench/arendt-1951-origins-totalitarianism.md:46 (Replication and critique); shared: stay_home, home, stay
    > Recruits to high-risk activism were better connected than those who stayed home: [mcadam-1986-high-risk-activism].
  - 0.17 `westgate-2023-pandemic-boredom (2023) Pandemic boredom: Little evidence that lockdown-rela` [library note; other file; primary-study] at library/frontier-2020s/westgate-2023-pandemic-boredom.md:57 (Key findings); shared: stay_home, home, stay, self, crowd
    > Across four behaviours (handwashing, staying home, self-quarantine and avoiding crowds), there was little evidence of a reliable link with boredom over time in either direction.
  - (1 more in the JSON)

### `cases/digital/meta-election-studies-2020.md` (2)

- **A0169** line 55, under `Timeline`; triggers: unknown
  > The erratum texts were not opened, so what they change is unknown here ([guess-2023-feed-algorithms], record).
  - 0.28 `aslett-2023-online-search-misinformation (2023) Online searches to evaluate misinformation` [library note; other file; primary-study] at library/frontier-2020s/aslett-2023-online-search-misinformation.md:91 (Method); shared: give_decemb, decemb_public, public_date, decemb, date, give
    > The GitHub repository could not be opened from this environment (HTTP 403 from the session proxy, 2026-12-19), so its contents are not confirmed. Year correction: the brief gave 2024, which is the date of the print issue; Crossref and OpenAlex give 20 Decembe…
- **A0171** line 97, under `Rival explanations`; triggers: untested
  > Verdict: alive, untested.
  - 0.27 `request:HANDOFF.md:268` [librarian request; other file; design words] at HANDOFF.md:268 (5. Open librarian requests > 5a. From the phase 5 frontier work); shared: strategy_second, week_individu, level_deactiv, effect_week, empiric_strategy, deactiv
    > (analyst, meta-election fix) allcott-2024 note Method could add: the paper estimates the effect of 5 weeks of individual-level deactivation (Empirical Strategy, second limitation); account dates (off 23 Sep Instagram, by end of 24 Sep Facebook; controls back…
  - 0.17 `luskin-2002-considered-opinions (2002) Considered Opinions: Deliberative Polling in Britai` [library note; other file; primary-study] at library/bench/luskin-2002-considered-opinions.md:40 (Replication and critique); shared: itself_say, control_group, itself, control, say, group
    > Later work in the same programme with a control group is [fishkin-2021-america-one-room]. The abstract does not itself say that groups failed to polarize.
  - 0.19 `request:HANDOFF.md:342 (+4 more on the line)` [librarian request; other file; paragraph points to that file] at HANDOFF.md:342 (5. Open librarian requests > 5b. From the case audits (205 requests across 40 cases)); shared: deactiv, feed, chang
    > Open the texts of the corrections: 10.1126/science.adu8261 and 10.1126/science.aeh2575 (feed paper), 10.1038/s41586-023-06795-x (Nature paper) and 10.1073/pnas.2607249123 (deactivation paper). Record in the study notes what each one changes.

### `map/7-media-digital-crowds/ai/ai-persuasion.md` (1)

- **A3552** line 199, under `Boundary conditions`; triggers: untested
  > Face-to-face talk is untested.
  - 0.28 `tufekci-2012-tahrir-participation (2012) Social Media and the Decision to Participate in P` [library note; other file; primary-study] at library/bench/tufekci-2012-tahrir-participation.md:36 (Key findings); shared: face_face, face, talk
    > People heard about the protests mainly through personal channels: Facebook, phone calls or talking face to face.
  - 0.21 `bowes-2023-conspiratorial-mind-meta (2023) The conspiratorial mind: A meta-analytic review` [library note; other file; meta-analysis] at library/frontier-2020s/bowes-2023-conspiratorial-mind-meta.md:31 (Key findings); shared: boundary_condition, boundary, condition
    > Relations shift with boundary conditions such as the kind of conspiracy theory.
  - 0.17 `collectif-2019-gilets-jaunes-survey (2019) Enquêter in situ par questionnaire sur une mobi` [library note; other file; primary-study] at library/bench/collectif-2019-gilets-jaunes-survey.md:34 (Method); shared: face_face, face, cov
    > A research note from a large collective of French social scientists. They ran a questionnaire face to face, on site, during the mobilization, between November 2018 and March 2019. The note covers three things: the method problems of surveying a live movement,…
  - (2 more in the JSON)

### `frontier/frontier-generative-ai-and-synthetic-crowds.md` (1)

- **A0470** line 360, under `What changed since 2020`; triggers: untested
  > The step the card names, a change in perceived majority caused by AI-written accounts, is still untested (searched 2026-12-13 and 2026-12-14: see Unknown, first bullet).
  - 0.28 `doi:10.1177/19401612251342679, zoizner-2025 (+3 more on the line)` [unlinked mention; other file; in HANDOFF; 10 mentions] at HANDOFF.md:216 (5. Open librarian requests > 5a. From the phase 5 frontier work); shared: synthetic_crowd, ai_synthetic, synthetic, generativ_ai, generativ, ai
    > [frontier-generative-ai-and-synthetic-crowds] Notes for Zoizner 2025 (doi 10.1177/19401612251342679), Gilardi 2026 (doi 10.1038/s41598-026-58743-0) and Valenzuela 2026 (doi 10.1080/21670811.2026.2649018). (optional). Why: These are the AI-label studies on the…
  - 0.22 `doi:10.18653/2026.emnlp-main.1862, emnlp-2026` [unlinked mention; other file; author-year only; 5 mentions] at frontier/hypothesis-synthetic-majority-perception.md:59 (frontmatter: redteam); shared: synthetic_crowd, ai_synthetic, synthetic, generativ_ai, generativ, ai
    > - "Librarian (blocking): a source note for doi 10.18653/2026.emnlp-main.1862 ('Forewarned Is Not Forearmed: How Coordinated LLMs Shift Reader Opinions in News Comment Sections', EMNLP 2026). The theme file frontier-generative-ai-and-synthetic-crowds records i…
  - 0.28 `doi:10.1016/j.chbr.2024.100538, diel-2024` [unlinked mention; other file; file names it elsewhere; in HANDOFF; design words; 15 mentions] at HANDOFF.md:213 (5. Open librarian requests > 5a. From the phase 5 frontier work); shared: synthetic_crowd, ai_synthetic, synthetic, generativ_ai, generativ, ai
    > [frontier-generative-ai-and-synthetic-crowds] Note for Diel and colleagues 2024, Computers in Human Behavior Reports, doi 10.1016/j.chbr.2024.100538. It is a meta-analysis of 56 papers and 86,155 participants; pooled text detection was 52.00%, with an interva…
  - (2 more in the JSON)

### `ledger/claims/network-contagion-of-obesity-and-happiness.md` (1)

- **A1130** line 22, under `Why this grade`; triggers: not established
  > The causal step is not established.
  - 0.28 `cftc-2021-tether-bitfinex-order (2021) CFTC Orders Tether and Bitfinex to Pay Fines Totali` [library note; other file; report] at library/frontier-2020s/cftc-2021-tether-bitfinex-order.md:46 (Replication and critique); shared: caus_step, step, caus
    > That causal step is argued in [griffin-2020-bitcoin-untethered] and disputed by the time-series work summarised there. No reversal or withdrawal of the order was searched for beyond the release page.
  - 0.27 `lindstrom-2021-reward-learning-social-media (2021) A computational reward learning account` [library note; other file; primary-study; design words] at library/frontier-2020s/lindstrom-2021-reward-learning-social-media.md:31 (Method); shared: caus_step, step, caus
    > Computational models from reinforcement learning theory were fitted to more than one million posts from more than 4,000 individuals on several platforms. An online experiment with n = 176, built to mimic key features of social media, tested the causal step.

### `cases/movements/tahrir-square-2011.md` (1)

- **A0277** line 67, under `Strongest counter-account`; triggers: leaves open
  > This case leaves open whether crowd violence came before or after police force.
  - 0.28 `stott-1998-how-conflict-escalates (1998) How Conflict Escalates: The Inter-Group Dynamics ` [library note; other file; primary-study] at library/bench/stott-1998-how-conflict-escalates.md:34 (Key findings); shared: violenc_came, crowd_violenc, violenc, came, polic, crowd
    > Over time, fans who had first rejected violence came into conflict with police.
  - 0.18 `barroso-2022-crowding-momentum (2022) Crowding and Tail Risk in Momentum Returns` [library note; other file; primary-study] at library/frontier-2020s/barroso-2022-crowding-momentum.md:42 (Replication and critique); shared: strongest_count, strongest, crowd, count
    > This is the strongest counter-evidence to the crowding half of [stein-2009-sophisticated-investors].
  - 0.17 `tufekci-2012-tahrir-participation (2012) Social Media and the Decision to Participate in P` [library note; other file; file names it elsewhere; primary-study] at library/bench/tufekci-2012-tahrir-participation.md:33 (Method); shared: tahrir_squar, tahrir, squar, protest
    > A survey of people who took part in the Tahrir Square protests, analysed with controls for other factors.
  - (2 more in the JSON)

### `ledger/claims/identity-first-sorting-by-feeds.md` (1)

- **A1092** line 37, under `Why this grade`; triggers: no study tests
  > No study tests the claim as stated.
  - 0.28 `hogg-2007-uncertainty-identity (2007) Uncertainty-Identity Theory` [library note; other file; theory] at library/bench/hogg-2007-uncertainty-identity.md:33 (Key findings); shared: stat, ident
    > The abstract states claims, not results.
  - 0.25 `cinelli-2021-echo-chamber-effect (2021) The echo chamber effect on social media` [library note; other file; primary-study] at library/frontier-2020s/cinelli-2021-echo-chamber-effect.md:41 (Thesis); shared: sort, inform, user
    > On controversial topics, users of Facebook and Twitter sort into like-minded clusters and pass information mostly within them. The degree of sorting depends on the platform.
  - 0.22 `parkinson-2011-interpersonal-emotion-transfer (2011) Interpersonal Emotion Transfer: Conta` [library note; other file; review] at library/bench/parkinson-2011-interpersonal-emotion-transfer.md:26 (Method); shared: sort, stat
    > A narrative review of studies on interpersonal emotion transfer, by one author. It sorts findings by the process they support and states what each process predicts.
  - (1 more in the JSON)

### `ledger/claims/outrage-is-socially-reinforced-online.md` (1)

- **A1140** line 31, under `Why this grade`; triggers: not known
  > The grade reflects missing confirmation, not known refutation.
  - 0.28 `martinovici-2026-forecasting-collaborative-reproduction (2026) Reproducibility Report for:` [library note; other file; critique] at library/frontier-2020s/martinovici-2026-forecasting-collaborative-reproduction.md:53 (Replication and critique); shared: confirm_refut, refut, confirm
    > This is a reproduction of code, not a new forecasting tournament. It neither confirms nor refutes the paper's substantive finding.
  - 0.20 `efferson-2019-harmful-traditions (2019) The promise and the peril of using social influenc` [library note; other file; theory; design words] at library/bench/efferson-2019-harmful-traditions.md:48 (Replication and critique); shared: confirm_refut, refut, confirm
    > This is a model, so it cannot confirm or refute an experiment. It challenges the reading of [centola-2018-tipping-points] as a fixed share that flips any convention, and it agrees with the payoff-dependent thresholds in [andreoni-2021-social-tipping]. It…
  - 0.18 `arxiv:2612.14298, anadu-2023, klaucke-2026, xiang-2026 (+1 more on the line)` [unlinked mention; other file; in HANDOFF; recorded as: no notes; 19 mentions] at frontier/hypothesis-run-chatter-follows-large-exits.md:112 (frontmatter: theorist_fix_r6); shared: confirm_refut, refut, confirm
    > Scope freeze (owner decision 2026-12-20): Xiang 2026, the April 2024 revision of Anadu 2023 and Briola 2023 have no notes and none will be written; they appear only as outside finds, not as support, and every number given for them is from a page the theorist…

### `cases/physical/astroworld-2021.md` (1)

- **A0294** line 102, under `What stayed unpredictable`; triggers: no model or measurement
  > No model or measurement in the six sources read would have produced ten.
  - 0.28 `bartolucci-2021-costa-concordia (2021) Cooperative and competitive behaviour among passeng` [library note; other file; primary-study] at library/frontier-2020s/bartolucci-2021-costa-concordia.md:36 (Key findings); shared: death_toll, toll, death
    > The authors suggest this help may have lowered the death toll.
  - 0.21 `mehrvarz-2021-mina-trauma-management (2021) Evaluation of trauma management in injured Ira` [library note; other file; primary-study] at library/frontier-2020s/mehrvarz-2021-mina-trauma-management.md:46 (Replication and critique); shared: death_toll, toll, death
    > The death toll is about three times the early Saudi figure. No independent clinical series from other national teams was found.
  - 0.17 `hsieh-2009-human-stampedes-epidemiology (2009) Epidemiological Characteristics of Human St` [library note; other file; dataset] at library/bench/hsieh-2009-human-stampedes-epidemiology.md:95 (Thesis); shared: death_toll, toll, death
    > Deadly crowd incidents can be studied like a disease: counted from news sources and regressed on setting. Place and setting predict the death toll.
  - (1 more in the JSON)

### `ledger/claims/parasocial-crowds-synchronize-like-physical-ones.md` (1)

- **A1141** line 20, under `Why this grade`; triggers: none measures
  > None measures felt emotion, real-time synchrony or joint action.
  - 0.28 `coviello-2014-detecting-emotional-contagion (2014) Detecting Emotional Contagion in Massiv` [library note; other file; primary-study; design words] at library/bench/coviello-2014-detecting-emotional-contagion.md:37 (Replication and critique); shared: felt_emotion, word_post, felt, emotion, word, post
    > The outcome is emotional words in posts, not felt emotion. One author, Kramer, also led the randomized feed experiment [kramer-2014-facebook-emotional-contagion], and both use Facebook's internal data, so the two are filed in one independence group. Evidenc…
  - 0.19 `jouhki-2016-facebook-experiment-research-ethics (2016) Facebook's Emotional Contagion Expe` [library note; other file; review; design words] at library/bench/jouhki-2016-facebook-experiment-research-ethics.md:44 (Replication and critique); shared: felt_emotion, felt, emotion, word
    > The essay accepts that the experiment proved online emotional contagion. That is too strong: [panger-2015-reassessing-facebook-experiment] and [kross-2019-counting-emotion-words] question whether word counts track felt emotion. The authors call their own…
  - 0.18 `fowler-2008-spread-happiness (2008) Dynamic spread of happiness in a large social network:` [library note; other file; primary-study; design words] at library/bench/fowler-2008-spread-happiness.md:39 (Replication and critique); shared: word_post, felt, emotion, word, post
    > Experimental work on emotion spread online ([kramer-2014-facebook-emotional-contagion]) finds a shift in the emotional wording of posts, which is not the same as felt happiness. This note and the obesity note share one dataset and one team; they are not ind…
  - (2 more in the JSON)

### `map/8-movements-physical-crowds/mobilization/networked-protest.md` (2)

- **A3617** line 74, under `Best counter-evidence`; triggers: not been tested
  > It has not been tested on a systematic sample.
  - 0.28 `ronson-2015-publicly-shamed (2015) So You've Been Publicly Shamed` [library note; other file; book] at library/bench/ronson-2015-publicly-shamed.md:34 (Method); shared: systematic_sampl, systematic, sampl
    > The book is built on interviews, not on platform data or systematic samples. The text of the book was not opened; only the Open Library work record and description were read.
  - 0.20 `request:HANDOFF.md:502` [librarian request; other file] at HANDOFF.md:502 (5. Open librarian requests > 5b. From the case audits (205 requests across 40 cases)); shared: fragil_argu, fragil, argu, case
    > Occupy: open a page of Tufekci 2017 that makes the fragility argument, or keep the book as record only. The case says the argument was not traced to an opened page.
  - 0.18 `doi:10.1177/00223433231220269, lutscher-2024` [unlinked mention; other file; design words; 2 mentions] at map/1-foundations-history/mass-society-propaganda/ellul-total-propaganda.md:26 (frontmatter: review); shared: best_count, best, count
    > - "Best counter-evidence: \"not replicated\" corrected after finding the Lutscher and Donnay 2024 extension."
- **A3619** line 80, under `Rival explanations`; triggers: leave this open
  > The panel result and the Paris comparison both leave this open.
  - 0.26 `meyer-2004-protest-opportunities (2004) Protest and Political Opportunities` [library note; other file; review] at library/bench/meyer-2004-protest-opportunities.md:37 (Key findings); shared: riv_explan, explan, riv, protest
    > Only a small number of studies had tested opportunity hypotheses against rival explanations.
  - 0.22 `hagger-2010-ego-depletion-meta-analysis (2010) Ego depletion and the strength model of sel` [library note; other file; meta-analysis] at library/bench/hagger-2010-ego-depletion-meta-analysis.md:39 (Key findings); shared: riv_explan, explan, riv
    > The authors note that motivation and fatigue remain rival explanations.
  - 0.16 `bradley-2024-wallstreetbets-research (2024) Place Your Bets? The Value of Investment Resea` [library note; other file; primary-study; design words] at library/frontier-2020s/bradley-2024-wallstreetbets-research.md:78 (Key findings); shared: panel, comparison
    > Seeking Alpha comparison (Table 1 Panel C, p. 50; p. 12): 23,659 reports over the same window, 19,902 before and 3,757 after; 85% buys; 10.98 reports per contributor. This 23,659 is the comparison sample, not a Wallstreetbets count.
  - (1 more in the JSON)

### `ledger/claims/backfire-effect.md` (1)

- **A1042** line 23, under `Why this grade`; triggers: no meta-analysis, not known
  > No meta-analysis of backfire was opened, so the rate of backfire is not known to be zero.
  - 0.28 `ireland-2026-science-versus-scientists-trust (2026) Scientists held their ground, science ` [library note; other file; primary-study] at library/frontier-2020s/ireland-2026-science-versus-scientists-trust.md:190 (Replication and critique); shared: singl_item, singl, item
    > Each outcome is a single item.
  - 0.23 `westgate-2023-pandemic-boredom (2023) Pandemic boredom: Little evidence that lockdown-rela` [library note; other file; primary-study] at library/frontier-2020s/westgate-2023-pandemic-boredom.md:51 (Method); shared: singl_item, singl, item
    > Boredom was a single item on a 5-point scale (p. 12); the authors note that single items rule out tests of measurement invariance across countries (p. 31).
  - 0.33 `swire-thompson-2020-backfire-review (2020) Searching for the backfire effect: Measurement ` [library note; other file; file names it elsewhere; review; design words] at library/frontier-2020s/swire-thompson-2020-backfire-review.md:41 (Replication and critique); shared: backfir, item
    > Limit: a narrative review selects its studies by judgment, so it does not replace a meta-analysis. No meta-analysis of backfire was opened for this note. Two experiments with 388 and 532 participants and 21 misinformation items found no item that backfired ag…

### `ledger/claims/crowds-follow-shared-identity-and-norms.md` (2)

- **A1063** line 26, under `Why this grade`; triggers: no independent replication
  > One network, no independent replication, mixed outside tests.
  - 0.25 `passaro-2026-network-llm-tipping (2026) Network topology shapes consensus and vulnerabilit` [library note; other file; primary-study] at library/frontier-2020s/passaro-2026-network-llm-tipping.md:48 (Key findings); shared: mix, network
    > For most models, networked populations tipped more easily than fully mixed ones (abstract). Medians by model and network under random placement are in Table 4 (p. 11).
  - 0.23 `mehdizadeh-2026-llm-naming-topology (2026) Exploring the Topology and Memory of Consensus:` [library note; other file; primary-study] at library/frontier-2020s/mehdizadeh-2026-llm-naming-topology.md:51 (Replication and critique); shared: mix, network
    > An independent extension, not a direct re-run of [ashery-2025-llm-conventions]: different model, 16-agent networks rather than mixed populations, and no committed-minority test. Its introduction cites Ashery and colleagues as early evidence from well-mixed…
  - 0.21 `almaatouq-2020-adaptive-networks (2020) Adaptive social networks promote the wisdom of cro` [library note; other file; primary-study; design words] at library/frontier-2020s/almaatouq-2020-adaptive-networks.md:61 (Key findings); shared: mix, network
    > Experiment 2, feedback (Results, section "Individual and Collective Outcomes"; mixed models in SI Table S2, not opened):
  - (2 more in the JSON)
- **A1065** line 28, under `Why this grade`; triggers: no field study
  > No field study from outside the network measured identity before or during a crowd event.
  - 0.27 `roos-2024-narratives-economics (2024) Narratives in economics` [library note; other file; review; design words] at library/frontier-2020s/roos-2024-narratives-economics.md:38 (Key findings); shared: pool_effect, pool, survey, effect
    > The survey reports no pooled effect size. It is not a meta-analysis.
  - 0.26 `drury-2026-psychology-crowd-behavior (2026) The Psychology of Crowd Behavior` [library note; other file; review] at library/frontier-2020s/drury-2026-psychology-crowd-behavior.md:38 (Key findings); shared: pool_effect, pool, crowd, effect
    > The abstract reports no pooled effect sizes.
  - 0.24 `isenberg-1986-group-polarization-meta (1986) Group polarization: A critical review and met` [library note; other file; meta-analysis] at library/bench/isenberg-1986-group-polarization-meta.md:35 (Key findings); shared: pool_effect, pool, effect
    > The pooled effect sizes are not in the opened text, so none are recorded here.
  - (2 more in the JSON)

### `frontier/frontier-crowd-safety-and-dynamics.md` (1)

- **A0419** line 190, under `Suspected`; triggers: no real sensor data
  > It did not test oscillation onset, and it used no real sensor data.
  - 0.27 `doi:10.1016/j.ssci.2026.107537 (+1 more on the line)` [unlinked mention; other file; in HANDOFF; 2 mentions] at HANDOFF.md:209 (5. Open librarian requests > 5a. From the phase 5 frontier work); shared: oscill_onset, oscill, onset, warn
    > [hypothesis-oscillation-onset-warning] Look again for abstracts of doi 10.1016/j.ssci.2026.107537, 10.1016/j.ssci.2026.107438 and 10.1016/j.ssci.2026.107450 (publisher pages). OpenAlex and Crossref hold none for any of the three. (optional).
  - 0.23 `doi:10.23919/icact68090.2026.11431437, chang-2026 (+2 more on the line)` [unlinked mention; other file; in HANDOFF; recorded as: nearest finds; 8 mentions] at HANDOFF.md:207 (5. Open librarian requests > 5a. From the phase 5 frontier work); shared: oscill_onset, oscill, onset, warn
    > [hypothesis-oscillation-onset-warning] Source notes for Chang 2026 (doi 10.23919/icact68090.2026.11431437) and Chang, Jung and Park 2024 (doi 10.18517/ijaseit.14.1.19764). The oscillation file cites them as record-only nearest finds. (optional).
  - 0.21 `request:HANDOFF.md:425` [librarian request; other file] at HANDOFF.md:425 (5. Open librarian requests > 5b. From the case audits (205 requests across 40 cases)); shared: kim_itaewon, itaewon_ear, itaewon, warn_index, warn, ear_warn
    > Orchestrator: kim-2026-itaewon-early-warning-index is verified: true but still status draft and unreviewed. I re-opened its abstract on OpenAlex and every figure the case uses matches. It needs a skeptic review pass to reach status verified.
  - (2 more in the JSON)

### `map/3-emotion-identity/emotional-contagion/emotional-contagion-mimicry.md` (2)

- **A3396** line 29, under `Mechanism`; triggers: not been tested
  > This is the standard three-step chain: mimicry, feedback, convergence. [hatfield-1994-emotional-contagion] The whole chain has not been tested in a crowd.
  - 0.27 `hogg-2001-social-identity-leadership (2001) A Social Identity Theory of Leadership` [library note; other file; theory] at library/bench/hogg-2001-social-identity-leadership.md:35 (Key findings); shared: chain, step
    > The abstract sets out a chain of four steps.
  - 0.20 `hess-2013-emotional-mimicry-social-regulation (2013) Emotional Mimicry as Social Regulatio` [library note; other file; file names it elsewhere; theory; design words] at library/bench/hess-2013-emotional-mimicry-social-regulation.md:36 (Replication and critique); shared: mimicry, contagion, emotion
    > This is the leading critique of automatic mimicry as the base of contagion in [hatfield-1994-emotional-contagion]. It is a narrative review, so study selection was not systematic. A later meta-analysis, [holland-2021-facial-mimicry-meta], found only a wea…
  - 0.18 `holland-2021-facial-mimicry-meta (2021) Facial mimicry, empathy, and emotion recognition: ` [library note; other file; file names it elsewhere; meta-analysis] at library/frontier-2020s/holland-2021-facial-mimicry-meta.md:30 (Key findings); shared: mimicry, emotion
    > Mimicry and emotion recognition: no significant relationship.
  - (1 more in the JSON)
- **A3397** line 43, under `Evidence`; triggers: no verified study
  > No verified study in the library shows mimicry carrying emotion through a crowd.
  - 0.27 `kramer-2014-facebook-emotional-contagion (2014) Experimental evidence of massive-scale emo` [library note; other file; primary-study; design words] at library/bench/kramer-2014-facebook-emotional-contagion.md:28 (Thesis); shared: face, face_face, emotion, emotion_contagion, contagion, peopl
    > Emotion can pass between people through text in a feed, with no face-to-face contact and no nonverbal cues. The authors present this as experimental proof of emotional contagion at network scale.
  - 0.34 `parkinson-2011-interpersonal-emotion-transfer (2011) Interpersonal Emotion Transfer: Conta` [library note; other file; file names it elsewhere; review] at library/bench/parkinson-2011-interpersonal-emotion-transfer.md:30 (Key findings); shared: mimicry, transf, emotion, contagion
    > Transfer of emotion does not appear to depend directly on that mimicry.
  - 0.27 `hess-2013-emotional-mimicry-social-regulation (2013) Emotional Mimicry as Social Regulatio` [library note; other file; file names it elsewhere; theory; design words] at library/bench/hess-2013-emotional-mimicry-social-regulation.md:36 (Replication and critique); shared: mimicry, emotion, contagion
    > This is the leading critique of automatic mimicry as the base of contagion in [hatfield-1994-emotional-contagion]. It is a narrative review, so study selection was not systematic. A later meta-analysis, [holland-2021-facial-mimicry-meta], found only a wea…
  - (2 more in the JSON)

### `cases/markets/crypto-cycle-2021.md` (1)

- **A0193** line 138, under `Rival explanations`; triggers: untested
  > Verdict: untested.
  - 0.27 `briola-2023 (+1 more on the line)` [unlinked mention; other file; in HANDOFF; 6 mentions] at HANDOFF.md:255 (5. Open librarian requests > 5a. From the phase 5 frontier work); shared: terra_luna, luna, terra
    > (theorist, review.md fix) Optional: add a source note for Briola et al. (2023) on the Terra-Luna collapse, mentioned in liu-2026-terra-luna-run.
  - 0.23 `meyer-2004-protest-opportunities (2004) Protest and Political Opportunities` [library note; other file; review] at library/bench/meyer-2004-protest-opportunities.md:37 (Key findings); shared: riv_explan, explan, riv
    > Only a small number of studies had tested opportunity hypotheses against rival explanations.
  - 0.20 `hagger-2010-ego-depletion-meta-analysis (2010) Ego depletion and the strength model of sel` [library note; other file; meta-analysis] at library/bench/hagger-2010-ego-depletion-meta-analysis.md:39 (Key findings); shared: riv_explan, explan, riv
    > The authors note that motivation and fatigue remain rival explanations.
  - (2 more in the JSON)

### `cases/physical/mina-hajj-crush-2015.md` (3)

- **A0319** line 44, under `Who moved first`; triggers: not established
  > Which group, flow or decision came first inside the crowd is not established (searched: [saudi-moh-2015-mina-statements], pages of the minister's statement and the obituary notice, full text; [mehrvarz-2021-mina-trauma-management], abstract; [salamati-2016-mina-stampede-intervention], abstract; [vakili-2016-mina-news-discourse], abstract).
  - 0.24 `doi:10.22610/imbr.v15i3(i).3538` [unlinked mention; other file; design words; 3 mentions] at frontier/frontier-crowd-safety-and-dynamics.md:205 (Unknown); shared: insid_crowd, insid, crowd
    > No evaluation of public education on behaviour inside a crowd was found (searched: library notes; OpenAlex from 2023, 'crowd safety public education training effect' and 'crowd safety education intervention attendees behaviour experiment'; Crossref from 2023,…
  - 0.17 `drury-2018-emergency-identity (2018) The role of social identity processes in mass emergen` [library note; other file; review] at library/core-50/drury-2018-emergency-identity.md:31 (Key findings); shared: insid_crowd, insid, crowd
    > Shared identity also changes relations inside the crowd. People expect support, coordinate their behaviour and feel more able to act together.
  - 0.16 `mcclure-2017-tulipmania-timing (2017) Explaining the timing of tulipmania's boom and bust:` [library note; other file; primary-study] at library/bench/mcclure-2017-tulipmania-timing.md:35 (Key findings); shared: came_first, came, first
    > The collapse came in the first week of February 1637, the time of sprouting, when quantities and condition became visible.
- **A0321** line 54, under `Mechanisms that fired`; triggers: untested
  > So this stays untested.
  - 0.27 `house-of-commons-1980-bristol-disturbance (1980) Bristol (Disturbance): statement by the S` [library note; other file; report] at library/bench/house-of-commons-1980-bristol-disturbance.md:44 (Key findings); shared: minist_prom, minist, prom, stat
    > Members asked for a public inquiry. The minister promised only to consider it.
- **A0324** line 72, under `Rival explanations`; triggers: no data
  > No data in the sources read support or refute it (searched: [saudi-moh-2015-mina-statements], pages of the minister's statement and the obituary notice, full text; [mehrvarz-2021-mina-trauma-management], abstract; [salamati-2016-mina-stampede-intervention], abstract; [vakili-2016-mina-news-discourse], abstract).
  - 0.26 `meyer-2004-protest-opportunities (2004) Protest and Political Opportunities` [library note; other file; review] at library/bench/meyer-2004-protest-opportunities.md:37 (Key findings); shared: riv_explan, explan, riv
    > Only a small number of studies had tested opportunity hypotheses against rival explanations.
  - 0.23 `hagger-2010-ego-depletion-meta-analysis (2010) Ego depletion and the strength model of sel` [library note; other file; meta-analysis] at library/bench/hagger-2010-ego-depletion-meta-analysis.md:39 (Key findings); shared: riv_explan, explan, riv
    > The authors note that motivation and fatigue remain rival explanations.

### `map/4-collective-dynamics/simulation/voter-model.md` (1)

- **A3464** line 46, under `Evidence`; triggers: no individual-level test
  > No individual-level test of the copying rule is in the library.
  - 0.27 `toyokawa-2019-wisdom-madness-crowds (2019) Social learning strategies regulate the wisdom ` [library note; other file; primary-study] at library/bench/toyokawa-2019-wisdom-madness-crowds.md:30 (Thesis); shared: copy_rule, copy, rule
    > Whether a group ends up wise or herds into a bad choice depends on the copying rules its members use. Those rules shift with task difficulty and group size, so the outcome can be predicted.
  - 0.24 `richerson-2004-not-by-genes-alone (2004) Not By Genes Alone: How Culture Transformed Human` [library note; other file; book] at library/core-50/richerson-2004-not-by-genes-alone.md:37 (Key findings); shared: copy_rule, copy, rule
    > Only a Darwinian theory of cultural evolution can explain human adaptability and the scale of human cooperation (publisher description, read at https://api.openalex.org/works/doi:10.7208/chicago/9780226712130.001.0001). The copying rules themselves are in the…
  - 0.20 `holley-1975-voter-model (1975) Ergodic Theorems for Weakly Interacting Infinite Systems an` [library note; other file; file names it elsewhere; theory] at library/bench/holley-1975-voter-model.md:36 (Key findings); shared: vot_model, vot, model
    > For the voter model itself the authors report a complete account of the ergodic behaviour.

### `ledger/claims/influencers-start-cascades.md` (1)

- **A1103** line 34, under `Why this grade`; triggers: no replication
  > Not solid: no replication, meta-analysis or large preregistered study on either side.
  - 0.27 `cai-2009-observational-learning-restaurant (2009) Observational Learning: Evidence from a ` [library note; other file; primary-study; design words] at library/bench/cai-2009-observational-learning-restaurant.md:41 (Replication and critique); shared: random_field, random, field, show
    > Other randomized field studies agree on the direction: [muchnik-2013-social-influence-bias], [van-de-rijt-2014-success-breeds-success], [glenski-2017-rating-effects-reddit]. [tucker-2011-popularity-information-field] shows the gain is not uniform acro…
  - 0.19 `szaszi-2022-no-large-consistent-nudge-effects (2022) No reason to expect large and consist` [library note; other file; critique] at library/frontier-2020s/szaszi-2022-no-large-consistent-nudge-effects.md:34 (Key findings); shared: side, larg
    > Under severe bias, 95% of study effects would fall within about 1.00 either side of the 0.08 average. Heterogeneity is very large.
  - 0.19 `asimovic-2021-facebook-deactivation-bosnia (2021) Testing the effects of Facebook usage in` [library note; other file; primary-study; design words] at library/frontier-2020s/asimovic-2021-facebook-deactivation-bosnia.md:41 (Method); shared: random_field, random, field
    > Preregistered randomized field experiment, with the NYU Institutional Review Board protocol stated in the text.
  - (2 more in the JSON)

### `map/2-social-influence/group-decisions/groupthink.md` (1)

- **A3352** line 58, under `Evidence`; triggers: no supporting source
  > No supporting source is a replication, a meta-analysis or a preregistered study, and the one meta-analysis cuts against the named cause.
  - 0.27 `liang-2024-seoul-crowd-crush (2024) Unraveling the causes of the Seoul Halloween crowd-cru` [library note; other file; primary-study] at library/frontier-2020s/liang-2024-seoul-crowd-crush.md:59 (Replication and critique); shared: nam_caus, nam, caus
    > Callers asking for crowd control are also evidence of people judging the danger correctly, so the label is an interpretation. Two of the three named causes are density and flow geometry, which agrees with [helbing-2007-crowd-disasters] and [helbing-2012-lo…

### `cases/digital/facebook-emotional-contagion-2014.md` (1)

- **A0122** line 95, under `Lessons`; triggers: unreplicated
  > A single unreplicated experiment stays `contested`, however large its sample.
  - 0.26 `rennung-2016-synchrony-prosociality-meta (2016) Prosocial Consequences of Interpersonal Sy` [library note; other file; meta-analysis; design words] at library/bench/rennung-2016-synchrony-prosociality-meta.md:38 (Key findings); shared: singl_experi, singl, experi
    > The authors note that the single experiments were sometimes contradictory.
  - 0.17 `ranehill-2015-power-posing-robustness (2015) Assessing the Robustness of Power Posing: No ` [library note; other file; replication; design words] at library/bench/ranehill-2015-power-posing-robustness.md:30 (Thesis); shared: larg_sampl, sampl, larg, experi
    > A rerun of the power-pose experiment in a large sample found that posing did not change hormones or risk taking.
  - 0.16 `jouhki-2016-facebook-experiment-research-ethics (2016) Facebook's Emotional Contagion Expe` [library note; other file; file names it elsewhere; review; design words] at library/bench/jouhki-2016-facebook-experiment-research-ethics.md:1 (title); shared: contagion_experi, facebook_emotion, emotion_contagion, experi, contagion, emotion
    > Facebook's Emotional Contagion Experiment as a Challenge to Research Ethics. Jouhki, Jukka; Lauk, Epp; Penttinen, Maija; Sormanen, Niina

### `map/2-social-influence/persuasion/elaboration-likelihood-model.md` (1)

- **A3378** line 56, under `Best counter-evidence`; triggers: no large preregistered test
  > No large preregistered test of the interaction is in the library.
  - 0.26 `doi:10.1177/00223433231220269, lutscher-2024` [unlinked mention; other file; design words; 2 mentions] at map/1-foundations-history/mass-society-propaganda/ellul-total-propaganda.md:26 (frontmatter: review); shared: best_count, best, count
    > - "Best counter-evidence: \"not replicated\" corrected after finding the Lutscher and Donnay 2024 extension."
  - 0.24 `wang-2026-tiktok-ai-label-deepfakes (2026) Understanding the Impact of AI Label Disclosure` [library note; other file; primary-study] at library/frontier-2020s/wang-2026-tiktok-ai-label-deepfakes.md:41 (Method); shared: likelihood_model, elabor_likelihood, likelihood, elabor, count, model
    > Design from the abstract: an observational analysis of 787 TikTok videos posted by 30 creators between 12 November 2024 and 14 April 2025, framed by the Elaboration Likelihood Model. The abstract does not say how inauthenticity was measured, who applied the A…
  - 0.20 `drury-2000-new-social-identities (2000) Collective action and psychological change: The em` [library note; other file; primary-study] at library/bench/drury-2000-new-social-identities.md:36 (Key findings); shared: interaction, elabor, model
    > The authors read this as support for an elaborated social identity model in which crowd events are developing interactions between groups.
  - (2 more in the JSON)

### `map/1-foundations-history/classical-crowd-theory/le-bon-group-mind.md` (1)

- **A3294** line 47, under `Evidence`; triggers: no study tests
  > No study tests a group mind directly, because the claim was never made measurable.
  - 0.26 `waddington-2008-madness-mob (2008) The Madness of the Mob? Explaining the 'Irrationality' ` [library note; other file; critique] at library/bench/waddington-2008-madness-mob.md:28 (Thesis); shared: group_mind, mind, le_bon, bon, le, group
    > The group mind account of Tarde and Le Bon should not be revived. Even the most destructive and emotional crowd violence has a logic that guides it and limits it. A multi-level analysis explains riots better than suggestibility does.
  - 0.20 `bernays-1928-propaganda (1928) Propaganda` [library note; other file; book] at library/core-50/bernays-1928-propaganda.md:29 (Key findings); shared: group_mind, mind, le_bon, bon, le, group
    > He applies the method in turn to business, political leadership, women's activities, education, social service, and art and science. The famous line calls these specialists an "invisible government". He names Trotter, Le Bon and Lippmann as students of the gr…
  - 0.19 `freud-1921-group-psychology (1921) Group Psychology and the Analysis of the Ego` [library note; other file; book] at library/core-50/freud-1921-group-psychology.md:29 (Key findings); shared: suggestion, le_bon, bon, le, group
    > These are propositions, not results. Freud accepts Le Bon's description of the crowd but rejects suggestion as an explanation, because it explains nothing by itself. He replaces it with libidinal bonds.
  - (2 more in the JSON)

### `map/8-movements-physical-crowds/crowd-physics/crowd-crush.md` (1)

- **A3603** line 54, under `Evidence`; triggers: no meta-analysis
  > No meta-analysis or large preregistered study exists.
  - 0.26 `vilanova-2025-astroworld-blame (2025) Blaming Blackness: Travis Scott, the Astroworld conc` [library note; other file; critique] at library/frontier-2020s/vilanova-2025-astroworld-blame.md:68 (Key findings); shared: caus_death, death, caus
    > Per the abstract, overcrowding at the festival caused 10 deaths among its 50,000 attendees and thousands of injuries.
  - 0.21 `edelmann-2026-stadium-crushes (2026) Global spatiotemporal analysis identifies patterns of` [library note; other file; dataset] at library/frontier-2020s/edelmann-2026-stadium-crushes.md:78 (Method); shared: crowd_crush, death, crush, caus, crowd
    > Inclusion (PDF p. 4). Every crowd crush event in a sports facility with one or more deaths, leaving out events caused purely by fire or structural failure. Non-fatal events are out by design.
  - 0.20 `ssrn:5096194 (+1 more on the line)` [unlinked mention; other file; 2 mentions] at frontier/hypothesis-warning-to-stop-interval.md:215 (Searched); shared: crowd_crush, crush, crowd
    > Seen by title only: a 2025 SSRN paper on weather and crowd crushes (doi 10.2139/ssrn.5096194) and a 2025 AcciMap of Itaewon (doi 10.1016/j.ssci.2024.106741).
  - (2 more in the JSON)

### `map/8-movements-physical-crowds/mobilization/resource-mobilization.md` (1)

- **A3624** line 57, under `Evidence`; triggers: no replication
  > No replication, meta-analysis or preregistered test of the organizational claim is in the library.
  - 0.26 `snow-1986-frame-alignment (1986) Frame Alignment Processes, Micromobilization, and Movemen` [library note; other file; theory] at library/bench/snow-1986-frame-alignment.md:31 (Thesis); shared: organiz, resourc_mobil, resourc, mobil
    > People join and stay in a movement only when their own way of reading a situation lines up with the movement's reading. The authors call this frame alignment. It links the psychology of participants to the organizational focus of resource mobilization theory.
  - 0.33 `piven-1991-collective-protest (1991) Collective protest: A critique of resource mobilizati` [library note; other file; file names it elsewhere; critique] at library/bench/piven-1991-collective-protest.md:38 (Key findings); shared: resourc_mobil, resourc, mobil
    > No numbers: this is an argument, not a study.
  - 0.27 `mccarthy-1977-resource-mobilization (1977) Resource Mobilization and Social Movements: A P` [library note; other file; file names it elsewhere; theory] at library/bench/mccarthy-1977-resource-mobilization.md:1 (title); shared: resourc_mobil, resourc, mobil
    > Resource Mobilization and Social Movements: A Partial Theory. McCarthy, John D.; Zald, Mayer N.
  - (2 more in the JSON)

### `cases/markets/gamestop-2021.md` (1)

- **A0203** line 104, under `Mechanisms that fired`; triggers: untested
  > The three sources read, two by abstract and Desiderio also by its Results, do not measure the committed share, so the tipping reading stays untested (searched: [lucchini-2022-reddit-committed-minorities], abstract; [mancini-2022-gamestop-consensus], abstract; [desiderio-2025-gamestop-collective-action], abstract and Results pp. 3-4 as recorded in the note).
  - 0.26 `centola-2018-tipping-points (2018) Experimental evidence for tipping points in social conv` [library note; other file; primary-study; design words] at library/bench/centola-2018-tipping-points.md:81 (Method); shared: commit_shar, commit, tip, shar
    > Committed shares across the 10 groups lay between 15% and 35% (p. 4). The study ran as five trials. Each trial paired two groups of the same size, one with a committed share below 25% and one with a share from 25% to 31% (p. 5; supplement, p. 12).

### `ledger/claims/lasting-isolation-residue.md` (1)

- **A1109** line 71, under `Why this grade`; triggers: none measures
  > None measures social behaviour, such as time spent with others, after restrictions ended or by birth cohort (searched: same six notes).
  - 0.26 `doi:10.1016/j.epidem.2024.100778, jarvis-2024` [unlinked mention; other file; in HANDOFF; recorded as: outside find; 8 mentions] at frontier/review.md:262 (frontmatter: recheck_r5); shared: restriction_end, soci_behaviour, restriction, end, behaviour, contact
    > - "Section 1 Unknown, lasting mark: 'no source in it measures social behaviour itself' narrowed to contact after restrictions ended; the CoMix contact survey (Jarvis and colleagues 2024) named as a second outside find, not cited as support; searched record ex…
  - 0.19 `jack-2023-tic-incidence-covid (2023) Impact of the COVID-19 pandemic on incidence of tics ` [library note; other file; primary-study] at library/frontier-2020s/jack-2023-tic-incidence-covid.md:113 (Key findings); shared: restriction_end, restriction, cohort, end, rate, pandemic
    > When restrictions ended. The Introduction says lockdown restrictions began in March 2020 and, with periodic relaxations, stayed in force until April 2021, and that schools were closed from March to May 2020. On those dates the decline after the peak runs thro…
  - 0.41 `sun-2023-mental-health-134-cohorts (2023) Comparison of mental health symptoms before and ` [library note; other file; file names it elsewhere; meta-analysis] at library/frontier-2020s/sun-2023-mental-health-134-cohorts.md:67 (Replication and critique); shared: soci_behaviour, time_spent, spent, cohort, symptom, oth
    > The outcomes are symptoms, not social behaviour such as time spent with others.

### `frontier/frontier-pandemic-collective-behaviour.md` (1)

- **A0508** line 254, under `Shown`; triggers: no source
  > The teams agree, but no source here is a replication, a meta-analysis or a large preregistered study.
  - 0.26 `da-costa-2023-collective-behavior-review (2023) Social movements and collective behavior: ` [library note; other file; review] at library/frontier-2020s/da-costa-2023-collective-behavior-review.md:40 (Key findings); shared: collectiv_behaviour, collectiv, behaviour
    > The authors note a lack of systematic studies of collective behaviour itself.
  - 0.25 `lorenz-spreen-2019-accelerating-attention (2019) Accelerating dynamics of collective atten` [library note; other file; primary-study] at library/bench/lorenz-spreen-2019-accelerating-attention.md:42 (Replication and critique); shared: team, collectiv
    > One team, one paper.
  - 0.22 `wood-2019-elusive-backfire-effect (2019) The Elusive Backfire Effect: Mass Attitudes' Stea` [library note; other file; primary-study; design words] at library/bench/wood-2019-elusive-backfire-effect.md:39 (Replication and critique); shared: agre, team, larg
    > The result agrees with [guess-2020-counter-attitudinal-backlash], an independent team that found no backlash in three large survey experiments. The author of the original finding accepted the newer evidence in [nyhan-2021-backfire-durability]. The origina…
  - (2 more in the JSON)

### `frontier/frontier-collective-intelligence-and-forecasting.md` (1)

- **A0406** line 182, under `Shown`; triggers: no second independent source
  > Grade by the ledger rule: contested, since one meta-analysis is one source and no second independent source has a note.
  - 0.25 `doi:10.23919/jsc.2026.0005, isch-2026 (+4 more on the line)` [unlinked mention; other file; in HANDOFF; recorded as: not cited as support; 9 mentions] at HANDOFF.md:202 (5. Open librarian requests > 5a. From the phase 5 frontier work); shared: intelligenc_forecast, collectiv_intelligenc, intelligenc, forecast, collectiv
    > [frontier-collective-intelligence-and-forecasting] Optional source notes for finds stated in the frontier files without notes: Isch and Centola 2026 (doi 10.23919/jsc.2026.0005), Abels and Lenaerts 2025 (doi 10.24963/ijcai.2025/37), Berger, Analytis and Satop…
  - 0.22 `registry:osf.io/p5byq (+1 more on the line)` [unlinked mention; other file; in HANDOFF; 2 mentions] at HANDOFF.md:203 (5. Open librarian requests > 5a. From the phase 5 frontier work); shared: intelligenc_forecast, collectiv_intelligenc, intelligenc, forecast, collectiv
    > [frontier-collective-intelligence-and-forecasting] Check the OSF data (osf.io/p5byq) for stein-2023, for the two p. 5 cells that do not reconcile with their ATEs (conservative-first true items; liberal-first false items). (optional). Why: Until checked, those…

### `map/5-judgment-uncertainty/forecasting-mimesis/mimetic-desire.md` (2)

- **A3488** line 47, under `Evidence`; triggers: no independent direct replication
  > The same lab found it again; no independent direct replication was found.
  - 0.25 `banerjee-1992-herd-behavior (1992) A Simple Model of Herd Behavior` [library note; other file; theory] at library/bench/banerjee-1992-herd-behavior.md:31 (Key findings); shared: sampl_effect, effect_size, sampl, size, effect
    > The paper is purely theoretical. It reports no sample and no effect size.
  - 0.17 `andre-2026-narratives-macroeconomy (2026) Narratives about the Macroeconomy` [library note; other file; primary-study] at library/frontier-2020s/andre-2026-narratives-macroeconomy.md:38 (Key findings); shared: effect_size, size, effect
    > Effect sizes were not read on an opened page.
  - 0.17 `shleifer-1997-limits-of-arbitrage (1997) The Limits of Arbitrage` [library note; other file; theory] at library/bench/shleifer-1997-limits-of-arbitrage.md:39 (Key findings); shared: effect_size, size, effect
    > It is a model. The paper reports no effect sizes.
  - (2 more in the JSON)
- **A3490** line 67, under `Real example`; triggers: unknown
  > The same unknown songs were offered in separate online worlds.
  - 0.25 `fox-2021-academic-literature-market (2021) An experimental study of the generation of ineq` [library note; other file; primary-study] at library/frontier-2020s/fox-2021-academic-literature-market.md:32 (Thesis); shared: less_predict, download_count, music_lab, download, music, lab
    > Showing download counts makes article downloads more unequal and the winners less predictable, as in the Music Lab.
  - 0.17 `salganik-2008-leading-herd-astray (2008) Leading the Herd Astray: An Experimental Study of` [library note; other file; primary-study; design words] at library/bench/salganik-2008-leading-herd-astray.md:26 (Method); shared: song, download_count, music_lab, download, music, lab
    > A web experiment in the Music Lab series. The sample was 12,207 people, who could play and download tracks by bands they did not know. The experimenters inverted the displayed download counts, so the least popular songs looked the most popular, and tracked wh…
  - 0.17 `krumme-2012-quantifying-social-influence (2012) Quantifying Social Influence in an Online ` [library note; other file; primary-study; design words] at library/bench/krumme-2012-quantifying-social-influence.md:31 (Method); shared: song, music_lab, download, music, onlin, lab
    > A reanalysis of the Music Lab experimental data, about 14,000 users, with a simple two-step model: first the decision to sample a song, then the decision to download it.

### `map/7-media-digital-crowds/misinformation/debunking.md` (1)

- **A3575** line 100, under `Best counter-evidence`; triggers: no meta-analysis, not known
  > No meta-analysis of backfire was opened, so the rate is not known to be zero.
  - 0.25 `lewandowsky-2019-science-by-social-media (2019) Science by social media: Attitudes towards` [library note; other file; primary-study] at library/bench/lewandowsky-2019-science-by-social-media.md:110 (Replication and critique); shared: design_read, design, read
    > Limits that follow from the design, read in the full text:
  - 0.22 `huang-2018-hard-propaganda (2018) The Pathology of Hard Propaganda` [library note; other file; primary-study] at library/bench/huang-2018-hard-propaganda.md:49 (Replication and critique); shared: backfir, correction
    > The backfire here concerns regime approval. It is separate from the dead claim that factual corrections backfire; see [nyhan-2021-backfire-durability].
  - 0.22 `doi:10.1177/00223433231220269, lutscher-2024` [unlinked mention; other file; design words; 2 mentions] at map/1-foundations-history/mass-society-propaganda/ellul-total-propaganda.md:26 (frontmatter: review); shared: best_count, best, count
    > - "Best counter-evidence: \"not replicated\" corrected after finding the Lutscher and Donnay 2024 extension."
  - (2 more in the JSON)

### `cases/digital/covid-infodemic-2020.md` (1)

- **A0109** line 81, under `Rival explanations`; triggers: not tested
  > Not tested in the sources read (searched: [islam-2020-covid-infodemic-public-health], sections Introduction to Discussion (full text); [cinelli-2020-covid-infodemic], abstract; [altay-2022-quantifying-infodemic], abstract; [simon-2021-autopsy-of-a-metaphor], abstract; [altay-2023-misinformation-on-misinformation], abstract).
  - 0.25 `meyer-2004-protest-opportunities (2004) Protest and Political Opportunities` [library note; other file; review] at library/bench/meyer-2004-protest-opportunities.md:37 (Key findings); shared: riv_explan, explan, riv
    > Only a small number of studies had tested opportunity hypotheses against rival explanations.
  - 0.22 `hagger-2010-ego-depletion-meta-analysis (2010) Ego depletion and the strength model of sel` [library note; other file; meta-analysis] at library/bench/hagger-2010-ego-depletion-meta-analysis.md:39 (Key findings); shared: riv_explan, explan, riv
    > The authors note that motivation and fatigue remain rival explanations.

### `map/2-social-influence/norms/pluralistic-ignorance.md` (1)

- **A3362** line 60, under `Best counter-evidence`; triggers: no independent replication
  > The Saudi result is one study with no independent replication in a new sample.
  - 0.25 `leong-2025-sentiment-replication (2025) Re-examining investor sentiment and stock returns:` [library note; other file; replication] at library/frontier-2020s/leong-2025-sentiment-replication.md:35 (Key findings); shared: new_sampl, sampl, new
    > It is also significant in the new sample, 2002 to 2023.
  - 0.18 `van-de-rijt-2014-success-breeds-success (2014) Field experiments of success-breeds-success` [library note; other file; primary-study] at library/bench/van-de-rijt-2014-success-breeds-success.md:26 (Method); shared: untr_control, untr, sampl, control
    > Their later success was compared with untreated controls. The significance statement in the Crossref record is the source; it does not name the platforms or give sample sizes.
  - 0.17 `doi:10.48152/ssrp-1wa4-dk30` [unlinked mention; other file; design words] at library/frontier-2020s/bursztyn-2020-misperceived-norms.md:41 (Replication and critique); shared: new_sampl, sampl, new
    > Crossref holds a 2024 record on the Social Science Reproduction Platform titled as a reproduction of this paper (DOI 10.48152/ssrp-1wa4-dk30); only the record was opened, so its result is not verified. I found no independent replication in a new sample.
  - (2 more in the JSON)

### `ledger/claims/social-influence-makes-hits-unpredictable.md` (1)

- **A1163** line 18, under `Why this grade`; triggers: not yet replicated
  > The unpredictability half is not yet replicated at scale for cultural products.
  - 0.25 `candia-2019-decay-collective-memory (2019) The universal decay of collective memory and at` [library note; other file; primary-study] at library/bench/candia-2019-decay-collective-memory.md:23 (Thesis); shared: cultur_product, product, cultur
    > Attention to cultural products fades in two stages. First it lives in talk between people, which the authors call communicative memory. Then it survives only in records, which they call cultural memory.
  - 0.19 `van-den-bulte-2004-contagion-income-heterogeneity (2004) Social Contagion and Income Heter` [library note; other file; meta-analysis] at library/bench/van-den-bulte-2004-contagion-income-heterogeneity.md:35 (Key findings); shared: product, cultur
    > Culture effects appear only for products without competing standards.
  - 0.18 `henrich-2016-secret-of-our-success (2016) The Secret of Our Success: How Culture Is Drivin` [library note; other file; book] at library/core-50/henrich-2016-secret-of-our-success.md:30 (Key findings); shared: cultur_product, product, cultur
    > Early cultural products such as fire, cooking, water containers, plant knowledge and projectile weapons changed selection pressures and drove brain growth and changes in anatomy.
  - (2 more in the JSON)

### `ledger/claims/indiscriminate-policing-escalates-crowd-conflict.md` (1)

- **A1101** line 30, under `Why this grade`; triggers: no study
  > Why not dead: no study found shows the opposite, and an independent book supports the interaction step.
  - 0.25 `yu-2024-partisanship-social-media (2024) Partisanship on Social Media: In-Party Love Among` [library note; other file; large-preregistered; design words] at library/frontier-2020s/yu-2024-partisanship-social-media.md:61 (Replication and critique); shared: show_opposit, opposit, show
    > The registered hypothesis on supply, H1, predicted that politicians would post more attacks on the other party than praise of their own (p. 805); the data showed the opposite and the paper rejects H1 (p. 813). The authors say departures from the registration…

### `map/8-movements-physical-crowds/ritual-crowds/pilgrimage-crowds.md` (1)

- **A3636** line 60, under `Best counter-evidence`; triggers: no second lottery study
  > No second lottery study exists.
  - 0.25 `doi:10.1177/00223433231220269, lutscher-2024` [unlinked mention; other file; design words; 2 mentions] at map/1-foundations-history/mass-society-propaganda/ellul-total-propaganda.md:26 (frontmatter: review); shared: best_count, best, count
    > - "Best counter-evidence: \"not replicated\" corrected after finding the Lutscher and Donnay 2024 extension."
  - 0.18 `doi:10.1002/ejsp.2420250402, martin-1995` [unlinked mention; other file; 4 mentions] at map/2-social-influence/minority-influence/minority-influence-and-conversion.md:21 (frontmatter: review); shared: best_count, best, count
    > - "Best counter-evidence: the afterimage sentence said the outcome was unverified; replaced with the outcome read in the opened abstract of Martin 1995 (doi 10.1002/ejsp.2420250402), now recorded in the moscovici-1969 note"
  - 0.17 `sias-2016` [unlinked mention; other file; 3 mentions] at map/6-markets/microstructure/positioning-and-crowding.md:24 (frontmatter: review); shared: best_count, best, count
    > - "added Sias, Turtle and Zykaj 2016 to Best counter-evidence: hedge fund portfolios largely independent, no reversal under stress"
  - (2 more in the JSON)

### `cases/movements/hong-kong-protests-2019.md` (1)

- **A0266** line 124, under `Sources`; triggers: no data
  > [bennett-2012-connective-action]: theory of organizing by sharing; no data.
  - 0.24 `mcpherson-2001-birds-of-a-feather (2001) Birds of a Feather: Homophily in Social Networks` [library note; other file; review] at library/bench/mcpherson-2001-birds-of-a-feather.md:36 (Key findings); shared: organ_shar, organ, shar
    > Much similarity comes from context: neighbourhood, family, organizations and shared positions put similar people together.
  - 0.19 `grechanaya-2026-belarus-telegram-leaders (2026) Social media and protests dynamic in autoc` [library note; other file; primary-study] at library/frontier-2020s/grechanaya-2026-belarus-telegram-leaders.md:45 (Replication and critique); shared: kong, hong_kong, hong, protest
    > It contrasts with the leaderless reading of Hong Kong Telegram data in [urman-2021-telegram-hong-kong], in a different regime and wave.
  - 0.28 `urman-2021-telegram-hong-kong (2021) Analyzing protest mobilization on Telegram: The case ` [library note; other file; file names it elsewhere; primary-study] at library/frontier-2020s/urman-2021-telegram-hong-kong.md:29 (Thesis); shared: kong_protest, kong, hong_kong, hong, protest
    > Telegram was a working tool of the 2019 Hong Kong protests. Its channel network spread protest information efficiently and had no fixed centre.
  - (2 more in the JSON)

### `map/6-markets/mania-anatomy/narrative-economics.md` (1)

- **A3522** line 52, under `Evidence`; triggers: untested
  > The strong claim, that stories spread like epidemics and cause price moves, is untested.
  - 0.24 `bonnasse-gahot-2018-french-riots-contagion (2018) Epidemiological modelling of the 2005 Fr` [library note; other file; primary-study] at library/bench/bonnasse-gahot-2018-french-riots-contagion.md:41 (Thesis); shared: like_epidemic, spread_like, epidemic, spread, like
    > The 2005 French riots spread like an epidemic. A contagion model with few parameters and one measure of neighbourhood deprivation reproduces where and when rioting occurred.
  - 0.16 `kogan-2024-cryptos-different (2024) Are cryptos different? Evidence from retail trading` [library note; other file; primary-study] at library/frontier-2020s/kogan-2024-cryptos-different.md:40 (Thesis); shared: pric_move, move, pric
    > The same retail traders behave in opposite ways across assets. They lean against price moves in stocks and gold, and chase price moves in cryptocurrencies.
  - 0.67 `bybee-2023-narrative-asset-pricing (2023) Narrative Asset Pricing: Interpretable Systemati` [library note; other file; file names it elsewhere; primary-study] at library/frontier-2020s/bybee-2023-narrative-asset-pricing.md:43 (Replication and critique); shared: epidemic_caus, caus_pric, like_epidemic, story_spread, spread_like, pric_move
    > The result is about priced risk. It does not show that stories spread like epidemics or cause price moves, which is the claim in [shiller-2019-narrative-economics]. News may simply report risks that investors already price.
  - (1 more in the JSON)

### `frontier/hypothesis-police-force-next-week-turnout.md` (1)

- **A0769** line 140, under `Proposed test`; triggers: no test
  > If (a), (b), (c) or (d) fails, no test has been run and the grade stays `hypothesis`.
  - 0.24 `ernst-2022-loneliness-meta-analysis (2022) Loneliness before and during the COVID-19 pande` [library note; other file; meta-analysis] at library/frontier-2020s/ernst-2022-loneliness-meta-analysis.md:37 (Key findings); shared: mean_differenc, standard_mean, standard, differenc, mean
    > Loneliness scores rose: 19 studies, standardized mean difference 0.27, 95% interval 0.14 to 0.40.
  - 0.21 `sun-2023-mental-health-134-cohorts (2023) Comparison of mental health symptoms before and ` [library note; other file; meta-analysis] at library/frontier-2020s/sun-2023-mental-health-134-cohorts.md:55 (Key findings); shared: mean_differenc, standard_mean, standard, popul, differenc, mean
    > General population, general mental health: standardized mean difference 0.11, 95% interval -0.00 to 0.22. No clear change.
  - 0.18 `foxcroft-2015-social-norms-alcohol (2015) Social norms information for alcohol misuse in u` [library note; other file; meta-analysis] at library/bench/foxcroft-2015-social-norms-alcohol.md:35 (Key findings); shared: mean_differenc, standard_mean, standard, differenc, mean
    > Binge drinking: standardised mean difference (SMD) -0.06, about 2.7% fewer binge drinkers.
  - (2 more in the JSON)

### `map/3-emotion-identity/identity/shared-fate.md` (1)

- **A3409** line 53, under `Evidence`; triggers: no meta-analysis
  > The chain from threat to common fate to identity to help rests on one research group, with no meta-analysis, replication or large preregistered study.
  - 0.24 `drury-2015-chile-earthquake (2015) Emergent social identity and observing social support p` [library note; other file; primary-study] at library/bench/drury-2015-chile-earthquake.md:37 (Key findings); shared: fate, common_fate, common, ident
    > Exposure predicted identification through a sense of common fate.
  - 0.20 `bree-2013-lppl-testing (2013) Testing for financial crashes using the Log Periodic Power L` [library note; other file; critique] at library/bench/bree-2013-lppl-testing.md:45 (Replication and critique); shared: research_group, research, group
    > It is an out-of-group test of the method in [sornette-2003-stock-markets-crash], whose supporting papers come from one research group.
  - 0.32 `drury-2018-emergency-identity (2018) The role of social identity processes in mass emergen` [library note; other file; file names it elsewhere; review] at library/core-50/drury-2018-emergency-identity.md:23 (Thesis); shared: fate, common_fate, threat, common, ident, shar
    > A threat that hits everyone creates a sense of common fate. Common fate produces a new shared identity among survivors. Shared identity motivates support for strangers.
  - (2 more in the JSON)

### `ledger/claims/forecasting-accuracy-differences-persist.md` (1)

- **A1082** line 23, under `Why this grade`; triggers: no significance test
  > The replication is small, not preregistered, and reports no significance test of persistence.
  - 0.24 `mellers-2014-forecasting-tournament (2014) Psychological Strategies for Winning a Geopolit` [library note; other file; primary-study] at library/bench/mellers-2014-forecasting-tournament.md:71 (Key findings); shared: best_forecast, tourna, best, forecast
    > Combined with statistical aggregation, these methods gave the best forecasts in both years.
  - 0.20 `tetlock-2015-superforecasting (2015) Superforecasting: The Art and Science of Prediction` [library note; other file; book] at library/core-50/tetlock-2015-superforecasting.md:40 (Key findings); shared: elit_team, elit, forecast, team
    > Tracking meant placing the top 2% of year-one forecasters into elite teams.
  - 0.25 `mellers-2015-superforecasters (2015) Identifying and Cultivating Superforecasters as a Met` [library note; other file; file names it elsewhere; primary-study] at library/bench/mellers-2015-superforecasters.md:46 (Replication and critique); shared: elit_team, persistenc, project, elit, person, team
    > Same project and data as [mellers-2014-forecasting-tournament] and [tetlock-2015-superforecasting], so it adds no independent confirmation. Selection and elite teaming are confounded: persistence may reflect the team setting as well as the person. [hauen…
  - (1 more in the JSON)

### `cases/physical/love-parade-2010.md` (1)

- **A0316** line 72, under `Mechanisms that fired`; triggers: no source
  > No source read measured visitors' identification or sense of safety on the day (searched: [sieben-2023-love-parade-eyewitnesses], abstract; [gerlach-2021-loveparade-ursachen], pp. 13, 28, 116-118; [helbing-2012-love-parade], abstract).
  - 0.24 `alnabulsi-2014-hajj-density-safety (2014) Social identification moderates the effect of cr` [library note; other file; primary-study] at library/bench/alnabulsi-2014-hajj-density-safety.md:41 (Replication and critique); shared: safety_physic, physic_safety, safety, identific, physic, crush
    > The outcome is reported safety, not physical safety. [helbing-2007-crowd-disasters] shows that at the same pilgrimage, extreme density produced a fatal crush through physics alone. Feeling safe in a dense crowd could delay the response to real danger; the p…
  - 0.17 `de-almeida-2019-human-stampedes (2019) Human Stampedes: An Updated Review of Current Liter` [library note; other file; file names it elsewhere; review] at library/bench/de-almeida-2019-human-stampedes.md:30 (Key findings); shared: parad, love_parad, love
    > Most studied events: Love Parade 2010 (6 publications) and Hillsborough 1989 (4).

### `ledger/claims/short-form-video-shortens-attention.md` (1)

- **A1158** line 27, under `Why this grade`; triggers: untested
  > Here the association is supported and the causal, lasting claim is simply untested.
  - 0.24 `dim-2025-social-media-analysts-skill (2025) Social Media Analysts' Skill: Evidence from Te` [library note; other file; primary-study] at library/frontier-2020s/dim-2025-social-media-analysts-skill.md:128 (Key findings); shared: associ_caus, last, associ, caus
    > **What tenure measures** (Table A1, p. 3112; Table A2, p. 3113). Years between an author's first and last article on the site: mean 2.811, median 1.956. It is an activity span over the whole sample, not a join date, split at the median one trait at a time; an…
  - 0.24 `flaxman-2016-filter-bubbles (2016) Filter Bubbles, Echo Chambers, and Online News Consumpt` [library note; other file; primary-study] at library/bench/flaxman-2016-filter-bubbles.md:52 (Replication and critique); shared: associ_caus, associ, caus
    > The sample is regular online news readers, not all internet users. The associations are not causal. A later independent browsing study, [guess-2021-online-media-diets], found the same moderate diets.
  - 0.19 `da-silva-2023-significance-quest-meta (2023) Significance Quest: A Meta-Analysis on the As` [library note; other file; meta-analysis] at library/frontier-2020s/da-silva-2023-significance-quest-meta.md:51 (Key findings); shared: associ, need, low
    > Need for significance: low association.

### `map/8-movements-physical-crowds/mobilization/political-opportunity.md` (1)

- **A3620** line 55, under `Evidence`; triggers: no replication
  > No replication, meta-analysis or preregistered study is in the library.
  - 0.24 `cheng-2022-total-mobilization-from-below (2022) Total Mobilization from Below: Hong Kong's` [library note; other file; primary-study] at library/frontier-2020s/cheng-2022-total-mobilization-from-below.md:48 (Key findings); shared: politic_opportun, opportun, politic
    > The movement lacked visible political opportunities and organizational resources, yet turnout was massive. The authors analyse threat and emotion as the drivers. The abstract does not rank the factors.
  - 0.21 `benford-2000-framing-processes (2000) Framing Processes and Social Movements: An Overview ` [library note; other file; review] at library/bench/benford-2000-framing-processes.md:29 (Thesis); shared: politic_opportun, opportun, politic
    > Framing now stands beside resource mobilization and political opportunity as one of the three central processes used to explain how social movements form and develop. The review takes stock of what the framing literature can and cannot explain.
  - 0.59 `meyer-2004-protest-opportunities (2004) Protest and Political Opportunities` [library note; other file; file names it elsewhere; review] at library/bench/meyer-2004-protest-opportunities.md:40 (Key findings); shared: politic_opportun, opportun, politic
    > No numbers in the abstract.
  - (1 more in the JSON)

### `ledger/claims/us-elite-outparty-posts-draw-more-engagement.md` (1)

- **A1205** line 91, under `Why this grade`; triggers: no source
  > No source separates user choice from what the feed shows.
  - 0.24 `levy-2021-social-media-news-polarization (2021) Social Media, News Consumption, and Polari` [library note; other file; primary-study] at library/frontier-2020s/levy-2021-social-media-news-polarization.md:38 (Thesis); shared: feed_show, feed, show, rank, user
    > What the feed shows changes which news people read and how they feel about the other party. Facebook's ranking shows less counter-attitudinal news than users signed up for.
  - 0.21 `drolsbach-2023-community-fact-checked (2023) Diffusion of Community Fact-Checked Misinform` [library note; other file; primary-study] at library/frontier-2020s/drolsbach-2023-community-fact-checked.md:45 (Method); shared: separ_user, separ, user
    > A separate user study assessed how reliable people found the community fact-checks. The number of posts is not in the abstract.
  - 0.20 `caffier-2026-llm-donation-appeals (2026) Prosocial Persuasion at Scale? Large Language Mod` [library note; other file; primary-study] at library/frontier-2020s/caffier-2026-llm-donation-appeals.md:64 (Replication and critique); shared: feed_show, feed, show
    > All six posts appeared on one page, inviting side-by-side comparison; a feed shows appeals one at a time among other content (p. 30).
  - (2 more in the JSON)

### `ledger/claims/spiral-of-silence.md` (1)

- **A1170** line 19, under `Why this grade`; triggers: not tested
  > That note records the theory's claims, not tested results.
  - 0.24 `kuligowski-2011-wtc-pre-evacuation (2011) Terror Defeated: Occupant Sensemaking, Decision-` [library note; other file; primary-study] at library/bench/kuligowski-2011-wtc-pre-evacuation.md:34 (Method); shared: theory_come, theory, come
    > The focus is the pre-evacuation period. Theory comes from collective behaviour and sensemaking research, protective action models from disaster research, and work on satisficing under uncertainty.

### `map/2-social-influence/minority-influence/committed-minorities.md` (1)

- **A3356** line 117, under `How to use it`; triggers: no source
  > No source in the library tests this in markets.
  - 0.24 `request:HANDOFF.md:257` [librarian request; other file] at HANDOFF.md:257 (5. Open librarian requests > 5a. From the phase 5 frontier work); shared: convention, commit_minor, commit, tip, threshold, minor
    > (librarian countersign) Optional: committed-minorities-flip-conventions claim could name the 35% tipping threshold from Andreoni's Results at its next edit.
  - 0.22 `state-2015-equal-sign (2015) The Diffusion of Support in an Online Social Movement: Eviden` [library note; other file; primary-study] at library/bench/state-2015-equal-sign.md:32 (Key findings); shared: give_threshold, threshold, give
    > The abstract gives no threshold values.
  - 0.25 `centola-2018-tipping-points (2018) Experimental evidence for tipping points in social conv` [library note; other file; file names it elsewhere; primary-study] at library/bench/centola-2018-tipping-points.md:74 (Thesis); shared: convention, commit_minor, commit, tip, minor
    > An established convention can be overturned by a committed minority once that minority passes a critical size. Below it, the minority fails; above it, the group tips.
  - (1 more in the JSON)

### `frontier/hypothesis-blind-first-forecast-gain.md` (1)

- **A0575** line 126, under `What is already tested`; triggers: no randomized blind-first test
  > No randomized blind-first test on an open forecasting platform outside earnings was found (searched: see the Searched section).
  - 0.24 `karger-2025-forecastbench (2025) ForecastBench: A Dynamic Benchmark of AI Forecasting Capa` [library note; other file; dataset] at library/frontier-2020s/karger-2025-forecastbench.md:84 (Method); shared: forecast_platform, forecast, platform
    > Questions come from prediction markets and forecasting platforms and from data series. A data-series question is asked at eight horizons, from 7 days to 10 years.
  - 0.21 `welch-2000-herding-security-analysts (2000) Herding among security analysts` [library note; other file; primary-study] at library/bench/welch-2000-herding-security-analysts.md:46 (Replication and critique); shared: earn, forecast, consensus
    > For earnings forecasts the picture differs: [bernhardt-2006-who-herds] and [chen-2006-analysts-weighting] report analysts leaning away from consensus.
  - 0.21 `hong-2000-analysts-career-concerns (2000) Security Analysts' Career Concerns and Herding o` [library note; other file; primary-study] at library/bench/hong-2000-analysts-career-concerns.md:35 (Key findings); shared: earn, forecast, consensus
    > Older analysts' forecasts deviate more from the consensus than younger analysts' forecasts.
  - (2 more in the JSON)

## 5b. Exams, mind, methods, forecasts, library (68)

Second pass. Most of these restate a card, claim or case: fix the twin first, then carry the fix here.

### `mind/playbooks/explain-a-market-move.md` (1)

- **A3685** line 66, under `Worked example`; triggers: not established
  > The mechanical share is plausible; its size is not established.
  - 0.47 `allen-2021-volkswagen-short-squeeze (2021) Market efficiency and limits to arbitrage: Evid` [library note; other file; primary-study] at library/frontier-2020s/allen-2021-volkswagen-short-squeeze.md:45 (Replication and critique); shared: hardest_borrow, recall_driven, driven_squeez, hardest, base_rate, borrow
    > [schultz-2024-short-squeezes] gives the base rate for recall-driven squeezes: very low for most stocks, material for the hardest to borrow.
  - 0.37 `schultz-2024-short-squeezes (2024) Short Squeezes and Their Consequences` [library note; other file; primary-study] at library/frontier-2020s/schultz-2024-short-squeezes.md:36 (Key findings); shared: hardest_borrow, borrow_stock, hardest, borrow, squeez, stock
    > For the hardest-to-borrow stocks squeezes are not rare.
  - (1 more in the JSON)

### `exams/exam-predict-and-forecast.md` (4)

- **A0391** line 169, under `Questions > Q53`; triggers: no source
  > Start from the base rate, not the famous case. [short-squeezes] (`contested`) says the one base-rate study in the library finds recall-driven squeezes very unlikely outside the hardest-to-borrow stocks, and that short interest alone says little. [gamestop-2021] agrees: most stocks are almost never squeezed, and short interest alone did not pick the crowd's targets, and no source gives a rule that picks the stock…
  - 0.46 `allen-2021-volkswagen-short-squeeze (2021) Market efficiency and limits to arbitrage: Evid` [library note; other file; primary-study] at library/frontier-2020s/allen-2021-volkswagen-short-squeeze.md:45 (Replication and critique); shared: hardest_borrow, recall_driven, driven_squeez, base_rate, hardest, squeez
    > [schultz-2024-short-squeezes] gives the base rate for recall-driven squeezes: very low for most stocks, material for the hardest to borrow.
  - 0.35 `schultz-2024-short-squeezes (2024) Short Squeezes and Their Consequences` [library note; other file; primary-study] at library/frontier-2020s/schultz-2024-short-squeezes.md:36 (Key findings); shared: hardest_borrow, borrow_stock, hardest, squeez, borrow, stock
    > For the hardest-to-borrow stocks squeezes are not rare.
  - (3 more in the JSON)
- **A0393** line 187, under `Questions > Q55`; triggers: not established
  > In the case the April action was sharply scaled back, and its turnout is not established.
  - 0.30 `gregory-2012-kony-video-advocacy (2012) Kony 2012 Through a Prism of Video Advocacy Practi` [library note; other file; review] at library/bench/gregory-2012-kony-video-advocacy.md:39 (Key findings); shared: sharp_scal, street_action, sharp, april, back, action
    > The video was meant to build towards street actions on 20 April 2012 ("Cover the Night"). The organisation sharply scaled those plans back to small local events.
- **A0394** line 196, under `Questions > Q56`; triggers: no source
  > Many independent lines agree, but no source gives a frequency of panic and none is a meta-analysis.
  - 0.28 `quarantelli-1954-panic (1954) The Nature and Conditions of Panic` [library note; other file; primary-study] at library/bench/quarantelli-1954-panic.md:31 (Key findings); shared: give_frequency, frequency, panic, give
    > By implication, danger without those conditions does not yield panic. The rarity of panic is the standard reading of this work, but the abstract does not give a frequency.
  - 0.17 `fahy-2012-panic-fire (2012) Panic or not in fire: Clarifying the misconception` [library note; other file; review] at library/bench/fahy-2012-panic-fire.md:35 (Replication and critique); shared: line_agre, line, agre, panic
    > The authors come from fire protection research, a field separate from both disaster sociology and social psychology, which makes this an independent line of agreement with [quarantelli-1954-panic] and [drury-2018-emergency-identity]. It is a narrative rev…
- **A0395** line 223, under `Questions > Q59`; triggers: unknown
  > The case records that the effect on Facebook and Instagram is still unknown, and the two attitude studies are observational.
  - 0.27 `allcott-2024-deactivation-2020-election (2024) The effects of Facebook and Instagram on th` [library note; other file; large-preregistered] at library/frontier-2020s/allcott-2024-deactivation-2020-election.md:119 (Replication and critique); shared: facebook_instagram, effect_facebook, instagram, facebook, effect
    > Allcott, Kiefer and Tangkitvanich, "The Effects of Facebook and Instagram on Political Outcomes for the Average User", SSRN 2025, doi 10.2139/ssrn.5341362. Only the record was seen (OpenAlex W4412653049, Crossref); neither serves an abstract, and the SSRN pag…
  - 0.24 `bergeron-boutin-2026-untrustworthy-sources-meta (2026) Untrustworthy sources on Facebook a` [library note; other file; large-preregistered] at library/frontier-2020s/bergeron-boutin-2026-untrustworthy-sources-meta.md:62 (Key findings); shared: facebook_instagram, instagram, facebook, exposur, effect
    > The top 20% of users accounted for 75.9% of exposure on Facebook and 90.1% on Instagram.
  - (3 more in the JSON)

### `forecasts/calibration.md` (1)

- **A0396** line 27, under `Brier score`; triggers: no calibration to report
  > There is no score and no calibration to report.
  - 0.46 `brier-1950-verification-probability-forecasts (1950) Verification of Forecasts Expressed i` [library note; other file; theory] at library/bench/brier-1950-verification-probability-forecasts.md:44 (Replication and critique); shared: bri_scor, bri, scor, forecast
    > The forecasting tournaments in [mellers-2014-forecasting-tournament] and [chang-2016-forecasting-training] report accuracy in Brier scores, so their claims inherit these limits.
  - 0.45 `karger-2025-forecastbench (2025) ForecastBench: A Dynamic Benchmark of AI Forecasting Capa` [library note; other file; dataset] at library/frontier-2020s/karger-2025-forecastbench.md:94 (Method); shared: bri_scor, bri, scor, forecast
    > Scoring (notes to Table 2; section 3.3). Brier score. The overall score is the mean of the data-series score and the market score.
  - (3 more in the JSON)

### `library/bench/ni-2014-ice-bucket-transmissibility.md` (1)

- **A1986** line 42, under `Replication and critique`; triggers: not measured
  > Donations were not measured.
  - 0.45 `request:HANDOFF.md:557 (+1 more on the line)` [librarian request; other file; design words] at HANDOFF.md:557 (5. Open librarian requests > 5b. From the case audits (205 requests across 40 cases)); shared: worth_stand, stand_follow, net_worth, transmissibil, follow_count, worth
    > Update library/bench/ni-2014-ice-bucket-transmissibility.md to record the full text read (PMC4267700): its Replication and critique line 'Net worth may stand in for follower count' should note that Results para 1 reports follower and like counts were not ...
  - 0.22 `sohn-2017-ice-bucket-delivers (2017) Fundraising: The Ice Bucket Challenge delivers` [library note; other file; report] at library/bench/sohn-2017-ice-bucket-delivers.md:1 (title); shared: bucket_challeng, ice_bucket, bucket, ice, challeng
    > Fundraising: The Ice Bucket Challenge delivers. Sohn, Emily
  - (3 more in the JSON)

### `exams/exam-explain-markets-and-digital.md` (4)

- **A0364** line 106, under `Q26`; triggers: no trace in the sources
  > The funding form of the card, a margin loop, has no trace in the sources searched.
  - 0.27 `kirilenko-2017-flash-crash (2017) The Flash Crash: High-Frequency Trading in an Electronic` [library note; other file; primary-study] at library/bench/kirilenko-2017-flash-crash.md:45 (Replication and critique); shared: margin_loop, loop, margin, market
    > The paper does not test the margin loop in [brunnermeier-2009-market-funding-liquidity]. Intraday intermediaries are not the leveraged position holders that model describes.
  - 0.25 `house-financial-services-2022-game-stopped (2022) Game Stopped: How the Meme Stock Market ` [library note; other file; report] at library/frontier-2020s/house-financial-services-2022-game-stopped.md:35 (Replication and critique); shared: margin_loop, loop, margin, fund, market
    > It contests the popular claim that hedge funds ordered the buying halt. The mechanism matches the margin loop in [brunnermeier-2009-market-funding-liquidity].
- **A0366** line 133, under `Q29`; triggers: untested
  > That finding rests on one report. [committed-minorities] (`contested`) stays untested, because the three abstracts read do not measure the committed share.
  - 0.43 `sec-2021-gamestop-staff-report (2021) Staff Report on Equity and Options Market Structure ` [library note; other file; report] at library/frontier-2020s/sec-2021-gamestop-staff-report.md:23 (Thesis); shared: sustain_buy, kept_pric, cover_kept, senti_short, positiv_senti, short_cover
    > SEC staff reconstruct trading in GameStop (GME) in January 2021. They conclude that sustained buying driven by positive sentiment, not short covering, kept the price high for weeks.
  - 0.27 `mancini-2022-gamestop-consensus (2022) Self-induced consensus of Reddit users to character` [library note; other file; primary-study] at library/frontier-2020s/mancini-2022-gamestop-consensus.md:53 (Replication and critique); shared: cover_small, shar_buy, buy_volum, short_cover, small_shar, cover
    > The authors state that available data cannot validate the model. The paper assumes Reddit users orchestrated a short squeeze. [sec-2021-gamestop-staff-report] found that short covering was a small share of buy volume, so the label is contested. A later pape…
  - (1 more in the JSON)
- **A0368** line 169, under `Q33`; triggers: no measure
  > This is inference from the format: there is no comparison with unnamed people and no measure of felt pressure. [status-seeking] (`contested`) fits the low information content of about a quarter of videos: 26% of 1,500 sampled videos never named the disease.
  - 0.29 `sohn-2017-ice-bucket-delivers (2017) Fundraising: The Ice Bucket Challenge delivers` [library note; other file; report] at library/bench/sohn-2017-ice-bucket-delivers.md:42 (Key findings); shared: nev_nam, nam_diseas, diseas, nev, video, nam
    > A private analysis of 1,500 videos found 26% never named the disease. Of those, 5% gave to ALS; of those who did name it, 25% gave. The article does not describe the sampling.
- **A0372** line 196, under `Q36`; triggers: not tested
  > Facebook and Instagram were not tested at the individual level in the sources read.
  - 0.26 `ruck-2019-ira-twitter-polls (2019) Internet Research Agency Twitter activity predicted 201` [library note; other file; primary-study] at library/bench/ruck-2019-ira-twitter-polls.md:98 (Replication and critique); shared: individu_level, polar_vote, attitud_polar, meaningful, level, individu
    > The data are aggregate, so nothing shows that the people who saw the tweets were the people who changed. The two individual-level studies in this library that measured attitudes found no meaningful effect: [eady-2023-ira-exposure-2016] linked 2016 feed expo…
  - 0.24 `eady-2023-ira-exposure-2016 (2023) Exposure to the Russian Internet Research Agency foreig` [library note; other file; primary-study] at library/frontier-2020s/eady-2023-ira-exposure-2016.md:67 (Method); shared: exposur_chang, polar_vote, attitud_polar, chang_attitud, vote, exposur
    > Longitudinal survey data on US respondents, joined to the content of their own Twitter feeds during the 2016 campaign. The team counted each respondent's exposures to posts from Russian accounts and related exposure to change in attitudes, polarization and vo…
  - (3 more in the JSON)

### `methods/evidence-literacy.md` (2)

- **A3645** line 88, under `6. Ecological validity`; triggers: none measures
  > None measures felt emotion.
  - 0.42 `kramer-2014-facebook-emotional-contagion (2014) Experimental evidence of massive-scale emo` [library note; other file; primary-study] at library/bench/kramer-2014-facebook-emotional-contagion.md:41 (Replication and critique); shared: felt_emotion, felt, emotion, word, count, post
    > The outcome is word counts in posts. It does not measure felt emotion.
  - 0.34 `kross-2019-counting-emotion-words (2019) Does counting emotion words on online social netw` [library note; other file; critique] at library/bench/kross-2019-counting-emotion-words.md:23 (Thesis); shared: word_post, count_emotion, emotion_word, emotion, word, count
    > Counting emotion words in posts does not reveal how the writer feels. Studies of emotion on social networks rest on the assumption that it does, and this paper tests that assumption directly.
  - (3 more in the JSON)
- **A3648** line 105, under `7. How the grades map onto the hierarchy`; triggers: no replication
  > Large samples do not lift a grade alone. [complex-contagion] cites a field experiment with about 4 million people and stays contested, because no replication or preregistration exists.
  - 0.25 `sohn-2017-ice-bucket-delivers (2017) Fundraising: The Ice Bucket Challenge delivers` [library note; other file; report] at library/bench/sohn-2017-ice-bucket-delivers.md:37 (Key findings); shared: million_peopl, million, peopl
    > Over 17 million people posted videos. More than 28 million people gave an estimated $220 million worldwide.
  - 0.18 `bergquist-2019-social-norms-field-meta (2019) A meta-analysis of field-experiments using s` [library note; other file; meta-analysis; design words] at library/bench/bergquist-2019-social-norms-field-meta.md:34 (Key findings); shared: field_experi, field, experi
    > 91 field experiments with 227,730 participants in total.
  - (3 more in the JSON)

### `library/frontier-2020s/leong-2025-sentiment-replication.md` (1)

- **A2957** line 41, under `Replication and critique`; triggers: no independent re-test of it was found
  > No independent re-test of it was found.
  - 0.42 `baker-2007-investor-sentiment-stock-market (2007) Investor Sentiment in the Stock Market` [library note; other file; review] at library/bench/baker-2007-investor-sentiment-stock-market.md:1 (title); shared: wurgl, senti_stock, bak, investor_senti, senti, investor
    > Investor Sentiment in the Stock Market. Baker, Malcolm; Wurgler, Jeffrey
  - 0.36 `huang-2015-sentiment-aligned (2015) Investor Sentiment Aligned: A Powerful Predictor of St` [library note; other file; primary-study] at library/bench/huang-2015-sentiment-aligned.md:45 (Replication and critique); shared: bak_wurgl, wurgl, bak, investor_senti, stock_return, senti
    > A different author team from Baker and Wurgler, but the inputs are the same family of proxies. It is not a fully independent test of [baker-2006-investor-sentiment].
  - (3 more in the JSON)

### `library/frontier-2020s/select-committee-2022-january-6-final-report.md` (1)

- **A3150** line 44, under `Replication and critique`; triggers: not tested
  > A political body, not a court: its findings were not tested at trial.
  - 0.41 `request:HANDOFF.md:517` [librarian request; other file] at HANDOFF.md:517 (5. Open librarian requests > 5b. From the case audits (205 requests across 40 cases)); shared: th_attack, investig_january, stat_capitol, committe_investig, attack_unit, select_committe
    > Add a source note for the Final Report of the Select Committee to Investigate the January 6th Attack on the United States Capitol, H. Rept. 117-663, U.S. Government Publishing Office, December 2022 (govinfo.gov, collection GPO-J6-REPORT). Facts needed: ...
  - 0.20 `mccabe-2024-deplatforming-january-6 (2024) Post-January 6th deplatforming reduced the reac` [library note; other file; primary-study] at library/frontier-2020s/mccabe-2024-deplatforming-january-6.md:55 (Thesis); shared: stat_capitol, attack_unit, january_th, capitol, th, attack
    > Twitter's mass removal of accounts after the 6 January 2021 attack on the United States Capitol cut the circulation of misinformation on the platform, both from the removed accounts and from those who followed them.

### `mind/playbooks/detect-capitulation.md` (1)

- **A3682** line 69, under `Worked example`; triggers: no card holds data
  > No card holds data on leveraged holders facing margin calls, so the forced share is inferred.
  - 0.41 `wardlaw-2020-flow-pressure (2020) Measuring Mutual Fund Flow Pressure as Shock to Stock Re` [library note; other file; critique] at library/frontier-2020s/wardlaw-2020-flow-pressure.md:44 (Replication and critique); shared: leverag_fac, fac_margin, margin_call, fac, leverag, margin
    > Its scope is limited. It tests one instrument, in equity mutual funds, at quarterly frequency. It does not test forced sales by leveraged holders facing margin calls, where [brunnermeier-2009-market-funding-liquidity] and [shleifer-1992-liquidation-values]…
  - 0.18 `gromb-2010-limits-of-arbitrage (2010) Limits of Arbitrage` [library note; other file; review] at library/bench/gromb-2010-limits-of-arbitrage.md:38 (Key findings); shared: leverag, margin
    > Cost three: leverage and margin constraints.

### `exams/exam-evidence-and-dead-claims.md` (6)

- **A0348** line 199, under `Questions > Q89`; triggers: no study
  > No study has tested it and refuted it.
  - 0.30 `desmet-2022-psychology-totalitarianism (2022) The Psychology of Totalitarianism` [library note; other file; book] at library/frontier-2020s/desmet-2022-psychology-totalitarianism.md:30 (Thesis); shared: form_psychosis, psychosis, mass_form, mass, form
    > The book argues that modern populations can fall into mass formation, a hypnosis-like state in which isolated, anxious people fuse around one narrative and stop tolerating dissent. It applies this to the COVID-19 response. This is the claim source for the mas…
- **A0353** line 243, under `Questions > Q93`; triggers: untested
  > In [gamestop-2021] the three abstracts the case read do not measure the committed share, so the tipping reading is untested there.
  - 0.34 `centola-2018-tipping-points (2018) Experimental evidence for tipping points in social conv` [library note; other file; primary-study; design words] at library/bench/centola-2018-tipping-points.md:81 (Method); shared: commit_shar, commit, tip, shar
    > Committed shares across the 10 groups lay between 15% and 35% (p. 4). The study ran as five trials. Each trial paired two groups of the same size, one with a committed share below 25% and one with a share from 25% to 31% (p. 5; supplement, p. 12).
  - 0.30 `andreoni-2021-social-tipping (2021) Predicting social tipping and norm change in controlle` [library note; other file; primary-study] at library/frontier-2020s/andreoni-2021-social-tipping.md:41 (Thesis); shared: devi_first, cost_devi, harmful_norm, devi, tip, cost
    > A threshold model predicts when a group will abandon a harmful norm. Tipping is real, but groups often stay stuck in a bad norm because the cost of deviating first is too high.
  - (2 more in the JSON)
- **A0354** line 253, under `Questions > Q94`; triggers: not established
  > The causal step is not established. [evidence-literacy] lists three explanations for friends who behave alike: influence, [homophily] (`contested`) and shared context.
  - 0.28 `christakis-2007-spread-obesity (2007) The Spread of Obesity in a Large Social Network over` [library note; other file; primary-study] at library/bench/christakis-2007-spread-obesity.md:44 (Replication and critique); shared: gener_separ, cannot_gener, observ_network, caus, separ, cannot
    > [shalizi-2011-homophily-contagion] proved that observational network data cannot in general separate contagion from homophily, and that the direction-of-friendship test does not identify causation.
  - 0.22 `linvill-2020-troll-factories (2020) Troll Factories: Manufacturing Specialized Disinformat` [library note; other file; primary-study] at library/frontier-2020s/linvill-2020-troll-factories.md:60 (Key findings); shared: behav_alik, alik, behav
    > Accounts of one type behaved alike. Types differed from each other in routine activity and in how they reacted to events.
  - (1 more in the JSON)
- **A0355** line 283, under `Questions > Q97`; triggers: none measures
  > None measures felt emotion.
  - 0.40 `kramer-2014-facebook-emotional-contagion (2014) Experimental evidence of massive-scale emo` [library note; other file; primary-study] at library/bench/kramer-2014-facebook-emotional-contagion.md:41 (Replication and critique); shared: felt_emotion, felt, emotion, word, count, post
    > The outcome is word counts in posts. It does not measure felt emotion.
  - 0.35 `kross-2019-counting-emotion-words (2019) Does counting emotion words on online social netw` [library note; other file; critique] at library/bench/kross-2019-counting-emotion-words.md:23 (Thesis); shared: word_post, count_emotion, emotion_word, emotion, feel, word
    > Counting emotion words in posts does not reveal how the writer feels. Studies of emotion on social networks rest on the assumption that it does, and this paper tests that assumption directly.
  - (3 more in the JSON)
- **A0356** line 283, under `Questions > Q97`; triggers: no direct replication
  > No direct replication of the experiment was found.
  - 0.26 `cai-2009-observational-learning-restaurant (2009) Observational Learning: Evidence from a ` [library note; other file; primary-study; design words] at library/bench/cai-2009-observational-learning-restaurant.md:41 (Replication and critique); shared: agre_direction, direction, experi, agre, observ, random
    > Other randomized field studies agree on the direction: [muchnik-2013-social-influence-bias], [van-de-rijt-2014-success-breeds-success], [glenski-2017-rating-effects-reddit]. [tucker-2011-popularity-information-field] shows the gain is not uniform acro…
  - 0.22 `pressman-2022-protests-under-trump (2022) Protests under Trump, 2017-2021` [library note; other file; dataset] at library/frontier-2020s/pressman-2022-protests-under-trump.md:54 (Replication and critique); shared: agre_direction, direction, agre
    > This abstract gives no percentage, so the two agree in direction, not on a measured share. That agreement is the main support for the "mostly peaceful" claim.
  - (3 more in the JSON)
- **A0358** line 303, under `Questions > Q99`; triggers: no reply
  > No reply was found.
  - 0.37 `mellers-2014-forecasting-tournament (2014) Psychological Strategies for Winning a Geopolit` [library note; other file; primary-study] at library/bench/mellers-2014-forecasting-tournament.md:75 (Replication and critique); shared: shrank_vanish, vanish_revers, train_team, shrank, vanish, reanalysis
    > The main critique is [hauenstein-2024-teams-training], a reanalysis of the same data. With an item response model and controls for extraneous variables, the training and teaming effects shrank, vanished or reversed. The training effect was re-estimated over…
  - 0.21 `mellers-2015-superforecasters (2015) Identifying and Cultivating Superforecasters as a Met` [library note; other file; primary-study] at library/bench/mellers-2015-superforecasters.md:46 (Replication and critique); shared: elit_team, project, confound, elit, team, person
    > Same project and data as [mellers-2014-forecasting-tournament] and [tetlock-2015-superforecasting], so it adds no independent confirmation. Selection and elite teaming are confounded: persistence may reflect the team setting as well as the person. [hauen…
  - (2 more in the JSON)

### `library/frontier-2020s/mccabe-2024-deplatforming-january-6.md` (1)

- **A3015** line 74, under `What it changes in the map`; triggers: leaves open
  > It supports "removal lowers reach on the platform" and leaves open the net effect across platforms.
  - 0.40 `horta-ribeiro-2023-parler-deplatforming (2023) Deplatforming did not decrease Parler users` [library note; other file; primary-study] at library/frontier-2020s/horta-ribeiro-2023-parler-deplatforming.md:57 (Replication and critique); shared: remov_low, reach_platform, low_reach, reach, platform, misinform_twit
    > Within the library, [mccabe-2024-deplatforming-january-6] finds that Twitter's removals cut misinformation on Twitter itself. The two results fit together: removal can lower reach on the platform that acts while total fringe use holds up elsewhere.

### `library/frontier-2020s/yan-2024-short-video-attention-eeg.md` (2)

- **A3273** line 39, under `Replication and critique`; triggers: not measured
  > The exposure is an addiction-style questionnaire, not measured viewing time. [tang-2026-short-form-video] shows that such problematic-use scales give stronger links than plain time or frequency of use.
  - 0.37 `nguyen-2025-short-form-video (2025) Feeds, feelings, and focus: A systematic review and me` [library note; other file; meta-analysis; design words] at library/frontier-2020s/nguyen-2025-short-form-video.md:37 (Replication and critique); shared: use_scal, plain_time, frequency_use, addiction_styl, time_frequency, problematic_use
    > An independent meta-analysis, [tang-2026-short-form-video], also finds links with depression, anxiety and stress, but shows that they come mostly from "problematic use" scales, while plain time or frequency of use shows weak and unstable links. That matters…
- **A3272** line 39, under `Replication and critique`; triggers: unknown
  > People with weaker executive control may be drawn to short video, so the direction is unknown.
  - 0.30 `nguyen-2025-short-form-video (2025) Feeds, feelings, and focus: A systematic review and me` [library note; other file; meta-analysis; design words] at library/frontier-2020s/nguyen-2025-short-form-video.md:37 (Replication and critique); shared: use_scal, plain_time, frequency_use, addiction_styl, time_frequency, problematic_use
    > An independent meta-analysis, [tang-2026-short-form-video], also finds links with depression, anxiety and stress, but shows that they come mostly from "problematic use" scales, while plain time or frequency of use shows weak and unstable links. That matters…

### `library/frontier-2020s/cookson-2023-echo-chambers.md` (1)

- **A2643** line 110, under `Replication and critique`; triggers: not assessed
  > Two later studies of echo chambers on Chinese investor forums (doi 10.1016/j.frl.2026.110006 and SSRN doi 10.2139/ssrn.5625050) have no abstract on OpenAlex or Crossref and were not assessed.
  - 0.36 `request:HANDOFF.md:260` [librarian request; other file; design words] at HANDOFF.md:260 (5. Open librarian requests > 5a. From the phase 5 frontier work); shared: echo_chamb, echo, chines, chamb, forum
    > (librarian, round 4) cookson-2023: two Chinese-forum echo-chamber papers (10.1016/j.frl.2026.110006; 10.2139/ssrn.5625050) cite it; no abstracts readable; whether they replicate it is unknown.
  - 0.28 `terren-2021-echo-chambers-systematic-review (2021) Echo Chambers on Social Media: A System` [library note; other file; review] at library/frontier-2020s/terren-2021-echo-chambers-systematic-review.md:41 (Key findings); shared: echo_chamb, echo, chamb, soci_media, media, soci
    > Every study reporting clear evidence of echo chambers used digital trace data.
  - (3 more in the JSON)

### `library/frontier-2020s/garz-2023-facebook-news-supply.md` (1)

- **A2752** line 52, under `What it changes in the map`; triggers: no study tests
  > This narrows any claim that no study tests whether ranking changes what publishers write.
  - 0.36 `ssrn:7642160, hotham-2026` [unlinked mention; other file; recorded as: no note; 7 mentions] at frontier/review.md:651 (2. Algorithmic feeds); shared: rank_chang, rank, engag_rank, chang, engag
    > None tests whether engagement ranking changes what is written (searched: [frontier-feeds-and-polarization], Unknown, The supply side; the skeptic's absence triage of 2026-12-14, which also found an outside study of European party and leader pages, Hotham 20…
  - 0.18 `reuning-2022-facebook-algorithm-republicans (2022) Facebook algorithm changes may have amp` [library note; other file; primary-study] at library/frontier-2020s/reuning-2022-facebook-algorithm-republicans.md:53 (Replication and critique); shared: rank_chang, rank, publish, chang, facebook, post
    > The authors hedge the causal claim themselves. Compare [garz-2023-facebook-news-supply], another study of a Facebook ranking change; Garz measured what publishers posted, not what users saw.
  - (1 more in the JSON)

### `library/core-50/postmes-1998-deindividuation.md` (1)

- **A2350** line 36, under `Replication and critique`; triggers: no updated meta-analysis
  > The primary studies are mostly older laboratory experiments, and the analysis predates modern bias-correction methods; I found no updated meta-analysis, preregistered re-analysis or failed replication in OpenAlex searches run on 2026-12-13.
  - 0.35 `wilson-1993-source-effects-meta (1993) Source effects in communication and persuasion rese` [library note; other file; meta-analysis] at library/bench/wilson-1993-source-effects-meta.md:42 (Replication and critique); shared: modern_bia, pred_modern, bia_correction, pred, lat_narrativ, modern
    > The review predates modern bias-correction methods. It measures persuasion soon after exposure; [kumkale-2004-sleeper-effect-meta] shows the source discount can shrink later under some conditions. [hovland-1951-source-credibility] is the founding study. A…
  - 0.25 `trappey-1996-subliminal-meta-analysis (1996) A meta-analysis of consumer choice and sublim` [library note; other file; meta-analysis] at library/bench/trappey-1996-subliminal-meta-analysis.md:39 (Replication and critique); shared: modern_bia, pred_modern, bia_correction, pred, modern, old
    > The analysis predates modern bias-correction methods and the pooled studies are old and mixed in quality, so the estimate is rough. It also predates goal-based priming studies. [karremans-2006-beyond-vicary] later reported a choice effect limited to thirsty…
  - (1 more in the JSON)

### `library/frontier-2020s/stray-2026-prosocial-ranking-challenge.md` (1)

- **A3192** line 107, under `Replication and critique`; triggers: not tested
  > The toxic-downranking arm is bundled with bridging upranking, so demotion of hostile posts alone was not tested.
  - 0.35 `challenge-2026` [unlinked mention; other file; 2 mentions] at frontier/hypothesis-hostile-content-dose.md:26 (frontmatter: redteam); shared: post_alon, demotion_hostil, hostil_post, demotion, bridg, hostil
    > - "Theorist: add a 'What is already tested' section with the Prosocial Ranking Challenge and Gauthier 2026, decide whether the claim must be re-scoped (for example to demotion of hostile posts alone, against a bridging ranker, or to effects beyond six months)…
  - 0.21 `rathje-2025-unfollowing-hyperpartisan-influencers (2025) Unfollowing hyperpartisan social ` [library note; other file; primary-study] at library/frontier-2020s/rathje-2025-unfollowing-hyperpartisan-influencers.md:60 (Replication and critique); shared: demotion_hostil, hostil_post, demotion, hostil, post, rank
    > It changes the social graph, not the ranking. It removes whole accounts at one strength, so it is not a test of ranked demotion of hostile posts or of dose.
  - (1 more in the JSON)

### `exams/exam-explain-physical-and-movements.md` (1)

- **A0382** line 235, under `Questions > Q20`; triggers: no independent re-analysis
  > It rests on one study, the sources read hold no independent re-analysis, and no critical size was measured.
  - 0.34 `madestam-2013-tea-party-protests (2013) Do Political Protests Matter? Evidence from the Te` [library note; other file; primary-study] at library/bench/madestam-2013-tea-party-protests.md:44 (Replication and critique); shared: affect_vote, rain_affect, rain, attendanc, rest, vote
    > The design rests on the assumption that rain affects votes only through attendance.

### `library/bench/cantoni-2017-curriculum-ideology.md` (1)

- **A1378** line 49, under `What it changes in the map`; triggers: stays open
  > The mechanism is schooling, not broadcast persuasion, and the gap between attitude and behaviour stays open.
  - 0.32 `rennung-2016-synchrony-prosociality-meta (2016) Prosocial Consequences of Interpersonal Sy` [library note; other file; meta-analysis] at library/bench/rennung-2016-synchrony-prosociality-meta.md:36 (Key findings); shared: attitud_behaviour, attitud, behaviour
    > The effect holds for attitudes and for behaviour.
  - 0.20 `hackenburg-2025-levers-political-persuasion (2025) The levers of political persuasion with` [library note; other file; primary-study] at library/frontier-2020s/hackenburg-2025-levers-political-persuasion.md:170 (Method); shared: persuasion_gap, gap, attitud, persuasion
    > Persuasion is the gap in mean post-treatment attitude between a treatment group and the control group, adjusted for the rating before treatment.
  - (1 more in the JSON)

### `library/frontier-2020s/valgardsson-2025-crisis-political-trust.md` (1)

- **A3231** line 75, under `What it changes in the map`; triggers: no measure, untested
  > The paper has no measure of trust in peers or in-groups, so the migration half stays untested.
  - 0.32 `pew-2025-public-trust-government (2025) Public Trust in Government: 1958-2025` [library note; other file; dataset] at library/frontier-2020s/pew-2025-public-trust-government.md:47 (Replication and critique); shared: trust_implement, implement_institution, implement, trust, institution, glob
    > The question covers one institution in one country. Globally, trust in implementing institutions has not fallen: [valgardsson-2025-crisis-political-trust].
  - 0.18 `cornelli-2023-crypto-shocks-retail-losses (2023) Crypto shocks and retail losses` [library note; other file; report] at library/frontier-2020s/cornelli-2023-crypto-shocks-retail-losses.md:84 (Replication and critique); shared: institution, peer
    > Not peer reviewed; the views are the authors', not the institution's (PDF p. 2).
  - (1 more in the JSON)

### `library/bench/kumkale-2004-sleeper-effect-meta.md` (1)

- **A1817** line 40, under `Replication and critique`; triggers: no large preregistered test
  > Whether the pool was corrected for publication bias was not verified, and no large preregistered test of the sleeper effect was located in this search.
  - 0.32 `schley-2026-anchoring-meta-analysis (2026) Fifty Years of Anchoring Effects: A Theoretical` [library note; other file; meta-analysis] at library/frontier-2020s/schley-2026-anchoring-meta-analysis.md:32 (Method); shared: correct_public, public_bia, correct, bia, public, effect
    > The authors correct for publication bias and test moderators. No volume or page numbers were assigned in the record on the day it was opened.
  - 0.25 `doi:10.1016/j.socnet.2011.05.003, noel-2011` [unlinked mention; other file; 3 mentions] at library/bench/christakis-2007-spread-obesity.md:48 (Replication and critique); shared: bia_verifi, verifi, bia
    > Record confirmed at https://api.crossref.org/works/10.1016/j.socnet.2011.05.003; no abstract was available, so the size of the bias is not verified. No source note yet.
  - (3 more in the JSON)

### `library/frontier-2020s/go-2026-coordinated-llm-comments.md` (2)

- **A2760** line 59, under `Replication and critique`; triggers: untested
  > The authors say repeated exposure could build or fade the effect and is untested (p. 42370).
  - 0.32 `doi:10.18653/2026.emnlp-main.1862, emnlp-2026` [unlinked mention; other file; author-year only; 5 mentions] at frontier/hypothesis-synthetic-majority-perception.md:59 (frontmatter: redteam); shared: shift_read, read_opinion, opinion_new, llm_shift, forewarn_forearm, forewarn
    > - "Librarian (blocking): a source note for doi 10.18653/2026.emnlp-main.1862 ('Forewarned Is Not Forearmed: How Coordinated LLMs Shift Reader Opinions in News Comment Sections', EMNLP 2026). The theme file frontier-generative-ai-and-synthetic-crowds records i…
- **A2761** line 69, under `What it changes in the map`; triggers: untested
  > It measures private agreement, not perceived majority share, and it does not vary the share of fake accounts, so the perceived-majority step stays untested.
  - 0.30 `doi:10.18653/2026.emnlp-main.1862, emnlp-2026` [unlinked mention; other file; author-year only; 5 mentions] at frontier/hypothesis-synthetic-majority-perception.md:59 (frontmatter: redteam); shared: coordin, synthetic, shift_read, read_opinion, opinion_new, llm_shift
    > - "Librarian (blocking): a source note for doi 10.18653/2026.emnlp-main.1862 ('Forewarned Is Not Forearmed: How Coordinated LLMs Shift Reader Opinions in News Comment Sections', EMNLP 2026). The theme file frontier-generative-ai-and-synthetic-crowds records i…
  - 0.21 `doi:10.3389/fsoc.2026.2018911` [unlinked mention; other file] at frontier/hypothesis-synthetic-majority-perception.md:171 (Searched); shared: perceiv_major, vary, major, priv, plant, perceiv
    > (3) A cross-sectional survey of 809 Jordanian students, doi 10.3389/fsoc.2026.2018911, on perceived comment climate and self-reported silence; no planted accounts. None measures perceived majority against private view while varying the number of planted accou…
  - (3 more in the JSON)

### `library/bench/walter-2019-continued-influence-meta.md` (1)

- **A2249** line 116, under `Replication and critique`; triggers: no opened source
  > No opened source says that, and the sentence is withdrawn.
  - 0.32 `amsalem-2020-framing-meta-analysis (2020) Real, but Limited: A Meta-Analytic Assessment of` [library note; other file; meta-analysis; design words] at library/frontier-2020s/amsalem-2020-framing-meta-analysis.md:73 (Replication and critique); shared: sentenc_withdrawn, withdrawn, sentenc, earli_version, minut, said
    > The abstract does not say what kind of experiments were pooled, where they were run or how long after exposure outcomes were measured, so this note records nothing on how long framing effects last (searched: the abstract at OpenAlex and at Crossref, 2026-12-1…

### `mind/04-rival-explanations.md` (2)

- **A3668** line 98, under `Procedure`; triggers: untested
  > When the influence card is `contested`, an untested rival keeps a large one.
  - 0.32 `meyer-2004-protest-opportunities (2004) Protest and Political Opportunities` [library note; other file; review] at library/bench/meyer-2004-protest-opportunities.md:37 (Key findings); shared: riv, riv_explan, explan
    > Only a small number of studies had tested opportunity hypotheses against rival explanations.
  - 0.28 `hagger-2010-ego-depletion-meta-analysis (2010) Ego depletion and the strength model of sel` [library note; other file; meta-analysis] at library/bench/hagger-2010-ego-depletion-meta-analysis.md:39 (Key findings); shared: riv, riv_explan, explan
    > The authors note that motivation and fatigue remain rival explanations.
  - (2 more in the JSON)
- **A3667** line 98, under `Procedure`; triggers: untested
  > Rivals left untested keep a real share.
  - 0.30 `meyer-2004-protest-opportunities (2004) Protest and Political Opportunities` [library note; other file; review] at library/bench/meyer-2004-protest-opportunities.md:37 (Key findings); shared: riv, riv_explan, explan
    > Only a small number of studies had tested opportunity hypotheses against rival explanations.
  - 0.27 `hagger-2010-ego-depletion-meta-analysis (2010) Ego depletion and the strength model of sel` [library note; other file; meta-analysis] at library/bench/hagger-2010-ego-depletion-meta-analysis.md:39 (Key findings); shared: riv, riv_explan, explan
    > The authors note that motivation and fatigue remain rival explanations.
  - (2 more in the JSON)

### `mind/03-mechanism-selector.md` (2)

- **A3664** line 20, under `How to use it`; triggers: unknown
  > Score each of the eight features as high, low or unknown, using [02-diagnostic-questions].
  - 0.31 `tetlock-2007-media-sentiment (2007) Giving Content to Investor Sentiment: The Role of Medi` [library note; other file; primary-study] at library/bench/tetlock-2007-media-sentiment.md:37 (Key findings); shared: high_low, scor, low, high
    > Trading volume rises after pessimism scores at either extreme, high or low.
  - 0.24 `brown-2022-crowded-trades (2022) Crowded Trades and Tail Risk` [library note; other file; primary-study] at library/frontier-2020s/brown-2022-crowded-trades.md:35 (Key findings); shared: high_low, low, high
    > The average return gap between high and low crowdedness portfolios is sizable.
- **A3665** line 89, under `Decision tree`; triggers: stay open
  > If no one was forced, sentiment and attention stay open: [attention-driven-trading], [retail-herding], [noise-traders], [market-reflexivity], [meme-stocks], [crypto-cycles].
  - 0.28 `shen-2025-forced-selective-propaganda (2025) The effects of forced versus selective exposu` [library note; other file; primary-study] at library/frontier-2020s/shen-2025-forced-selective-propaganda.md:87 (Key findings); shared: selector, forc
    > | selectors | -0.054 | 0.043 |
  - 0.16 `cookson-2024-social-signal (2024) The social signal` [library note; other file; primary-study] at library/frontier-2020s/cookson-2024-social-signal.md:53 (Key findings); shared: senti, attention
    > Attention is highly correlated across the three platforms; sentiment is not. The leading common component of sentiment adds little beyond what each platform's own sentiment explains.

### `library/bench/letexier-2019-debunking-spe.md` (1)

- **A1838** line 39, under `Replication and critique`; triggers: no experiment tests
  > It is not a replication and no experiment tests it.
  - 0.31 `haslam-2019-rethinking-cruelty (2019) Rethinking the nature of cruelty: The role of identi` [library note; other file; critique] at library/bench/haslam-2019-rethinking-cruelty.md:39 (Replication and critique); shared: read_archiv, historian, prison_experi, stanford_prison, stanford, prison
    > It converges with [letexier-2019-debunking-spe], written independently by a historian from the same archive. Two readings of one archive are stronger than one, but the underlying evidence is shared. The original authors replied in [zimbardo-2020-dehumanizi…
  - 0.25 `carnahan-2007-self-selection (2007) Revisiting the Stanford Prison Experiment: Could Parti` [library note; other file; primary-study] at library/bench/carnahan-2007-self-selection.md:39 (Key findings); shared: prison_experi, stanford_prison, stanford, prison, participant, experi
    > No effect sizes in the abstract.
  - (3 more in the JSON)

### `library/frontier-2020s/aslett-2023-online-search-misinformation.md` (1)

- **A2453** line 120, under `What it changes in the map`; triggers: no formal test
  > It gives no discernment score (true ratings of true items minus true ratings of false items) and no formal test of the Study 2 against Study 3 difference; the two studies are reported side by side.
  - 0.30 `lu-2023-inoculation-meta (2023) Psychological Inoculation for Credibility Assessment, Shar` [library note; other file; meta-analysis] at library/frontier-2020s/lu-2023-inoculation-meta.md:92 (Thesis); shared: item_minus, rat_fals, fals_item, true, minus, discern
    > Across 42 studies, inoculation lowered how credible people found false items. It also raised discernment, but discernment here is a difference score: the mean rating of real items minus the mean rating of false items (Introduction, PMC10498317; definition add…
  - 0.29 `higham-2024-difference-scores-discernment (2024) Mean rating difference scores are poor me` [library note; other file; critique] at library/frontier-2020s/higham-2024-difference-scores-discernment.md:32 (Thesis); shared: rat_fals, rat_true, true_item, fals_item, true, discern
    > A common way to score whether a misinformation intervention helps people tell true from false content is to subtract the mean rating of false items from the mean rating of true items. The authors argue this score is not a clean measure of discernment. It move…
  - (1 more in the JSON)

### `library/frontier-2020s/ashery-2025-llm-conventions.md` (2)

- **A2436** line 115, under `Replication and critique`; triggers: none found
  > None found.
  - 0.30 `pmid:36138223` [unlinked mention; other file; 6 mentions] at ledger/claims/committed-minorities-flip-conventions.md:110 (frontmatter: countersign_r6c); shared: mark_retract, retract, mark
    > - "OpenAlex records for all nine DOIs (HTTP 200, 2026-12-20); abstracts served for eight; ehret-2022 abstract taken from PubMed efetch (PMID 36138223). None is marked retracted."
  - 0.23 `doi:10.3386/w2024` [unlinked mention; other file; 3 mentions] at library/frontier-2020s/koont-2024-digital-bank-walks.md:32 (frontmatter: redteam_r7); shared: retract, upd_notic, notic, upd
    > - 'Crossref record re-fetched (report, NBER, June 2024, no update notice). OpenAlex: is_retracted false, 43 citations, abstract matches the Thesis and Key findings.
  - (3 more in the JSON)
- **A2438** line 119, under `Replication and critique`; triggers: none found
  > None found (searched 2026-12-14: OpenAlex works citing Barrie and Tornberg, W4414855135, cited_by_count 23 with 22 returned by the cites filter; OpenAlex search "Baronchelli Aiello Flint naming game memorization reply", 2025 to 2026).
  - 0.29 `doi:10.1177/0956797614566855` [unlinked mention; other file] at library/bench/ranehill-2015-power-posing-robustness.md:33 (Method); shared: rep_origin, rep, origin
    > PubMed links it as a comment on the 2010 paper and lists a reply by the original authors in the same issue (DOI 10.1177/0956797614566855). The sample size and the result for self-reported power were not on any page opened, so they are not recorded.
  - 0.21 `ranehill-2015-power-posing-robustness (2015) Assessing the Robustness of Power Posing: No ` [library note; other file; replication] at library/bench/ranehill-2015-power-posing-robustness.md:33 (Method); shared: rep_origin, rep, origin
    > The full title, as given by PubMed, states the result. PubMed links it as a comment on the 2010 paper and lists a reply by the original authors in the same issue (DOI 10.1177/0956797614566855).
  - (1 more in the JSON)

### `methods/computational-social-science.md` (1)

- **A3640** line 67, under `3. What the large platform studies identified`; triggers: none found
  > None found attitude change.
  - 0.30 `brady-2023-algorithm-mediated-social-learning (2023) Algorithm-mediated social learning in` [library note; other file; theory; design words] at library/frontier-2020s/brady-2023-algorithm-mediated-social-learning.md:45 (Replication and critique); shared: attitud_chang, mind_content, algorithm, like_mind, attitud, content
    > Opposing field evidence: the Meta 2020 experiments found little attitude change when ranking or like-minded content was reduced, see [guess-2023-feed-algorithms] and [nyhan-2023-like-minded-sources].
  - 0.20 `lorenz-spreen-2022-digital-media-democracy (2022) A systematic review of worldwide causal ` [library note; other file; review; design words] at library/frontier-2020s/lorenz-spreen-2022-digital-media-democracy.md:45 (Replication and critique); shared: rank_algorithm, larg_platform, algorithm, attitud, platform, cut
    > The review covers digital media in general, not ranking algorithms. It predates the large platform experiments that found near-zero attitude effects: [guess-2023-feed-algorithms], [nyhan-2023-like-minded-sources] and [allcott-2024-deactivation-2020-elect…
  - (3 more in the JSON)

### `library/bench/cuddy-2018-postural-feedback-p-curve.md` (1)

- **A1463** line 39, under `Replication and critique`; triggers: no source
  > No source in the library restores the hormone or risk-taking claims.
  - 0.29 `ranehill-2015-power-posing-robustness (2015) Assessing the Robustness of Power Posing: No ` [library note; other file; replication; design words] at library/bench/ranehill-2015-power-posing-robustness.md:30 (Thesis); shared: hormon_risk, risk_tak, hormon, tak, pow_pos, pos
    > A rerun of the power-pose experiment in a large sample found that posing did not change hormones or risk taking.
  - 0.20 `chapkovski-2025-gamified-risk-taking (2025) Gamified risk-taking` [library note; other file; primary-study] at library/frontier-2020s/chapkovski-2025-gamified-risk-taking.md:50 (Key findings); shared: risk_tak, tak, risk
    > Nudges significantly increased risk-taking.
  - (2 more in the JSON)

### `library/bench/black-1986-noise.md` (1)

- **A1321** line 45, under `Replication and critique`; triggers: unmeasured
  > The standing objection is the efficient-markets view in [fama-2014-two-pillars]: tests of mispricing are joint tests of a pricing model, so "noise" may be unmeasured risk.
  - 0.29 `hommes-2013-reflexivity-expectations-feedback (2013) Reflexivity, expectations feedback an` [library note; other file; review] at library/bench/hommes-2013-reflexivity-expectations-feedback.md:45 (Replication and critique); shared: market_view, efficient_market, efficient, view, market
    > [notturno-2013-soros-popper] disputes the philosophical claims in the same issue. [fama-2014-two-pillars] gives the efficient-markets view.
  - 0.26 `brunnermeier-2004-hedge-funds-bubble (2004) Hedge Funds and the Technology Bubble` [library note; other file; primary-study] at library/bench/brunnermeier-2004-hedge-funds-bubble.md:44 (Replication and critique); shared: market_view, efficient_market, efficient, view, pric, market
    > The paper challenges the efficient-market view that rational speculators always stabilise prices. It is a direct empirical complement to [delong-1990-noise-trader-risk] and [shleifer-1997-limits-of-arbitrage].
  - (1 more in the JSON)

### `library/frontier-2020s/chenoweth-2023-role-of-violence.md` (1)

- **A2607** line 43, under `What it changes in the map`; triggers: open question
  > It narrows the defensible claim: armed flanks hurt; rioting is an open question.
  - 0.29 `chenoweth-2015-violent-flanks (2015) Do Contemporaneous Armed Challenges Affect the Outcom` [library note; other file; primary-study] at library/bench/chenoweth-2015-violent-flanks.md:37 (Key findings); shared: flank_hurt, flank, hurt, arm, nonviolent
    > In Burma 1988 and South Africa 1952 to 1961, the violent flank hurt.
  - 0.19 `chenoweth-2011-why-civil-resistance-works (2011) Why Civil Resistance Works: The Strategic` [library note; other file; book] at library/bench/chenoweth-2011-why-civil-resistance-works.md:39 (Replication and critique); shared: fall_success, success_rate, resistanc, nonviolent, success, fall
    > The main critique is [anisin-2020-debunking-nonviolent-myths]: coding choices, left-out cases and the handling of unarmed violence inflate the nonviolent success rate. [onken-2021-criticisms-civil-resistance] replies. The author later reported falling suc…

### `library/frontier-2020s/efendic-2022-affect-heuristic-replication.md` (1)

- **A2715** line 40, under `Key findings`; triggers: not reported
  > The replication effect size is not stated in the abstract and is not reported here.
  - 0.29 `andre-2026-narratives-macroeconomy (2026) Narratives about the Macroeconomy` [library note; other file; primary-study] at library/frontier-2020s/andre-2026-narratives-macroeconomy.md:38 (Key findings); shared: effect_size, size, effect
    > Effect sizes were not read on an opened page.
  - 0.28 `shleifer-1997-limits-of-arbitrage (1997) The Limits of Arbitrage` [library note; other file; theory] at library/bench/shleifer-1997-limits-of-arbitrage.md:39 (Key findings); shared: effect_size, size, effect
    > It is a model. The paper reports no effect sizes.
  - (3 more in the JSON)

### `library/frontier-2020s/dahlke-2026-ai-untrustworthy-websites-2024.md` (1)

- **A2665** line 77, under `Replication and critique`; triggers: no outcome data
  > No outcome data: exposure is not shown to change belief or behaviour.
  - 0.28 `cha-2010-million-follower-fallacy (2010) Measuring User Influence in Twitter: The Million ` [library note; other file; primary-study] at library/bench/cha-2010-million-follower-fallacy.md:39 (Replication and critique); shared: belief_behaviour, chang_belief, belief, behaviour, chang
    > Conference paper, one platform, early Twitter data. Retweets and mentions are engagement measures, not proof that anyone changed belief or behaviour. The finding is independent of the Watts group and consistent with [bakshy-2011-everyones-influencer], which…
  - 0.20 `bursztyn-2022-misperceptions-about-others (2022) Misperceptions About Others` [library note; other file; meta-analysis] at library/frontier-2020s/bursztyn-2022-misperceptions-about-others.md:26 (Thesis); shared: chang_belief, belief, behaviour, chang
    > People's beliefs about what others think and do are often wrong, in patterned ways. Correcting those beliefs usually changes the beliefs. It changes behaviour less reliably and often only for a short time.
  - (3 more in the JSON)

### `library/frontier-2020s/gallup-2026-confidence-institutions.md` (1)

- **A2748** line 46, under `What it changes in the map`; triggers: not measured
  > Because peers are not measured, the series cannot show where trust went.
  - 0.28 `cologna-2025-trust-scientists-68-countries (2025) Trust in scientists and their role in so` [library note; other file; large-preregistered] at library/frontier-2020s/cologna-2025-trust-scientists-68-countries.md:44 (Replication and critique); shared: cannot_show, cannot, trust, show, trend
    > The study is one cross-section. It cannot show a trend up or down.
  - 0.16 `carnahan-2007-self-selection (2007) Revisiting the Stanford Prison Experiment: Could Parti` [library note; other file; primary-study] at library/bench/carnahan-2007-self-selection.md:37 (Key findings); shared: cannot_show, cannot, show
    > The authors admit they cannot show that this is what happened at Stanford in 1971.
  - (2 more in the JSON)

### `library/bench/lowenthal-1949-prophets-deceit.md` (1)

- **A1854** line 43, under `Replication and critique`; triggers: no later test
  > The book itself does not test its psychoanalytic reading of the audience; no later test was searched for.
  - 0.28 `ronson-2015-publicly-shamed (2015) So You've Been Publicly Shamed` [library note; other file; book] at library/bench/ronson-2015-publicly-shamed.md:39 (Key findings); shared: book_itself, itself, book, read
    > No numbers are recorded here, because none were read in the book itself.
  - 0.24 `mcphail-1991-madding-crowd (1991) The Myth of the Madding Crowd` [library note; other file; book; design words] at library/core-50/mcphail-1991-madding-crowd.md:37 (Replication and critique); shared: book_itself, journ_sociology, american_journ, american, itself, book
    > The book is itself a critique of Le Bon and his successors. It was reviewed on publication in the American Journal of Sociology (Oliver, DOI 10.1086/229932), Contemporary Sociology (DOI 10.2307/2072197) and Social Forces (Johnson, DOI 10.2307/2579983). The bo…
  - (3 more in the JSON)

### `library/bench/molleman-2014-learning-strategy-differences.md` (1)

- **A1951** line 50, under `Cards that depend on it`; triggers: not tested
  > Conformist transmission (decision-based learners as the likely conformists, an inference not tested in the abstract).
  - 0.28 `doi:10.3390/g12040089, watson-2021` [unlinked mention; other file; 24 mentions] at library/bench/mcelreath-2008-payoff-frequency-strategies.md:44 (Replication and critique); shared: decision_bas, bas_learn, conform, learn, decision, payof
    > Watson and colleagues (2021), Games 12(4), 89, DOI 10.3390/g12040089, abstract opened on OpenAlex, found payoff bias but no conformity in an online social dilemma game, which does not match a shared payoff-then-frequency rule. A partly conflicting result from…
  - 0.24 `henrich-1998-conformist-transmission (1998) The Evolution of Conformist Transmission and t` [library note; other file; theory] at library/bench/henrich-1998-conformist-transmission.md:37 (Key findings); shared: conform_transmission, conform, transmission, differenc
    > No numbers are recorded.
  - (3 more in the JSON)

### `library/frontier-2020s/kelly-2025-rushing-to-judgment.md` (1)

- **A2906** line 92, under `Replication and critique`; triggers: none found
  > None found was a direct rebuttal (searched: OpenAlex list of works citing this DOI, titles scanned on 2026-12-13).
  - 0.28 `doi:10.3758/s13423-025-02827-x, loughnan-2025, seabrooke-2025 (+1 more on the line)` [unlinked mention; other file; in HANDOFF; 4 mentions] at library/frontier-2020s/higham-2024-difference-scores-discernment.md:27 (frontmatter: review); shared: rebut, cit, list
    > - "Both leads (doi 10.3758/s13423-025-02827-x and 10.21203/rs.3.rs-6660774/v1) appear in the OpenAlex citing list; no citing work is titled as a reply or rebuttal."

### `library/bench/luo-2018-agenda-setting-meta.md` (1)

- **A1857** line 45, under `Replication and critique`; triggers: stays open
  > Most pooled studies are cross-sectional, so the direction of influence between media and public stays open in many of them.
  - 0.26 `barbera-2019-who-leads-who-follows (2019) Who Leads? Who Follows? Measuring Issue Attentio` [library note; other file; primary-study] at library/bench/barbera-2019-who-leads-who-follows.md:37 (Key findings); shared: set_effect, agenda_set, agenda, public, media, set
    > The result held after controlling for the agenda-setting effect of the media.

### `methods/simulation.md` (1)

- **A3656** line 69, under `3. The workflow > Step 6. Compare with data`; triggers: no data
  > If no data exist, the result is a hypothesis with a proposed test.
  - 0.26 `weng-2012-competition-memes-attention (2012) Competition among memes in a world with limit` [library note; other file; primary-study] at library/bench/weng-2012-competition-memes-attention.md:26 (Method); shared: agent_bas, bas_model, agent, bas, compar, model
    > An agent-based model compared with Twitter data. Agents post messages on a social network. Each agent can attend to only part of what arrives.
  - 0.19 `barrie-2025-llm-data-leakage (2025) Emergent LLM behaviors are observationally equivalent ` [library note; other file; critique] at library/frontier-2020s/barrie-2025-llm-data-leakage.md:68 (Key findings); shared: agent_bas, bas_model, agent, bas, model
    > They extend the point to all generative agent-based models that try to reproduce known results about human systems.
  - (3 more in the JSON)

### `library/frontier-2020s/beknazar-yuzbashev-2026-toxicity-mental-health.md` (1)

- **A2495** line 141, under `What it changes in the map`; triggers: unreported
  > Political effects of the same intervention are preregistered (affective polarization among them) but unreported.
  - 0.26 `piccardi-2025-feed-reranking (2025) Reranking partisan animosity in algorithmic social med` [library note; other file; large-preregistered] at library/frontier-2020s/piccardi-2025-feed-reranking.md:35 (Key findings); shared: affectiv_polar, affectiv, polar, partisan, chang, content
    > The authors read this as causal evidence that exposure to this content changes affective polarization.
  - 0.21 `request:HANDOFF.md:290` [librarian request; other file] at HANDOFF.md:290 (5. Open librarian requests > 5a. From the phase 5 frontier work > Added 2026-12-19 (recheck batch 3)); shared: affectiv_polar, affectiv, polar, effect, soci_media, media
    > allcott-2020-welfare-effects-social-media: only the abstract was read. Record from the full text which polarization measure fell in 2018; the affective-polarization card and the feeds theme lean on it.
  - (3 more in the JSON)

### `mind/playbooks/tell-herding-from-common-information.md` (1)

- **A3691** line 83, under `Worked example`; triggers: no replication
  > Confidence is low to moderate, because no replication or meta-analysis is in the library.
  - 0.26 `kim-2023-do-analysts-herd (2023) Do Financial Analysts Herd?` [library note; other file; primary-study; design words] at library/frontier-2020s/kim-2023-do-analysts-herd.md:31 (Method); shared: merg, earn_forecast, brokerag, earn, firm, herd
    > They apply this to I/B/E/S earnings forecasts. Brokerage house mergers serve as a natural experiment that changes how many analysts cover a firm.
  - 0.18 `salanti-2024-mental-health-dose-response (2024) Changes in the prevalence of mental health` [library note; other file; meta-analysis] at library/frontier-2020s/salanti-2024-mental-health-dose-response.md:51 (Key findings); shared: confidenc, low
    > The authors rate confidence in the evidence as low to very low.
  - (2 more in the JSON)

### `library/frontier-2020s/liang-2023-vaccine-mobility-107-countries.md` (1)

- **A2961** line 64, under `Replication and critique`; triggers: none found
  > None found is a comment or rebuttal.
  - 0.26 `request:HANDOFF.md:224` [librarian request; other file] at HANDOFF.md:224 (5. Open librarian requests > 5a. From the phase 5 frontier work); shared: vaccin, mobil_increas, human_mobil, vaccin_coverag, coverag, increas
    > [frontier-pandemic-collective-behaviour] A source note for Liang et al. 2023, 'Human mobility increased with vaccine coverage...', J Glob Health, doi 10.7189/jogh.13.06009 (107 countries, Feb 2020 to Feb 2022). (blocking). Why: Without it the theorist cannot…
  - 0.22 `ireland-2026-science-versus-scientists-trust (2026) Scientists held their ground, science ` [library note; other file; primary-study] at library/frontier-2020s/ireland-2026-science-versus-scientists-trust.md:171 (Key findings); shared: vaccin, vaccin_coverag, coverag, country, covid
    > First-dose vaccine coverage, December 2021 (87): 1.16 (−0.47 to 2.78); with regions 1.37 (−1.17 to 3.92).
  - (3 more in the JSON)

### `library/core-50/bail-2021-social-media-prism.md` (1)

- **A2289** line 35, under `Replication and critique`; triggers: still open
  > So the evidence says more cross-cutting exposure does not reliably depolarize; whether it actively backfires is still open.
  - 0.26 `bakshy-2015-ideologically-diverse-news (2015) Exposure to ideologically diverse news and o` [library note; other file; primary-study] at library/bench/bakshy-2015-ideologically-diverse-news.md:36 (Key findings); shared: cut_exposur, cross_cut, cut, cross, exposur, less
    > Algorithmic ranking reduced cross-cutting exposure by less than individual choice did.
  - 0.22 `levy-2021-social-media-news-polarization (2021) Social Media, News Consumption, and Polari` [library note; other file; primary-study] at library/frontier-2020s/levy-2021-social-media-news-polarization.md:50 (Replication and critique); shared: cut_exposur, cross_cut, cut, cross, exposur, polar
    > The author's conclusion is cautious: algorithms may limit cross-cutting exposure and so raise polarization. The link from ranking to attitudes is inferred from two separate findings, not tested in one step. Direct tests of ranking changes found little attitud…
  - (1 more in the JSON)

### `library/frontier-2020s/douven-2026-llm-crowds.md` (1)

- **A2689** line 161, under `What it changes in the map`; triggers: not tested
  > On clean questions a plain equal-weight mean of 15 models still beat every single model, but its margin over the best one was small, read from Figure 1, and not tested in the paper; the median did not beat the best single model.
  - 0.26 `doi:10.5281/zenodo.22589676, sun-2026` [unlinked mention; other file; design words; 3 mentions] at frontier/hypothesis-model-ensembles-share-errors.md:235 (Searched for a direct test); shared: equ_weight, singl_model, best_singl, best, weight, singl
    > Sun 2026 (Zenodo doi 10.5281/zenodo.22589676): one ForecastBench round; the best single model against the medians of 40 superforecasters and 500 public forecasters; equal-weight pools of model and superforecaster median did worse than that median alone. Media…
  - 0.22 `doi:10.1007/978-3-032-11892-9_3, csaszar-2026, husu-2026 (+1 more on the line)` [unlinked mention; other file; in HANDOFF; recorded as: not cited as support; 9 mentions] at frontier/hypothesis-model-ensembles-share-errors.md:151 (What is already tested); shared: singl_model, beat_best, best_singl, beat, best, singl
    > Other near-tests were found without library notes, so they are not cited as support (see the Searched section): a venture tournament run after every model's cut-off, where neither crowd ensembles nor human-AI teams beat the best single model (Csaszar, Peterso…
  - (3 more in the JSON)

### `library/bench/howard-2018-ira-polarization-report.md` (1)

- **A1735** line 82, under `Replication and critique`; triggers: unknown
  > The data set was selected by the platforms, so coverage is unknown.
  - 0.25 `request:HANDOFF.md:572` [librarian request; other file] at HANDOFF.md:572 (5. Open librarian requests > 5b. From the case audits (205 requests across 40 cases)); shared: polar_unit, ira_soci, media_politic, politic_polar, ira, platform
    > Open the full text of Howard et al. 2018, The IRA, Social Media and Political Polarization in the United States, 2012-2018 (https://digitalcommons.unl.edu/senatedocs/1/) and record page locators for platform order, 30 million sharers, April 2017 ad peak ...
  - 0.19 `mueller-2019-russian-interference-report (2019) Report On The Investigation Into Russian I` [library note; other file; report] at library/bench/mueller-2019-russian-interference-report.md:100 (Replication and critique); shared: attitud_effect, individu_level, attitud, level, individu, effect
    > The two individual-level studies in this library that measured attitudes found no measurable attitude effect: [eady-2023-ira-exposure-2016] and [bail-2020-ira-twitter-attitudes]. A third, [dutta-2021-ira-contact-behavior], measured posting behaviour onl…

### `mind/playbooks/explain-a-viral-event.md` (1)

- **A3687** line 52, under `Checks`; triggers: unknown
  > The acceleration point is tied to a dated event or marked unknown.
  - 0.25 `request:HANDOFF.md:479` [librarian request; other file] at HANDOFF.md:479 (5. Open librarian requests > 5b. From the case audits (205 requests across 40 cases)); shared: dat_event, dat, event
    > A dated event record of the attacks on police stations, to settle their order relative to police force
  - 0.22 `request:HANDOFF.md:482` [librarian request; other file] at HANDOFF.md:482 (5. Open librarian requests > 5b. From the case audits (205 requests across 40 cases)); shared: dat_event, dat, event, check
    > Full text or a dated event record of the attacks on police stations (Kadivar and Ketchley 2018, case-study section, open access at DOI 10.1177/2378023118773614). [Note now in library: kadivar-2018-unarmed-collective-violence; check whether the request is done…
  - (1 more in the JSON)

### `exams/exam-intervene-ethically.md` (1)

- **A0384** line 133, under `Q70`; triggers: no source
  > Failures: a queue barrier can become a trap; no source shows how much any one measure lowers deaths.
  - 0.25 `ventre-1981-crowd-ingress (1981) Crowd ingress to places of assembly: summary and proceedi` [library note; other file; report] at library/bench/ventre-1981-crowd-ingress.md:39 (Key findings); shared: queu, publish_door, loudspeak, door_time, workshop, wait
    > Suggested practice: publish door times, inform waiting crowds by loudspeaker, avoid packing people into enclosed areas, break bulk queues into small groups.

### `library/bench/gurcay-2015-social-influence-estimation.md` (1)

- **A1661** line 64, under `What it changes in the map`; triggers: not tested
  > Do not cite this paper for a gain in the crowd's aggregate; that was not tested in the tables read.
  - 0.24 `wolfowicz-2021-radicalization-risk-factors (2021) Cognitive and behavioral radicalization:` [library note; other file; meta-analysis] at library/frontier-2020s/wolfowicz-2021-radicalization-risk-factors.md:242 (Key findings); shared: tabl_read, tabl, read
    > Small mismatches between the text and the tables, noted so readers do not over-read single values:
  - 0.22 `himmelstein-2021-forecasting-forecaster-accuracy (2021) Forecasting forecaster accuracy: C` [library note; other file; primary-study] at library/frontier-2020s/himmelstein-2021-forecasting-forecaster-accuracy.md:49 (Key findings); shared: crowd_aggreg, aggreg, accuracy, crowd
    > The pattern held out of sample (202 forecasters, 64 questions) and improved weighted crowd aggregates.
  - (3 more in the JSON)

### `library/frontier-2020s/sparkman-2022-false-social-reality.md` (1)

- **A3171** line 46, under `What it changes in the map`; triggers: untested
  > It leaves "correction changes behaviour" untested.
  - 0.24 `ogorman-1986-discovery-pluralistic-ignorance (1986) The discovery of pluralistic ignorance` [library note; other file; review] at library/bench/ogorman-1986-discovery-pluralistic-ignorance.md:35 (Replication and critique); shared: chang_behaviour, misperception_common, misperception, common, behaviour, chang
    > The empirical revival it describes is represented by [prentice-1993-pluralistic-ignorance]. Modern large-sample evidence that such misperceptions are common is in [sparkman-2022-false-social-reality] and [bursztyn-2022-misperceptions-about-others]. Doub…
  - 0.17 `request:HANDOFF.md:342 (+4 more on the line)` [librarian request; other file] at HANDOFF.md:342 (5. Open librarian requests > 5b. From the case audits (205 requests across 40 cases)); shared: correction, chang
    > Open the texts of the corrections: 10.1126/science.adu8261 and 10.1126/science.aeh2575 (feed paper), 10.1038/s41586-023-06795-x (Nature paper) and 10.1073/pnas.2607249123 (deactivation paper). Record in the study notes what each one changes.
  - (1 more in the JSON)

### `library/bench/mullen-1994-cohesiveness-decision-quality.md` (1)

- **A1968** line 41, under `Replication and critique`; triggers: no update was found
  > The meta-analysis dates from 1994 and covers a small experimental literature; no update was found in this search.
  - 0.24 `park-1990-groupthink-review (1990) A Review of Research on Groupthink` [library note; other file; review] at library/bench/park-1990-groupthink-review.md:40 (Replication and critique); shared: flag_retraction, retraction, groupthink, flag
    > The theory is [janis-1982-groupthink]. OpenAlex does not flag a retraction.
  - 0.22 `diprete-2006-cumulative-advantage-review (2006) Cumulative Advantage as a Mechanism for In` [library note; other file; review; design words] at library/bench/diprete-2006-cumulative-advantage-review.md:41 (Replication and critique); shared: experiment_literatur, literatur, experiment, lat
    > Causal designs that address this came later, see [bol-2018-matthew-effect-funding] and [van-de-rijt-2014-success-breeds-success]. The founding statement is [merton-1968-matthew-effect]. The review predates most of the experimental literature in this lib…
  - (3 more in the JSON)

### `library/frontier-2020s/bandy-2023-marginally-abusive-exposure.md` (1)

- **A2466** line 83, under `What it changes in the map`; triggers: untested
  > That claim remains untested in this source.
  - 0.24 `brady-2026-redesigning-algorithms-norms (2026) Redesigning algorithms to intervene on soci` [library note; other file; large-preregistered] at library/frontier-2020s/brady-2026-redesigning-algorithms-norms.md:55 (Key findings); shared: pra_post, attack_post, pra, attack, post
    > Does the paper split hostile or attack posts from praise posts? Not in anything read. The perceived-intergroup survey item asks about posts that are biased toward a party, and its examples put praise of one side and criticism of the other in one question (SI…
  - 0.17 `yu-2024-partisanship-social-media (2024) Partisanship on Social Media: In-Party Love Among` [library note; other file; large-preregistered] at library/frontier-2020s/yu-2024-partisanship-social-media.md:49 (Thesis); shared: pra, reward, attack, post, engag
    > Politicians post more praise of their own party than attacks on the other. Their audiences do the opposite of rewarding that balance: attacks on the out-party get more likes and shares.

## 6. Other live statements with a weaker candidate

689 statements whose best fresh candidate is under 0.24, or whose candidates are all named elsewhere in the same file. One entry each: id, line, best candidate and its score. Candidates are in the JSON.

- `applications/marketing/crowd-patterns-in-marketing.md`: A0083 l.71 -> gausby-2015-microsoft-attention-spans 0.17; A0085 l.119 -> london-assembly-2006-7-july-review 0.17
- `applications/sales/crowd-patterns-in-sales.md`: A0089 l.92 -> toyokawa-2019-wisdom-madness-crowds 0.17; A0091 l.119 -> mercier-2017-how-gullible 0.21; A0093 l.143 -> linvill-2020-troll-factories 0.23
- `applications/trading/crowd-patterns-in-markets.md`: A0095 l.79 -> konvalinka-2011-synchronized-arousal-firewal 0.17; A0096 l.87 -> wardlaw-2020-flow-pressure 0.19; A0097 l.90 -> arxiv:2207.13914 0.32; A0099 l.108 -> dorn-2008-correlated-trading 0.22
- `cases/digital/covid-infodemic-2020.md`: A0105 l.55 -> allen-2022 0.16; A0111 l.95 -> rathje-2021-outgroup-animosity 0.23
- `cases/digital/facebook-emotional-contagion-2014.md`: A0113 l.35 -> kramer-2014-facebook-emotional-contagion 0.28; A0115 l.54 -> rosenbusch-2019-emotion-transfer-youtube 0.20; A0117 l.56 -> request:HANDOFF.md:511 0.16; A0118 l.68 -> flick-2015-informed-consent-facebook 0.30; A0119 l.74 -> meyer-2004-protest-opportunities 0.17; A0120 l.86 -> request:HANDOFF.md:511 0.26; A0121 l.88 -> request:HANDOFF.md:511 0.22
- `cases/digital/ice-bucket-challenge-2014.md`: A0123 l.54 -> request:HANDOFF.md:558 0.26; A0124 l.58 -> rathje-2025-unfollowing-hyperpartisan-influe 0.17; A0128 l.87 -> request:HANDOFF.md:558 0.17; A0129 l.88 -> request:HANDOFF.md:558 0.27; A0130 l.88 -> request:HANDOFF.md:558 0.26; A0131 l.89 -> request:HANDOFF.md:558 0.20; A0132 l.90 -> pressgrove-2017-what-is-contagious 0.33; A0133 l.98 -> ni-2014-ice-bucket-transmissibility 0.22; A0134 l.100 -> request:HANDOFF.md:558 0.23; A0135 l.115 -> request:HANDOFF.md:558 0.18; A0136 l.115 -> request:HANDOFF.md:558 0.24
- `cases/digital/ira-troll-farm-2016.md`: A0137 l.138 -> us-senate-2021-capitol-attack-security-revie 0.19; A0141 l.165 -> kelly-2025-rushing-to-judgment 0.21; A0142 l.169 -> pmc:6955293 0.30; A0144 l.179 -> barroso-2022-crowding-momentum 0.18; A0148 l.189 -> kelly-2025-rushing-to-judgment 0.22; A0149 l.189 -> esser-1998-groupthink-review 0.18; A0150 l.212 -> howard-2018-ira-polarization-report 0.20
- `cases/digital/justine-sacco-2013.md`: A0154 l.94 -> meyer-2004-protest-opportunities 0.21; A0155 l.95 -> request:HANDOFF.md:564 0.17; A0156 l.96 -> meyer-2004-protest-opportunities 0.24; A0157 l.98 -> ronson-2015-publicly-shamed 0.54; A0158 l.100 -> meyer-2004-protest-opportunities 0.19; A0159 l.101 -> meyer-2004-protest-opportunities 0.17; A0160 l.123 -> request:HANDOFF.md:564 0.19; A0162 l.137 -> request:HANDOFF.md:564 0.21
- `cases/digital/kony-2012.md`: A0167 l.52 -> goel-2012-diffusion-structure 0.17
- `cases/digital/qanon-2017-2021.md`: A0178 l.150 -> doi:10.1093/pnasnexus/pgad346 0.21; A0179 l.150 -> doi:10.1093/pnasnexus/pgad346 0.18
- `cases/digital/tiktok-tics-2021.md`: A0180 l.63 -> radhakrishnan-2022-pediatric-ed-mental-healt 0.30; A0181 l.65 -> hull-2021-tics-tiktok 0.22
- `cases/digital/war-of-the-worlds-1938.md`: A0184 l.79 -> potter-2003-letters-fcc-war-worlds 0.22
- `cases/markets/bitcoin-bubble-2017.md`: A0187 l.47 -> ssrn:3182169 0.28
- `cases/markets/crypto-cycle-2021.md`: A0189 l.107 -> auer-2022 0.21; A0192 l.135 -> briola-2023 0.17
- `cases/markets/dot-com-bubble-2000.md`: A0196 l.58 -> iacopini-2022-critical-mass-groups 0.20
- `cases/markets/flash-crash-2010.md`: A0200 l.55 -> request:HANDOFF.md:377 0.22; A0202 l.83 -> request:HANDOFF.md:382 0.48
- `cases/markets/gamestop-2021.md`: A0205 l.127 -> meyer-2004-protest-opportunities 0.22
- `cases/markets/silicon-valley-bank-run-2023.md`: A0212 l.305 -> request:HANDOFF.md:274 0.22
- `cases/markets/south-sea-bubble-1720.md`: A0214 l.50 -> doi:10.1111/j.1468-0289.2007.00379.x 0.23; A0215 l.80 -> doi:10.1111/j.1468-0289.2007.00379.x 0.23
- `cases/markets/tulip-mania-1637.md`: A0218 l.31 -> arxiv:2101.08750 0.21; A0222 l.79 -> garber-1989-tulipmania 0.20; A0225 l.107 -> mackay-1841-delusions 0.29
- `cases/markets/us-housing-bubble-2008.md`: A0228 l.119 -> aliber-2023-manias-panics-crashes 0.17
- `cases/markets/wall-street-crash-1929.md`: A0232 l.47 -> cipriani-2024-tracing-bank-runs 0.23; A0233 l.68 -> notturno-2013-soros-popper 0.20; A0234 l.79 -> brunnermeier-2005-predatory-trading 0.17
- `cases/movements/black-lives-matter-2020.md`: A0237 l.85 -> request:HANDOFF.md:459 0.40; A0238 l.89 -> request:HANDOFF.md:464 0.26; A0239 l.89 -> request:HANDOFF.md:464 0.28; A0240 l.108 -> fcic-2011-financial-crisis-inquiry-report 0.22
- `cases/movements/capitol-january-6-2021.md`: A0241 l.67 -> request:HANDOFF.md:517 0.19; A0242 l.71 -> hackenburg-2025-levers-political-persuasion 0.22; A0243 l.73 -> cheng-2014-wall-street-housing-bubble 0.19; A0244 l.75 -> dim-2025-social-media-analysts-skill 0.17; A0245 l.88 -> us-senate-2021-capitol-attack-security-revie 0.21; A0246 l.89 -> steffens-2021-leader-prototypicality 0.20
- `cases/movements/freedom-summer-1964.md`: A0248 l.73 -> mcadam-1993-social-ties-activism 0.22
- `cases/movements/gezi-park-2013.md`: A0253 l.97 -> cologna-2025-trust-scientists-68-countries 0.17; A0254 l.101 -> demirel-pegg-2018-gezi-escalation 0.26; A0255 l.122 -> meyer-2004-protest-opportunities 0.18; A0257 l.131 -> commission-2013 0.17
- `cases/movements/gilets-jaunes-2018.md`: A0261 l.84 -> meyer-2004-protest-opportunities 0.20; A0262 l.104 -> chacoma-2015-opinion-experiments 0.21; A0263 l.117 -> hassanpour-2014-media-disruption 0.22
- `cases/movements/hong-kong-protests-2019.md`: A0264 l.66 -> urman-2021-telegram-hong-kong 0.23; A0265 l.90 -> stott-2020-patterns-disorder-hong-kong 0.28
- `cases/movements/leipzig-monday-demonstrations-1989.md`: A0267 l.74 -> lohmann-1994-informational-cascades 0.18
- `cases/movements/occupy-wall-street-2011.md`: A0270 l.84 -> allcott-2020-welfare-effects-social-media 0.22; A0271 l.100 -> request:HANDOFF.md:506 0.21; A0272 l.105 -> knuckey-2012-suppressing-protest 0.23; A0273 l.127 -> chenoweth-2020-future-nonviolent-resistance 0.23
- `cases/movements/tahrir-square-2011.md`: A0275 l.54 -> ketchley-2014-army-people-one-hand 0.20; A0276 l.58 -> request:HANDOFF.md:479 0.39; A0278 l.87 -> doi:10.1017/s0003055423000230 0.17; A0279 l.98 -> kuran-1991-now-out-of-never 0.23
- `cases/movements/tea-party-2009.md`: A0282 l.60 -> williamson-2011-tea-party-remaking 0.46; A0283 l.72 -> centola-2018-tipping-points 0.17
- `cases/physical/astroworld-2021.md`: A0286 l.50 -> request:HANDOFF.md:539 0.21; A0287 l.62 -> request:HANDOFF.md:536 0.18; A0290 l.77 -> barroso-2022-crowding-momentum 0.16; A0293 l.87 -> meyer-2004-protest-opportunities 0.23; A0296 l.109 -> ssrn:5096194 0.18
- `cases/physical/itaewon-crush-2022.md`: A0299 l.31 -> un-hrc-2023-korea-concluding-observations 0.21; A0302 l.70 -> choi-2025-itaewon-bystander-cpr 0.26
- `cases/physical/london-bombings-2005.md`: A0304 l.45 -> request:HANDOFF.md:542 0.37; A0307 l.70 -> drury-2009-london-bombings 0.16; A0309 l.81 -> doi:10.1097/dmp.0b013e3181c5b494 0.20
- `cases/physical/london-riots-2011.md`: A0310 l.51 -> request:HANDOFF.md:479 0.23; A0313 l.90 -> lehoucq-2016-does-nonviolence-work 0.17
- `cases/physical/love-parade-2010.md`: A0315 l.48 -> request:HANDOFF.md:438 0.39
- `cases/physical/mina-hajj-crush-2015.md`: A0317 l.28 -> saudi-moh-2015-mina-statements 0.27; A0320 l.46 -> request:HANDOFF.md:479 0.19; A0323 l.72 -> meyer-2004-protest-opportunities 0.17; A0325 l.73 -> campbell-2010-getting-it-wrong 0.18; A0326 l.78 -> meyer-2004-protest-opportunities 0.21; A0327 l.97 -> doi:10.3390/g12040089 0.24
- `cases/physical/st-pauls-riot-1980.md`: A0328 l.36 -> echr-2019-kavala-v-turkey 0.23; A0329 l.51 -> request:HANDOFF.md:453 0.27; A0330 l.55 -> request:HANDOFF.md:453 0.20; A0333 l.78 -> reicher-1984-st-pauls 0.26; A0334 l.99 -> maguire-2015-protest-policing 0.23
- `cases/physical/the-who-cincinnati-1979.md`: A0335 l.51 -> request:HANDOFF.md:442 0.22
- `exams/exam-evidence-and-dead-claims.md`: A0340 l.123 -> allport-1924-social-psychology 0.19; A0344 l.183 -> swire-thompson-2020-backfire-review 0.22; A0346 l.193 -> brady-2017-moral-contagion 0.23; A0349 l.203 -> desmet-2022-psychology-totalitarianism 0.18; A0350 l.203 -> desmet-2022-psychology-totalitarianism 0.17
- `exams/exam-explain-markets-and-digital.md`: A0360 l.61 -> mcclure-2017-tulipmania-timing 0.23; A0361 l.70 -> eaton-2022-brokerage-outages 0.17; A0362 l.79 -> wardlaw-2020-flow-pressure 0.21; A0363 l.80 -> fletcher-2024-understanding-mass-panic 0.18; A0367 l.133 -> sec-2021-gamestop-staff-report 0.21; A0373 l.196 -> ruck-2019-ira-twitter-polls 0.16
- `exams/exam-explain-physical-and-movements.md`: A0375 l.91 -> request:HANDOFF.md:536 0.17; A0376 l.100 -> murray-2024-astroworld-crisis-management 0.18; A0377 l.101 -> salamati-2016-mina-stampede-intervention 0.24; A0378 l.145 -> osc-2015-reproducibility 0.16; A0380 l.181 -> stott-2017-tottenham-hackney-riots 0.17; A0381 l.181 -> arxiv:2008.01273 0.20
- `exams/exam-intervene-ethically.md`: A0385 l.142 -> rose-2023-speed-size-bank-runs 0.17
- `exams/exam-predict-and-forecast.md`: A0387 l.80 -> choi-2024-itaewon-victim-blaming 0.18; A0388 l.97 -> perrin-1981-asch-child-of-time 0.17; A0389 l.142 -> doi:10.1287/mnsc.2023.02887 0.21; A0390 l.142 -> dworschak-2023 0.17; A0392 l.178 -> doi:10.1287/mnsc.2023.02887 0.16
- `forecasts/reasoning-2026-12.md`: A0397 l.60 -> efendic-2022-affect-heuristic-replication 0.23; A0399 l.66 -> lewandowsky-2019-science-by-social-media 0.21; A0400 l.240 -> tarde-1890-laws-of-imitation 0.22
- `frontier/frontier-collective-intelligence-and-forecasting.md`: A0404 l.178 -> luskin-2022-deliberative-distortions 0.17; A0405 l.178 -> mercier-2022-discussion-crowds-wiser 0.24
- `frontier/frontier-crowd-safety-and-dynamics.md`: A0420 l.190 -> doi:10.1371/journal.pone.0299950 0.43; A0421 l.190 -> doi:10.1371/journal.pone.0299950 0.64; A0424 l.192 -> doi:10.14311/app.2026.57.0246 0.28; A0429 l.193 -> doi:10.1038/s42005-024-01646-1 0.18; A0432 l.195 -> ammon-1999-crowd-management-practices 0.20
- `frontier/frontier-feeds-and-polarization.md`: A0443 l.188 -> bandy-2023-marginally-abusive-exposure 0.33; A0455 l.218 -> brady-2023-algorithm-mediated-social-learnin 0.24
- `frontier/frontier-generative-ai-and-synthetic-crowds.md`: A0457 l.327 -> carrillo-2026-talk2ai-llm-persuasion 0.25
- `frontier/frontier-misinformation-and-correction.md`: A0474 l.236 -> maertens-2021-long-term-inoculation 0.17; A0477 l.249 -> costello-2024-ai-conspiracy-dialogues 0.23; A0489 l.269 -> dahlke-2026-ai-untrustworthy-websites-2024 0.24; A0490 l.272 -> doi:10.1145/3799682.3840957 0.26
- `frontier/frontier-movements-and-mobilization.md`: A0494 l.199 -> chenoweth-2011-why-civil-resistance-works 0.21; A0497 l.203 -> doi:10.1038/s41598-022-10070-w 0.19; A0507 l.220 -> diprete-2006-cumulative-advantage-review 0.19
- `frontier/frontier-pandemic-collective-behaviour.md`: A0511 l.265 -> mueller-vahl-2022-social-media-illness 0.31; A0520 l.296 -> cialdini-2021-influence 0.18
- `frontier/frontier-retail-investors-and-social-finance.md`: A0522 l.161 -> arxiv:2612.14298 0.20
- `frontier/hypothesis-ai-persuasion-attention-cap.md`: A0531 l.124 -> altay-2026-misinformation-prevalence-review 0.18; A0535 l.133 -> doi:10.1177/19401612251342679 0.21
- `frontier/hypothesis-ai-persuasion-edge-fades.md`: A0553 l.216 -> doi:10.1093/pnasnexus/pgag066 0.35; A0555 l.228 -> doi:10.1093/pnasnexus/pgag066 0.22; A0556 l.230 -> doi:10.1093/pnasnexus/pgag066 0.24; A0557 l.234 -> doi:10.1093/pnasnexus/pgag066 0.25; A0558 l.256 -> doi:10.1093/pnasnexus/pgag066 0.28; A0569 l.290 -> doi:10.1093/pnasnexus/pgag066 0.24; A0570 l.292 -> carrillo-2026-talk2ai-llm-persuasion 0.29
- `frontier/hypothesis-blind-first-forecast-gain.md`: A0571 l.111 -> arxiv:2603.29866 0.21; A0573 l.116 -> schoenegger-2024-silicon-crowd 0.18; A0574 l.120 -> arxiv:2612.14298 0.23; A0577 l.147 -> bandy-2023-marginally-abusive-exposure 0.18
- `frontier/hypothesis-exchange-helps-mean-hurts-vote.md`: A0582 l.85 -> becker-2021-crowd-classification 0.20; A0583 l.87 -> asch-1956-minority-of-one 0.19; A0585 l.96 -> becker-2021-crowd-classification 0.23; A0586 l.120 -> frye-2017-putin-popularity 0.21; A0587 l.122 -> asch-1956-minority-of-one 0.19
- `frontier/hypothesis-fact-check-selection-spread-gap.md`: A0592 l.100 -> mosleh-2025-news-quality-seven-platforms 0.34; A0593 l.101 -> doi:10.1609/icwsm.v18i1.31387 0.23; A0594 l.103 -> mosleh-2025-news-quality-seven-platforms 0.24; A0597 l.130 -> mosleh-2025-news-quality-seven-platforms 0.24
- `frontier/hypothesis-finfluencer-audience-ignores-accuracy.md`: A0601 l.86 -> openalex:w4368249759 0.28; A0602 l.88 -> almaatouq-2020-adaptive-networks 0.21; A0604 l.96 -> openalex:w4368249759 0.17; A0605 l.99 -> openalex:w4368249759 0.24; A0607 l.126 -> openalex:w4368249759 0.19; A0608 l.128 -> doi:10.1007/s11142-026-10004-1 0.21; A0609 l.130 -> openalex:w4368249759 0.18; A0610 l.130 -> pmid:42203878 0.18
- `frontier/hypothesis-forum-fame-dilutes-signal.md`: A0616 l.224 -> jin-2026-learning-digital-crowd 0.25; A0619 l.255 -> request:HANDOFF.md:206 0.17; A0622 l.256 -> request:HANDOFF.md:206 0.24; A0633 l.294 -> cookson-2024-social-signal 0.23
- `frontier/hypothesis-fresh-falsehood-discernment-gap.md`: A0634 l.113 -> aslett-2023-online-search-misinformation 0.24; A0636 l.121 -> pmc:10794132 0.23; A0637 l.124 -> aslett-2023-online-search-misinformation 0.24; A0638 l.128 -> doi:10.1038/s41598-026-39555-8 0.17; A0639 l.132 -> doi:10.1038/s41598-026-39555-8 0.21; A0640 l.154 -> aslett-2023-online-search-misinformation 0.20; A0641 l.156 -> aslett-2023-online-search-misinformation 0.23
- `frontier/hypothesis-hostile-content-dose.md`: A0646 l.171 -> rathje-2025-unfollowing-hyperpartisan-influe 0.21; A0647 l.172 -> registry:aearctr-0013997 0.24; A0650 l.180 -> beknazar-yuzbashev-2026-toxicity-mental-heal 0.23; A0651 l.189 -> arxiv:2612.14298 0.21; A0652 l.192 -> registry:aearctr-0013997 0.21; A0653 l.192 -> greenwood-2022-predictable-financial-crises 0.21; A0654 l.193 -> registry:aearctr-0013997 0.37; A0655 l.193 -> registry:aearctr-0013997 0.23; A0656 l.194 -> registry:aearctr-0013997 0.19; A0657 l.203 -> registry:aearctr-0013997 0.23; A0659 l.233 -> frye-2017-putin-popularity 0.17; A0660 l.235 -> rathje-2025-unfollowing-hyperpartisan-influe 0.18; A0661 l.239 -> stray-2026-prosocial-ranking-challenge 0.17; A0669 l.265 -> registry:aearctr-0013997 0.42; A0670 l.265 -> registry:aearctr-0013997 0.28
- `frontier/hypothesis-hostility-edge-from-ranking.md`: A0671 l.240 -> pmid:42203878 0.18; A0673 l.247 -> gauthier-2026-x-feed-algorithm 0.21; A0675 l.251 -> pmid:42203878 0.28; A0676 l.256 -> doi:10.1007/s11109-025-10115-6 0.34; A0679 l.281 -> brady-2026-redesigning-algorithms-norms 0.22; A0680 l.283 -> pmid:42203878 0.16
- `frontier/hypothesis-identity-tags-block-tipping.md`: A0690 l.100 -> centola-2018-tipping-points 0.24; A0691 l.109 -> centola-2018-tipping-points 0.24; A0692 l.111 -> arxiv:2609.25194 0.50; A0694 l.136 -> centola-2018-tipping-points 0.24; A0697 l.185 -> centola-2018-tipping-points 0.25
- `frontier/hypothesis-model-ensembles-share-errors.md`: A0698 l.141 -> doi:10.1098/rstb.2024.0456 0.24; A0700 l.147 -> spiro-2026-oracles-fingerprint 0.17; A0702 l.153 -> douven-2026-llm-crowds 0.19; A0703 l.158 -> karger-2025-forecastbench 0.44; A0704 l.160 -> abels-2025-hybrid-human-llm-crowds 0.30; A0705 l.165 -> arxiv:2608.24001 0.21; A0706 l.194 -> schoenegger-2024-silicon-crowd 0.18; A0708 l.211 -> spiro-2026-oracles-fingerprint 0.19; A0719 l.249 -> khiani-2026-correlated-minds-prereg 0.21; A0720 l.249 -> arxiv:2606.29661 0.18
- `frontier/hypothesis-network-level-feed-effects.md`: A0721 l.101 -> doi:10.1093/restud/rdag099 0.36; A0722 l.101 -> doi:10.1093/restud/rdag099 0.41; A0725 l.131 -> doi:10.1093/restud/rdag099 0.19; A0727 l.140 -> oswald-2025 0.16; A0737 l.162 -> braghieri-2022-social-media-mental-health 0.20
- `frontier/hypothesis-oscillation-onset-warning.md`: A0740 l.117 -> doi:10.23919/icact68090.2026.11431437 0.24; A0741 l.118 -> request:HANDOFF.md:425 0.17; A0743 l.121 -> doi:10.51685/jqd.2023.004 0.19; A0745 l.124 -> doi:10.1016/j.ssci.2026.107537 0.17; A0746 l.127 -> doi:10.1016/j.ssci.2026.107537 0.24; A0748 l.150 -> arxiv:2608.17625 0.20; A0754 l.176 -> fruin-1971-pedestrian-planning 0.19; A0755 l.178 -> gerlach-2021-loveparade-ursachen 0.27
- `frontier/hypothesis-police-force-next-week-turnout.md`: A0757 l.94 -> kishi-2020-acled-summer-demonstrations 0.27; A0758 l.96 -> doi:10.1080/03050629.2023.2149513 0.20; A0760 l.98 -> castro-2022-deterrence-or-defiance 0.18; A0761 l.99 -> doi:10.1080/03050629.2023.2149513 0.39; A0763 l.101 -> request:HANDOFF.md:464 0.20; A0766 l.106 -> bangladesh-2024 0.29; A0767 l.108 -> kishi-2020-acled-summer-demonstrations 0.32; A0768 l.111 -> doi:10.2466/pr0.1996.78.1.271 0.20
- `frontier/hypothesis-protest-news-not-calls.md`: A0772 l.106 -> doi:10.1017/s0003055423000230 0.18; A0773 l.107 -> mateo-2022-belarus-pre-existing-networks 0.23; A0774 l.109 -> kadivar-2024-online-calls-iran 0.18; A0777 l.113 -> doi:10.1177/14614448261445077 0.34; A0778 l.118 -> doi:10.1177/14614448261445077 0.36; A0781 l.145 -> doi:10.1177/14614448261445077 0.24; A0782 l.155 -> grechanaya-2026-belarus-telegram-leaders 0.18
- `frontier/hypothesis-run-chatter-follows-large-exits.md`: A0786 l.168 -> liu-2026-terra-luna-run 0.25; A0787 l.171 -> rose-2023-speed-size-bank-runs 0.20; A0790 l.184 -> liu-2026-terra-luna-run 0.23; A0791 l.186 -> liu-2026-terra-luna-run 0.21; A0796 l.201 -> barber-2008-all-that-glitters 0.18; A0799 l.215 -> cookson-2026-social-media-bank-run 0.16; A0800 l.220 -> dutta-2021-ira-contact-behavior 0.17
- `frontier/hypothesis-science-trust-fall-is-partisan.md`: A0809 l.285 -> doi:10.3389/fcomm.2026.1975700 0.34; A0811 l.292 -> doi:10.1177/09636625241302970 0.28; A0812 l.295 -> doi:10.1093/poq/nfaf059 0.58; A0814 l.299 -> doi:10.1080/1369118x.2024.2413121 0.35; A0816 l.321 -> cologna-2025-trust-scientists-68-countries 0.26; A0817 l.323 -> ireland-2026-science-versus-scientists-trust 0.26; A0819 l.327 -> liang-2023-vaccine-mobility-107-countries 0.20; A0829 l.353 -> doi:10.3389/fcomm.2026.1975700 0.26; A0830 l.353 -> doi:10.1080/1369118x.2024.2413121 0.31; A0831 l.353 -> doi:10.1080/1369118x.2024.2413121 0.37
- `frontier/hypothesis-staff-guidance-cuts-delay.md`: A0832 l.116 -> doi:10.1016/j.dibe.2026.101104 0.19; A0833 l.120 -> proulx-1991-underground-evacuation-messages 0.40; A0838 l.141 -> doi:10.1016/j.dibe.2026.101104 0.24; A0840 l.181 -> van-der-wal-2021-incident-videos 0.26
- `frontier/hypothesis-stockpiling-follows-announcements.md`: A0844 l.175 -> doi:10.24055/kaps.28.2.12 0.67; A0846 l.185 -> chua-2024 0.18; A0848 l.192 -> chua-2024 0.18; A0864 l.240 -> doi:10.1016/j.jbankfin.2023.107038 0.18
- `frontier/hypothesis-superspreader-supply-substitution.md`: A0865 l.163 -> doi:10.1038/s41598-022-10070-w 0.20; A0868 l.200 -> jaidka-2026-elite-effect 0.18; A0869 l.202 -> doi:10.1038/s41598-022-10070-w 0.21; A0871 l.205 -> grinberg-2019-fake-news-twitter 0.21; A0872 l.207 -> beknazar-yuzbashev-2025-toxic-content-engage 0.24
- `frontier/hypothesis-synthetic-majority-perception.md`: A0886 l.114 -> doi:10.3389/fsoc.2026.2018911 0.59; A0887 l.117 -> doi:10.1145/3799682.3840957 0.18; A0888 l.118 -> doi:10.1145/3799682.3840957 0.34; A0891 l.122 -> doi:10.1145/3799682.3840957 0.28; A0894 l.127 -> doi:10.3389/fsoc.2026.2018911 0.30; A0897 l.149 -> doi:10.1145/3799682.3840957 0.25; A0898 l.151 -> doi:10.1145/3799682.3840957 0.29; A0908 l.181 -> doi:10.1145/3799682.3840957 0.30
- `frontier/hypothesis-tic-wave-recedes-with-restrictions.md`: A0910 l.203 -> doi:10.5334/tohm.1165 0.40; A0911 l.203 -> doi:10.5334/tohm.1165 0.36; A0912 l.212 -> hull-2021-tics-tiktok 0.18; A0913 l.232 -> pew-2012-viral-kony-video 0.20; A0915 l.234 -> martino-2022-functional-tic-registry 0.20
- `frontier/hypothesis-warning-to-stop-interval.md`: A0929 l.167 -> edelmann-2026-stadium-crushes 0.32; A0930 l.171 -> ssrn:5096194 0.58; A0932 l.180 -> doi:10.61511/sudeij.v1i1.2024.633 0.21; A0933 l.203 -> edelmann-2026-stadium-crushes 0.20; A0934 l.205 -> doi:10.1016/j.ssci.2026.107412 0.23; A0939 l.223 -> doi:10.1016/j.ssci.2026.107412 0.18; A0940 l.230 -> doi:10.1016/j.ssci.2026.107412 0.29
- `frontier/review.md`: A0949 l.633 -> shen-2025-forced-selective-propaganda 0.19; A0950 l.638 -> registry:aearctr-0013997 0.26; A0951 l.638 -> tang-2026-short-form-video 0.20; A0959 l.667 -> mueller-vahl-2022-social-media-illness 0.30; A0972 l.723 -> doi:10.5465/amproc.2026.22294abstract 0.25; A0988 l.768 -> ruggeri-2020-prospect-theory-replication 0.20; A0996 l.824 -> doi:10.23919/jsc.2026.0005 0.24; A1001 l.853 -> maertens-2021-long-term-inoculation 0.17
- `ledger/claims/algorithms-drive-polarization.md`: A1030 l.77 -> boxell-2024-cross-country-affective-polariza 0.28; A1031 l.87 -> tetlock-2005-expert-political-judgment 0.18
- `ledger/claims/anonymity-makes-crowds-antisocial.md`: A1038 l.34 -> kakhbod-2023-finfluencers 0.20
- `ledger/claims/automatic-obedience.md`: A1039 l.31 -> gauthier-2026-x-feed-algorithm 0.24
- `ledger/claims/bystander-apathy.md`: A1044 l.30 -> philpot-2020-cctv-intervention 0.24
- `ledger/claims/collective-effervescence-bonds-ritual-crowds.md`: A1046 l.33 -> letexier-2019-debunking-spe 0.19
- `ledger/claims/committed-minorities-flip-conventions.md`: A1047 l.158 -> ashery-2025-llm-conventions 0.25; A1049 l.168 -> petherick-2021-pandemic-fatigue-adherence 0.21
- `ledger/claims/complex-contagion.md`: A1050 l.22 -> zeif-2022-loss-aversion-small-losses 0.23; A1051 l.28 -> centola-2010-online-network-experiment 0.21
- `ledger/claims/conformist-and-prestige-biased-learning.md`: A1052 l.28 -> mullen-1992-ingroup-bias-meta 0.22
- `ledger/claims/crowd-crushes-come-from-density-not-panic.md`: A1059 l.112 -> liang-2024-seoul-crowd-crush 0.57
- `ledger/claims/crowd-wisdom-needs-independence.md`: A1062 l.53 -> becker-2021-crowd-classification 0.23
- `ledger/claims/crowds-follow-shared-identity-and-norms.md`: A1064 l.28 -> roos-2024-narratives-economics 0.23
- `ledger/claims/dense-crowds-move-collectively-without-intent.md`: A1066 l.25 -> ma-2013-crowd-quakes 0.36
- `ledger/claims/ego-depletion.md`: A1069 l.27 -> chan-2017-debunking-meta 0.17
- `ledger/claims/emotional-contagion-through-feeds.md`: A1070 l.20 -> panger-2015-reassessing-facebook-experiment 0.24
- `ledger/claims/exchange-after-first-estimates-helps.md`: A1071 l.105 -> surowiecki-2004-wisdom-of-crowds 0.21; A1072 l.107 -> jegadeesh-2010-do-analysts-herd 0.24; A1073 l.109 -> becker-2019-wisdom-partisan-crowds 0.53
- `ledger/claims/false-news-spreads-faster-than-true.md`: A1079 l.17 -> manning-2007-kitty-genovese 0.19; A1080 l.23 -> da-2020-harnessing-wisdom-crowds 0.22
- `ledger/claims/forecasting-skill-is-real-and-trainable.md`: A1083 l.74 -> mellers-2014-forecasting-tournament 0.43; A1085 l.79 -> pmc:7333631 0.44
- `ledger/claims/groupthink-causes-fiascos.md`: A1089 l.26 -> park-2000-groupthink-empirical 0.41
- `ledger/claims/identity-first-sorting-by-feeds.md`: A1093 l.37 -> cinelli-2021-echo-chamber-effect 0.24; A1094 l.39 -> kleinberg-2023-inconsistent-preferences-enga 0.24
- `ledger/claims/identity-leadership.md`: A1096 l.23 -> barreto-2017-prototypical-leaders 0.33; A1097 l.25 -> bikhchandani-2024-cascades-social-learning 0.23
- `ledger/claims/indiscriminate-policing-escalates-crowd-conflict.md`: A1100 l.30 -> yu-2024-partisanship-social-media 0.20
- `ledger/claims/lasting-isolation-residue.md`: A1108 l.71 -> kennedy-2023-trust-scientists-decline 0.19
- `ledger/claims/llms-persuade-as-well-as-humans.md`: A1112 l.210 -> dorn-2008-correlated-trading 0.17
- `ledger/claims/mass-formation-psychosis.md`: A1115 l.17 -> bail-2021-social-media-prism 0.24; A1116 l.17 -> bail-2021-social-media-prism 0.23; A1117 l.17 -> luo-2018-agenda-setting-meta 0.21; A1119 l.23 -> desmet-2022-psychology-totalitarianism 0.28
- `ledger/claims/mass-panic-in-disasters-is-rare.md`: A1121 l.23 -> doi:10.1057/palgrave.jphp.3200088 0.21; A1122 l.23 -> quarantelli-1954-panic 0.37
- `ledger/claims/mass-social-media-induced-illness.md`: A1126 l.27 -> hull-2021-tics-tiktok 0.20
- `ledger/claims/moral-outgroup-content-spreads-further.md`: A1127 l.70 -> brady-2017-moral-contagion 0.49
- `ledger/claims/network-contagion-of-obesity-and-happiness.md`: A1132 l.28 -> card-2011-family-violence-football 0.23
- `ledger/claims/nonviolent-campaigns-succeed-more-often.md`: A1136 l.21 -> brackley-2025-panic-buying-newspapers 0.17
- `ledger/claims/outrage-is-socially-reinforced-online.md`: A1139 l.31 -> doi:10.1002/ejsp.2420250402 0.17
- `ledger/claims/parasocial-crowds-synchronize-like-physical-ones.md`: A1142 l.22 -> drury-2016-chile-earthquake 0.19; A1143 l.22 -> thomas-2023-disrupting-hate-deplatforming 0.21
- `ledger/claims/pluralistic-ignorance-is-common-and-correctable.md`: A1145 l.27 -> cookson-2024-social-signal 0.18
- `ledger/claims/prebunking-durability.md`: A1151 l.77 -> martinovici-2026-forecasting-collaborative-r 0.19
- `ledger/claims/preference-falsification-and-sudden-cascades.md`: A1152 l.17 -> kuran-1991-now-out-of-never 0.29
- `ledger/claims/rational-herding-and-fragile-cascades.md`: A1154 l.24 -> hong-2000-analysts-career-concerns 0.19
- `ledger/claims/retail-attention-herds-predict-poor-returns.md`: A1156 l.28 -> barreto-2017-prototypical-leaders 0.21
- `ledger/claims/short-form-video-shortens-attention.md`: A1157 l.17 -> chiossi-2023-short-form-videos-prospective-m 0.25; A1159 l.27 -> chiossi-2023-short-form-videos-prospective-m 0.22
- `ledger/claims/shorter-attention-wave-half-life.md`: A1160 l.21 -> arxiv:2008.01273 0.19
- `ledger/claims/social-influence-makes-hits-unpredictable.md`: A1164 l.26 -> macy-2019-opinion-cascades 0.29; A1166 l.35 -> arxiv:1606.06140 0.33
- `ledger/claims/social-media-harms-teen-mental-health.md`: A1167 l.22 -> lemahieu-2025-social-media-abstinence 0.18
- `ledger/claims/social-media-lowers-protest-coordination-costs.md`: A1168 l.48 -> enikolopov-2020-social-media-protest 0.18
- `ledger/claims/spiral-of-silence.md`: A1169 l.17 -> katz-1955-personal-influence 0.22; A1171 l.25 -> glynn-1997-spiral-silence-meta 0.26
- `ledger/claims/stanford-prison-experiment-roles-create-cruelty.md`: A1172 l.19 -> cipriani-2005-herd-behavior-laboratory-marke 0.21
- `ledger/claims/the-3-5-percent-rule.md`: A1174 l.24 -> chenoweth-2011-why-civil-resistance-works 0.27; A1175 l.26 -> granovetter-1978-threshold 0.21
- `ledger/claims/the-38-genovese-witnesses.md`: A1178 l.21 -> frey-2021-sequential-wisdom 0.17
- `ledger/claims/the-8-second-attention-span.md`: A1183 l.32 -> kumar-2006-retail-sentiment-comovement 0.23; A1184 l.40 -> gausby-2015-microsoft-attention-spans 0.29
- `ledger/claims/the-group-mind.md`: A1186 l.29 -> allport-1924-social-psychology 0.22
- `ledger/claims/troll-farms-shift-opinion.md`: A1188 l.109 -> eady-2023-ira-exposure-2016 0.45; A1189 l.111 -> ibrahim-2026-tiktok-partisan-skew 0.17
- `ledger/claims/tulip-mania-as-economic-catastrophe.md`: A1200 l.30 -> goldgar-2007-tulipmania 0.49
- `ledger/claims/untrustworthy-source-volume-is-concentrated.md`: A1204 l.40 -> altay-2026-misinformation-prevalence-review 0.22
- `ledger/claims/war-of-the-worlds-mass-panic.md`: A1206 l.23 -> kontalexi-2026-mean-vs-median 0.23
- `ledger/claims/weak-ties-carry-novel-opportunities.md`: A1208 l.31 -> granovetter-1973-weak-ties 0.20
- `library/bench/bail-2018-opposing-views-polarization.md`: A1251 l.41 -> bail-2021-social-media-prism 0.22
- `library/bench/baker-2007-investor-sentiment-stock-market.md`: A1255 l.49 -> tetlock-2007-media-sentiment 0.18
- `library/bench/ben-rephael-2017-institutional-attention.md`: A1300 l.45 -> hsieh-2020-attention-herding 0.17
- `library/bench/benford-1997-insiders-critique.md`: A1301 l.31 -> benford-2000-framing-processes 0.17
- `library/bench/burger-2009-replicating-milgram.md`: A1369 l.39 -> henrich-1998-conformist-transmission 0.17
- `library/bench/dechene-2010-truth-effect-meta.md`: A1473 l.48 -> allcott-2024-deactivation-2020-election 0.18
- `library/bench/drury-2000-new-social-identities.md`: A1503 l.40 -> vanzomeren-2008-simca 0.17
- `library/bench/efferson-2019-harmful-traditions.md`: A1530 l.48 -> request:HANDOFF.md:262 0.22
- `library/bench/ellul-1965-propaganda.md`: A1538 l.35 -> ronson-2015-publicly-shamed 0.20
- `library/bench/fernandez-gracia-2014-voter-model-voters.md`: A1558 l.28 -> holley-1975-voter-model 0.19
- `library/bench/garber-1989-tulipmania.md`: A1594 l.31 -> mackay-1841-delusions 0.23
- `library/bench/goetzmann-2015-bubble-investing.md`: A1623 l.45 -> balliet-2014-ingroup-favoritism-meta 0.18
- `library/bench/hommes-2013-reflexivity-expectations-feedback.md`: A1722 l.43 -> merton-1948-self-fulfilling-prophecy 0.17
- `library/bench/katz-2006-rediscovering-tarde.md`: A1781 l.41 -> tarde-1890-laws-of-imitation 0.29
- `library/bench/kross-2019-counting-emotion-words.md`: A1810 l.34 -> alsharawy-2025-tiktok-influencers 0.17
- `library/bench/matthes-2018-spiral-silence-meta.md`: A1887 l.39 -> noelle-neumann-1984-spiral-of-silence 0.20
- `library/bench/mcgrattan-2004-irving-fisher-right.md`: A1913 l.44 -> rappoport-1993-bubble-1929 0.23
- `library/bench/mcphail-1994-dark-side-purpose.md`: A1918 l.40 -> reicher-1984-st-pauls 0.17
- `library/bench/paez-2015-perceived-emotional-synchrony.md`: A2005 l.38 -> garcia-2019-collective-emotions-paris 0.24
- `library/bench/park-2000-groupthink-empirical.md`: A2010 l.42 -> doi:10.1002/1099-1379(200012)21:8%3c873::aid 0.22
- `library/bench/pressgrove-2017-what-is-contagious.md`: A2047 l.39 -> frey-2014-measuring-fund-herding 0.18
- `library/bench/sigelman-1986-birg-replication.md`: A2134 l.44 -> cialdini-1976-basking-reflected-glory 0.30
- `library/bench/simmons-2017-power-posing-p-curve.md`: A2135 l.39 -> carney-2010-power-posing 0.18
- `library/bench/sohn-2017-ice-bucket-delivers.md`: A2149 l.45 -> ni-2014-ice-bucket-transmissibility 0.17
- `library/bench/tufekci-2017-twitter-tear-gas.md`: A2211 l.39 -> ronson-2015-publicly-shamed 0.22
- `library/bench/van-dick-2018-identity-leadership-global.md`: A2225 l.39 -> kwon-2022-team-identification-meta-analysis 0.20
- `library/bench/van-knippenberg-2011-embodying.md`: A2227 l.39 -> drury-2020-covid-emergencies 0.18
- `library/bench/van-knippenberg-2013-charisma-critique.md`: A2231 l.43 -> degroot-2000-charismatic-leadership-meta 0.23
- `library/bench/walter-2019-continued-influence-meta.md`: A2248 l.116 -> doi:10.1177/1529100612451018 0.23
- `library/bench/wood-1994-minority-influence-meta-analysis.md`: A2269 l.45 -> van-de-rijt-2019-self-correcting 0.21
- `library/core-50/bernays-1928-propaganda.md`: A2297 l.32 -> haslam-2012-contesting-conformity 0.18
- `library/core-50/mackay-1841-delusions.md`: A2343 l.32 -> bentley-1841 0.22
- `library/core-50/postmes-1998-deindividuation.md`: A2351 l.36 -> wilson-1993-source-effects-meta 0.23
- `library/core-50/salganik-2006-music-lab.md`: A2363 l.36 -> salganik-2009-web-experiments-cultural-marke 0.17
- `library/core-50/schroeder-2026-ai-swarms.md`: A2368 l.37 -> simoiu-2019-wisdom-at-scale 0.20
- `library/core-50/shiller-2019-narrative-economics.md`: A2373 l.39 -> andre-2026-narratives-macroeconomy 0.18
- `library/core-50/tetlock-2015-superforecasting.md`: A2379 l.45 -> kassin-2017-killing-kitty-genovese 0.17
- `library/frontier-2020s/allcott-2024-deactivation-2020-election.md`: A2400 l.119 -> cinelli-2021-echo-chamber-effect 0.20
- `library/frontier-2020s/almaatouq-2022-initial-estimates.md`: A2410 l.35 -> doi:10.31234/osf.io/f5ky3 0.20
- `library/frontier-2020s/andreoni-2021-social-tipping.md`: A2428 l.53 -> request:HANDOFF.md:257 0.23
- `library/frontier-2020s/asimovic-2023-deactivation-replication-cyprus.md`: A2447 l.96 -> asimovic-2021-facebook-deactivation-bosnia 0.21
- `library/frontier-2020s/barton-2025-context-switching-prospective-memory.md`: A2482 l.44 -> chiossi-2023-short-form-videos-prospective-m 0.45
- `library/frontier-2020s/benjamin-2023-hybrid-forecasting.md`: A2501 l.64 -> arxiv:2603.29866 0.21
- `library/frontier-2020s/bentall-2021-pandemic-buying.md`: A2506 l.76 -> ireland-2026-science-versus-scientists-trust 0.17
- `library/frontier-2020s/boissin-2025-ai-perceived-human.md`: A2521 l.79 -> ballot-2026-chatbots-conspiracy-ai-label 0.19
- `library/frontier-2020s/brady-2026-redesigning-algorithms-norms.md`: A2545 l.69 -> doi:10.1007/s11109-025-10115-6 0.26
- `library/frontier-2020s/bybee-2023-narrative-asset-pricing.md`: A2572 l.47 -> roos-2024-narratives-economics 0.21
- `library/frontier-2020s/capuano-2024-conformity-systematic-review.md`: A2579 l.43 -> request:HANDOFF.md:279 0.16
- `library/frontier-2020s/chen-2023-youtube-subscriptions.md`: A2594 l.139 -> hosseinmardi-2021-radical-content-youtube 0.20; A2595 l.139 -> pmc:10468121 0.17
- `library/frontier-2020s/dahlke-2026-ai-untrustworthy-websites-2024.md`: A2666 l.82 -> moore-2023-untrustworthy-websites-2020 0.19
- `library/frontier-2020s/dang-2021-ego-depletion-multilab.md`: A2667 l.42 -> hagger-2016-ego-depletion-rrr 0.23
- `library/frontier-2020s/desmet-2022-psychology-totalitarianism.md`: A2676 l.41 -> haghani-2019-panic-irrationality-herding 0.17
- `library/frontier-2020s/drury-2020-covid-emergencies.md`: A2694 l.46 -> doi:10.1111/bjso.12457 0.40
- `library/frontier-2020s/ehret-2022-group-identities-tipping.md`: A2721 l.69 -> hobolt-2023-partisan-echo-chambers 0.17
- `library/frontier-2020s/gauthier-2026-x-feed-algorithm.md`: A2755 l.61 -> ludwig-2023-news-recommender-polarization 0.18
- `library/frontier-2020s/greenwood-2022-predictable-financial-crises.md`: A2774 l.45 -> schularick-2012-credit-booms-gone-bust 0.25
- `library/frontier-2020s/gric-2023-sentiment-meta-analysis.md`: A2776 l.45 -> baker-2006-investor-sentiment 0.17
- `library/frontier-2020s/gu-2025-collective-oscillations.md`: A2785 l.51 -> doi:10.3758/s13423-025-02827-x 0.23
- `library/frontier-2020s/haghani-2023-swiss-cheese-crowd-safety.md`: A2801 l.55 -> doi:10.22610/imbr.v15i3(i).3538 0.17; A2802 l.55 -> doi:10.22610/imbr.v15i3(i).3538 0.21
- `library/frontier-2020s/heath-2023-reusing-natural-experiments.md`: A2810 l.41 -> allen-2024-vaccine-skeptical-facebook 0.18
- `library/frontier-2020s/hirshleifer-2026-ai-opinion-ecosystems.md`: A2819 l.57 -> kakhbod-2023-finfluencers 0.22; A2820 l.62 -> nadeem-2026 0.21; A2821 l.62 -> caffier-2026-llm-donation-appeals 0.22
- `library/frontier-2020s/hobolt-2023-partisan-echo-chambers.md`: A2824 l.43 -> doi:10.1371/journal.pdig.0000035 0.18
- `library/frontier-2020s/horta-ribeiro-2023-parler-deplatforming.md`: A2837 l.61 -> doi:10.51685/jqd.2023.004 0.20
- `library/frontier-2020s/ipsos-2020-npr-misinformation-poll.md`: A2860 l.43 -> request:HANDOFF.md:515 0.22
- `library/frontier-2020s/ireland-2026-science-versus-scientists-trust.md`: A2864 l.184 -> cologna-2025-trust-scientists-68-countries 0.19
- `library/frontier-2020s/jack-2023-tic-incidence-covid.md`: A2870 l.117 -> doi:10.1136/bmjment-2025-301599 0.22
- `library/frontier-2020s/jahani-2023-long-ties-prosperity.md`: A2876 l.40 -> centola-2007-complex-contagions 0.19
- `library/frontier-2020s/levy-2021-social-media-news-polarization.md`: A2959 l.50 -> brady-2023-algorithm-mediated-social-learnin 0.22
- `library/frontier-2020s/liang-2023-vaccine-mobility-107-countries.md`: A2962 l.65 -> hagger-2016-ego-depletion-rrr 0.18
- `library/frontier-2020s/lin-2025-ai-voter-persuasion.md`: A2964 l.75 -> pmc:10121227 0.20; A2967 l.104 -> kalla-2018-minimal-persuasive-effects 0.18
- `library/frontier-2020s/lorenz-spreen-2022-digital-media-democracy.md`: A2978 l.51 -> cress-1996-mobilization-margins 0.17
- `library/frontier-2020s/lu-2023-inoculation-meta.md`: A2982 l.124 -> doi:10.2196/64430 0.17; A2983 l.126 -> doi:10.4337/9781035301447.vol2.00053 0.17
- `library/frontier-2020s/mancini-2022-gamestop-consensus.md`: A2998 l.53 -> schultz-2024-short-squeezes 0.17
- `library/frontier-2020s/martin-gutierrez-2024-in-party-love.md`: A3004 l.43 -> yu-2024-partisanship-social-media 0.17
- `library/frontier-2020s/martinovici-2026-forecasting-collaborative-reproduction.md`: A3006 l.55 -> grossmann-2023-societal-change-forecasts 0.53
- `library/frontier-2020s/mehdizadeh-2026-llm-naming-topology.md`: A3017 l.51 -> passaro-2026-network-llm-tipping 0.20
- `library/frontier-2020s/mehrvarz-2021-mina-trauma-management.md`: A3020 l.46 -> bartolucci-2021-costa-concordia 0.20
- `library/frontier-2020s/mitts-2022-anti-vaccine-removal.md`: A3032 l.92 -> allen-2024-vaccine-skeptical-facebook 0.20
- `library/frontier-2020s/moore-2023-untrustworthy-websites-2020.md`: A3039 l.49 -> guess-2020-untrustworthy-websites 0.25
- `library/frontier-2020s/ntontis-2020-emergent-groups.md`: A3052 l.40 -> dahlke-2026-ai-untrustworthy-websites-2024 0.19
- `library/frontier-2020s/petherick-2021-pandemic-fatigue-adherence.md`: A3073 l.86 -> sulemana-2023-pandemic-fatigue-japan 0.19
- `library/frontier-2020s/pew-2025-public-trust-government.md`: A3075 l.39 -> ireland-2026-science-versus-scientists-trust 0.19
- `library/frontier-2020s/pressman-2022-protests-under-trump.md`: A3086 l.54 -> stott-2025-columbus-dialogue-policing 0.16
- `library/frontier-2020s/rathje-2021-outgroup-animosity.md`: A3100 l.52 -> yu-2024-partisanship-social-media 0.21
- `library/frontier-2020s/rebasso-2026-moral-content-selection.md`: A3108 l.39 -> sieber-2019-processing-effort 0.18
- `library/frontier-2020s/roozenbeek-2022-inoculation-videos.md`: A3128 l.49 -> doi:10.1038/s41562-024-02023-2 0.26
- `library/frontier-2020s/sulemana-2023-pandemic-fatigue-japan.md`: A3197 l.56 -> request:HANDOFF.md:225 0.20
- `library/frontier-2020s/zimbardo-2020-dehumanizing-environments.md`: A3289 l.41 -> letexier-2019-debunking-spe 0.24
- `map/1-foundations-history/classical-crowd-theory/freud-leader-identification.md`: A3290 l.27 -> freud-1921-group-psychology 0.44; A3292 l.41 -> freud-1921-group-psychology 0.22
- `map/1-foundations-history/classical-crowd-theory/tarde-imitation.md`: A3299 l.47 -> reicher-2012-working-toward-experimenter 0.18
- `map/1-foundations-history/mass-society-propaganda/arendt-mass-atomization.md`: A3302 l.67 -> arendt-1951-origins-totalitarianism 0.54; A3303 l.83 -> arendt-1951-origins-totalitarianism 0.21; A3304 l.90 -> arendt-1951-origins-totalitarianism 0.28; A3305 l.109 -> arendt-1951-origins-totalitarianism 0.21; A3306 l.110 -> arendt-1951-origins-totalitarianism 0.25
- `map/1-foundations-history/mass-society-propaganda/bernays-engineering-consent.md`: A3308 l.58 -> kalla-2018-minimal-persuasive-effects 0.36; A3309 l.80 -> bernays-1947-engineering-consent 0.43; A3310 l.95 -> bernays-1947-engineering-consent 0.41
- `map/1-foundations-history/mass-society-propaganda/canetti-crowd-types.md`: A3313 l.51 -> drury-2015-averting-disaster-music-event 0.24; A3314 l.54 -> brighenti-2010-crowds-packs 0.20; A3315 l.54 -> pastor-2006-nasdaq-bubble 0.20
- `map/1-foundations-history/mass-society-propaganda/ellul-total-propaganda.md`: A3318 l.60 -> ellul-1965-propaganda 0.18
- `map/1-foundations-history/mass-society-propaganda/hoffer-true-believer.md`: A3320 l.98 -> hoffer-1951-true-believer 0.38
- `map/1-foundations-history/mass-society-propaganda/lippmann-pseudo-environment.md`: A3322 l.47 -> ellul-1965-propaganda 0.23
- `map/1-foundations-history/modern-turn/mcphail-critique.md`: A3328 l.52 -> mcphail-1991-madding-crowd 0.29
- `map/1-foundations-history/what-died/what-died-and-why.md`: A3338 l.64 -> allport-1924-social-psychology 0.21
- `map/2-social-influence/conformity/informational-conformity.md`: A3339 l.50 -> bailey-2022-weight-of-advice-meta 0.18; A3340 l.53 -> sherif-1936-social-norms 0.28
- `map/2-social-influence/group-decisions/bystander-intervention.md`: A3342 l.60 -> doi:10.1177/00223433231220269 0.20; A3344 l.73 -> darley-1968-bystander-intervention 0.21
- `map/2-social-influence/group-decisions/group-polarization.md`: A3345 l.53 -> moscovici-1969-group-polarizer 0.23
- `map/2-social-influence/group-decisions/groupthink.md`: A3347 l.35 -> moscovici-1969-consistent-minority 0.19; A3349 l.44 -> tetlock-1992-groupthink-test 0.23; A3350 l.49 -> park-2000-groupthink-empirical 0.54; A3353 l.80 -> janis-1982-groupthink 0.50
- `map/2-social-influence/minority-influence/committed-minorities.md`: A3355 l.97 -> centola-2018-tipping-points 0.28
- `map/2-social-influence/minority-influence/minority-influence-and-conversion.md`: A3357 l.69 -> wood-1994-minority-influence-meta-analysis 0.27; A3359 l.96 -> wood-1994-minority-influence-meta-analysis 0.23
- `map/2-social-influence/norms/pluralistic-ignorance.md`: A3363 l.61 -> sparkman-2022-false-social-reality 0.46; A3364 l.74 -> goetzmann-2015-bubble-investing 0.21
- `map/2-social-influence/norms/preference-falsification.md`: A3366 l.49 -> jiang-2016-lying-or-believing 0.37; A3367 l.49 -> kuran-1991-now-out-of-never 0.31
- `map/2-social-influence/norms/spiral-of-silence-model.md`: A3370 l.51 -> glynn-1997-spiral-silence-meta 0.38; A3371 l.51 -> glynn-1997-spiral-silence-meta 0.26
- `map/2-social-influence/obedience/obedience-to-authority.md`: A3374 l.26 -> milgram-1974-obedience 0.41; A3375 l.60 -> jouhki-2016-facebook-experiment-research-eth 0.23
- `map/2-social-influence/persuasion/cialdini-principles.md`: A3376 l.43 -> bowes-2023-conspiratorial-mind-meta 0.23
- `map/2-social-influence/persuasion/elaboration-likelihood-model.md`: A3377 l.49 -> petty-1986-elaboration-likelihood-model 0.36
- `map/3-emotion-identity/collective-emotion/collective-effervescence.md`: A3382 l.71 -> challenge-2026 0.21
- `map/3-emotion-identity/collective-emotion/collective-euphoria.md`: A3383 l.27 -> da-costa-2023-collective-behavior-review 0.22; A3384 l.65 -> edmans-2007-sports-sentiment 0.19
- `map/3-emotion-identity/collective-emotion/collective-fear.md`: A3385 l.54 -> doi:10.1111/j.1467-9280.2008.02257.x 0.26; A3387 l.70 -> mawson-2005-mass-panic 0.35; A3388 l.74 -> proulx-1991-underground-evacuation-messages 0.19
- `map/3-emotion-identity/emotional-contagion/digital-emotion-contagion.md`: A3391 l.66 -> kross-2019-counting-emotion-words 0.23
- `map/3-emotion-identity/emotional-contagion/emotional-contagion-appraisal.md`: A3394 l.44 -> parkinson-2011-interpersonal-emotion-transfe 0.32; A3395 l.47 -> parkinson-2011-interpersonal-emotion-transfe 0.36
- `map/3-emotion-identity/emotional-contagion/emotional-contagion-mimicry.md`: A3398 l.63 -> hess-2013-emotional-mimicry-social-regulatio 0.19
- `map/3-emotion-identity/identity/collective-narcissism.md`: A3399 l.49 -> golec-de-zavala-2009-collective-narcissism 0.56
- `map/3-emotion-identity/identity/identity-fusion.md`: A3402 l.70 -> swann-2009-identity-fusion 0.33; A3403 l.73 -> swann-2009-identity-fusion 0.19; A3404 l.74 -> swann-2009-identity-fusion 0.22; A3405 l.74 -> klein-2024-fusion-outgroup-trust 0.21; A3406 l.75 -> klein-2024-fusion-outgroup-trust 0.21; A3407 l.80 -> klein-2024-fusion-outgroup-trust 0.20
- `map/3-emotion-identity/identity/shared-fate.md`: A3410 l.74 -> doi:10.1371/journal.pone.0307829 0.35
- `map/3-emotion-identity/leadership/charisma.md`: A3411 l.27 -> antonakis-2021-charismatic-speech 0.34
- `map/3-emotion-identity/leadership/demagoguery.md`: A3413 l.50 -> heemeijer-2009-expectations-feedback 0.17
- `map/3-emotion-identity/needs/significance-quest.md`: A3419 l.105 -> edmans-2007-sports-sentiment 0.20; A3420 l.105 -> request:HANDOFF.md:306 0.17; A3421 l.108 -> da-silva-2023-significance-quest-meta 0.22; A3424 l.127 -> da-silva-2023-significance-quest-meta 0.55
- `map/3-emotion-identity/needs/status-seeking.md`: A3425 l.44 -> anderson-2015-desire-for-status 0.29
- `map/3-emotion-identity/needs/uncertainty-identity.md`: A3427 l.54 -> hogg-2007-uncertainty-identity 0.27; A3428 l.55 -> hogg-2007-uncertainty-identity 0.27; A3429 l.71 -> choi-2019-self-uncertainty-meta 0.32
- `map/4-collective-dynamics/cascades-herding/reputational-herding.md`: A3433 l.42 -> hong-2000-analysts-career-concerns 0.24
- `map/4-collective-dynamics/diffusion/bass-diffusion-model.md`: A3435 l.46 -> van-den-bulte-2004-contagion-income-heteroge 0.24
- `map/4-collective-dynamics/diffusion/cumulative-advantage.md`: A3437 l.43 -> diprete-2006-cumulative-advantage-review 0.18
- `map/4-collective-dynamics/diffusion/diffusion-of-innovations.md`: A3438 l.49 -> rogers-2003-diffusion-innovations 0.31
- `map/4-collective-dynamics/feedback/feedback-loops.md`: A3439 l.41 -> notturno-2013-soros-popper 0.23; A3440 l.44 -> muchnik-2013-social-influence-bias 0.41; A3441 l.70 -> notturno-2013-soros-popper 0.21
- `map/4-collective-dynamics/feedback/reflexivity.md`: A3444 l.52 -> hommes-2013-reflexivity-expectations-feedbac 0.19
- `map/4-collective-dynamics/networks/small-world-networks.md`: A3454 l.73 -> watts-1998-small-world-networks 0.28; A3455 l.77 -> watts-1998-small-world-networks 0.22
- `map/4-collective-dynamics/simulation/bounded-confidence-models.md`: A3459 l.48 -> hegselmann-2002-bounded-confidence 0.42; A3460 l.48 -> hegselmann-2002-bounded-confidence 0.50
- `map/4-collective-dynamics/simulation/voter-model.md`: A3461 l.23 -> fernandez-gracia-2014-voter-model-voters 0.20; A3462 l.28 -> fernandez-gracia-2014-voter-model-voters 0.18; A3465 l.52 -> holley-1975-voter-model 0.25
- `map/4-collective-dynamics/thresholds-tipping/critical-mass.md`: A3466 l.57 -> iacopini-2022-critical-mass-groups 0.24; A3468 l.62 -> iacopini-2022-critical-mass-groups 0.28
- `map/4-collective-dynamics/thresholds-tipping/schelling-tipping.md`: A3471 l.40 -> doi:10.1111/imre.12066 0.60
- `map/4-collective-dynamics/thresholds-tipping/threshold-models.md`: A3473 l.39 -> granovetter-1978-threshold 0.37
- `map/5-judgment-uncertainty/cultural-learning/payoff-biased-learning.md`: A3477 l.41 -> doi:10.1016/j.evolhumbehav.2010.12.001 0.26; A3478 l.53 -> doi:10.1016/j.evolhumbehav.2010.12.001 0.27
- `map/5-judgment-uncertainty/cultural-learning/prestige-bias.md`: A3480 l.46 -> brand-2021-domain-specific-prestige 0.23
- `map/5-judgment-uncertainty/forecasting-mimesis/forecasting-and-calibration.md`: A3481 l.84 -> chenoweth-2017-structural-conditions 0.20; A3482 l.85 -> lane-2016-discrimination-laboratory 0.16; A3484 l.105 -> mellers-2015-superforecasters 0.30
- `map/5-judgment-uncertainty/forecasting-mimesis/mimetic-desire.md`: A3485 l.29 -> lebreton-2012-mimetic-desires-brain 0.22; A3486 l.42 -> girard-1961-deceit-desire-novel 0.21; A3487 l.46 -> lebreton-2012-mimetic-desires-brain 0.21; A3489 l.51 -> lebreton-2012-mimetic-desires-brain 0.18
- `map/5-judgment-uncertainty/heuristics-prospect/affect-heuristic.md`: A3491 l.50 -> finucane-2000-affect-heuristic 0.21; A3493 l.71 -> efendic-2022-affect-heuristic-replication 0.51
- `map/5-judgment-uncertainty/heuristics-prospect/dual-process-thinking.md`: A3495 l.50 -> evans-2013-dual-process-theories 0.33
- `map/5-judgment-uncertainty/heuristics-prospect/heuristics-and-biases.md`: A3497 l.43 -> gigerenzer-1996-narrow-norms 0.40
- `map/5-judgment-uncertainty/heuristics-prospect/loss-aversion-model.md`: A3500 l.78 -> brown-2024-loss-aversion-meta-analysis 0.29
- `map/5-judgment-uncertainty/vigilance-wisdom/epistemic-vigilance.md`: A3501 l.49 -> sperber-2010-epistemic-vigilance 0.24
- `map/5-judgment-uncertainty/vigilance-wisdom/wisdom-of-crowds.md`: A3504 l.67 -> levy-2021-social-media-news-polarization 0.19
- `map/6-markets/herding/analyst-herding.md`: A3506 l.53 -> bernhardt-2006-who-herds 0.28; A3508 l.79 -> kim-2023-do-analysts-herd 0.38
- `map/6-markets/herding/attention-driven-trading.md`: A3509 l.53 -> gargano-2018-pay-attention 0.22
- `map/6-markets/herding/institutional-herding.md`: A3510 l.53 -> sias-2004-institutional-herding 0.37
- `map/6-markets/mania-anatomy/market-reflexivity.md`: A3513 l.56 -> mcclure-2017-tulipmania-timing 0.20
- `map/6-markets/mania-anatomy/minsky-kindleberger-anatomy.md`: A3515 l.43 -> aliber-2023-manias-panics-crashes 0.24; A3516 l.45 -> bowes-2023-conspiratorial-mind-meta 0.23; A3517 l.48 -> schularick-2012-credit-booms-gone-bust 0.20; A3518 l.68 -> schularick-2012-credit-booms-gone-bust 0.20
- `map/6-markets/mania-anatomy/narrative-economics.md`: A3519 l.38 -> roos-2024-narratives-economics 0.24; A3520 l.48 -> shiller-2019-narrative-economics 0.32; A3521 l.52 -> bybee-2023-narrative-asset-pricing 0.62
- `map/6-markets/microstructure/forced-selling.md`: A3523 l.45 -> brunnermeier-2005-predatory-trading 0.24; A3524 l.49 -> brunnermeier-2005-predatory-trading 0.32; A3525 l.54 -> wardlaw-2020-flow-pressure 0.38; A3526 l.67 -> brunnermeier-2005-predatory-trading 0.17
- `map/6-markets/microstructure/positioning-and-crowding.md`: A3528 l.46 -> coval-2007-asset-fire-sales 0.20
- `map/6-markets/microstructure/short-squeezes.md`: A3531 l.46 -> schultz-2024-short-squeezes 0.30; A3532 l.52 -> schultz-2024-short-squeezes 0.37
- `map/6-markets/retail-era/trading-apps.md`: A3538 l.46 -> bowes-2023-conspiratorial-mind-meta 0.21; A3539 l.58 -> doi:10.1016/j.gfj.2025.101222 0.23; A3540 l.77 -> chapkovski-2025-gamified-risk-taking 0.21; A3541 l.83 -> doi:10.1016/j.gfj.2025.101222 0.20
- `map/6-markets/sentiment/limits-to-arbitrage.md`: A3542 l.33 -> carpenter-2014-elm-argument-quality-meta 0.22; A3543 l.46 -> battalio-2006-options-bubble 0.21; A3544 l.61 -> mitchell-2002-limited-arbitrage 0.26
- `map/6-markets/sentiment/noise-traders.md`: A3548 l.62 -> hsieh-2020-attention-herding 0.21
- `map/7-media-digital-crowds/ai/ai-persuasion.md`: A3555 l.211 -> hackenburg-2025-levers-political-persuasion 0.53
- `map/7-media-digital-crowds/ai/companion-bots.md`: A3558 l.71 -> request:HANDOFF.md:321 0.20; A3559 l.86 -> de-freitas-2025-ai-companions-loneliness 0.20
- `map/7-media-digital-crowds/ai/synthetic-consensus.md`: A3562 l.87 -> doi:10.1145/3799682.3840957 0.24; A3566 l.112 -> grinberg-2019-fake-news-twitter 0.21
- `map/7-media-digital-crowds/misinformation/prebunking.md`: A3577 l.72 -> doi:10.1098/rsos.251377 0.30
- `map/7-media-digital-crowds/online-collectives/fandoms.md`: A3578 l.37 -> wolf-2025-online-experience-sharing 0.17
- `map/7-media-digital-crowds/online-collectives/parasocial-bonds.md`: A3580 l.35 -> tukachinsky-2020-parasocial-meta-analysis 0.24; A3582 l.88 -> tukachinsky-2020-parasocial-meta-analysis 0.28
- `map/7-media-digital-crowds/online-collectives/pile-ons.md`: A3584 l.62 -> rost-2011 0.24; A3585 l.76 -> shleifer-1992-liquidation-values 0.18
- `map/7-media-digital-crowds/polarization/affective-polarization.md`: A3589 l.121 -> piccardi-2025-feed-reranking 0.22
- `map/7-media-digital-crowds/propaganda-agenda-framing/agenda-setting.md`: A3595 l.51 -> luo-2018-agenda-setting-meta 0.27
- `map/7-media-digital-crowds/propaganda-agenda-framing/propaganda.md`: A3598 l.41 -> bowes-2023-conspiratorial-mind-meta 0.19
- `map/7-media-digital-crowds/virality/structural-virality.md`: A3599 l.42 -> bowes-2023-conspiratorial-mind-meta 0.22; A3601 l.58 -> goel-2016-structural-virality 0.25
- `map/8-movements-physical-crowds/crowd-physics/crowd-crush.md`: A3602 l.37 -> vilanova-2025-astroworld-blame 0.18
- `map/8-movements-physical-crowds/crowd-physics/crowd-safety-engineering.md`: A3610 l.53 -> ammon-1999-crowd-management-practices 0.22
- `map/8-movements-physical-crowds/emergencies/collective-resilience.md`: A3611 l.58 -> drury-2015-averting-disaster-music-event 0.18
- `map/8-movements-physical-crowds/emergencies/panic-myth.md`: A3612 l.39 -> select-committee-2022-january-6-final-report 0.18; A3613 l.57 -> fahy-2012-panic-fire 0.23
- `map/8-movements-physical-crowds/mobilization/collective-action-framing.md`: A3614 l.60 -> benford-2000-framing-processes 0.31; A3615 l.74 -> benford-2000-framing-processes 0.35
- `map/8-movements-physical-crowds/mobilization/networked-protest.md`: A3616 l.60 -> tufekci-2017-twitter-tear-gas 0.17; A3618 l.75 -> doi:10.1177/00223433231220269 0.19
- `map/8-movements-physical-crowds/mobilization/resource-mobilization.md`: A3621 l.51 -> piven-1991-collective-protest 0.29; A3622 l.52 -> piven-1991-collective-protest 0.21; A3623 l.54 -> piven-1991-collective-protest 0.33
- `map/8-movements-physical-crowds/riots/policing-legitimacy.md`: A3625 l.55 -> scraton-2013-legacy-hillsborough 0.24; A3628 l.62 -> mazerolle-2013-procedural-justice-review 0.21
- `map/8-movements-physical-crowds/riots/riot-escalation.md`: A3631 l.58 -> ssrn:4922430 0.18; A3632 l.65 -> stott-2018-normative-dimensions-riot 0.42; A3633 l.66 -> doi:10.1177/00223433231220269 0.21
- `methods/computational-social-science.md`: A3639 l.31 -> gee-2017-strong-ties-job-finding 0.20; A3641 l.67 -> huszar-2022-algorithmic-amplification-politi 0.23; A3642 l.73 -> van-knippenberg-2011-embodying 0.17; A3643 l.95 -> drury-2015-averting-disaster-music-event 0.20
- `methods/evidence-literacy.md`: A3647 l.99 -> szaszi-2022-no-large-consistent-nudge-effect 0.23
- `methods/fieldwork.md`: A3649 l.154 -> alnabulsi-2014-hajj-density-safety 0.18
- `methods/forecasting.md`: A3651 l.75 -> schoenegger-2024-silicon-crowd 0.21; A3653 l.170 -> mellers-2014-forecasting-tournament 0.30; A3654 l.176 -> simoiu-2019-wisdom-at-scale 0.19
- `methods/networks.md`: A3655 l.107 -> beknazar-yuzbashev-2026-toxicity-mental-heal 0.18
- `methods/simulation.md`: A3657 l.86 -> windrum-2007-empirical-validation-abm 0.19; A3658 l.86 -> windrum-2007-empirical-validation-abm 0.28; A3659 l.87 -> windrum-2007-empirical-validation-abm 0.20
- `mind/00-identity.md`: A3660 l.126 -> ye-2021-inertia-trend-seeking 0.21
- `mind/01-reasoning-protocol.md`: A3661 l.22 -> doi:10.1146/annurev-financial-110821-020744 0.18
- `mind/08-ethics-line.md`: A3673 l.99 -> andre-2026-narratives-macroeconomy 0.21
- `mind/playbooks/assess-a-claim-of-mass-panic.md`: A3674 l.71 -> pmc:10794132 0.17
- `mind/playbooks/audit-a-pop-science-claim.md`: A3677 l.45 -> chu-2020-causal-limits-arbitrage 0.17
- `mind/playbooks/detect-a-late-stage-mania.md`: A3679 l.47 -> da-costa-2023-collective-behavior-review 0.21; A3680 l.73 -> edmans-2007-sports-sentiment 0.20
- `mind/playbooks/detect-synthetic-consensus.md`: A3683 l.81 -> doi:10.1007/s11187-021-00471-y 0.19
- `mind/playbooks/explain-a-market-move.md`: A3684 l.64 -> prime-ministers-office-2021-step-4 0.18; A3686 l.72 -> bond-2012-real-effects-financial-markets 0.16
- `mind/playbooks/seed-adoption-of-a-costly-behaviour.md`: A3688 l.41 -> banerjee-2013-diffusion-microfinance 0.20; A3689 l.59 -> drury-2020-covid-emergencies 0.17
- `mind/playbooks/tell-herding-from-common-information.md`: A3692 l.83 -> eaton-2022-brokerage-outages 0.23

## 7. Live statements with no candidate

194 paired live statements have no candidate at or above 0.16 outside their own paragraph. By folder: applications 3, cases 20, exams 10, frontier 54, ledger 9, library 75, map 16, methods 2, mind 5. In the JSON they carry `"paired":true` and `"candidates":[]`.

