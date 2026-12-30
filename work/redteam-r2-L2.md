# Red-team round 2, part L2: 20 library source notes

Date: 2026-12-28. Agent: skeptic. No repo file edited except this one.

## Counts

- Units: 20. Pass: 9. Minor: 9. Fail: 2. Fail rate: 10% (2 of 20).
- Fails by class: W50 (a later item the record or the library holds and the note omits): 2.
- Firm: 0. JC: 2.
- Could not audit: none.

Every unit was re-audited from scratch. For each note: the record was re-fetched (Crossref and OpenAlex by DOI; Open Library for the one book; DataCite for one abstract); every sentence under Thesis, Method and Key findings was read against the abstract or the open full text; later items were searched (Crossref `updated-by` and `relation`, OpenAlex `is_retracted`, PubMed "Comment in" where the paper is indexed, an OpenAlex citing-works title search, grep of `library/`); every absence line was tried; the cross-referenced notes were opened; `tools/carryback.py --unit <slug> --min-score 3` was read; sibling cards, claims, frontier files and cases were opened.

Tool results over the 20 files:

- `tools/wording_check.py --notes` (online, private cache): 16 notes with an abstract, 3 with full text, 4 with neither; 0 prose hits, 0 quote-rule hits. `--offline --cross --paths`: 0 prose hits, 0 long quotes. A separate 7-word run check against the full texts opened for Clarke, Christakis and Drehmann found no shared run.
- `tools/dependents.py --check -v --paths`: 20 source notes, 0 stale. Every note has the generated "Cited by" line. No note was failed for older hand-written text below it.
- No retraction flag on any of the 19 DOIs (OpenAlex, Crossref).

Rule used for a held item that a note omits. Fail (W50, JC) when the item is a reply to, critique of or test against this study, and the record flags it or a sibling file uses it that way. Minor (W49) when the item only qualifies a side sentence about other studies, or the note already carries an equivalent caveat.

One slip of my own: I ran one read-only `git status`. It changed nothing.

## Table

| # | note (`library/bench/`) | verdict | class | finding |
|---|---|---|---|---|
| 1 | christakis-2013-social-contagion-theory | **fail (JC)** | W50 | The PubMed record (PMID 22711416) flags three published comments in the same issue, by Wasserman, Thomas and VanderWeele, plus the authors' rejoinder. The note names none of them. |
| 2 | clarke-2018-launching-revolution | pass | | Record matches. Every located figure was confirmed on the open Cambridge PDF at the printed page the note gives. |
| 3 | collectif-2019-gilets-jaunes-survey | pass | | Record, 33 authors and the French abstract match. No later item found. HAL copy not re-opened (504). |
| 4 | cuddy-2018-postural-feedback-p-curve | minor | stale line | Record matches; the "no abstract" line holds on Crossref, OpenAlex and PubMed. Line 47 "Planned ledger claim on power posing" is stale: the claim exists and cites the note. |
| 5 | dale-2005-south-sea-irrational | pass | | Record and abstract match. The Shea 2007 rebuttal and the authors' reply are recorded with correct pages. |
| 6 | darley-1968-bystander-intervention | minor | W44 (hedge) | Findings match the abstract. Lines 26 and 36 state as settled what the abstract hedges ("may lie more in"). |
| 7 | de-almeida-2019-human-stampedes | minor | W49, W44 | All counts match the abstract. The note does not name the two held later items its siblings pair it with (chowhan-2026, feliciani-2023). "Which the engineering literature avoids" has no source. |
| 8 | dejong-2009-dual-listed-arbitrage | pass | | Record and abstract match (12 dual-listed companies, 1980 to 2002, almost 10% a year). Cross-referenced notes agree. |
| 9 | delong-1990-positive-feedback-trading | minor | W44 | Line 31 "three kinds of trader ... passive investors" is in neither the journal abstract nor the NBER abstract, the only pages the note opened. |
| 10 | diener-1976-halloween-deindividuation | minor | W44, W52 (narrow) | Line 28 "the most cited support" has no source. Line 38 "no direct replication" holds strictly, but two close 1979 Halloween studies exist and are not named. |
| 11 | douglas-2017-psychology-conspiracy-theories | **fail (JC)** | W50, W49 | The held core-50 note costello-2024-ai-conspiracy-dialogues is a later experiment framed against the needs account and cites this paper. The card and the bowes-2023 note use it that way. This note omits it. |
| 12 | drehmann-2005-herding-contrarian-internet | minor | W49 | Record, abstract and open copy match. The held note roider-2016-reputational-herding-lab, by a co-author of this paper, says its result differs from this one; this note does not name it or the shared author. |
| 13 | drury-2000-new-social-identities | pass | | Record and abstract match; cross-referenced notes agree; the "no preregistered test" line holds against the library. |
| 14 | du-2018-cip-deviations | pass | | Record and abstract match. The citation count is stale (853, now 878). One outside follow-up listed below. |
| 15 | eady-2019-political-bubbles | pass | | All six figures match the abstract. Shared-author statements are right. |
| 16 | easterly-2009-racial-tipping-point | pass | | Record and abstract match in both the journal and NBER versions. The conflict with card-2008 is stated fairly. |
| 17 | efferson-2008-conformists-mavericks | pass | | Record and DataCite abstract match. The acerbi-2016 sentence matches that note. |
| 18 | elliott-1993-football-stadia-disasters | minor | wrong small detail, W49 | Findings match the abstract. Line 43 sends the reader to de-almeida-2019 for "a wider count of events"; that note counts publications. The held event list is feliciani-2023. |
| 19 | ellul-1965-propaganda | minor | W49, missing link | Open Library record confirmed. The note names neither held study that says it bears on the book (cantoni-2017, huang-2018), and names the Mercier bench note without a link. |
| 20 | eriksson-2007-conformist-critique | minor | W49 | Findings match the abstract. Line 42 says later experiments "did observe" conformist copying and leaves out the held critique acerbi-2016, which all four notes it cites carry. |

