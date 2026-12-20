# Twins triage, part TW1 (skeptic, read-only)

- Date: 2026-12-20
- Input: `work/twins-report.md` and `work/twins-report.json` (sweep of 2026-12-20).
- Scope: conflict tiers 1, 2, 3 and 6 (8 + 21 + 74 + 69 pairs) and orphan-figure tiers 1, 3 and 4 (21 + 52 + 8). 253 hits, all read.
- Nothing in the knowledge base was edited. This file is the only file written.

## Result in one paragraph

No drift and no untraceable figure in these tiers. One citation is attached to the wrong source (a card line). 29 hits are note gaps: the figure is on the cited page, the citing file is right, and the source note does not record it. 2 hits could not be re-opened today (Madestam manuscript, bot challenge at two repositories). The other 221 are two different facts, the file's own arithmetic or design value, or a figure that sits in a different note from the one the tool named.

## Counts by verdict and tier

| class | tier | hits | ok | drift | wrong-attachment | untraceable | note-gap | not opened |
|---|---|---|---|---|---|---|---|---|
| conflict | 1 | 8 | 4 | 0 | 0 | 0 | 4 | 0 |
| conflict | 2 | 21 | 12 | 0 | 0 | 0 | 7 | 2 |
| conflict | 3 | 74 | 74 | 0 | 0 | 0 | 0 | 0 |
| conflict | 6 | 69 | 68 | 0 | 0 | 0 | 1 | 0 |
| orphan-figure | 1 | 21 | 12 | 0 | 1 | 0 | 8 | 0 |
| orphan-figure | 3 | 52 | 43 | 0 | 0 | 0 | 9 | 0 |
| orphan-figure | 4 | 8 | 8 | 0 | 0 | 0 | 0 | 0 |
| total | | 253 | 221 | 0 | 1 | 0 | 29 | 2 |

"Not opened" is not one of the brief's five verdicts. It is used for two hits where the figure is in no note and the page would not open today, but the case's own review block records a strict read of those pages on 2026-12-13. Calling them untraceable would order a cut on the strength of a bot wall. See "Could not open".

Why the 63 `ok` orphan hits are not orphans:

| reason | hits |
|---|---|
| the figure is in another note that the same paragraph links (the tool tied it to the wrong slug through `name` or `carried`) | 30 |
| the file's own arithmetic, a design value in a Proposed test, or a search-hit count | 26 |
| a rounding, a unit conversion (139 days told as about 4.5 months), a count told as a share, or a section label read as a number | 7 |

## Fixes needed, by owner

### Theorist (1)

**T-1. `map/7-media-digital-crowds/ai/companion-bots.md:76` (Boundary conditions). Verdict: wrong-attachment. Hit O1-12.**

- Current sentence: "The 981-person trial had no arm without a chatbot; the 2,028-person trial compared variants of one model with each other ([[kirk-2025-relationship-seeking-ai]], Method, v2 pp. 2-3)."
- Defect: the sentence states a fact about the 981-person trial and cites only the Kirk note. The 981-person trial is the Fang trial. Nothing in the sentence is false; the citation does not cover its first half.
- What the pages say. Fang: arXiv abstract, opened 2026-12-20 at https://export.arxiv.org/api/query?id_list=2503.17473, gives a four-week randomized experiment with n = 981. The Fang note records, from the full text, that the chatbot was ChatGPT (Method) and that no arm went without a chatbot (Replication and critique). Kirk: the note records 2,028 in the trial (v2 throughout) and five steered variants of one model with no arm that used no AI (review block, pp. 3, 14 and 15).
- Replacement sentence: "The 981-person trial had no arm without a chatbot ([[fang-2025-chatbot-psychosocial-rct]], Method; Replication and critique); the 2,028-person trial compared variants of one model with each other ([[kirk-2025-relationship-seeking-ai]], Method, v2 pp. 2-3)."
- Twin lines: none. `python3 tools/twins.py --figure 981` lists 13 statements in 4 files; every other body statement that carries 981 already cites the Fang note (`companion-bots.md:82`, `:92`, `:104`; `frontier/frontier-generative-ai-and-synthetic-crowds.md:342`; `frontier/review.md:777`).

### Analyst, librarian, skeptic (ledger), modeler

No fix is needed in `cases/`, `applications/`, `ledger/` or `methods/` from these tiers. The librarian's work is the note-gap list at the end.

## Wording notes (not defects under the brief's verdicts)

These came up while reading. Each copy is compatible with its twin, but a reader can take it the wrong way.

1. `cases/digital/tiktok-tics-2021.md:72` (hit C3-51). "it was reported after onset" can be read as "the exposure came after onset". The ledger twin, `ledger/claims/mass-social-media-induced-illness.md:22`, says the exposure came before onset, and the Hull note agrees (Key findings, line 47); the note's point is that patients gave the report after symptoms began (line 51). Suggested wording for the analyst: "In the two patient sources that report exposure, patients reported it themselves after their symptoms had begun, with no comparison group".
2. `frontier/frontier-generative-ai-and-synthetic-crowds.md:349`, `frontier/review.md:728` and `:734`, `map/7-media-digital-crowds/ai/ai-persuasion.md:200` (hits O1-2 to O1-5, C2-6 to C2-9). "About 4.5 months" is the note's median of 139 days. The copies agree with each other and with the note. Writing "a median of 139 days (about 4.5 months)" in one of them, or adding the month figure to the note, would stop the tool flagging it again. Optional.

## Pages opened today

Every `note-gap` verdict below rests on a page fetched on 2026-12-20, not on another file's paraphrase. PDF text was searched with line breaks joined.

