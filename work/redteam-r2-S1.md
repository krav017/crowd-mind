# Red-team round 2, part S1: 2 cases

Date: 2026-12-28. Agent: skeptic. Round: 2. No repo file edited except this one.

## Counts

- Units: 2. Pass: 0. Minor: 2. Fail: 0. Fail rate: 0% (0 of 2).
- Fails by class: none. Firm: 0. JC: 0.
- Could not audit in full: 1 (`cases/digital/kony-2012.md`: the Gregory and Drumbl essay texts could not be opened today; see "Not re-opened"). That unit is given minor, not pass.

Both cases were re-audited from scratch under case procedure 2. Earlier review records were not used as evidence. Slugs are written as code spans, not links.

What was opened today:

- Pew report page and Pew methodology page (the two `/markdown` URLs in the note `pew-2012-viral-kony-video`), both 200, read in full. Paragraphs recounted by the case's stated rule.
- OpenAlex records for the Gregory essay (10.1093/jhuman/hus024) and the Drumbl essay (10.1093/jhuman/hus023): 200, metadata match, `abstract_inverted_index` is null on both, `updated_date` 2026-12-27. Crossref record for the Gregory DOI: no abstract. Semantic Scholar: abstract withheld by the publisher. Publisher page academic.oup.com: 403. Author repository copy of Drumbl (scholarlycommons.law.wlu.edu): 403. CORE: 429. None was worked around.
- OpenAlex abstracts: Engelhardt and Jansz 2014, Amsalem and Zoizner 2020, Bakshy and others 2011, McAdam 1986, Wu and Huberman 2007, Howell and others 2020, Griffin and Shams 2020, Liu and Tsyvinski 2021, Kogan and others 2024, Augustin and others 2023, Lyons and Viswanath-Natraj (journal and NBER versions), Grobys and Sapkota 2019, Grobys and Shahzad 2025. None is flagged retracted.
- Crossref abstracts: Benedetti and Kostovetsky working paper (10.2139/ssrn.3182169), Wei working paper (10.2139/ssrn.3175876). Crossref chapter records of Aliber and others 2023, chapters 1 to 15 (all 15 titles read; several needed a second request after a 429).
- IDEAS abstracts: Hattori and Ishida 2021, Liu and others 2020 (the two URLs in the note `hale-2018-futures-bitcoin-prices`), and the journal version of Benedetti and Kostovetsky (ideas.repec.org/a/eee/corfin/v66y2021ics0929119920302303.html).
- San Francisco Fed letter page (17 text paragraphs recounted by the case's rule), CFTC release 8450-21 (11 body paragraphs recounted), BIS Bulletin 69 PDF (all 8 PDF pages; the bulletin's own page numbers 1 to 5).
- All 17 source notes, the 14 cards, 4 claims and 2 playbooks linked, `tools/carryback.py --min-score 3` on both units, grep of `library/` for Kony, Invisible Children, slacktivism, clicktivism, Lotan, ICO, token sale, Tether, bitcoin, crypto and the authors named inline, the sibling files (`crypto-cycles`, `crypto-cycle-2021`, the three exam files, the marketing and trading tables, the synthesis), `tools/wording_check.py --offline --cross` on both files (0 prose hits, 0 long quotes), and my own 7-word run check of each case body against every page and abstract opened (0 shared runs).

## Table

| # | case | verdict | class | finding |
|---|---|---|---|---|
| 1 | `cases/digital/kony-2012.md` | minor | P2 rule 9 (searched list), P2 rule 3 (order word), thin counter-account line; not re-opened in part | Every Pew-located line holds: paras 2, 4, 5, 6, 9, 10, 11, 13, 14, 15, 20, 23 and the methodology page. Three wording slips. The 14 lines located in the Gregory essay and the 4 in the Drumbl essay could be checked only against the library notes: OpenAlex serves no text for either today. |
| 2 | `cases/markets/bitcoin-bubble-2017.md` | minor | W52 (two unscoped absence lines, no held contradiction), W49 (twin of exam Q30), P2 rule 3 | All 8 Timeline bullets and 6 who-moved-first claims hold at their locations; every number traced. Six wording slips, none on a date, number, order or locator. |