## Failed units

### 1. christakis-2013-social-contagion-theory (fail, JC, W50)

- Opened: `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=22711416&retmode=xml` and the esummary for PMIDs 23341079, 23341080, 23341081. The record carries three "CommentIn" entries, all in Statistics in Medicine 32(4), 20 February 2013:
  - Wasserman S. "Comments on 'Social contagion theory...'", pp. 578-580, doi 10.1002/sim.5483.
  - Thomas AC. "The social contagion hypothesis: comment on 'Social contagion theory...'", pp. 581-590, doi 10.1002/sim.5551. Its PubMed abstract says the author stays pessimistic about showing contagion from data observed at the same time.
  - VanderWeele TJ. "Inference for influence over multiple degrees of separation on a social network", pp. 591-596, doi 10.1002/sim.5653. Its PubMed abstract says the evidence supports only the association reading of the three-degrees rule.
  - The authors' rejoinder is at pp. 597-599 (the "discussion" pages on each entry).
- The note (line 41) lists the earlier critics the paper answers and says nothing of the comments printed beside it. Its `verified_via` is Crossref only. Sibling notes written on 2026-12-27 (yakusheva-2011, eisenberg-2013) do record a PubMed comment check.
- No file in the repo names any of the three (grep for the three DOIs: nothing). None has a note.
- Why JC and not firm: the note already says the paper is the authors' own defence and is not independent support. The omission misleads only on a strict reading.
- Also checked and right: the record (Stat Med 32(4) 556-577); the abstract; the "reply to" line (PMC3830455 full text addresses Lyons, Shalizi and Thomas, Cohen-Cole and Fletcher, and VanderWeele); the four roommate figures against their notes.
- Exact correction. Add to Replication and critique: "The paper was printed with three invited comments in the same issue (Statistics in Medicine 32(4), 2013): Wasserman (pp. 578-580, doi 10.1002/sim.5483), Thomas (pp. 581-590, doi 10.1002/sim.5551) and VanderWeele (pp. 591-596, doi 10.1002/sim.5653), with the authors' rejoinder at pp. 597-599. Per the PubMed abstracts, Thomas remains pessimistic that contagion can be shown from data observed at the same time, and VanderWeele holds that the evidence supports only the association reading of the three-degrees rule. None has a note; the comments were read as PubMed abstracts only."

### 11. douglas-2017-psychology-conspiracy-theories (fail, JC, W50 and W49)

- The note's Replication and critique names two meta-analyses (bowes-2023 and Biddlestone 2025) and ends: the motives are real but modest and mostly correlational.
- The library holds `library/core-50/costello-2024-ai-conspiracy-dialogues.md`. Its Thesis (line 81) opens with the view that conspiracy beliefs resist evidence because they meet psychological needs, and tests against it. OpenAlex lists Douglas 2017 (W2731369199) in that paper's reference list.
- Siblings use it against this framework:
  - `map/7-media-digital-crowds/misinformation/conspiracy-belief.md` line 71: "Against the trait-and-motive account: if belief served deep needs, tailored facts should not move it. They did." Line 47 says belief "shifts more with strong tailored evidence than the needs-based account predicts".
  - `library/frontier-2020s/bowes-2023-conspiratorial-mind-meta.md` line 35 says the result "sits awkwardly with a purely trait-and-motive account".
- The douglas note does not mention it. A reader of this note alone sees no experimental challenge to the framework.
- Why JC: the 2017 paper itself says belief does not seem to satisfy the needs, and the note already calls the motives modest. The omission misleads on a strict reading.
- Also checked and right: record; abstract; Biddlestone 2025 figures (971 effect sizes, 279 studies, r = .14, .16, .16, weaker in experiments) on OpenAlex; the bowes-2023 line.
- Exact correction. Add to Replication and critique: "The library also holds an experimental challenge: [[costello-2024-ai-conspiracy-dialogues]] found that tailored, evidence-based dialogue lowered belief by roughly 20%, lasting 2 months. That paper sets itself against the view that such beliefs resist evidence because they meet needs, and it cites this paper. See its note for the 2026 expression of concern (rescinded) and erratum."

## Minor units

