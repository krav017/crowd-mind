# Red-team round 2, part M1 (skeptic)

Date: 2026-12-28. Round 2, seed 20261225. Part M1: 4 units (2 mind files, 2 playbooks).

**Counts: units 4, pass 1, minor 1, fail 2, fail rate 50% (2 of 4). Fails by firmness: 2 firm, 0 JC as the deciding finding; one further JC finding sits inside a unit that already fails firm.**

No repo file was edited. Each unit was read whole and audited from scratch: every link resolved and every grade label compared with the linked file by script; every factual sentence compared with the card, claim or note it links; the four-place search run (`tools/carryback.py --unit <slug> --min-score 3`, the "Replication and critique" section of each cited note, sibling files, every absence or only-one line tried by grep over `library/`); `tools/wording_check.py --offline --cross --paths <4 files>`; `tools/validate.py`.

Process note: one read-only `git log` call was made while reconciling a search count, against the rule that auditors do not run git. It wrote nothing and no finding rests on it.

## Results

| unit | verdict | class | firmness | finding |
|---|---|---|---|---|
| `mind/01-reasoning-protocol.md` | minor | internal consistency | na | The step 6 and step 7 illustrations give no share of belief and no probability, though the steps require both. No fact, grade or link is wrong. |
| `mind/06-intervention-design.md` | fail | W54 | firm | Two unquoted runs of 11 and 13 words copied from the Costello preprint sit in the frontmatter record `skeptic_r6t_p8` (line 10). The body is clean. |
| `mind/playbooks/audit-a-pop-science-claim.md` | pass | | na | Nothing wrong. All 21 links, grade labels, figures, the absence line and the three tool commands hold. |
| `mind/playbooks/detect-a-late-stage-mania.md` | fail | W44 (with W53, W55); second finding W48 | firm (second finding JC) | Line 87 says the second team had "separate data" for the hedge fund result. Both open full texts show the two studies took hedge fund holdings from the same 13F filings database. Line 63's absence line leaves out one held study that scored a happy mood dimension and tested the index. |

## Failed and minor units

### 1. `mind/01-reasoning-protocol.md`: minor (internal consistency)

Evidence, all in the file:
- Line 95, step 6 Output: a ranked list with a rough share of belief for each explanation, and a share left for something not on the list. Line 97, the illustration: ranks only, no share.
- Line 101, step 7 Do: a confidence level in words and as a probability. Line 105, the illustration: "Moderate confidence", no probability.
- `synthesis/unified-model.md` section 5, step 5, also asks for a probability.

A reader who models an answer on the illustration leaves out both. No fact changes.

Exact correction, one of two:
- Add the figures and mark them as invented. Line 97: "Shares, invented for the illustration: common signal about 55%, cascade about 20%, filming artefact about 15%, something not on the list about 10%, mass panic under 5%." Line 105: "Moderate confidence, about 55%."
- Or add one line under line 27: "The case is invented, so the illustrations give no shares and no probability; a real answer must give both." This is the wording `mind/06-intervention-design.md` line 80 uses for its own invented case.

Everything else checked and held:
- 22 link occurrences (21 files) resolve; every grade label equals today's grade (mcphail-critique, informational-conformity, informational-cascades, reflexivity, collective-fear, normative-conformity and both broad claims contested; asch-minority-yields-to-wrong-majority and lab-cascades-form-but-subjects-under-follow solid; mass-panic-in-disasters-is-rare contested).
- "Most cards and claims are contested": 124 of 136 cards, 57 of 84 claims (counted today).
- The eight features equal the eight headings of `mind/03-mechanism-selector.md`; the two mandatory rivals equal `mind/04-rival-explanations.md`.
- The case bullet (line 113) against `cases/README.md` rules 1 to 5: all five carried correctly.
- `INDEX.md` and `ledger/LEDGER.md` are laid out as line 80 and line 82 say.
- carryback: 0 candidates. wording check: 0 hits. No absence line in the file.