## Blocks

### 1. `cases/digital/kony-2012.md`: minor

Checked: 9 Timeline bullets, 6 who-moved-first claims, 7 mechanism paragraphs, the counter-account, 11 absence lines, every number.

Holds on the opened Pew pages: 5 March release (para 11); about 66,000 views on day one and more than 9 million the next day, both Invisible Children's figures (para 15); 9.6 million followers, 6 March (para 15); nearly 5 million tweets in the first week (para 11); 66%, 17%, 16% for 5 to 12 March (para 13); 77% and 7% in the first two days, 17% from 7 March (para 14); three evening newscasts on 8 March (para 20); more than 76 million and 16 million views at 13 March (para 2); 58% heard (para 4), 23% watched (para 9); 47% and 5% for age 65 and over, 29% and 12% for 50 to 64 (para 6); the celebrity goal (para 10); critiques never dominant (para 23); 814 adults, 9 to 11 March 2012, 4.0 points, more than 5.4 million tweets, 5 to 12 March (methodology page). The Engelhardt abstract, and the Amsalem, Bakshy, McAdam and Wu abstracts, say what the case says. Seven cards are `contested`, `framing-effects` is `solid`, `mass-persuasion-is-easy` is `dead`, `influencers-start-cascades` is `contested`, all as labelled. The library holds only the four event notes, so the absence lines scoped to "the four sources on the event" stand.

Minor 1 (P2 rule 3, order word). Line 49, Timeline "March and after": "Per Pew, journalists and pundits started to question the film after the network coverage (para 20)."
- Evidence: Pew para 20 names the 8 March newscasts, says a 9 March New York Times front-page story followed, and then adds that some reporters and commentators began to raise questions. It gives no date for the questions and does not say they came after the newscasts. Para 14 puts the rise in skeptical tweets from 7 March.
- Correction: "Per Pew, in the same passage as the network coverage, some reporters and commentators began to raise questions about the film; Pew gives no date for this (para 20)."

Minor 2 (P2 rule 9, searched list). Line 57, Who moved first: "whether she was the first large account is not known (searched: Pew, page text of the full report; Gregory, sections held at OpenAlex, the whole essay text)."
- Evidence: the claim is worded without scope, and its list names two of the four event sources. Every other absence line in the case names all four. Drumbl and the Engelhardt abstract are missing.
- Correction: "so the four sources on the event do not say whether she was the first large account (searched: Pew, full report page; Gregory, essay text; Drumbl, essay text; Engelhardt and Jansz, abstract)."

Minor 3 (judgement item, counter-account). Line 77: "No official account (a government, court or regulator finding on the campaign) is among the four sources on the event."
- Evidence: true as worded, since no finding is there. But Pew para 10, which the case cites three times for the celebrity goal, also reports an official reaction in the same sentence: the White House press secretary said the President congratulated the campaign for drawing attention to the effort against Kony. The case never mentions it. It is the only government statement in the four sources, and it bears on the first counter-account (that the campaign did more than the case credits) and on `agenda-setting`.
- Correction: add after the absence line: "The one official reaction in the sources is praise, not a finding: per Pew, the White House press secretary said the President congratulated the campaign for calling attention to the effort to stop Kony (Pew, para 10). That agrees with this case's reading of reach; it does not measure policy."
- I report this as minor, not as a JC fail, because the absence line is true under rule 5's meaning of an official account and the reaction agrees with the case's reading.

### 2. `cases/markets/bitcoin-bubble-2017.md`: minor

Checked: 8 Timeline bullets, 6 who-moved-first claims, 5 mechanism paragraphs, the counter-account, 16 absence lines, every number.

