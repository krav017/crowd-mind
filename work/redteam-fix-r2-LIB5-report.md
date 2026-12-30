# Red-team round 2 fixes, part LIB5 (owner: librarian), 2026-12-30

14 notes, every entry on the list applied. None declined. All are `status: draft` for the skeptic. No grade is touched. Validator: 0 errors. `wording_check --offline --cross` over the 14 files: one hit, in `henein-2008` (7 words shared with an unrelated report, `london-assembly-2006-7-july-review`), in a sentence that predates this fix and was left alone. The new text was also compared with the saved full texts: no run of 7 words except the toll list in `salamati-2016` (years and numbers, older text) and one URL.

## Units

| note | what changed | source it was written from |
|---|---|---|
| `mark-2008-cost-interrupted-work` | Map section: the study gives a cost of interruption, not a count of interruptions or switching. The last sentence of Replication and critique made the same leap ("shows that the environment fragments work") and is corrected too | OpenAlex abstract, 10.1145/1357054.1357072 |
| `luskin-2022-deliberative-distortions` | Full-text status, design features, the authors' standing on their own interpretation, and the three features they argue matter, each with a page | OpenAlex abstract; article PDF at cambridge.org (HTTP 200 today), pp. 1214-1215 and 1221-1223 |
| `cialdini-1990-focus-theory` | Salience rose in the follow-up; the littering effect reversed. The inference is marked as the note's reading. The authors' pointer to a weakening injunctive norm added | OpenAlex abstract, 10.1016/j.jenvp.2021.101573 |
| `ashery-2025-llm-conventions` | Settling times by memory length, and the dependence on the model | arXiv 2606.04197 PDF v2: abstract, paragraphs 3.16 and 3.17, Table 4 |
| `ruck-2019-ira-twitter-polls` | Posting is the less settled behaviour, from one uncontrolled association; the null on whom users follow added | `dutta-2021-ira-contact-behavior`; Bail full text PMC6955293 (NCBI efetch, HTTP 200): two outcomes from Twitter accounts, no significant effect on any of the 6 |
| `fatfouta-2021-collective-narcissism-replication` | The hostility link rests on the founding paper; the 2021 study is cited for what it measured | OpenAlex abstract, 10.1177/01461672211054947; `golec-de-zavala-2009-collective-narcissism` |
| `enikolopov-2020-social-media-protest` | Thesis: the channel is a suggestion. Map section: the causal estimate is for protest, not for the channel | OpenAlex abstract, 10.3982/ecta14281 |
| `evans-2013-dual-process-theories` | The three charges in the 2018 abstract | PubMed 29571664 |
| `johnson-1987-who-concert` | The lesson asks about motive, not direction | OpenAlex abstract, 10.1525/sp.1987.34.4.03a00040 |
| `andrews-1997-movements-political-process` | Thesis and Key findings: White strategies are essential to the analysis; no result on their effect is claimed | OpenAlex abstract, 10.2307/2657361 |
| `benedetti-2021-digital-tulips` | The journal abstract gives the same figures | IDEAS page of the journal article (HTTP 200) |
| `henein-2008-crowds-made-of-people` | Full-text status; account of the night and plaza reconstruction added, limited to what `the-who-cincinnati-1979` cites | Saved text of the open thesis PDF (2026-12-28), printed pp. 21-24 and 161-168, each figure checked on its page |
| `salamati-2016-mina-stampede-intervention` | Full letter read; toll credited to the Associated Press (at least 2,177) and Reuters (at least 2,070) | Saved copy of PMC5038153 (2026-12-28), para 2 and references 3 and 4 |
| `beknazar-yuzbashev-2025-toxic-content-engagement` | Venue and Replication and critique: forthcoming in the American Economic Review; the figures stay tied to the working paper | AEA page for 10.1257/aer.20250068 (HTTP 200) |

## Not opened today

- Europe PMC answered 500 for PMC5038153. The saved copy was used and the note says so.
- The Carleton repository was not fetched today; the saved copy was used and the note says so.
- The accepted text of the American Economic Review paper (members only) and the full journal article of Benedetti and Kostovetsky were not opened.

## Twins in files outside this list