### 4. cuddy-2018-postural-feedback-p-curve (minor, stale line)

- Line 47: "Planned ledger claim on power posing." `ledger/claims/power-posing.md` exists and cites the note; the generated line above it says so.
- Correction: delete line 47.
- Outside finds are listed below (Credé 2019, Elkjær 2020).

### 6. darley-1968-bystander-intervention (minor, W44 hedge)

- OpenAlex abstract: the experiment suggests the explanation "may lie more in" the response to other observers than in indifference. Line 26: "The cause is the presence of other observers, not indifference to the victim." Line 36: "The authors reject apathy, alienation and anomie as the explanation."
- Correction. Line 26: "The authors suggest the cause lies more in the presence of other observers than in indifference to the victim." Line 36: "The authors suggest the explanation lies less in apathy or indifference than in the response to other observers."
- Fischer 2011 (105 effect sizes, g = -0.35), Latané 1981, Philpot 2020 and Levine lines match their notes.

### 7. de-almeida-2019-human-stampedes (minor, W49 and W44)

- `map/8-movements-physical-crowds/crowd-physics/crowd-safety-engineering.md` line 58 and `frontier/frontier-crowd-safety-and-dynamics.md` line 204 pair this review with `chowhan-2026-stampede-prevention-review` and `feliciani-2023-crowd-accident-trends`. The chowhan note (line 70) records that its reference list does not include this review and that both reach the same broad verdict. This note names neither.
- Line 37: "the word stampede, which the engineering literature avoids." No opened page or held note says this in general terms. Held notes support a narrower line (chertkoff-1999 line 43; salamati-2016 line 44).
- Correction. Add: "A later review, [[chowhan-2026-stampede-prevention-review]], does not cite this one and reaches the same broad verdict: evidence on prevention is thin. An event list for 1900 to 2019 is in [[feliciani-2023-crowd-accident-trends]]." Replace the terminology clause with: "The authors keep the word stampede, a label that other notes here question ([[chertkoff-1999-dont-panic]])."

### 9. delong-1990-positive-feedback-trading (minor, W44)

- Line 31 names three kinds of trader, including "passive investors". The journal abstract (OpenAlex) and the NBER working paper abstract (doi 10.3386/w2880, opened today) name only positive-feedback noise traders and rational speculators. The DASH full text returned 429 and was not re-opened.
- Correction: "A theoretical model of an asset market with positive-feedback traders and forward-looking rational speculators (abstract). The full text, not opened, is the source for any third trader type."

### 10. diener-1976-halloween-deindividuation (minor, W44 and W52 narrow)

- Line 28: "the most cited support". No source. OpenAlex cited-by counts today: this paper 331; the held Zimbardo 1969 chapter 1,335.
- Line 38: "I found no direct replication in OpenAlex searches on 2026-12-13." Strictly true. An OpenAlex citing-works search today finds two close studies:
  - Miller and Rowold 1979, "Halloween Masks and Deindividuation", doi 10.2466/pr0.1979.44.2.422. Masked against unmasked children, 58 children, 62% against 37% took extra candy, p < .10 (abstract).
  - Beaman, Klentz, Diener and Svanum 1979, doi 10.1037/0022-3514.37.10.1835. Same lab; two field studies of self-awareness and transgression, with 363 and 349 trick-or-treaters (abstract).
- Neither has a note; both are outside finds, not fails.
- Correction. Line 28: "A field experiment often cited in support of the claim..." Line 38: add "Two close 1979 Halloween studies exist and have no note: Miller and Rowold (doi 10.2466/pr0.1979.44.2.422; masks, 58 children, marginal result) and Beaman and colleagues from the same lab (doi 10.1037/0022-3514.37.10.1835)."
- Twin: `map/1-foundations-history/modern-turn/deindividuation-and-side.md` line 91 says "No replication was found."
- The "no abstract" line holds (Crossref, OpenAlex, Semantic Scholar; not in PubMed).

### 12. drehmann-2005-herding-contrarian-internet (minor, W49)

- `library/bench/roider-2016-reputational-herding-lab.md` (authors Roider and Voskort) line 40 says its trend-following result differs from this paper and from cipriani-2005, and calls the gap unexplained. Roider is the third author here. This note does not name that note or the shared author. DECISIONS.md (2026-12-27 author rule) asks for a single shared author to be stated in text.
- The note already says the boundary "is not absolute" (Park and Sgroi 2012), so the caveat exists in another form.
- Correction. Add: "Roider, an author here, later ran a laboratory asset market in which a sizable share of investors followed a trend even with no reputational motive ([[roider-2016-reputational-herding-lab]]). The designs differ and the gap is unexplained. One shared author; the notes are not linked."
- Checked: 6,400 subjects, 267 consultants, 20 decisions (abstract); design details on the open Regensburg copy; Cipriani 2005 in the same issue.

### 18. elliott-1993-football-stadia-disasters (minor, wrong small detail)