| source note | URL opened | what was found, and where |
|---|---|---|
| home-office-2011-disorder-overview | https://assets.publishing.service.gov.uk/media/5a748264ed915d0e8bf18ddf/overview-disorder-aug2011.pdf | p. 3: data from 19 forces cover 4,105 arrests, against 4,681 disorder-related arrests reported by all forces in England and Wales up to 29 September 2011. pp. 4 and 15: the ten main forces had arrested 3,960 people; p. 15 dates this to 12 September 2011. Printed and PDF page numbers are the same. |
| pew-2012-viral-kony-video | https://www.pewresearch.org/internet/2012/03/15/the-viral-kony-2012-video-2/markdown | First two days: 77% of the Twitter conversation supportive, 7% skeptical or negative; from 7 March the skeptical share rose to 17%. Nearly 5 million tweets in the week after posting. |
| pew-2012-viral-kony-video | https://www.pewresearch.org/internet/2012/03/15/methodology-36-6/markdown | Telephone interviews 9 to 11 March 2012 with 814 adults; margin of error 4.0 points; tone analysis of more than 5.4 million tweets, 5 to 12 March, by keyword search. |
| sec-2021-gamestop-staff-report | https://www.sec.gov/files/staff-report-equity-options-market-struction-conditions-early-2021.pdf | Printed p. 18: 13 January close and volume (about 144 million against about 7 million); 22 January rise from 43 to 72 dollars in about three hours. Printed p. 19: 197.2 million shares on 22 January, the month's highest. Printed p. 20, note 60: unique accounts from 9,220 to 60,515 on 13 January. Printed p. 21: short interest 122.97% of float; AMC 11.4%. Printed page is PDF page minus 1. |
| assemblee-nationale-2021-maintien-ordre | https://www.assemblee-nationale.fr/dyn/opendata/RAPPANR5L15B3786.html | The Justice Minister's hearing figure of 3,393 custody orders at Gilets jaunes demonstrations is quoted directly before the Amnesty figure of 11,203 (3,213 in Paris), under heading 1.a on faster prosecution. The quote states no period or area. The roman and letter levels of the heading (III.B) were not re-checked. |
| averill-2005-wtc-occupant-behavior | https://nvlpubs.nist.gov/nistpubs/Legacy/NCSTAR/ncstar1-7.pdf | Table 6-13, printed p. 94 (PDF p. 132): sources of help before WTC 2 survivors began to leave, n = 60; co-worker 56%, stranger 5%. |
| hillsborough-independent-panel-2012-report | https://assets.publishing.service.gov.uk/media/5a7c9e4840f0b65b3de0a0ff/0581.pdf | Para 1.61, printed p. 35 (PDF p. 39): the split between pens was not recorded; the two central pens had capacities of 1,000 and 1,100. |
| house-of-commons-1721-committee-of-secrecy | https://archive.org/download/bim_eighteenth-century_the-several-reports-of-t_great-britain-parliamen_1721/bim_eighteenth-century_the-several-reports-of-t_great-britain-parliamen_1721_djvu.txt | The committee found the company then held in its own right only a small quantity of stock, not above 25,000 or 30,000 pounds. The OCR text carries no usable page numbers, so the case's "p. 2" was not re-checked. |
| jaidka-2026-elite-effect | https://www.researchsquare.com/article/rs-9347980/latest.pdf | Table 2, printed p. 12: median active days 20 (control), 16 (blocking), 15.5 (scrubbing). |
| jaidka-2026-elite-effect | https://assets-eu.researchsquare.com/files/rs-9347980/v1/2dfa90e013cec0ad101b19a1.pdf | Supplement, Appendix E, PDF p. 19: use on at least nine days among endline respondents, 194/213 = 91.1%, 181/204 = 88.7%, 227/227 = 100%. |
| liang-2024-seoul-crowd-crush | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11244771/fullTextXML | From 18:30 the crowd was let onto the south-street driveways (citing its reference 22); overcrowding calls between 18:34 and 22:11; order to send all personnel at 22:18; first rescue team at 22:28. |
| cipriani-2024-tracing-bank-runs | https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr1104.pdf | Table 5, printed p. 25 (PDF p. 27): afternoon share of payment value sent, 28.21 (significant at 1%) for banks run on 10 March; 4.67 (standard error 3.62, not significant) for 13 March. |
| gauthier-2026-x-feed-algorithm | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13061628/fullTextXML | Results, the passage before Fig. 3: increases of 480%, 408% and 508% in likes, reposts and comments. |
| potter-2003-letters-fcc-war-worlds | https://www.archives.gov/publications/prologue/2003/fall/war-of-worlds.html | CBS and American Institute of Public Opinion surveys found between 40 and 50 percent of listeners tuned in late. |
| select-committee-2022-january-6-final-report | https://www.govinfo.gov/content/pkg/GPO-J6-REPORT/pdf/GPO-J6-REPORT.pdf | Printed p. 644 (PDF p. 670): the Proud Boys reached the west side of the Capitol shortly after 11:00 a.m. |
| (no note) Pew page cited by URL in `ledger/claims/trust-migration-from-institutions-to-in-groups.md:105` | https://www.pewresearch.org/2025/05/08/americans-trust-in-one-another/markdown | General Social Survey: 46% in 1972 and 34% in 2018 said most people can be trusted. Matches the claim. |
| fang-2025-chatbot-psychosocial-rct | https://export.arxiv.org/api/query?id_list=2503.17473 | Abstract: four-week randomized experiment, n = 981. |

## Could not open

- **madestam-2013-tea-party-protests**, accepted manuscript on Harvard DASH (handle 1/13457753). DASH returned a human-verification page (HTTP 405); EconStor (handle 10419/280507) returned a bot challenge; the author-page and working-paper URLs tried returned 403 or 404; the CORE API returned 429. The challenges were not worked around. Two hits depend on it, both in `cases/movements/tea-party-2009.md`: line 70, rain cut coverage by about one article per newspaper, 20% to 25% of the mean (p. 22); line 86, 2.7 to 5.5 million extra Republican House votes (p. 26). Neither figure is in the note. The case's review block (line 30) records that the strict audit of 2026-12-13 read printed pp. 19-23 and 25-26 of the DASH copy. Recommendation: leave the two sentences as they are, and have the librarian add both figures to the note when the manuscript can next be opened. If the orchestrator wants the stricter reading, the fix is to append "(not re-opened on 2026-12-20)" to each of the two locators, not to cut.
- Two locators were confirmed in content but not in page or section number: the South Sea report's "p. 2" (OCR text without page numbers) and the upper levels of "section III.B.1.a" in the Assemblée nationale report.

## Notes for the tool's owner (modeler)

1. 32 of the 81 orphan hits read here were tied to the wrong slug (30 of them end as `ok`, one as the wrong-attachment above, one as a note gap in the right note). The figure belongs to another note linked earlier in the same bullet or paragraph (examples: `kirk` for `fang`, `piccardi` for `stray`, `higham` for `lu`, `hoffer` for `wolfowicz`, `janis` for `park`, `schultz` for `sec-2021`, `mehrvarz` for `saudi-moh`). Testing the figure against every note linked in the same paragraph before reporting it would remove most of orphan tier 3.
2. 26 hits are design values or arithmetic inside "Proposed test" sections of hypothesis files, or hit counts inside search records.
3. Tier 6 produced no real conflict in 69 pairs. Tier 3 produced none in 74. In both, the two copies state one fact from opposite ends ("A more than B" against "B less than A") or state two findings of one paper.
4. Section labels such as "I.4 to I.5" and ranges such as "60 to 66 days" are read as figures or as arithmetic.

## Every hit and its verdict

IDs follow the order of `work/twins-report.json` inside each tier.

### Conflict tier 1