| place | what is wrong | corrected fact |
|---|---|---|
| `library/bench/golec-de-zavala-2009-collective-narcissism.md:45` | Cites `sternisko-2021-national-narcissism` for a link to "hostile" beliefs about outsiders in larger data | That study measured COVID-19 conspiracy belief, readiness to spread it, health behaviour and policy support; not hostility |
| `cases/movements/freedom-summer-1964.md:156` | Calls White counter-strategy a driver of long-run outcomes | The abstract calls the strategies critical to the analysis and reports no result on them; lines 126 and 140 of the same case have it right or nearly so |
| `frontier/hypothesis-protest-news-not-calls.md:175` | "points to coordination instead", without the hedge of its own line 128 | The abstract only suggests the channel, from additional results |
| `map/3-emotion-identity/emotional-contagion/digital-emotion-contagion.md:65`, `cases/digital/facebook-emotional-contagion-2014.md:126`, `frontier/frontier-feeds-and-polarization.md:231`, `frontier/hypothesis-hostility-edge-from-ranking.md:260`, `frontier/hypothesis-superspreader-supply-substitution.md:166` | `beknazar-yuzbashev-2025` called a working paper | Forthcoming in the American Economic Review (AEA page, 2026-12-30); the figures come from the working paper |

`map/7-media-digital-crowds/attention-ranking/engagement-ranking.md:99` and `ledger/claims/emotional-contagion-through-feeds.md:57` say "working paper" beside the figures. That is true of the version the figures come from, but silent on the acceptance.

`library/BIBLIOGRAPHY.md:808` carries the old venue until the index is rebuilt.

## Unsettled

- `andrews-1997`, Thesis: "not a single season of protest, explains" is stronger than the abstract, which gives local movements "a central, though complex, role" and does not name Freedom Summer. The note marks the contrast as its own reading further down. Not on the list, left alone.

## Second key (skeptic, 2026-12-30)

17 files checked, 0 fail: 10 pass, 7 minor (fixed in place). All are signed `verified`. Sources were opened again today: the OpenAlex and PubMed abstracts, arXiv 2606.04197v2, PMC6955293 and PMC5038153 at NCBI, the Carleton thesis PDF, the AEA and IDEAS pages. The Luskin article PDF was read from the copy saved by an earlier part.

| file | verdict | note |
|---|---|---|
| `mark-2008-cost-interrupted-work` | minor | The cost was laid on "the situation". The abstract says personality predicts it too, so the line now says that it arises under interruption and differs between people |
| `luskin-2022-deliberative-distortions` | pass | pp. 1214 and 1221-1223 carry every statement |
| `cialdini-1990-focus-theory` | pass | |
| `ashery-2025-llm-conventions` | pass | All six settling times match Table 4 |
| `ruck-2019-ira-twitter-polls` | pass | |
| `fatfouta-2021-collective-narcissism-replication` | minor | "Did not measure hostility" was wider than what was read; limited to the abstract |
| `enikolopov-2020-social-media-protest` | pass | |
| `evans-2013-dual-process-theories` | pass | |
| `johnson-1987-who-concert` | pass | |
| `andrews-1997-movements-political-process` | minor | Thesis was stronger than the abstract (10.2307/2657361). It now gives local movements a major but complex part long after the peak, and drops "not a single season of protest, explains" |
| `benedetti-2021-digital-tulips` | pass | |
| `henein-2008-crowds-made-of-people` | minor | The match with Johnson's interviews is not independent: the thesis draws on that paper (p. 21). Said so |
| `salamati-2016-mina-stampede-intervention` | pass | |
| `beknazar-yuzbashev-2025-toxic-content-engagement` | pass | |
| `golec-de-zavala-2009-collective-narcissism` | minor | Same narrowing as in `fatfouta-2021-collective-narcissism-replication` |
| `freedom-summer-1964` | minor | Sources line: the abstract studies local movements, so "local organization" was replaced. Existing record extended |
| `hypothesis-protest-news-not-calls` | minor | The new line is right as written; the word minor comes from the earlier check in the same record, which was extended |

The `andrews-1997` item under "Unsettled" is closed. `wording_check --offline --cross`: one hit, the older sentence in `henein-2008-crowds-made-of-people`. The twins in files outside the list were not touched.