- Line 43: "A wider count of events is in [[de-almeida-2019-human-stampedes]]". That note is a review of 64 publications. It does not count events. The held event list is feliciani-2023 (281 events, 1900 to 2019).
- Correction: "A wider review of the literature is in [[de-almeida-2019-human-stampedes]], and a list of 281 crowd accidents is in [[feliciani-2023-crowd-accident-trends]]".
- The four disasters, about 250 deaths, Mexico City 1985 and Bastia 1992 match the abstract. The Hillsborough panel line matches that note (line 44).

### 19. ellul-1965-propaganda (minor, W49 and missing link)

- Record: `https://openlibrary.org/works/OL1985884W/editions.json` confirms A. Colin 1962, Knopf 1965 (LCCN 64017708, 320 pages, translators Kellen and Lerner, introduction by Kellen) and Vintage 1973.
- Two held notes say they bear on the book and this note names neither: `cantoni-2017-curriculum-ideology` line 51 (causal support for slow, integrating propaganda) and `huang-2018-hard-propaganda` line 60 (counter-evidence to the belief-control reading; fits the aim-at-action point). The card `ellul-total-propaganda` uses both. Line 35's absence line says "direct" and is limited to its own searches, so it is not false.
- Line 37 names "The bench note on Mercier (2020, Not Born Yesterday)" in plain text. The file exists: `library/bench/mercier-2020-not-born-yesterday.md`.
- Correction. Line 35, add: "Indirect tests held here: [[cantoni-2017-curriculum-ideology]] supports the slow, integrating kind; [[huang-2018-hard-propaganda]] counts against belief control and fits the aim at action." Line 37: write the link `[[mercier-2020-not-born-yesterday]]`.
- The Tal and Gordon 2016 "no abstract" line holds (Crossref, OpenAlex). The Key findings rest on a Wikipedia article that was not re-opened (429).

### 20. eriksson-2007-conformist-critique (minor, W49)

- Line 42: later experiments "did observe disproportionate majority-copying in the laboratory" (efferson-2008, muthukrishna-2016). The held critique `acerbi-2016-conformity-signatures` shows by simulation that the curve read as conformity can arise with no conformist bias. The efferson-2008, morgan-2012 and muthukrishna-2016 notes all carry it. This note does not. `carryback.py` scores it 7.
- The acerbi note says it did not check whether muthukrishna-2016 is exposed, so the sentence is not contradicted; it is unqualified.
- Correction. Add after that sentence: "A methods critique, [[acerbi-2016-conformity-signatures]], shows by simulation that the curve read as conformity can appear with no conformist bias, so curve-based answers are weaker than they look; it should bear less on the Efferson study, which classified individuals."
- Advisory: the Thesis says "copying someone at random"; the abstract speaks of picking cultural variants at random.

## Advisories on passed units (no verdict change)

- dejong-2009 and easterly-2009 have `access: paywalled`. OpenAlex lists an open location for each (bronze publisher PDF; NBER working paper). Both returned 403 and were not opened.
- drury-2000 line 42 names four joined notes. True. The validator unit that holds this note has 35 notes.
- efferson-2008 line 44 says two notes carry one group label. True. The validator unit also holds efferson-2019-harmful-traditions and ehret-2022-group-identities-tipping through `shares_authors_with`.
- du-2018 line 50: "853 on OpenAlex" is undated; OpenAlex shows 878 today.
- clarke-2018: the note's "more than 30,000" is hedged as "likely" at p. 1032 of the source.

## Not re-opened

- De Long 1990 full text (DASH, 429). De Jong 2009 full text (OUP, 403). Easterly 2009 NBER PDF (403). Collectif 2019 HAL copy (504).
- Wikipedia: "Deindividuation" and the article on the Ellul book (rate-limit refusal, three attempts in all). Ellul's Key findings were therefore not checked against their stated source.
- Diener 1976: no index holds an abstract; percentages and sample size not checked.
- Cuddy 2018: no abstract anywhere; study counts not checked.
- Darley 1968 sample size. Dale 2005 gap sizes and the text of the 2007 reply. Collectif 2019 questionnaire count. Du 2018 sample period.
- Crossref records for Biddlestone 2025 and Park and Sgroi 2012 (429); OpenAlex records were opened instead.

## Outside finds (no note; never a fail)

- Christakis 2013: Wasserman, Thomas and VanderWeele comments and the rejoinder (DOIs above).
- Cuddy 2018: Credé 2019, comment on this paper, Meta-Psychology, doi 10.15626/mp.2019.1723 (most included studies lack a neutral-pose control; the effect is mostly a cost of contractive poses). Elkjær and colleagues 2020, meta-analysis of 73 studies, doi 10.1177/1745691620919358.
- Diener 1976: Miller and Rowold 1979; Beaman, Klentz, Diener and Svanum 1979 (DOIs above).
- Darley 1968: Fromell, Nosenzo and Owens, "Revisiting the Bystander Effect" (doi 10.3917/reco.706.0927); Hortensius and de Gelder 2018 (doi 10.1177/0963721417749653); Stalder 2008 (doi 10.1080/15534510701766181).
- Du 2018: Rime, Schrimpf and Syrstad 2022, Review of Financial Studies, doi 10.1093/rfs/hhac026. Abstract: with marginal funding costs the parity holds fairly well for most participants; a few high-rated banks can arbitrage, and the trade is hard to scale.
- Eady 2019: Wojcieszak, Casas, Yu, Nagler and colleagues 2022, Science Advances, doi 10.1126/sciadv.abn9418; Shamir, Oser and Grinberg 2023, doi 10.1177/19401612231213291.
- Still without notes and correctly described as such: Park and Sgroi 2012 (drehmann note); Biddlestone 2025 (douglas note); Clarke 2014 (clarke note).