Holds on the opened pages: 1 June 2016 and the backing claim (CFTC para 6); under 1,150 dollars until 22 February 2017, about 10 months, 19,511 dollars on 17 December 2017 (letter para 2; Bloomberg on the Figure 1 source line); CBOE on 10 December with thin trading, CME on 17 December (para 8); the two earlier falls recovered in about a month, the last was clearly larger, and the price had not regained its pre-futures peak by late April (para 10); about 12,000 against 200,000 bitcoins (para 12); the optimists-only story (para 7); the conclusion (para 17); the disclaimer below the references; 7 May 2018 on the date line; 15 October 2021 (CFTC date line, paras 1-2); 27.6% of days in a 26-month sample (para 7); audits promised (para 6) and not completed (para 8); financed retail trading from 1 March 2016 through 31 December 2018, mostly peer-to-peer funded (paras 9-10); 2,390 sales, 12 billion dollars, "nearly all since January 2017" placed after the sum, 179%, 16 days, Twitter (working-paper abstract); more than 1,500 sales and 12.9 billion dollars, the listing result (Howell abstract); the Griffin, Liu and Kogan abstracts; over 200 apps and 95 countries (bulletin p. 1), about 100 million new users in late 2017 (p. 2), the two-month lag (p. 3). Hattori, Liu and others 2020, Augustin, Wei, Lyons, Grobys and Sapkota (143 coins) and Grobys and Shahzad say what the case says of them. Aliber chapter 6 is on fraud and chapter 14 on Bitcoin. Five cards and two claims are `contested`, `source-credibility` is `contested`, as labelled. None of the five inline papers has a note. The library holds no issuer document. No trade instruction.

Minor 1 (W52 wording, W49). Line 70, `crypto-cycles` paragraph: "Limit: the Kogan abstract calls the adoption belief a conjecture; nobody measured beliefs."
- Evidence: "nobody measured beliefs" is an absence line with no scope and no searched list (P2 rule 4). The twin in `exams/exam-explain-markets-and-digital.md` Q30 was already narrowed to "the sources read do not measure beliefs"; the case was not. No held note contradicts the line. One outside study did measure investors' beliefs about cryptocurrencies by survey (Benetton and Compiani 2024, see Outside finds); it measures optimism about future value, not the price-to-adoption inference, so it does not make the line plainly false.
- Correction: "Limit: the Kogan abstract calls the adoption belief a conjecture, and none of the sources read measures beliefs (searched: `kogan-2024-cryptos-different`, abstract; `liu-2021-risks-returns-cryptocurrency`, abstract; `cornelli-2023-crypto-shocks-retail-losses`, pp. 1-5)."

Minor 2 (W52 wording). Line 92, rival 1: "That is one primary study without replication".
- Evidence: an absence line with no searched list. The Howell note records no replication search; it says only that later work on fraud in token sales was listed and not opened. Outside studies by other teams test nearby questions on other samples (see Outside finds). No held note contradicts the line.
- Correction: "That is one primary study, and the library holds no replication of it (searched: grep of library/ for ICO, initial coin and token sale, 2026-12-28: only the Howell and the Benedetti notes)".

Minor 3 (P2 rule 3, attribution). Line 61: "for late 2017 the bulletin gives only a count, about 100 million new users (p. 2)."
- Evidence: bulletin p. 2 gives the figure with the citation "(Auer et al (2022))". The note `cornelli-2023-crypto-shocks-retail-losses` says the figure is cited from that working paper and not measured in the bulletin. The case drops that.
- Correction: "for late 2017 the bulletin gives only a count, which it cites from Auer and colleagues (2022): about 100 million new users (p. 2)."

Minor 4 (stale line). Line 65: "The journal version may report different figures; it was not checked."
- Evidence: the abstract of the journal version is open at IDEAS (URL above) and gives the same figures: 2,390 completed sales, 12 billion dollars, 179%, 16 days, 48% over the first 30 trading days.
- Correction: "The abstract of the journal version, read at IDEAS, gives the same figures." The note `benedetti-2021-digital-tulips` carries the same stale sentence in Method (librarian).

Minor 5 (attribution, judgement item). Line 84: "On their reading, crowd buying was partly a response to price support, not its source."
- Evidence: the Griffin and Shams abstract says the flow patterns fit unbacked issuance better than demand from cash investors. It does not say that crowd buying responded to the support.
- Correction: "On this case's reading of their result, crowd buying was partly a response to price support, not its source."