| id | slug | A | B | verdict | reason |
|---|---|---|---|---|---|
| C1-1 | gerlach-2021-loveparade-ursachen | `frontier/hypothesis-oscillation-onset-warning.md:117` | `frontier/hypothesis-warning-to-stop-interval.md:224` | ok | Two different intervals, both marked as file arithmetic: first waves (16:30 or 16:38) to pile, and fence opening (16:31) to pile at 16:45 to 16:49, which is 14 to 18 minutes. Times are in the note (lines 100-118). |
| C1-2 | gerlach-2021-loveparade-ursachen | `frontier/hypothesis-warning-to-stop-interval.md:224` | `library/frontier-2020s/gerlach-2021-loveparade-ursachen.md:118` | ok | 14 to 18 minutes is the file's arithmetic; the note's 10 to 15 minutes is how long the pile would still have lasted (p. 77). Different quantities. |
| C1-3 | home-office-2011-disorder-overview | `cases/physical/london-riots-2011.md:38` | `library/bench/home-office-2011-disorder-overview.md:38` | note-gap | 3,960 is on pp. 4 and 15 of the report; the note holds only 4,105. |
| C1-4 | ireland-2026-science-versus-scientists-trust | `frontier/hypothesis-science-trust-fall-is-partisan.md:327` | `library/frontier-2020s/ireland-2026-science-versus-scientists-trust.md:160` | ok | 55 is the hypothesis's own design floor (its precondition asks for at least 55 indexed countries); 67 is the note's face-to-face country count. |
| C1-5 | nyhan-2023-like-minded-sources | `frontier/frontier-feeds-and-polarization.md:180` | `frontier/review.md:637` | ok | 19,857 belongs to allcott-2024 and is in that note; 23,377 belongs to nyhan-2023 and is in that note. Two studies. |
| C1-6 | pew-2012-viral-kony-video | `cases/digital/kony-2012.md:33` | `library/bench/pew-2012-viral-kony-video.md:38` | note-gap | 77% and 7% for the first two days are on the report page; the note holds only the 5 to 12 March shares. |
| C1-7 | sec-2021-gamestop-staff-report | `cases/markets/gamestop-2021.md:96` | `library/frontier-2020s/sec-2021-gamestop-staff-report.md:31` | note-gap | 9,220 to 60,515 is in note 60 on printed p. 20; the note says only 'under 10,000'. |
| C1-8 | sec-2021-gamestop-staff-report | `cases/markets/gamestop-2021.md:83` | `library/frontier-2020s/sec-2021-gamestop-staff-report.md:31` | note-gap | Same pair of figures as C1-7. |

### Conflict tier 2

| id | slug | A | B | verdict | reason |
|---|---|---|---|---|---|
| C2-1 | assemblee-nationale-2021-maintien-ordre | `cases/movements/gilets-jaunes-2018.md:38` | `library/frontier-2020s/assemblee-nationale-2021-maintien-ordre.md:40` | note-gap | 3,393 custody orders is in the report beside the Amnesty figure; the note holds 11,203 only. |
| C2-2 | averill-2005-wtc-occupant-behavior | `cases/physical/world-trade-center-evacuation-2001.md:62` | `library/bench/averill-2005-wtc-occupant-behavior.md:50` | note-gap | 56% and 5% (n = 60) are in Table 6-13, printed p. 94; the note does not record that table. |
| C2-3 | becker-2021-crowd-classification | `frontier/hypothesis-exchange-helps-mean-hurts-vote.md:124` | `ledger/claims/exchange-after-first-estimates-helps.md:109` | ok | Groups of 35 is the hypothesis's design (from becker-2019, in that note); 60 trials of 20 is in the becker-2021 note. |
| C2-4 | gerlach-2021-loveparade-ursachen | `frontier/hypothesis-oscillation-onset-warning.md:139` | `frontier/hypothesis-warning-to-stop-interval.md:224` | ok | Two file-arithmetic intervals from different start times (15:54 east-entry waves; 16:31 fence opening). 15:54 to 16:45 is 51 minutes. |
| C2-5 | go-2026-coordinated-llm-comments | `frontier/frontier-generative-ai-and-synthetic-crowds.md:333` | `frontier/review.md:760` | ok | Two sources: go-2026 (1,000 adults, 20 comments, in its note) and lewandowsky-2019 (393 adults, about 16 points, in its note). |
| C2-6 | hackenburg-2026-ai-out-persuades-experts | `frontier/hypothesis-ai-persuasion-edge-fades.md:239` | `frontier/review.md:734` | ok | Two follow-ups in one note: attitudes at medians of 154 to 305 days (5 to 10 months) and the Study 4 donation at a median of 139 days (about 4.5 months). Table S63. |
| C2-7 | hackenburg-2026-ai-out-persuades-experts | `frontier/frontier-generative-ai-and-synthetic-crowds.md:349` | `frontier/hypothesis-ai-persuasion-edge-fades.md:239` | ok | As C2-6. |
| C2-8 | hackenburg-2026-ai-out-persuades-experts | `frontier/frontier-generative-ai-and-synthetic-crowds.md:349` | `frontier/review.md:722` | ok | As C2-6. |
| C2-9 | hackenburg-2026-ai-out-persuades-experts | `frontier/frontier-generative-ai-and-synthetic-crowds.md:349` | `map/7-media-digital-crowds/ai/ai-persuasion.md:240` | ok | As C2-6. |
| C2-10 | hillsborough-independent-panel-2012-report | `cases/physical/hillsborough-1989.md:55` | `ledger/claims/crowd-crushes-come-from-density-not-panic.md:98` | note-gap | Capacities of 1,000 and 1,100 are in para 1.61, printed p. 35; the note does not record them. |
| C2-11 | home-office-2011-disorder-overview | `cases/physical/london-riots-2011.md:38` | `library/bench/home-office-2011-disorder-overview.md:38` | note-gap | As C1-3. |
| C2-12 | home-office-2011-disorder-overview | `cases/physical/london-riots-2011.md:38` | `library/bench/home-office-2011-disorder-overview.md:38` | note-gap | 4,681 arrests up to 29 September 2011 is on p. 3; the note holds 4,105 only. |
| C2-13 | house-of-commons-1721-committee-of-secrecy | `cases/markets/south-sea-bubble-1720.md:34` | `library/bench/house-of-commons-1721-committee-of-secrecy.md:39` | note-gap | The report says the company held not more than 25,000 or 30,000 pounds of stock in its own right; the note does not record it. |
| C2-14 | ipcc-2020-thematic-study-public-order-events | `cases/movements/hong-kong-protests-2019.md:64` | `library/frontier-2020s/ipcc-2020-thematic-study-public-order-events.md:43` | ok | 1,641 is 542 plus 1,099, both in the note. |
| C2-15 | madestam-2013-tea-party-protests | `cases/movements/tea-party-2009.md:70` | `library/bench/madestam-2013-tea-party-protests.md:38` | not-opened | Different facts (coverage cut against rally-size cut). The 20% to 25% figure is not in the note and the manuscript could not be opened today. |
| C2-16 | madestam-2013-tea-party-protests | `cases/movements/tea-party-2009.md:86` | `library/bench/madestam-2013-tea-party-protests.md:40` | not-opened | Different facts (national estimate against votes per protester). The 2.7 to 5.5 million figure is not in the note and the manuscript could not be opened today. |
| C2-17 | piccardi-2025-feed-reranking | `frontier/frontier-feeds-and-polarization.md:192` | `frontier/hypothesis-hostile-content-dose.md:171` | ok | 0.03 s.d. and 1.5 points belong to stray-2026 and are in that note; the 2 points belong to piccardi-2025. |
| C2-18 | piccardi-2025-feed-reranking | `frontier/frontier-feeds-and-polarization.md:192` | `library/frontier-2020s/piccardi-2025-feed-reranking.md:33` | ok | As C2-17. |
| C2-19 | sec-2021-gamestop-staff-report | `cases/markets/gamestop-2021.md:85` | `library/frontier-2020s/sec-2021-gamestop-staff-report.md:30` | note-gap | 22 January figures (43 to 72 dollars, 197.2 million shares) are on printed pp. 18-19; the note holds only the 13 January volume. Two different days. |
| C2-20 | sohn-2017-ice-bucket-delivers | `cases/digital/ice-bucket-challenge-2014.md:60` | `library/bench/sohn-2017-ice-bucket-delivers.md:42` | ok | 74% is 100 minus 26, marked 'computed here'. |
| C2-21 | ye-2021-inertia-trend-seeking | `frontier/hypothesis-identity-tags-block-tipping.md:133` | `library/frontier-2020s/ye-2021-inertia-trend-seeking.md:77` | ok | 40 rounds is the hypothesis's own design value. |