## Second look

Second skeptic, 2026-12-28. This skeptic did not audit part L2. No repo file was edited except this one; scratch files are in its own scratch folder (`L2-second/`). Eleven units: the two fails and the nine minors.

Result: 2 confirmed-fail (both JC), 9 confirmed-minor, 0 refuted, 0 upgraded, 0 downgraded. Part L2 stays at 2 fails of 20 (10%). Four of the auditor's corrections are changed below (units 1, 6, 7, 9); the rest are tightened. The fixer starts from the corrections in this section.

Line used for a held item that a note omits, the same one the other library parts use. Fail (JC) when the item is, by its own framing or its record, a comment on, critique of or test against this source. Minor (W49) when the library, not the item, makes the link, or the item qualifies only a side sentence about other studies, or the note already carries the same caveat.

| # | unit (`library/bench/`) | auditor | ruling | firmness | reason in one line |
|---|---|---|---|---|---|
| 1 | christakis-2013-social-contagion-theory | fail, W50, JC | confirmed-fail | JC | PubMed record flags three comments in the same issue; the note names none; Crossref flags nothing, which is why a Crossref-only check missed them. |
| 4 | cuddy-2018-postural-feedback-p-curve | minor | confirmed-minor | na | Line 47 is stale; the claim exists and cites the note. PubMed record has no abstract and no "CommentIn". |
| 6 | darley-1968-bystander-intervention | minor | confirmed-minor | na | The abstract hedges ("suggests", "may lie more in"); lines 26 and 36 do not. Direction unchanged. |
| 7 | de-almeida-2019-human-stampedes | minor | confirmed-minor | na | Counts match. Chowhan 2026 does not cite this review and agrees with it; "which the engineering literature avoids" is on no opened page and held titles run against it. |
| 9 | delong-1990-positive-feedback-trading | minor | confirmed-minor | na | "Passive investors" is in neither abstract; nothing opened contradicts it; the full text could not be opened today either. |
| 10 | diener-1976-halloween-deindividuation | minor | confirmed-minor | na | "Most cited support" is unsourced and the held Zimbardo chapter has four times the citing works; "no direct replication" holds strictly. |
| 11 | douglas-2017-psychology-conspiracy-theories | fail, W50, W49, JC | confirmed-fail | JC | The held Costello 2024 paper sets itself against the needs account and cites this paper; card and bowes note use it so; this note omits it. |
| 12 | drehmann-2005-herding-contrarian-internet | minor | confirmed-minor | na | Roider 2016 tests another model and no sibling uses it against the price result; the note already says the boundary is not absolute. |
| 18 | elliott-1993-football-stadia-disasters | minor | confirmed-minor | na | The de Almeida abstract counts publications, not events; the pointer is loose, the Elliott facts are right. |
| 19 | ellul-1965-propaganda | minor | confirmed-minor | na | Both held studies are indirect; the link to Ellul is the library's reading; neither paper's indexed reference list names the book. |
| 20 | eriksson-2007-conformist-critique | minor | confirmed-minor | na | Acerbi 2016 qualifies a side sentence about two other studies, not this paper. |

### 1. christakis-2013-social-contagion-theory: confirmed-fail, JC (W50)