### 2. `mind/06-intervention-design.md`: fail, W54, firm

Evidence:
- `python3 tools/wording_check.py --offline --cross --paths mind/06-intervention-design.md` reports 2 prose hits, both at line 10, section `frontmatter: skeptic_r6t_p8 > checked`, both against the full text of `costello-2025-just-the-facts`.
- Run A, 11 words: the bracket that follows "Table 1, p. 4 (Overt:". It equals the Overt row of Table 1 of the preprint.
- Run B, 13 words: the clause that follows "the supplement line that only for this arm". It equals the sentence of the supplement that follows the non-inferiority result.
- Both checked by eye in the cached text of https://arxiv.org/pdf/2611.05572 (the tool's cache, 225,560 characters, 91 pages). Neither run is inside quotation marks in the record. Two runs from one source would also break the one-quote rule if they were quoted.
- Rule: DECISIONS.md, 2026-12-20: the copied-run rule covers the whole file, frontmatter change records included. Round 1 M1 failed `methods/forecasting.md` on the same class of record and called the location a judgement call; the round 2 addendum lists a copied run as firm, so it is marked firm here. The owner may weigh the location.
- The same record states "wording_check offline cross - 0 prose hits; 7-word run test against the PDF text - 0 hits". That statement is false today, because the record itself carries the runs.

Exact correction (record only; no body sentence changes):
- Run A: replace the bracket with "(Overt: participants get advance notice that the AI aims to change their minds)".
- Run B: replace the clause with "the supplement line that this is the only arm whose 95% interval still allows over half the effect to be lost".
- Then re-run the wording check and correct the record's closing line.

The body passes on every other check:
- 49 link occurrences (44 files) resolve. All 32 grade labels beside links equal today's grades. The three solid cards are solid (ingroup-and-outgroup, framing-effects, debunking); the six dead items are dead.
- All 14 "how it fails" cells compared with today's "How it fails or backfires" sections of their 18 cards: none stale.
- Credible-source cell. Rauchfleisch: abstract re-opened today at http://export.arxiv.org/api/query?id_list=2608.11794 (preregistered, 1,500 UK adults, 12.6 points without disclosure, 6.3 with the intent disclosure; still version 1, no journal reference). Costello: abstract re-opened in the same call (US adults, total N = 2,193, still version 1); the power sentence (80% power for 6 to 7 points, 53% to 63% of the baseline effect) and "did not detectably weaken" read in the cached full text. Direction, country, hedge and figures match.
- "The two held tests of stating it": tried by grep over `library/` for forewarn, persuasive intent, persuasion knowledge, told beforehand, aim or goal to persuade, disclosure, sponsor. No third held test of a stated aim. `go-2026-coordinated-llm-comments` tests an AI badge, not a stated aim. `velez-2026-stealth-ai-persuasion` does not isolate a disclosure. The line holds.
- Warn-in-advance cell. den Elzen abstract re-opened at https://api.openalex.org/works/doi:10.1016/j.chbr.2026.101471 (credible information rated somewhat less reliable; exploratory; not retracted). The pointer to `mind/08-ethics-line.md` rule 7 holds: rule 7 now lists three held items on one side and two pooled analyses on the other.
- "Most of these levers" against `synthesis/unified-model.md` section 7: holds.
- carryback at 3: 9 candidates and 2 inline items, all on the blanket-doubt dispute, the label result or the expression of concern on the 2024 paper; none contradicts a sentence here.
- Fabricated proof is named only as out of scope. No buy or sell line.

### 3. `mind/playbooks/detect-a-late-stage-mania.md`: fail, W44 with W53 and W55, firm; second finding W48, JC

**Finding A (firm). Line 87: "A second team with separate data agrees that hedge funds were the most aggressive buyers."**