### Conflict tier 3

All 74 are `ok`. One reason per slug.

| ids | slug | pairs | verdict | reason |
|---|---|---|---|---|
| C3-1 to C3-2 | alsharawy-2025-tiktok-influencers | 2 | ok | Same finding in two wordings (felt worse; more negative feeling). |
| C3-3 to C3-4 | aral-2011-diversity-bandwidth | 2 | ok | Same claim told from both ends: weak bridges can carry less new information than strong, high-volume ties. |
| C3-5 | aral-2012-influential-susceptible | 1 | ok | Two findings of one paper: some people are more influential, and they are less susceptible. |
| C3-6 to C3-10 | atkisson-2012-prestige-arrowheads | 5 | ok | Same finding in all four files: prestige was used as much as success although success was the better cue. |
| C3-11 to C3-12 | bakshy-2015-ideologically-diverse-news | 2 | ok | Same finding both ways round: own choices cut cross-cutting exposure more than ranking did. |
| C3-13 to C3-14 | bergeron-boutin-2026-untrustworthy-sources-meta | 2 | ok | Same finding: visits unchanged, 1,154 and 928 tracked users. |
| C3-15 | card-2008-tipping-segregation | 1 | ok | 'Minority share' against 'most cities'. No shared fact in conflict. |
| C3-16 | cftc-2022-ftx-complaint | 1 | ok | 'Held by' against 'failed because'. Same allegation. |
| C3-17 to C3-26 | cipriani-2024-tracing-bank-runs | 10 | ok | 'Returns led outflows' equals 'lagged returns predicted outflows' (Section 5.3, Table 8). The 1.7 to 2.1 text range against the 1.7 to 2.0 table range is stated in the note and explained in both files. Higher HTM loss (0.099 against 0.053) and lower tier-1 ratio are two rows of Table 6, both in the note. |
| C3-27 | cornelli-2023-crypto-shocks-retail-losses | 1 | ok | A heading against a finding. |
| C3-28 | dasgupta-2011-trade-persistence | 1 | ok | Same finding both ways round. |
| C3-29 | dezeeuw-2020-tracing-normiefication | 1 | ok | Both statements are in the note (lines 36 and 39). |
| C3-30 | ferrara-2015-measuring-emotional-contagion | 1 | ok | Two findings, 4.34% negative and 4.50% positive, both in the note. |
| C3-31 to C3-32 | gerlach-2021-loveparade-ursachen | 2 | ok | Same times in all three files (15:53, 15:55, 4 and 7 minutes, 16:02 to 16:55, pile at 16:45 to 16:49); note lines 77-87 and 110. |
| C3-33 to C3-42 | gonzalez-bailon-2021-bots-less-central | 10 | ok | Same finding in every copy: verified accounts were more visible than bots. 'Bots outdrew ordinary users' is the note's second finding (line 47). |
| C3-43 to C3-44 | gorton-2020-good-booms-bad-booms | 2 | ok | Two findings: booms begin with rising productivity growth; in bad booms it then falls faster. |
| C3-45 to C3-47 | guess-2023-feed-algorithms | 3 | ok | Same finding both ways round (ranked feed showed more uncivil content than the time-ordered one); 'no detectable change' equals 'unchanged'. |
| C3-48 | hartung-2025-msmi-tic-followup | 1 | ok | Same null result. |
| C3-49 | horta-ribeiro-2023-parler-deplatforming | 1 | ok | Two levels, both in the note: aggregate fringe activity higher during the shutdown (line 41); user-level net effect small and not significant (line 44). |
| C3-50 | huang-2023-ai-persuasion-meta-analysis | 1 | ok | Same finding both ways round. |
| C3-51 | hull-2021-tics-tiktok | 1 | ok | Compatible: exposure came before onset (note line 47) and was reported after onset (note line 51). The case wording is easy to misread; see the wording note. |
| C3-52 | jiang-2024-bank-fragility-2023 | 1 | ok | Same period, 'fell' is asset values, 'rises' is interest rates. |
| C3-53 | kakhbod-2023-finfluencers | 1 | ok | Same order: optimistic tweets, then reversals. |
| C3-54 to C3-55 | kim-2015-network-targeting-trial | 2 | ok | A question against a finding. |
| C3-56 to C3-57 | kishi-2020-acled-summer-demonstrations | 2 | ok | Same shares in all copies (over 5% force, more than 9% against 3%, under 1%); 'lower' refers to the hypothesis's event count, about 388, which is 5% of 7,750. |
| C3-58 to C3-60 | lucchini-2022-reddit-committed-minorities | 3 | ok | Same order: commitment first, price after. |
| C3-61 | matthes-2018-spiral-silence-meta | 1 | ok | No conflict. |
| C3-62 | maybin-2017-attention-span-myth | 1 | ok | Same trace back to the 2015 report. |
| C3-63 | mitchell-2002-limited-arbitrage | 1 | ok | No conflict; 82 cases is in the note. |
| C3-64 | mullen-1994-cohesiveness-decision-quality | 1 | ok | Same three conditions as the note (lines 35-38). |
| C3-65 | nyhan-2023-like-minded-sources | 1 | ok | Same nulls on eight outcomes. |
| C3-66 | simoiu-2019-wisdom-at-scale | 1 | ok | Same finding. |
| C3-67 | thomas-2023-disrupting-hate-deplatforming | 1 | ok | Average effect (less hate) and short-term backlash in the closest quartile are both in the note (lines 66 and 85). |
| C3-68 | van-de-rijt-2019-self-correcting | 1 | ok | Same finding. |
| C3-69 to C3-70 | weng-2013-virality-community | 2 | ok | 'The most viral memes' against 'a few viral memes'. Same finding. |
| C3-71 | wolfowicz-2021-radicalization-risk-factors | 1 | ok | Same figure, .36 for collective relative deprivation. |
| C3-72 to C3-74 | zimbardo-1969-human-choice | 3 | ok | Students gave longer shocks, soldiers shorter. Both are in the note and both are in the card. |