- Opened: PubMed efetch for PMID 22711416 (HTTP 200). Three `CommentIn` entries, all Stat Med 32(4), 20 February 2013: pp. 578-80 (doi 10.1002/sim.5483, PMID 23341079), pp. 581-90 (doi 10.1002/sim.5551, PMID 23341080), pp. 591-6 (doi 10.1002/sim.5653, PMID 23341081), each "discussion 597-9". PubMed text records for the three: Wasserman (no abstract), Thomas (abstract), VanderWeele (abstract). OpenAlex, filter on the journal, volume 32, issue 4, first page 597: "Rejoinder to commentaries on social contagion theory", Christakis and Fowler, pp. 597-599, doi 10.1002/sim.5698. Crossref record for 10.1002/sim.5408: `updated-by` empty, `relation` empty.
- Repo: note line 41 names only the earlier critics. Grep for the three DOIs and for "Wasserman" over `library/`, `map/`, `ledger/`, `frontier/`: nothing.
- Ruling. The brief, source-note step 3: a later item that the record itself flags and the note does not mention is a fail. The PubMed record flags three. JC, not firm: no sentence in the note is false, and the note already says the paper is the authors' own defence.
- Two points the auditor did not make. Thomas is co-author of the held `shalizi-2011-homophily-contagion`. VanderWeele is the author of the held `vanderweele-2011-sensitivity-contagion`, which line 41 calls "independent partial support"; his comment says the authors' evidence is for the association reading.
- The auditor's correction is changed: "invited" is on no page I opened; the rejoinder now has its DOI; the Thomas line is narrowed to what his abstract says (yes-or-no outcomes and product adoptions).
- Exact correction. Add to Replication and critique, after the sentence on the four earlier critics: "The paper was printed with three comments in the same issue, flagged on its PubMed record (PMID 22711416; Statistics in Medicine 32(4), 2013): Wasserman (pp. 578-580, doi 10.1002/sim.5483; no abstract), Thomas (pp. 581-590, doi 10.1002/sim.5551) and VanderWeele (pp. 591-596, doi 10.1002/sim.5653), and with the authors' rejoinder (pp. 597-599, doi 10.1002/sim.5698). Read as PubMed abstracts only: Thomas, co-author of [[shalizi-2011-homophily-contagion]], tests how sensitive such results are to other model choices and stays pessimistic that contagion of a yes-or-no health outcome or of a product adoption can be shown when all the data are observed at one time. VanderWeele, author of [[vanderweele-2011-sensitivity-contagion]], separates three readings of the three-degrees rule (association, causation, direct effects) and says the evidence Christakis and Fowler give is for the association reading. None of the four has a note; the rejoinder was confirmed as a record only." Add the PubMed efetch URL beside `verified_via`'s Crossref URL in the Method line.

### 4. cuddy-2018-postural-feedback-p-curve: confirmed-minor

- Opened: `ledger/claims/power-posing.md` (line 6 lists the note under `supporting`; line 23 uses it). PubMed efetch for PMID 29498906: no abstract; one `CommentOn` (the Simmons paper, which the note names); no `CommentIn`. So the record flags no later item, and the Credé 2019 comment stays an outside find. Grep of `library/` for Credé and Elkjær: no note.
- Ruling. A stale hand-written line below the generated one. Addendum item 4 bars a fail for it.
- Correction: delete line 47 ("Planned ledger claim on power posing.").

### 6. darley-1968-bystander-intervention: confirmed-minor (dropped hedge)

- Opened: OpenAlex record W2171602877. The last sentence of the abstract says the experiment "suggests" the explanation "may lie more in" the bystander's response to other observers than in indifference to the victim. It names apathy, alienation and anomie as the usual explanations of real-life inaction; it does not say the authors reject them.
- Ruling. Lines 26 and 36 are stronger than the abstract, the only text read. Direction and comparison are right, so no meaning turns. Round 1 ruled dropped hedges minor (L2 dellavigna-2007, L8 un-hrc-2023).
- The auditor's correction is changed in one word: the abstract speaks of the bystander's response to other observers, not their presence.
- Exact correction. Line 26, second sentence: "The authors suggest the reason lies more in how a bystander reacts to the other observers than in indifference to the victim." Line 36: "The authors suggest that how a bystander reacts to other observers may explain inaction better than apathy, alienation or anomie." Same-file twin, line 42: replace "the original authors argued against apathy" with "the original authors pointed away from apathy as the explanation".

### 7. de-almeida-2019-human-stampedes: confirmed-minor (W49, W44)

- Opened: OpenAlex abstract (64 publications, 34 from 2013 to 2016, Love Parade n = 6, Hillsborough n = 4; conflicting definitions; a call for a common definition). `crowd-safety-engineering` line 58; `frontier-crowd-safety-and-dynamics` line 204; `chowhan-2026-stampede-prevention-review` line 70 (reference list does not include this review; same broad verdict); `feliciani-2023-crowd-accident-trends` line 148 (281 events, 1900 to 2019).
- Ruling on the omitted items. Chowhan 2026 is not a reply to or critique of this review: it does not cite it and it agrees with it. Feliciani 2023 is an event list. A reader of this note alone still ends at "evidence on prevention is thin", which is what the library says. Minor.
- Ruling on line 37. "Which the engineering literature avoids" is on no opened page. Held titles run against the general form: `vanumu-2020-human-stampedes-overview` (Collective Dynamics) and `chowhan-2026-stampede-prevention-review` both use the word. It is a side remark on terms and changes nothing about this review, so it stays minor; cut it.
- The auditor's replacement clause is changed. It leaned on the chertkoff note's wording about a third paper (W55). The abstract itself gives a sourced line.
- Exact correction. Line 37, third sentence: "The authors keep the word stampede while reporting that its definitions conflict and asking for a common one (abstract)." Add at the end of the paragraph: "A later systematic review, [[chowhan-2026-stampede-prevention-review]], does not list this review among its references and reaches the same broad verdict, that evidence on what prevents these events is thin; see that note for its limits. A press-based list of 281 crowd accidents, 1900 to 2019, is in [[feliciani-2023-crowd-accident-trends]]."

### 9. delong-1990-positive-feedback-trading: confirmed-minor (W44)