Evidence:
- The line ends "abstracts only". Neither abstract names a data source (both re-opened today at OpenAlex: `10.1111/j.1540-6261.2004.00690.x` and `10.1111/j.1540-6261.2011.01663.x`). The Method of `library/bench/griffin-2011-tech-bubble.md` says "Data source and sample size not verified", while its line 47 says "separate data on hedge fund holdings. That is independent support." So no opened page stood behind "separate data".
- Griffin, Harris, Shu and Topaloglu, open repository copy (record https://api.figshare.com/v2/articles/23890674, file https://ndownloader.figshare.com/files/41888757), section I, Data. Part B: quarterly institutional holdings come from the Thomson Financial 13f database, and the authors identify 688 hedge fund firms in that database. The hedge fund result (largest technology exposure, most aggressive buyers in the run-up) is read from those holdings (Figure 1, Panel B). The text calls it nearly identical to the earlier study's result, with thirteen times as many hedge fund firms (688 against 53). Part C: the separate source is proprietary Nasdaq clearing records, used for trading around the March 2000 peak.
- Brunnermeier and Nagel, author's page copy (https://www.princeton.edu/~markus/research/papers/hedgefunds_bubble.pdf), section I.B, Data on Hedge Fund Holdings: holdings of 53 hedge fund managers from the CDA/Spectrum database of Thomson Financial, built on 13F filings, first quarter of 1998 to last quarter of 2000.
- So the agreement on hedge fund buying comes from the same filings database, with a larger and very probably overlapping sample. It is a wider draw from one kind of record, not separate data. Only the March 2000 finding (institutions sold broadly, individuals bought faster) rests on data the first study did not use.

Exact correction, line 87, replacing the two sentences on the second team:
"A second team agrees that hedge funds were the most aggressive buyers, but not from separate data: both studies read hedge fund holdings from quarterly 13F filings in the Thomson Financial database, 53 managers in the first and 688 hedge fund firms in the second. From Nasdaq clearing records, which the first study did not use, the second team adds that the turn in March 2000 came with a broad sell-off by institutions, while individuals bought faster as prices fell ([[griffin-2011-tech-bubble]]). Two teams, one episode; the data sections of both full texts were opened on 2026-12-28, the rest is from the abstracts."

Twins that carry the same words (outside this part; the fix must start from the two opened pages, class W55):
- `library/bench/griffin-2011-tech-bubble.md` line 47 (the origin; also add the data sources to Method).
- `ledger/claims/bubbles-are-identifiable-in-advance.md` line 30.
- `map/6-markets/mania-anatomy/market-reflexivity.md` line 59.
- `map/6-markets/microstructure/positioning-and-crowding.md` line 50.

**Finding B (JC, W48). Line 63: "No study in the library measures shared joy and then a change in collective behaviour."**

Evidence:
- `library/bench/bollen-2011-twitter-mood.md`, Method: daily Twitter text scored on six mood dimensions, happy among them, plus positive against negative mood, then tested against changes in the Dow Jones index. Its last section records that the critique found calm, not happiness, to be the dimension that mattered, and Replication and critique records no out-of-sample value. The Lachanski and Pav abstract was opened today at OpenAlex (W2766829297): the original result is on a calm measure; the reproduction failed.
- `library/bench/edmans-2007-sports-sentiment.md`, Key findings: index falls after national soccer losses; no matching rise after wins reported.
- The card `collective-euphoria` carries both under Best counter-evidence. The playbook carries only the card's absence line. On a strict reading a markets reader is told that nobody measured collective happiness and then the market, when one held study did and happiness was not the dimension that predicted. The line is defensible if "shared joy" means joy among people who see each other as one group, which tweets by the public are not. Hence JC.

Exact correction, line 63, after the absence sentence:
"The nearest held tests point away from joy. One study scored public mood in Twitter posts on six dimensions, happy among them, and tested it against daily moves of the Dow Jones index; a later attempt could not reproduce it out of sample and reports that calm, not happiness, was the dimension that mattered ([[bollen-2011-twitter-mood]]). National stock indexes fell after soccer losses, and no matching rise after wins is reported ([[edmans-2007-sports-sentiment]])."

Everything else in the unit checked and held:
- 36 link occurrences (24 files) resolve; every grade label equals today's grade (collective-euphoria hypothesis, with its proposed test; tulip claim dead; the rest contested).
- Step 1 and worked example step 1 against the three notes, the claim and the abstracts re-opened today at OpenAlex: `10.3386/w34903` (1792 to 2024; bubbles extremely rare; 2019 findings repeated on 1871 to 1938 data; booms do not reliably predict crashes, they predict higher volatility), `10.3386/w21693` (crash chance after a boom only slightly higher; about 10% of doublings given back), `10.3386/w23191` (1926 to 2014; substantially heightened crash probability). "The one outside test held": grep of `library/` for the slug and for run-up and crash-probability wording finds no second test.
- Step 4. The cash-boom line is marked as an inference on the card. "No data study of that case": grep for margin call, fire sale, forced sale, liquidation, deleveraging and brokers' loans returns 19 notes; none is a data study of leveraged holders forced to sell by margin calls.
- Steps 3, 6, 8, 9 against the cards narrative-economics, market-reflexivity, positioning-and-crowding and sentiment-measures: each gloss is on the card.
- Worked example step 9 against the Nobel Foundation copy of the lecture, opened today (https://www.nobelprize.org/uploads/2018/06/fama-lecture.pdf, p. 377): 1518 on 3 December 1996, 1739 at the low of 11 March 2003, about 15% above; the speech two days after the lunch; the author picks the case and the date.
- Step 12: mid-1995 confirmed in the Phillips abstract (OpenAlex, `10.1111/j.1468-2354.2010.00625.x`).
- Probabilities only; no buy or sell instruction. wording check: 0 hits.

## Not re-opened

- `pastor-2006-nasdaq-bubble` abstract: the NBER page returned 403 and was left; the author-page copy returned 404; Crossref and OpenAlex hold no abstract. "High but plausible" and "fitted to one peak after the fact" (mania playbook, line 89) rest on the note.
- `bollen-2011-twitter-mood` abstract: the arXiv API answered 429 twice and was left; OpenAlex and Crossref hold no abstract. The six mood dimensions rest on the note.
- The Harvey 2016 critique of the dating test (mania playbook, line 89): read in the claim file only; it has no note.
- Costello, full text beyond the cached copy: not fetched again today; the cache copy of the arXiv PDF was read.
- den Elzen full text (d = 0.22 for true posts): abstract only re-opened. The playbooks give no figure from it.
- The count "112 notes returned" in the audit playbook, line 94, is dated 2026-12-27. The same grep today returns 116 notes without regard to case and 111 with it. All 116 theses were read today; none has panic flight as the common response to physical danger. The line holds.

## Outside finds

- Twin chain "separate data" (see unit 3, finding A): four files outside this part carry it. The griffin-2011 note should take its data sources from the open full text: 13f holdings from Thomson Financial with 688 hedge fund firms, and proprietary Nasdaq clearing records.
- The open full text of Griffin 2011 also says hedge funds cut technology exposure in the first two quarters of 1999 and bought again in the second half, which it calls nearly identical to the earlier study's failed attack on the bubble. No held file carries this. It bears on "the informed money did not fight the rise".
- `library/bench/griffin-2011-tech-bubble.md` and `library/bench/brunnermeier-2004-hedge-funds-bubble.md` are "abstract only" notes with open full texts (class W46).
- Studies with no note, named in held notes and met again here: Lachanski and Pav 2017 (reproduction attempt of the Twitter mood result); Harvey and colleagues 2016 (critique of the explosive-price test); Kaplanski and Levy 2010 (World Cup returns). None is a fail.
- `tools/validate.py` today: 1 error, in another part's results file (`work/redteam-r2-L3.md`, a broken link to a slug that does not exist). Not in this part.

## Could not audit

Nothing. All four units were audited in full.