Minor 6 (reported for the librarian, not a defect of the case as scoped). Line 57: "The sources read do not give the size or trough date of the 2018 decline".
- Evidence: true for the nine listed sources at the listed places. But the two abstracts that the note `hale-2018-futures-bitcoin-prices` records, and that the case uses in the `limits-to-arbitrage` paragraph, do give a size. Hattori and Ishida: the price fell by about 70% over two months. Liu and others: a loss of 26.50% within the first 45 days after the launch and of 80% in the following year. The note does not carry these figures, so the case is not behind the library.
- Correction: after the librarian adds the figures to the note, the case line should read: "The nine sources read do not give the size or trough date of the 2018 decline; two abstracts recorded in the Fed letter's note give about 70% over two months and 80% over the following year."

## Not re-opened

- Gregory essay text (10.1093/jhuman/hus024). The case and the note cite "essay text at OpenAlex". OpenAlex returns no text today (record updated 2026-12-27). Not re-opened, and checked against the note only: about seven years, yearly films and the student base (note holds these); the 500,000-view target; 100 million in ten days with no citation in the sentence; the scaled-back 20 April action; the 600,000-view response video; the screening in northern Uganda; the chief executive's remark to the New York Times. Not in the note and so not checked at all: "thousands of American schools" and "public actions" (line 43), "volunteer work" (line 50), the reliance on another author's analysis (lines 57 and 61), "did not expect such fast success" (line 105), the first-sentence policy claim (line 79), and the three passage locators.
- Drumbl essay text (10.1093/jhuman/hus023). Same position. Checked against the note only: the picture of child soldiers, the International Criminal Court point, and the unquantified rise and fall of search interest.
- The two CFTC orders behind release 8450-21 (the case says they were not opened).
- Aliber and others 2023: chapter titles only, as the case says.
- BIS Working Paper 1049: not opened; the case does not cite it.

## Outside finds (no note; never a fail)

- Benetton and Compiani 2024, "Investors' Beliefs and Cryptocurrency Prices", Review of Asset Pricing Studies, 10.1093/rapstu/raad015 (abstract opened at OpenAlex). Individual-level survey data on beliefs; younger, lower-income and late investors are more optimistic about future value. Bears on the `crypto-cycles` limit and on who entered late.
- Bourveau, De George, Ellahie and Macciocchi 2021, Journal of Accounting Research, 10.1111/1475-679x.12404 (abstract opened at OpenAlex). 2,113 token sales; more disclosure goes with more capital raised, more so where disclosure is credible. Another team and sample beside Howell, on funding and not on employment or failure.
- Lyandres, Palazzo and Rabetti 2022, Management Science, 10.1287/mnsc.2022.4312 (abstract opened at OpenAlex). Determinants of token-sale success and later operating performance.
- Journal abstract of Benedetti and Kostovetsky at IDEAS: same figures as the working paper.
- Decline sizes in the Hattori and Ishida and the Liu and others abstracts at IDEAS (see minor 6).
- US Senate Resolution 402, 112th Congress, submitted 21 March 2012 and agreed to 2 August 2012 (govinfo.gov, BILLS-112sres402ats, opened). It condemns Kony and backs efforts to remove him. The agreed text does not mention the video or Invisible Children. It is a candidate for the policy record the Kony case asks the librarian for.

## Notes for owners outside this part

- `library/bench/gregory-2012-kony-video-advocacy.md` and `library/bench/drumbl-2012-child-soldiers-clicktivism.md`: "Record and opening text read on OpenAlex" can no longer be repeated. Both need a locator that still opens, or a dated statement that the text was served until 2026-12-26.
- `library/bench/gregory-2012-kony-video-advocacy.md` Key findings says the author "quotes" the chief executive; the case says he reports the remark. One of the two is behind. Not settled here: the text could not be opened.
- `exams/exam-explain-markets-and-digital.md` Q30 repeats "one primary study without replication".