- Opened: OpenAlex abstracts for the journal article (10.1111/j.1540-6261.1990.tb03695.x) and the NBER working paper (10.3386/w2880). Both name noise traders who follow positive-feedback strategies and forward-looking rational speculators. Neither names passive investors.
- Not re-opened: the NBER PDF (403) and the open Harvard DASH copy (504). One attempt each; neither was retried or reached another way.
- Ruling. The detail is on no page opened by the note, the auditor or me, and no opened page contradicts it. That is "not on an opened page", not a wrong fact. Minor.
- The auditor's correction is changed: its second sentence reads oddly and asserts a source nobody opened.
- Exact correction. Line 31, first sentence: "A theoretical model of an asset market. The abstract names two kinds of trader: noise traders who follow positive-feedback strategies and forward-looking rational speculators. A third kind, passive investors, was not read on an opened page." If the fixer can open the DASH copy (`http://nrs.harvard.edu/urn-3:HUL.InstRepos:27693805`), keep the three kinds and add the section or page as locator instead.

### 10. diener-1976-halloween-deindividuation: confirmed-minor (W44, W52 narrow)

- Opened: OpenAlex records. Diener 1976: 331 citing works, no abstract. Zimbardo 1969 (W3161615994, held as `zimbardo-1969-human-choice`): 1,335. Miller and Rowold 1979 (doi 10.2466/pr0.1979.44.2.422), abstract: follows the Diener procedure with a two-sweet rule; an unseen observer recorded whether each child wore a mask; 58 unaccompanied children; 24 of 39 masked (62%) and 7 of 19 unmasked (37%) broke the rule; chi-square 3.14, p < .10. Beaman, Klentz, Diener and Svanum 1979 (doi 10.1037/0022-3514.37.10.1835), abstract: 363 and 349 trick-or-treaters; a mirror lowered rule-breaking among children asked name and address, not among children left anonymous.
- Ruling on line 28. The superlative has no source, and the count for a held chapter is four times higher. It is a remark on standing, not on what the study found; the other parts rule such words minor. Cut it.
- Ruling on line 38. The line is dated, limited to OpenAlex and says "direct". The mask study changes the manipulation and the same-lab study tests self-awareness, so neither is a direct replication and the line is not false. Both have no note: outside finds, never fails (addendum item 6).
- The auditor's correction is tightened: "often cited" was also unsourced.
- Exact correction. Line 28, first sentence: "A field experiment cited in support of the claim that anonymity and group presence raise rule-breaking (331 citing works on OpenAlex, 2026-12-28)." Line 38, after the second sentence: "Two close 1979 Halloween studies are indexed there and have no note. Miller and Rowold (Psychological Reports 44(2), 422, doi 10.2466/pr0.1979.44.2.422; abstract) followed this procedure and compared children who came masked with children who came unmasked: 24 of 39 masked (62%) and 7 of 19 unmasked (37%) took more than the two sweets allowed, chi-square 3.14, p < .10. Beaman, Klentz, Diener and Svanum (doi 10.1037/0022-3514.37.10.1835; same lab; abstract) ran two Halloween studies of self-awareness with 363 and 349 children; a mirror cut rule-breaking among children asked their name and address and not among children left anonymous. Neither is a direct replication."
- Twin outside the unit, for the owner: `map/1-foundations-history/modern-turn/deindividuation-and-side.md` line 91 says "No replication was found" with no limit.

### 11. douglas-2017-psychology-conspiracy-theories: confirmed-fail, JC (W50, W49)

- Opened: OpenAlex record for 10.1126/science.adq1814: 89 referenced works, W2731369199 (Douglas 2017) among them; the abstract's second sentence names the hypothesis that such beliefs meet psychological needs and so resist counter-evidence, and the paper tests against it. OpenAlex abstract of Douglas 2017. Repo: `costello-2024-ai-conspiracy-dialogues` Thesis; `conspiracy-belief` lines 47 and 71; `bowes-2023-conspiratorial-mind-meta` line 35. The douglas note links the costello note nowhere.
- Ruling. A held core-50 experiment that, by its own abstract, is a test against the account this review is the standard source for, that cites the review, and that two siblings use against it. The note's Replication and critique carries only the two meta-analyses. JC, not firm: no sentence in the note is false, and the review itself says belief may not satisfy the motives.
- The auditor's correction is tightened: sample and lab added, and one line on what the experiment does not measure.
- Exact correction. Add to Replication and critique: "A later held experiment bears on the framework. [[costello-2024-ai-conspiracy-dialogues]] (one lab; about 2,000 believers) found that a tailored, evidence-based dialogue with an AI model lowered belief in the chosen theory by roughly 20%, and the drop was still there 2 months later. Its abstract sets the result against the view that such beliefs resist counter-evidence because they meet psychological needs, and its reference list includes this paper (OpenAlex). Its abstract reports no measure of the three motives. See that note for the 2026 expression of concern (rescinded) and the erratum."

### 12. drehmann-2005-herding-contrarian-internet: confirmed-minor (W49)

