# Red-team round 2, fix part CARD2: owner's report (theorist, 2026-12-30)

All 6 listed cards changed, all under `map/`: 4 fails, 2 minors, and the two "Also in" entries. No grade touched. Each card is `draft`, `reviewer_agent` empty, with one `redteam_fix_r2` record.

## Per unit

| card | what changed | source it was written from |
|---|---|---|
| `dual-process-thinking` (minor, plus "Also in") | Evidence: the Kahneman book is given as not opened. Best counter-evidence, first bullet: the two details that are not in the abstract are out; the bullet says what the abstract says. The 2018 comment by Pennycook and colleagues and the authors' rejoinder are named, with no side given | `kahneman-2011-thinking-fast-slow`, Method; `melnikoff-2018-mythical-number-two` as corrected today; PubMed 29571664, 29571662, 29571665, 29937319 and 29937320, opened |
| `minsky-kindleberger-anatomy` (fail, plus "Also in") | Boundary conditions: a second group with a price-based test, its after-the-event dating of the Nasdaq start, no false-alarm rate in the abstract, and the critique on shifting volatility. Real example: the options reading of the tulip prices; "prices" now "quoted prices" where the card says they rose and crashed. Glossary: revulsion is the fourth of five stages | OpenAlex abstracts 10.1111/j.1468-2354.2010.00625.x and 10.1590/0101-31572001-1462; EconPapers abstract of Harvey and colleagues 2016; IDEAS abstract of Thompson 2007; all opened |
| `narrative-economics` (fail) | Evidence, last bullet: who withdrew (large institutional depositors; that study has no social-media data), and the critique of the size and order of the Twitter effect | OpenAlex abstract 10.59576/sr.1104; `cipriani-2024-tracing-bank-runs`, Key findings; Chicago Fed PDF wp2025-04, printed pp. 28 to 30, opened |
| `pile-ons` (minor) | Boundary conditions: the content analysis of user comments is counted | OpenAlex abstract 10.1177/1461444817741883 |
| `propaganda` (fail) | Boundary conditions, Evidence and the grade bullet: the German exposure mixed school, the Hitler Youth and state media, so neither long-exposure study isolates broadcasts; the bullet's label no longer says schooling. Troll bullet: the poll series and the before-and-after posting study added with their limits | OpenAlex abstracts 10.1073/pnas.1414822112, 10.1086/690951, 10.5210/fm.v24i7.10107 and 10.1145/3449164; `voigtlander-2015-nazi-indoctrination`, `ruck-2019-ira-twitter-polls`, `dutta-2021-ira-contact-behavior` |
| `networked-protest` (fail) | Real example: the coordination channel is a suggestion from further results. The same unhedged fact stood in the Evidence bullet on China and was corrected too. Spanish recruitment bullet: the second confound, from a model with no protest data | OpenAlex abstracts 10.3982/ecta14281 and 10.1073/pnas.2312202121; `enikolopov-2020-social-media-protest`, last Key finding |

## Corrections declined or narrowed

None declined. Three narrowed or adjusted against the source:

- `narrative-economics`: the auditor's "Twitter effects real but small" is tied to what the paper calls minor. Printed p. 29 says this of the extra deposit outflow that goes with Twitter exposure, bond losses and uninsured deposits combined, not of the share-price loss. The two points stand on pp. 29 and 30, so the locator is pp. 29 to 30, not 28 to 30. The card adds that it is a working paper with no new test.
- `propaganda`: the auditor's "cohort studies" was not used for both. The Chinese study compares students across a staggered provincial rollout. The card says "long-exposure studies".
- `propaganda`, Boundary conditions: "went with shifted attitudes" in place of "shifted", because the German study is observational.

## Twins of a wrong fact in other files

- `ledger/claims/two-systems-fast-and-slow.md`:42: the abstract does not say that the four features are separate dimensions that do not line up. It says the two-type scheme lacks support, conflicts with established findings and is incoherent. Same line, and lines 58 and 63: PubMed lists three comments and one rejoinder by the authors, not four comments. One comment has a short abstract (Chater, PMID 29571665). Also handed on by LIB2.
- `frontier/hypothesis-protest-news-not-calls.md`:126: says the Russian study names cheaper coordination as the channel. The abstract says further results suggest it; it is not a separately identified estimate.
- `map/1-foundations-history/mass-society-propaganda/ellul-total-propaganda.md`:34 and 49: call the long-exposure evidence schooling. For Germany the exposure mixed school, the Hitler Youth, radio, print and film.
- `GLOSSARY.md`:530 (generated): clears when the index is rebuilt.

## Outside finds

Harvey, Leybourne, Sollis and Taylor 2016 (doi 10.1016/j.jempfin.2015.09.002) has no note of its own. The card cites it as recorded in `phillips-2011-explosive-behavior`. Already logged there.

## Grade doubts

None. All six stay contested. The added items are primary studies, a model and critiques; none is a replication, a meta-analysis or a large preregistered study of the card's claim.

## Unsettled

`dutta-2021-ira-contact-behavior` is `verified: true` but its note was in `status: draft` (another part's fix) when cited. The sentences used here rest on its Method, Key findings and Limitations.