### Conflict tier 6

68 are `ok`: in each pair both copies say the same thing and the negator sits in another clause, in a question, or in a contrast ('not X but Y' against 'Y'). One is a `note-gap`.

| ids | slug | pairs | verdict |
|---|---|---|---|
| C6-1 | abels-2025-hybrid-human-llm-crowds | 1 | ok |
| C6-2 to C6-3 | allcott-2024-deactivation-2020-election | 2 | ok |
| C6-4 | barber-2024-resolving-paradox | 1 | ok |
| C6-5 | battalio-2006-options-bubble | 1 | ok |
| C6-6 to C6-7 | becker-2021-crowd-classification | 2 | ok |
| C6-8 | boissin-2025-ai-perceived-human | 1 | ok |
| C6-9 | bradley-2024-wallstreetbets-research | 1 | ok |
| C6-10 | candia-2026-moral-saturation | 1 | ok |
| C6-11 | chen-2023-youtube-subscriptions | 1 | ok |
| C6-12 to C6-15 | cinelli-2020-covid-infodemic | 4 | ok |
| C6-16 to C6-17 | cipriani-2024-tracing-bank-runs | 2 | ok |
| C6-18 | dim-2025-social-media-analysts-skill | 1 | ok |
| C6-19 to C6-20 | doj-oig-2024-fbi-sources-january-6 | 2 | ok |
| C6-21 to C6-22 | drolsbach-2023-community-fact-checked | 2 | ok |
| C6-23 | ehret-2022-group-identities-tipping | 1 | ok |
| C6-24 to C6-25 | fama-2014-two-pillars | 2 | ok |
| C6-26 | gauthier-2026-x-feed-algorithm | 1 | ok |
| C6-27 | gu-2025-collective-oscillations | 1 | ok |
| C6-28 to C6-29 | guess-2020-counter-attitudinal-backlash | 2 | ok |
| C6-30 | guess-2023-reshares | 1 | ok |
| C6-31 | hassanpour-2014-media-disruption | 1 | ok |
| C6-32 | howard-2018-ira-polarization-report | 1 | ok |
| C6-33 to C6-36 | ireland-2026-science-versus-scientists-trust | 4 | ok |
| C6-37 | jacobs-2020-anomalies-across-globe | 1 | ok |
| C6-38 | johnson-1987-who-concert | 1 | ok |
| C6-39 to C6-40 | keane-2021-consumer-panic-covid | 2 | ok |
| C6-41 | kelly-2025-rushing-to-judgment | 1 | ok |
| C6-42 to C6-43 | kogan-2024-cryptos-different | 2 | ok |
| C6-44 | kross-2019-counting-emotion-words | 1 | ok |
| C6-45 | letexier-2019-debunking-spe | 1 | ok |
| C6-46 to C6-47 | lewandowsky-2019-science-by-social-media | 2 | ok |
| C6-48 | ludwig-2023-news-recommender-polarization | 1 | ok |
| C6-49 | manacorda-2020-liberation-technology | 1 | ok |
| C6-50 | martino-2022-functional-tic-registry | 1 | ok |
| C6-51 | mcphail-1994-dark-side-purpose | 1 | ok |
| C6-52 | mitchell-2002-limited-arbitrage | 1 | ok |
| C6-53 | muravyev-2025-anomalies-short-sale-costs | 1 | ok |
| C6-54 to C6-55 | nassauer-2019-situational-breakdowns | 2 | ok |
| C6-56 | national-commission-2004-911-report | 1 | ok |
| C6-57 | newburn-2021-urban-riot | 1 | ok |
| C6-58 to C6-59 | perry-2019-credibility-incredulity | 2 | ok |
| C6-60 | pew-2012-viral-kony-video | 1 | note-gap (the note says the methodology page was not opened; the case opened it; see the librarian list) |
| C6-61 | piven-1991-collective-protest | 1 | ok |
| C6-62 | postmes-1998-deindividuation | 1 | ok |
| C6-63 | rauchfleisch-2026-persuasive-intent-disclosure | 1 | ok |
| C6-64 | reicher-1996-battle-westminster | 1 | ok |
| C6-65 | satyanath-2017-bowling-for-fascism | 1 | ok |
| C6-66 | siddiqui-2025-bangladesh-repression-backfire | 1 | ok |
| C6-67 | sigelman-1986-birg-replication | 1 | ok |
| C6-68 | terren-2021-echo-chambers-systematic-review | 1 | ok |
| C6-69 | wolfowicz-2021-radicalization-risk-factors | 1 | ok |

### Orphan-figure tier 1