- Opened: OpenAlex abstracts for this paper (6,400 subjects, 267 consultants, 20 decisions; all match) and for Roider and Voskort 2016 (10.1080/15427560.2016.1203322): a sequential asset market built on a career-concerns model; a sizable share of investors follow an established trend with no reputational incentive. The abstract does not name this paper or the Avery and Zemsky theory. `roider-2016-reputational-herding-lab` line 40. DECISIONS.md line 117 (author rule). Every non-frontmatter use of `roider-2016` in `map/`, `ledger/` and `mind/`: all concern the reputational motive; none sets it against the price result.
- Ruling. The contrast with this paper is the roider note's own reading, with "the designs differ". Roider 2016 is not a failed replication of, reply to or critique of this paper. The note already tells the reader the boundary is not absolute (Park and Sgroi 2012). Minor. The unstated shared author is a breach of the author rule's text requirement, also minor.
- Exact correction. Add to Replication and critique: "Roider, the third author here, later ran a laboratory asset market with Voskort in which a sizable share of investors followed an established trend even with no reputational motive ([[roider-2016-reputational-herding-lab]]; abstract). That study tests a career-concerns model, not the Avery and Zemsky theory; its note says the designs differ and leaves the gap unexplained. One shared author; the tie is stated here and the notes are not linked."

### 18. elliott-1993-football-stadia-disasters: confirmed-minor (wrong pointer)

- Opened: the de Almeida abstract (counts 64 publications; counts no events); `feliciani-2023-crowd-accident-trends` line 148.
- Ruling. A loose description of another held note. Every fact about the Elliott paper stands. The other parts rule loose restatements of held notes minor (round 2 L1 bakshy-2015).
- Exact correction. Line 43, last sentence: "A wider review of the literature (64 publications) is in [[de-almeida-2019-human-stampedes]], a press-based list of 281 crowd accidents from 1900 to 2019 is in [[feliciani-2023-crowd-accident-trends]], and a systems reading of a later case is in [[helbing-2012-love-parade]]."

### 19. ellul-1965-propaganda: confirmed-minor (W49, missing link)

- Opened: Open Library editions record (A. Colin 1962; Knopf 1965, LCCN 64017708, 320 pages, Kellen and Lerner, introduction by Kellen; Vintage 1973: all confirmed). `cantoni-2017-curriculum-ideology` line 51 and `huang-2018-hard-propaganda` line 60: both sentences sit under "What it changes in the map". `ellul-total-propaganda` lines 59, 66 and 79. OpenAlex reference lists of the two papers (10.1086/690951: 42 listed; 10.1086/696863: 26 listed): no work by Ellul in either. Book references are often missing from such lists, so this is weak evidence.
- Ruling. I weighed an upgrade, because part L3 failed the Girard note on a like pattern. The cases differ. There the held studies call themselves tests of the idea. Here neither study was designed as a test of the book; the link is the library's reading. Line 35 says "direct" and is limited to its own searches, so it is not false. The note already carries the counter-direction through Mercier. Minor.
- The auditor's correction is tightened to mark the link as the library's reading.
- Exact correction. Line 35, add: "Two held studies bear on the book indirectly; neither was designed as a test of it, and the link is this library's reading. [[cantoni-2017-curriculum-ideology]]: a curriculum reform moved students' stated views toward those the government intended, read as support for the slow, integrating kind. [[huang-2018-hard-propaganda]]: crude state messages lowered opinion of the regime and lowered stated willingness to protest, read as evidence against belief control that fits the aim at action." Line 37: replace "The bench note on Mercier (2020, Not Born Yesterday)" with "[[mercier-2020-not-born-yesterday]]".

### 20. eriksson-2007-conformist-critique: confirmed-minor (W49)

- Opened: `acerbi-2016-conformity-signatures` (Thesis; Replication and critique: exposure of morgan-2012 and muthukrishna-2016 not checked; efferson-2008 less exposed because it classified individuals). The acerbi sentences in `efferson-2008` line 44, `morgan-2012` line 42 and `muthukrishna-2016` line 44. `carryback.py --unit eriksson-2007-conformist-critique --min-score 3`: one candidate, acerbi-2016, score 7.
- Ruling. Acerbi 2016 is a critique of how other studies read their curves. It is not a later item on this paper, and it does not contradict "did observe": the acerbi note did not check the Muthukrishna study. It qualifies one side sentence. Minor.
- The auditor's correction is changed: "so curve-based answers are weaker than they look" is an inference the acerbi note does not make for these two studies.
- Exact correction. Line 42, after the sentence on the two later experiments: "A held methods critique, [[acerbi-2016-conformity-signatures]], shows by simulation that the S-shaped copying curve read as conformity can appear with no conformist bias. That note judges the Efferson study less exposed, because it classified individuals, and did not check whether the Muthukrishna study is exposed."

### Not re-opened by the second look

- De Long 1990 full text: NBER PDF (403), DASH (504).
- Crossref search for the Christakis rejoinder (429); the OpenAlex record was opened instead.
- Diener 1976 has no abstract on OpenAlex; the "no abstract" line was not tried again on other indexes.
- Wikipedia pages behind the Diener and Ellul notes: not tried.
