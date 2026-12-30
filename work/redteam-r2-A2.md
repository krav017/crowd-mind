# Red-team round 2, part A2 (exam questions)

Date: 2026-12-28. Auditor: skeptic. Round: 2. Seed 20261225.

Counts: units 10, pass 8, minor 2, fail 0, fail rate 0%.

No repo file was edited. Earlier review records were not used as evidence. Slugs are written as code spans, not links.

## Results

| # | unit | verdict | class | firmness | finding |
|---|---|---|---|---|---|
| 1 | `exams/exam-evidence-and-dead-claims.md` Q81 | pass | | na | Every sentence matches `the-group-mind` (dead), the cards and the Baudains abstract re-opened at OpenAlex. |
| 2 | `exams/exam-evidence-and-dead-claims.md` Q91 | pass | | na | 18 notes, 11 lines, six Sussex notes, evidence types, 126 videos of 107 incidents and the maritime study all match the claim and the opened pages. |
| 3 | `exams/exam-evidence-and-dead-claims.md` Q92 | minor | W49 | na | Line 253 gives a direction for Morgan 2012 that the abstract does not state; the claim it rests on was hedged on 2026-12-28 and this twin was not. |
| 4 | `exams/exam-explain-markets-and-digital.md` Q22 | pass | | na | Matches the case, the two cards and the Temin and Voth abstract re-opened at OpenAlex. |
| 5 | `exams/exam-explain-markets-and-digital.md` Q32 | minor | W44 | na | Line 176 says "trained student network"; no case, note or opened page says the students were trained. |
| 6 | `exams/exam-explain-markets-and-digital.md` Q33 | pass | | na | Matches the case, the conformity card, the Ni abstract and full text; the Sohn figures could not be re-opened (503). |
| 7 | `exams/exam-explain-markets-and-digital.md` Q34 | pass | | na | Matches the case, the Laidlaw full text (170, 15,000, tens of thousands, dismissed by landing) and the Tsikata abstract. |
| 8 | `exams/exam-explain-markets-and-digital.md` Q40 | pass | | na | Matches the case, the claim and the Martino, Radhakrishnan and Hartung abstracts re-opened at OpenAlex. |
| 9 | `exams/exam-explain-physical-and-movements.md` Q5 | pass | | na | Matches the case, both Saudi ministry pages, and the Mehrvarz and Helbing abstracts. |
| 10 | `exams/exam-explain-physical-and-movements.md` Q11 | pass | | na | Matches the case, the ACLED report page and the New York inquiry PDF (printed pp. 1, 7, 39, 40). |

## Minor units

### 3. Q92, `exams/exam-evidence-and-dead-claims.md` line 253 (W49, twin behind the claim)

Sentence: "Two held experiments on copying fit it better: people leaned more on others' choices when the task was harder (`toyokawa-2019-wisdom-madness-crowds`, `morgan-2012-social-learning`)."