| id | slug the tool named | figure | where | verdict | reason |
|---|---|---|---|---|---|
| O1-1 | fishkin-2021-america-one-room | 500 | `ledger/claims/group-polarization-in-deliberation.md:24` | ok | Note gives 526 deliberators; 'more than 500' is a rounding down. |
| O1-2 | hackenburg-2026-ai-out-persuades-experts | 4.5 | `frontier/frontier-generative-ai-and-synthetic-crowds.md:349` | ok | About 4.5 months is the note's median of 139 days (Table S63), converted. |
| O1-3 | hackenburg-2026-ai-out-persuades-experts | 4.5 | `frontier/review.md:728` | ok | As O1-2. |
| O1-4 | hackenburg-2026-ai-out-persuades-experts | 4.5 | `frontier/review.md:734` | ok | As O1-2. |
| O1-5 | hackenburg-2026-ai-out-persuades-experts | 4.5 | `map/7-media-digital-crowds/ai/ai-persuasion.md:200` | ok | As O1-2. |
| O1-6 | higham-2024-difference-scores-discernment | 0.20 | `frontier/frontier-misinformation-and-correction.md:236` | ok | d = 0.20 belongs to lu-2023-inoculation-meta, linked in the sentence before, and is in that note. |
| O1-7 | higham-2024-difference-scores-discernment | 0.20 | `frontier/review.md:853` | ok | As O1-6. |
| O1-8 | jaidka-2026-elite-effect | 15.5 | `frontier/hypothesis-superspreader-supply-substitution.md:181` | note-gap | Table 2, printed p. 12: median active days 20, 16 and 15.5. |
| O1-9 | jaidka-2026-elite-effect | 91.1% | `frontier/hypothesis-superspreader-supply-substitution.md:181` | note-gap | Supplement, Appendix E, PDF p. 19: 194/213 = 91.1%. |
| O1-10 | jaidka-2026-elite-effect | 88.7% | `frontier/hypothesis-superspreader-supply-substitution.md:181` | note-gap | Same passage: 181/204 = 88.7%. |
| O1-11 | jaidka-2026-elite-effect | 100% | `frontier/hypothesis-superspreader-supply-substitution.md:181` | note-gap | Same passage: 227/227 = 100%. |
| O1-12 | kirk-2025-relationship-seeking-ai | 981 | `map/7-media-digital-crowds/ai/companion-bots.md:76` | wrong-attachment | 981 is the fang-2025 trial, but the sentence's only citation is kirk-2025. Fix block below. |
| O1-13 | liang-2024-seoul-crowd-crush | 18:30 | `cases/physical/itaewon-crush-2022.md:123` | note-gap | 18:30 driveway decision is in the full text; the note does not record it. |
| O1-14 | martino-2022-functional-tic-registry | 100% | `library/frontier-2020s/hull-2021-tics-tiktok.md:51` | ok | 100% is six of six patients, in the hull note. |
| O1-15 | mlakar-2026-consistent-minorities-tipping | 35% | `frontier/hypothesis-identity-tags-block-tipping.md:148` | ok | Design value of the proposed test. |
| O1-16 | pew-2012-viral-kony-video | 814 | `cases/digital/kony-2012.md:40` | note-gap | Methodology page: 814 adults. |
| O1-17 | pew-2012-viral-kony-video | 4.0 percentage points | `cases/digital/kony-2012.md:40` | note-gap | Methodology page: 4.0 points. |
| O1-18 | pew-2012-viral-kony-video | 5.4 million | `cases/digital/kony-2012.md:40` | note-gap | Methodology page: more than 5.4 million tweets. |
| O1-19 | piccardi-2025-feed-reranking | 3,739 | `frontier/review.md:649` | ok | 3,739 of 9,386 belongs to stray-2026 and is in that note. |
| O1-20 | piccardi-2025-feed-reranking | 9,386 | `frontier/review.md:649` | ok | As O1-19. |
| O1-21 | ye-2021-inertia-trend-seeking | 40 | `frontier/hypothesis-identity-tags-block-tipping.md:133` | ok | Design value of the proposed test. |

### Orphan-figure tier 3