Evidence.
- Toyokawa 2019, PubMed abstract (https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=30944445&rettype=abstract&retmode=text): harder tasks drew more conformity. The sentence holds for this study.
- Morgan 2012, OpenAlex abstract (https://api.openalex.org/works/doi:10.1098/rspb.2011.1172): task difficulty is one of eight listed factors that influenced the use of social information, "adaptively". No direction is given for any factor.
- `ledger/claims/conformity-under-ambiguity-and-unanimity.md`, ambiguity paragraph, as changed on 2026-12-28: the direction is marked as the note's reading, the abstract does not spell it out, and the full text was not opened.
- Full text tried today: Europe PMC `PMC3248730/fullTextXML` answered 500. Not re-opened.

Why minor and not fail: the direction is the one the note's Thesis gives, no opened page contradicts it, and the answer's conclusion does not move (the two papers count as one line and the grade stays contested). What is missing is the hedge the claim now carries.

Correction: "Two held experiments on copying fit it better. In one, harder tasks drew more conformity (`toyokawa-2019-wisdom-madness-crowds`). In the other, task difficulty was among the factors that shifted the use of others' choices in the direction its models call adaptive; its note reads that as more copying on hard tasks, and the abstract gives no direction (`morgan-2012-social-learning`)."

Checked and right in Q92: 133 studies and 17 countries (Bond and Smith abstract), N = 210 and 33% (Franzen abstract), 1 of 396 critical trials (Perrin abstract), almost no difference from unanimity with sincere majorities (Mori abstract), the Sherif note built from a secondary description, both grade labels, `normative-conformity` contested.

### 5. Q32, `exams/exam-explain-markets-and-digital.md` line 176 (W44, unsupported detail word)

Sentence: "`resource-mobilization` (contested) explains the timing: an organization with a film and a trained student network launched the push."

Evidence.
- `cases/digital/kony-2012.md`, Timeline bullet 1 and Who moved first: a student base built through screenings and public actions; a committed student base. No word about training.
- `library/bench/gregory-2012-kony-video-advocacy.md`, Key findings: about seven years building a student base through school screenings and yearly films. No word about training.
- Repo grep for "trained student", "trained network", "trained youth": the only hit on this topic is this line.
- The Gregory essay text could not be re-opened today: OpenAlex returns no abstract for the DOI, Crossref holds none, and the publisher page answered 403.

Correction: "an organization with a film and a student base built over about seven years of school screenings launched the push."

Checked and right in Q32: 66,000 views on day one, over 9 million the next day, 9.6 million followers, and a large amount of awareness traced to one account (Pew report page, https://www.pewresearch.org/internet/2012/03/15/the-viral-kony-2012-video-2/markdown, opened today); other celebrities listed without dates (same page); the card wording for `structural-virality` and the reach-is-not-influence step of `network-degree-and-hubs`; all six grade labels.

## Pass units: what was opened

- Q81. `ledger/claims/the-group-mind.md`, `ledger/claims/crowds-follow-shared-identity-and-norms.md`, `cases/physical/st-pauls-riot-1980.md`, the Baudains note. Abstracts at OpenAlex: 10.1111/1745-9125.12004 (far from random, crime pattern theory in particular, contagion within 24 hours, police-detected incidents only) and 10.1002/ejsp.2420140102 (limits of participation and of crowd action). Five grade labels equal the files.
- Q91. `ledger/claims/mass-panic-in-disasters-is-rare.md` and `ledger/changelog.md` row of 2026-12-13 (solid to contested). The 18 supporting notes counted by hand: 11 lines, six Sussex notes, three fire-engineering notes; evidence types read in each frontmatter, none a replication, meta-analysis or large preregistered study. Europe PMC full text PMC10620751: 126 videos, 107 incidents, panic only in the background section. OpenAlex abstract 10.1073/pnas.1207156109: 18 disasters, over 15,000 people, crew above passengers. Library grep for a panic rate: none held.
- Q22. `cases/markets/south-sea-bubble-1720.md`, step 5 of `market-reflexivity`, step 3 of `limits-to-arbitrage`, the Temin note (no replication with a second ledger). OpenAlex abstract 10.1257/0002828043052268.
- Q33. `cases/digital/ice-bucket-challenge-2014.md`, `normative-conformity` (step 6 and the grade paragraph: one lab's direct test). OpenAlex abstract 10.1136/bmj.g7185 (99 participants, 1.43, median 1 day, moderately transmissible) and Europe PMC full text PMC4267700 (the authors say the figure understates overall spread; no response found counted as declined). OpenAlex abstract 10.1016/j.joep.2023.102624.
- Q34. `cases/digital/justine-sacco-2013.md`. MDPI full text https://www.mdpi.com/2075-471X/6/1/3/htm. OpenAlex abstract 10.1080/02500167.2015.1020505.
- Q40. `cases/digital/tiktok-tics-2021.md`, `ledger/claims/mass-social-media-induced-illness.md`. OpenAlex abstracts 10.1111/ene.15611 (294, 87%, 66%, almost 60%, social modelling), 10.15585/mmwr.mm7108e2 (two of nine conditions in 2020), 10.1002/mdc3.70384 (30 patients, daily social media time no influence). Eleven tic notes in the library, all eleven in the case.
- Q5. `cases/physical/mina-hajj-crush-2015.md`. Saudi ministry pages news-2015-09-24-007 and News-2015-09-24-009 (possible violation of the movement plans, probe ordered; 700 dead, over 860 injured). OpenAlex abstracts 10.32592/ircmj.2021.23.3.92 (25 September, 2,431, 403 records, dehydration then heat exhaustion) and 10.1103/physreve.75.046109 (stop-and-go then turbulent flow, falling and trampling, no wedged pile). Library grep: no inquiry report and no video analysis of the 2015 event.
- Q11. `cases/movements/black-lives-matter-2020.md`, `ledger/claims/indiscriminate-policing-escalates-crowd-conflict.md`. ACLED report page (7,750; 93%; more than 9% against 3%; footnote 7; Oregon under 17% to over 42%). New York inquiry PDF, 116 pages, fetched 200 from nyc.gov: printed p. 1 (largely peaceful, most officers appropriate), p. 7 (violence toward officers), p. 39 (looting by opportunists), p. 40 (size and look of the force provoking additional violence, followed by the crowd-psychology guidance).

Tools. `carryback.py --paths exams --unit <file> --min-score 3` for the three files: no lead touches these ten questions beyond what is noted under Q92 (the Acerbi 2016 caution on response curves is carried by the claim, not by Q92; it does not change the sentence Q92 makes). `wording_check.py --offline --cross --paths` on the three files: 2 prose hits, neither in these ten questions (Q93 line 263, 8 tokens; Q36 line 212, 8 tokens). All grade labels in the ten answers equal the linked files today.

## Not re-opened

- Sohn 2017 (Q33): 26% of 1,500 videos, an estimated 220 million dollars, donations near earlier levels by September 2014, the wider donor pool. nature.com answered 503. Read only in the note and the case.
- Gregory 2012 (Q32): the 500,000-view target, the scaled-back April action, the first sharers as existing supporters, the credit for a push on policy. OpenAlex no longer returns text for 10.1093/jhuman/hus024, Crossref holds no abstract, the publisher page answered 403. The case and note locators "essay text at OpenAlex" could not be reproduced today.
- Morgan 2012 full text (Q92): Europe PMC answered 500.
- Jack 2023 (Q40): the summer 2020 start of the rise in girls, read in the note only.
- Mueller-Vahl 2022 full text (Q40): channel start 21 February 2019, first patient May 2019, every patient reported watching. Read in the note only.
- Reny 2021, Pressman 2022 (Q11): not opened; Q11 uses only that the Pressman abstract does not name its sources, read in the case.

## Outside finds

None new. Items seen that the notes already record as having no note: Davies and colleagues 2013 (10.1038/srep01303, in the Baudains note); Shea 2007, two papers (in the Dale and Temin notes); the ACLED 2021 companion report (in the Kishi note); Gary and colleagues 2026 (10.3389/frcha.2026.1936806, in the Martino note).

## Notes for the orchestrator

- `tools/validate.py` today prints one error, a broken link in `work/redteam-r2-L3.md`. It is not from this part.
- The Q92 twin at line 253 is the same statement that `work/r6t-twins.md` line 33 listed for correction. It is still in the file.