| id | slug the tool named | figure | where | verdict | reason |
|---|---|---|---|---|---|
| O3-1 | aslett-2023-online-search-misinformation | 4,000 | `frontier/review.md:872` | ok | Design value (4,000 readers) of the proposed test. |
| O3-2 | bass-1969-new-product-growth | 20% | `map/4-collective-dynamics/diffusion/bass-diffusion-model.md:49` | ok | Belongs to van-den-bulte-1997, linked at the head of the bullet; 20% and 30% are in that note. |
| O3-3 | bass-1969-new-product-growth | 30% | `map/4-collective-dynamics/diffusion/bass-diffusion-model.md:49` | ok | Belongs to van-den-bulte-1997, linked at the head of the bullet; 20% and 30% are in that note. |
| O3-4 | baumeister-1995-need-to-belong | 88 | `map/3-emotion-identity/needs/need-to-belong.md:86` | ok | 88 experiments is in the blackhart-2009 note (Gerber and Wheeler 2009). |
| O3-5 | cftc-sec-2010-flash-crash-findings | I.5 | `cases/markets/flash-crash-2010.md:111` | ok | False alarm: the section label 'I.4 to I.5' was read as a figure. |
| O3-6 | cipriani-2024-tracing-bank-runs | $0.99 | `frontier/hypothesis-run-chatter-follows-large-exits.md:218` | ok | Design value ($0.99 marker) of the proposed test. |
| O3-7 | cipriani-2024-tracing-bank-runs | $0.99 | `frontier/hypothesis-run-chatter-follows-large-exits.md:218` | ok | Design value ($0.99 marker) of the proposed test. |
| O3-8 | cipriani-2024-tracing-bank-runs | 4.67 | `frontier/hypothesis-run-chatter-follows-large-exits.md:239` | note-gap | Table 5, printed p. 25: 4.67, not significant, for 13 March. The note records 28.21 only. |
| O3-9 | cookson-2023-echo-chambers | 0.3 | `frontier/hypothesis-finfluencer-audience-ignores-accuracy.md:130` | ok | Design value. |
| O3-10 | cookson-2026-social-media-bank-run | 38 | `frontier/hypothesis-run-chatter-follows-large-exits.md:239` | ok | Search-hit counts in a searched record. |
| O3-11 | cookson-2026-social-media-bank-run | 23 | `frontier/hypothesis-run-chatter-follows-large-exits.md:239` | ok | Search-hit counts in a searched record. |
| O3-12 | forssberg-2019-pre-movement-time | 29% | `frontier/hypothesis-staff-guidance-cuts-delay.md:175` | ok | File arithmetic from the note's Table 6 rows: 46.6 s against 65.4 s is 29% shorter. |
| O3-13 | gauthier-2026-x-feed-algorithm | 408% | `frontier/hypothesis-hostility-edge-from-ranking.md:253` | note-gap | 480%, 408% and 508% are in the full text; the note says 'several times'. |
| O3-14 | gauthier-2026-x-feed-algorithm | 508% | `frontier/hypothesis-hostility-edge-from-ranking.md:253` | note-gap | 480%, 408% and 508% are in the full text; the note says 'several times'. |
| O3-15 | gurcay-2015-social-influence-estimation | 99% | `frontier/hypothesis-exchange-helps-mean-hurts-vote.md:87` | ok | Belongs to becker-2021 ('same note'); 1% to 99% is in that note. |
| O3-16 | hackenburg-2024-llm-microtargeting | 0.83 | `frontier/hypothesis-ai-persuasion-attention-cap.md:174` | ok | File arithmetic: one sixth of 5 points. |
| O3-17 | hoffer-1951-true-believer | .37 | `map/1-foundations-history/mass-society-propaganda/hoffer-true-believer.md:101` | ok | Belongs to wolfowicz-2021, linked at the head of the bullet; .37, .01, .05 and -.22 (-.38 to -.05) are in that note. |
| O3-18 | hoffer-1951-true-believer | .01 | `map/1-foundations-history/mass-society-propaganda/hoffer-true-believer.md:101` | ok | Belongs to wolfowicz-2021, linked at the head of the bullet; .37, .01, .05 and -.22 (-.38 to -.05) are in that note. |
| O3-19 | hoffer-1951-true-believer | .05 | `map/1-foundations-history/mass-society-propaganda/hoffer-true-believer.md:101` | ok | Belongs to wolfowicz-2021, linked at the head of the bullet; .37, .01, .05 and -.22 (-.38 to -.05) are in that note. |
| O3-20 | hoffer-1951-true-believer | .22 | `map/1-foundations-history/mass-society-propaganda/hoffer-true-believer.md:101` | ok | Belongs to wolfowicz-2021, linked at the head of the bullet; .37, .01, .05 and -.22 (-.38 to -.05) are in that note. |
| O3-21 | hoffer-1951-true-believer | .38 | `map/1-foundations-history/mass-society-propaganda/hoffer-true-believer.md:101` | ok | Belongs to wolfowicz-2021, linked at the head of the bullet; .37, .01, .05 and -.22 (-.38 to -.05) are in that note. |
| O3-22 | hoffer-1951-true-believer | .05 | `map/1-foundations-history/mass-society-propaganda/hoffer-true-believer.md:101` | ok | Belongs to wolfowicz-2021, linked at the head of the bullet; .37, .01, .05 and -.22 (-.38 to -.05) are in that note. |
| O3-23 | ireland-2026-science-versus-scientists-trust | 55 | `frontier/hypothesis-science-trust-fall-is-partisan.md:327` | ok | Design floor of the proposed test. |
| O3-24 | jack-2023-tic-incidence-covid | 6.5 | `frontier/hypothesis-tic-wave-recedes-with-restrictions.md:237` | ok | Design threshold: half of the note's 13.1. |
| O3-25 | janis-1982-groupthink | 23 | `ledger/claims/groupthink-causes-fiascos.md:21` | ok | Belongs to park-2000-groupthink-empirical, linked in the same lines; 2 of 23 is in that note. |
| O3-26 | janis-1982-groupthink | 23 | `map/2-social-influence/group-decisions/groupthink.md:63` | ok | Belongs to park-2000-groupthink-empirical, linked in the same lines; 2 of 23 is in that note. |
| O3-27 | jiang-2024-bank-fragility-2023 | 1.7 | `cases/markets/silicon-valley-bank-run-2023.md:336` | ok | Belongs to cipriani-2024; 1.7 to 2.1 and 0.020 are in that note. |
| O3-28 | jiang-2024-bank-fragility-2023 | 2.1 percentage points | `cases/markets/silicon-valley-bank-run-2023.md:336` | ok | Belongs to cipriani-2024; 1.7 to 2.1 and 0.020 are in that note. |
| O3-29 | jiang-2024-bank-fragility-2023 | 0.020 | `cases/markets/silicon-valley-bank-run-2023.md:336` | ok | Belongs to cipriani-2024; 1.7 to 2.1 and 0.020 are in that note. |
| O3-30 | laidlaw-2017-online-shaming-privacy | 88 | `cases/digital/justine-sacco-2013.md:66` | ok | File arithmetic: 15,000 over 170, both in the note. |
| O3-31 | landgericht-duisburg-2020-loveparade-einstellung | 15:53 | `frontier/hypothesis-warning-to-stop-interval.md:186` | ok | Belongs to gerlach-2021; 15:53 and 15:55 are in that note. |
| O3-32 | landgericht-duisburg-2020-loveparade-einstellung | 15:55 | `frontier/hypothesis-warning-to-stop-interval.md:186` | ok | Belongs to gerlach-2021; 15:53 and 15:55 are in that note. |
| O3-33 | liang-2024-seoul-crowd-crush | 22:28 | `cases/physical/itaewon-crush-2022.md:41` | note-gap | 22:28 first rescue team is in the full text; the note does not record it. |
| O3-34 | liang-2024-seoul-crowd-crush | 59 | `cases/physical/itaewon-crush-2022.md:41` | ok | 59 minutes belongs to choi-2025 and is in that note. |
| O3-35 | liang-2024-seoul-crowd-crush | 3.5 | `cases/physical/itaewon-crush-2022.md:64` | ok | File arithmetic from 18:34 to 22:11, both in the note. |
| O3-36 | liang-2024-seoul-crowd-crush | 18:30 | `cases/physical/itaewon-crush-2022.md:64` | note-gap | As O1-13. |
| O3-37 | mehrvarz-2021-mina-trauma-management | 700 | `cases/physical/mina-hajj-crush-2015.md:50` | ok | 700 and 860 belong to saudi-moh-2015 and are in that note; 2,431 and 1,633 are in the mehrvarz note. |
| O3-38 | mehrvarz-2021-mina-trauma-management | 700 | `cases/physical/mina-hajj-crush-2015.md:77` | ok | 700 and 860 belong to saudi-moh-2015 and are in that note; 2,431 and 1,633 are in the mehrvarz note. |
| O3-39 | mehrvarz-2021-mina-trauma-management | 860 | `cases/physical/mina-hajj-crush-2015.md:77` | ok | 700 and 860 belong to saudi-moh-2015 and are in that note; 2,431 and 1,633 are in the mehrvarz note. |
| O3-40 | muchnik-2013-social-influence-bias | 11.02% | `ledger/claims/social-influence-makes-hits-unpredictable.md:35` | ok | 11.02% belongs to glenski-2017 and is in that note. |
| O3-41 | pew-2025-public-trust-government | 46% | `ledger/claims/trust-migration-from-institutions-to-in-groups.md:105` | ok | The claim cites a Pew page by URL, with no library note. Page re-opened today: 46% in 1972 and 34% in 2018 are there. |
| O3-42 | pew-2025-public-trust-government | 34% | `ledger/claims/trust-migration-from-institutions-to-in-groups.md:105` | ok | The claim cites a Pew page by URL, with no library note. Page re-opened today: 46% in 1972 and 34% in 2018 are there. |
| O3-43 | potter-2003-letters-fcc-war-worlds | 50 percent | `cases/digital/war-of-the-worlds-1938.md:86` | note-gap | The 40 to 50 percent late-tuning figure is on the page; the note does not record it. |
| O3-44 | schultz-2024-short-squeezes | 11.4% | `cases/markets/gamestop-2021.md:143` | note-gap | AMC 11.4% of float is on printed p. 21 of the SEC report; the SEC note does not record it. |
| O3-45 | schultz-2024-short-squeezes | 122.97% | `cases/markets/gamestop-2021.md:143` | ok | 122.97% is in the SEC note; the tool tied it to schultz-2024. |
| O3-46 | select-committee-2022-january-6-final-report | 11:00 | `cases/movements/capitol-january-6-2021.md:45` | note-gap | 'Shortly after 11:00 a.m.' is on printed p. 644; the note does not record it. |
| O3-47 | select-committee-2022-january-6-final-report | 11:00 | `cases/movements/capitol-january-6-2021.md:59` | note-gap | 'Shortly after 11:00 a.m.' is on printed p. 644; the note does not record it. |
| O3-48 | socolow-2008-hyped-panic | 5,000 | `cases/digital/war-of-the-worlds-1938.md:30` | ok | 5,000 households belongs to pooley-2013-panic-myth and is in that note. |
| O3-49 | velez-2026-stealth-ai-persuasion | 25 | `frontier/hypothesis-ai-persuasion-attention-cap.md:174` | ok | Design values and file arithmetic (25 times the square root of 0.51 is 17.9). |
| O3-50 | velez-2026-stealth-ai-persuasion | 0.7 | `frontier/hypothesis-ai-persuasion-attention-cap.md:174` | ok | Design values and file arithmetic (25 times the square root of 0.51 is 17.9). |
| O3-51 | velez-2026-stealth-ai-persuasion | 17.9 | `frontier/hypothesis-ai-persuasion-attention-cap.md:174` | ok | Design values and file arithmetic (25 times the square root of 0.51 is 17.9). |
| O3-52 | ye-2021-inertia-trend-seeking | 30 | `frontier/hypothesis-identity-tags-block-tipping.md:133` | ok | Design value. |

### Orphan-figure tier 4

| id | slug the tool named | figure | where | verdict | reason |
|---|---|---|---|---|---|
| O4-1 | aslett-2023-online-search-misinformation | 60 | `frontier/review.md:872` | ok | Design range '60 to 66 days' read as arithmetic. |
| O4-2 | aslett-2023-online-search-misinformation | 66 | `frontier/review.md:872` | ok | As O4-1. |
| O4-3 | aslett-2023-online-search-misinformation | 60 | `frontier/review.md:872` | ok | As O4-1. |
| O4-4 | godel-2021-crowdsourced-fact-checking | 272 | `frontier/hypothesis-fresh-falsehood-discernment-gap.md:158` | ok | Design arithmetic: 109 plus 163. |
| O4-5 | godel-2021-crowdsourced-fact-checking | 109 | `frontier/hypothesis-fresh-falsehood-discernment-gap.md:158` | ok | As O4-4. |
| O4-6 | godel-2021-crowdsourced-fact-checking | 163 | `frontier/hypothesis-fresh-falsehood-discernment-gap.md:158` | ok | As O4-4. |
| O4-7 | ipcc-2020-thematic-study-public-order-events | 1,641 | `cases/movements/hong-kong-protests-2019.md:43` | ok | Sum of 542 and 1,099, both in the note. |
| O4-8 | jaidka-2026-elite-effect | 16 | `frontier/hypothesis-superspreader-supply-substitution.md:181` | ok | Three medians read as a ratio; see O1-8. |

## Note-gap list for the librarian

No error in the citing file. Each line gives the slug, the figure to add and its locator. Entries marked (already requested) overlap a request already listed in HANDOFF.md section 5.

1. `home-office-2011-disorder-overview`: 3,960 people arrested by the ten main forces by 12 September 2011 (pp. 4, 15); 4,681 disorder-related arrests reported by all forces in England and Wales up to 29 September 2011 (p. 3).
2. `pew-2012-viral-kony-video` (already requested): first two days 77% supportive and 7% skeptical or negative, skeptical share 17% from 7 March (report page). Methodology page: 814 adults, telephone, 9 to 11 March 2012, margin 4.0 points; more than 5.4 million tweets, 5 to 12 March, keyword search. Also remove the Method sentence at line 32 that says the page gives no sample size and the methodology page was not opened; it is now out of date (hit C6-60).
3. `sec-2021-gamestop-staff-report` (already requested, as page locators): 9,220 to 60,515 unique accounts on 13 January (p. 20, note 60); 43 to 72 dollars in about three hours on 22 January (p. 18); 197.2 million shares on 22 January, the month's highest (p. 19); AMC short interest 11.4% of float (p. 21).
4. `assemblee-nationale-2021-maintien-ordre`: 3,393 custody orders, the Justice Minister's hearing figure, no period or area stated, quoted beside the Amnesty figure (section III.B.1.a as the case numbers it).
5. `averill-2005-wtc-occupant-behavior`: Table 6-13, p. 94: of WTC 2 survivors helped before they began to leave (n = 60), 56% named a co-worker and 5% a stranger.
6. `hillsborough-independent-panel-2012-report`: para 1.61, p. 35: central pen capacities 1,000 and 1,100; distribution between pens not recorded.
7. `house-of-commons-1721-committee-of-secrecy` (already requested, in part): the company held in its own right not above 25,000 or 30,000 pounds of stock (Report No. 1; the case cites p. 2).
8. `jaidka-2026-elite-effect` (already requested, for Table 2): median active days 20, 16 and 15.5 (Table 2, p. 12); use on at least nine days 91.1%, 88.7% and 100% of endline respondents (supplement, Appendix E, PDF p. 19). The standing warning against arm-level endline counts still applies: record the shares as printed, with that caveat.
9. `liang-2024-seoul-crowd-crush`: 18:30 decision to open the south-street driveways (section "An empirical report of the disaster", para 4, citing the National Assembly report); 22:18 order to send all personnel; 22:28 arrival of the first rescue team (para 5 and list item 3).
10. `cipriani-2024-tracing-bank-runs`: Table 5, p. 25: 13 March coefficient 4.67, standard error 3.62, not significant, beside the 28.21 already recorded.
11. `gauthier-2026-x-feed-algorithm`: increases of 480%, 408% and 508% in likes, reposts and comments on posts shown in the ranked feed, as platform-wide counts per post (Results, before Fig. 3; Europe PMC PMC13061628).
12. `potter-2003-letters-fcc-war-worlds`: CBS and AIPO surveys put late tuning at 40 to 50 percent of listeners (para 12 by the case's count).
13. `select-committee-2022-january-6-final-report`: Proud Boys at the west side of the Capitol shortly after 11:00 a.m. (p. 644).
14. `madestam-2013-tea-party-protests`, when the manuscript opens again: rain cut local coverage by about one article per newspaper, 20% to 25% of the mean (p. 22); rough national estimate of 2.7 to 5.5 million extra Republican House votes (p. 26). Not confirmed today.
15. Optional, `hackenburg-2026-ai-out-persuades-experts`: beside "a median of 139 days" add "(about 4.5 months)", the form four files use.
