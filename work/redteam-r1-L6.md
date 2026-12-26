# Red-team round 1, part L6 (30 library source notes)

Date: 2026-12-26. Auditor: skeptic. Each note audited from scratch against pages fetched today. Earlier review records were not used as evidence.

**Counts: units 30; pass 18; minor 9; fail 3; fail rate 10.0% (3 of 30).**

- Fails by class: W50 later item omitted, with an absence line that is false today (W48), 3: dahlke-2026 (firm), castro-2022 (judgement), fang-2025 (judgement).
- Judgement calls are marked **J** in the table. Two of the three fails are judgement calls. Without them: fail 1, fail rate 3.3% (1 of 30). With them: 10.0%.
- Minor by class: "Cards that depend on it" names cards that do not cite the note, 3 (benjamin-2023, brady-2026, go-2026). W44 unsupported detail word, 2, both J (chenoweth-2023, costello-2026). W53 open full text names what the note says is unknown, 1, J (almaatouq-2022). W49 twin drift, 1 (eady-2023). Wrong small detail, 1 (choi-2024). Missing locator, 1 (desmet-2022).
- All 30 audited. Nothing left unaudited. Figures I could not re-open are listed at the end.

## How each note was checked

1. Record: Crossref and OpenAlex by DOI, fetched today, for 28 DOIs (Boyer: OpenAlex only, Crossref answered 429 three times). arXiv API for fang-2025. Open Library search for desmet-2022. Title, authors, year, venue, volume and pages compared.
2. Every sentence under Thesis, Method and Key findings against the abstract. Open full text was opened today for 12 notes: almaatouq (PMC9530231), asimovic (PMC8237683 and the correction PMC13187782), ballot (PMC13482579), barr (St Andrews repository PDF), bartolucci (Leiden repository PDF), becker (arXiv 2104.11300), benjamin (arXiv 2412.10981v1), deverna (PLOS), eady (PMC9829855), fang (arXiv v2 and v3 HTML), go (ACL Anthology PDF). Two more were checked against the wording cache's copy because OSF answered 403 today: da-silva (OSF preprint) and dahlke (Nature Communications article-in-press PDF).
3. Later items: Crossref `updated-by`, OpenAlex `is_retracted`, OpenAlex citing works for every DOI (titles screened for comment, reply, replication, correction, erratum, retraction, critique, reanalysis), OpenAlex title search for a published version of each preprint, and library grep.
4. Absence lines tried by OpenAlex and arXiv search.
5. `python3 tools/wording_check.py --offline --notes <30 slugs>`: 0 prose hits, 0 quote-rule hits. `--cross --paths`: 4 hits, see "Wording" below.
6. Duplicate records: `grep -rl` for each DOI or ID in `library/`: no second note for any of the 30.
7. Every wikilink in the 30 notes resolves; every linked library note is `verified: true`.

## How two rules were applied

- **W42, "Cards that depend on it".** 24 of 30 lines name topics and not files. Class-wide, reported as a count, no verdict rests on it. Of the six lines that name files or say "None yet": asimovic and castro are right; benjamin, brady-2026 and go name cards that do not cite the note (minor); dahlke's "None yet" is stale (folded into its fail).
- **W50.** Fail when the note's own record, or a page the note names as its record, shows a later version or a published version that the note says does not exist. Minor when a held note bears on a secondary point or a different outcome (eady). A later study found only outside, with no note, is an outside find.

## Table

| # | unit | verdict | class | finding |
|---|---|---|---|---|
| 1 | `library/frontier-2020s/almaatouq-2022-initial-estimates.md` | minor **J** | W53 | Says overlap with library notes "is not verified". The open full text names the four reanalysed datasets; all four are library notes. |
| 2 | `library/frontier-2020s/anisin-2020-debunking-nonviolent-myths.md` | pass | | 48%, 61%, 60%, 30% and 1800-99 match the abstract. Anisin's 2021 response opened and matches. |
| 3 | `library/frontier-2020s/asimovic-2021-facebook-deactivation-bosnia.md` | pass | | Every number checked in the PMC full text and the 2026 correction. Citing count 115 is now 119. |
| 4 | `library/frontier-2020s/ballot-2026-chatbots-conspiracy-ai-label.md` | pass | | All numbers match the PMC full text. |
| 5 | `library/frontier-2020s/baribi-bartov-2024-supersharers.md` | pass | | 2,107, 80%, 664,391, 5.2% match the abstract. "A few thousand" in the Thesis is loose for 2,107. |
| 6 | `library/frontier-2020s/barr-2023-bethnal-green.md` | pass | | 85 transcripts, 79 witnesses, 11-17 March 1943, HO 205/379, one coder and page locators 6, 7, 11, 12 all match the repository PDF. |
| 7 | `library/frontier-2020s/bartolucci-2021-costa-concordia.md` | pass | | 49 statements, 32 deaths, lack of management as main factor, crushing and pushing near the lifeboats: all in the full text. "Bottleneck" (map section and cards line) is the note's word, not the paper's. |
| 8 | `library/frontier-2020s/becker-2021-crowd-classification.md` | pass | | All numbers match the arXiv PDF. "Last updated 4 March 2021" not re-opened. |
| 9 | `library/frontier-2020s/benjamin-2023-hybrid-forecasting.md` | minor | cards line | All numbers match arXiv 2412.10981v1. The cards line names two cards that do not cite it. |
| 10 | `library/frontier-2020s/bos-2020-populist-identity-framing.md` | pass | | 15 countries, N = 7,286 match. No replication or meta-analysis found today either. |
| 11 | `library/frontier-2020s/boulianne-2020-twenty-years-digital-media.md` | pass | | Matches the abstract. Two outside finds. |
| 12 | `library/frontier-2020s/boyer-2020-origins-gilets-jaunes.md` | pass | | Matches the OpenAlex record and French abstract. Crossref line not re-opened (429). |
| 13 | `library/frontier-2020s/brady-2022-declining-confidence-institutions.md` | pass | | Daedalus 151(4), 43-66; matches the abstract. |
| 14 | `library/frontier-2020s/brady-2026-redesigning-algorithms-norms.md` | minor | cards line, stale count | Abstract-level content matches. The cards line names five cards, none of which cites it. "16 citing works" is now 32. Supplement figures not re-opened (503). |
| 15 | `library/frontier-2020s/braghieri-2022-social-media-mental-health.md` | pass | | Matches the abstract. 870 citing titles screened: no comment or replication of this paper. |
| 16 | `library/frontier-2020s/budak-2024-misinformation-harms.md` | pass | | Matches the PubMed abstract. Ecker comment record matches. |
| 17 | `library/frontier-2020s/castro-2022-deterrence-or-defiance.md` | **fail J** | W50 | Says "Not peer reviewed" and "Preprint". The paper was published in Mobilization 30(4), 387-408, December 2025, a year before the note's last check. |
| 18 | `library/frontier-2020s/chenoweth-2023-role-of-violence.md` | minor **J** | W44 | "Such as rioting" and "rioting is an open question": the abstract does not name rioting. |
| 19 | `library/frontier-2020s/choi-2024-itaewon-victim-blaming.md` | minor | wrong small detail | "Two waves 10 days apart": the abstract puts both waves inside the first 10 days. The Method line has it right. |
| 20 | `library/frontier-2020s/coles-2022-many-smiles.md` | pass | | 3,878, 19 countries match PubMed. Coles 2019 record matches. Two outside finds. |
| 21 | `library/frontier-2020s/costello-2026-unfolding-conspiracies.md` | minor **J** | W44 | Two glosses are not in the abstract: "when settled fact-checks do not yet exist" and the inference from the fact-sheet control. |
| 22 | `library/frontier-2020s/da-2020-harnessing-wisdom-crowds.md` | pass | | Matches the abstract. 193 citing titles: no reply. |
| 23 | `library/frontier-2020s/da-silva-2023-significance-quest-meta.md` | pass | | r = .15, .34, .24, .26; 33 and 9 studies; I-squared 76-94%: match the cached OSF copy. |
| 24 | `library/frontier-2020s/dahlke-2026-ai-untrustworthy-websites-2024.md` | **fail** | W50, W48 | Says no journal version exists. Published in Nature Communications on 2026-12-19. Cards line "None yet" is also stale. |
| 25 | `library/frontier-2020s/desmet-2022-psychology-totalitarianism.md` | minor | missing locator | Open Library, VRT and AP pages match. One of the two sources for the outline is an unnamed "short 2022 profile indexed at OpenAlex". |
| 26 | `library/frontier-2020s/deverna-2024-superspreaders-low-credibility.md` | pass | | All numbers match the PLOS full text. |
| 27 | `library/frontier-2020s/drury-2020-riot-diffusion.md` | pass | | Three locations, 68 interviews, two pathways match. No reply found. |
| 28 | `library/frontier-2020s/eady-2023-ira-exposure-2016.md` | minor | W49 | Does not mention the held note dutta-2021-ira-contact-behavior, which cites it. Says sample size "not given"; the open full text gives 1,496. |
| 29 | `library/frontier-2020s/fang-2025-chatbot-psychosocial-rct.md` | **fail J** | W50, W48 | The note's own `verified_via` page now shows version 3 (2026-12-23), accepted at a journal, with a new title. The note says "revised October 2025" and "No peer-reviewed version found". |
| 30 | `library/frontier-2020s/go-2026-coordinated-llm-comments.md` | minor | cards line | All numbers match the ACL PDF. The cards line names two cards that do not cite it. |

## Failed units

### 24. dahlke-2026-ai-untrustworthy-websites-2024 (fail, firm; W50 and W48)

Evidence:
- `https://api.crossref.org/works/10.1038/s41467-026-80223-2` (200): "Exposure to untrustworthy and AI-generated untrustworthy websites in the 2024 U.S. election", Dahlke, Moore, Hancock, Nature Communications, published online 2026-12-19, CC BY-NC-ND.
- `https://api.openalex.org/works/doi:10.31234/osf.io/qtdmg_v1` (200, the note's own DOI, work W7128615445): the record now carries the journal title, date 2026-12-19 and source Nature Communications.
- Article-in-press PDF `https://www.nature.com/articles/s41467-026-80223-2_reference.pdf`, read in the wording cache's copy: received 12 February 2026, accepted 5 November 2026.
- Note, frontmatter: venue "PsyArXiv preprint ... version 1", `last_checked: 2026-12-26`. Note line 71: "Only version 1 exists on OSF, and no journal version was found on Crossref or OpenAlex as of 2026-12-14." That line is false today.
- Note line 93: "None yet." Three files cite the note: `frontier/frontier-misinformation-and-correction.md`, `frontier/review.md`, `ledger/claims/untrustworthy-source-volume-is-concentrated.md`.

What still holds: the journal text carries the same main figures as the note (1,069 adults; 6,052,629 visits; 8 October to 12 November 2024; 810 listed domains; 16.5%, CI 13.7 to 19.4, against 26.1%; 22.8 to 46.0 visits, CI 23.4 to 68.6, p 0.029; 6.5%, CI 4.6 to 8.5, against 2.6%; 1.6% against 2.1%).

What the journal version adds that touches note lines: a Trump against Harris contrast for untrustworthy sites (29.0% against 8.9%); a detector check on the AI list (50.4% of sampled articles from listed AI sites classed as AI-written, against 10.8% and 0.4% in comparison sets); untrustworthy sites as 1.5% of news visits in 2024 against 1.7% in 2020.

Correction:
1. Add the journal record: DOI 10.1038/s41467-026-80223-2, Nature Communications, online 2026-12-19, new title. Set venue, `doi_or_url`, `verified_via` and `evidence_type` to the peer-reviewed article, or keep the preprint DOI and name the journal version in the first line of the body.
2. Replace line 71 with: "Published in Nature Communications on 2026-12-19 (doi 10.1038/s41467-026-80223-2, Crossref and OpenAlex opened 2026-12-26). The preprint is version 1."
3. Re-read the "limits" bullets at lines 83-84 (2020 AI baseline not explained; registered Trump against Harris contrast not reported for AI sites; 810 against 1,100 planned) against the journal text and keep only what still holds. Re-anchor page locators to the journal PDF.
4. Replace "None yet" with the three citing files.

Twins that call it a preprint or cite OSF page numbers: `library/frontier-2020s/moore-2023-untrustworthy-websites-2020.md` (review block, lines 32-33), `frontier/frontier-misinformation-and-correction.md` (lines 107, 114, 242, 274), `frontier/review.md` (line 889), `ledger/claims/untrustworthy-source-volume-is-concentrated.md` (line 63). The figures in those files match the journal text; the venue and locators need the same update.

### 17. castro-2022-deterrence-or-defiance (fail, judgement; W50)

Evidence:
- `https://api.crossref.org/works/10.17813/1086-671x-30-4-387` (200): "Deterrence or Defiance? How Severity and Selectivity Shape Protest Responses to Repression", Francisca Castro, Mobilization: An International Quarterly 30(4), 387-408, December 2025, type journal-article.
- `https://api.openalex.org/works/doi:10.17813/1086-671x-30-4-387` (200, W7125970072, not retracted). The abstract is word for word the abstract on the preprint record.
- Found with `https://api.openalex.org/works?search=Deterrence or Defiance Severity Selectivity Protest Repression Chile` (second hit).
- Note: venue "OSF Preprints", `last_checked: 2026-12-14`; body line "Not peer reviewed"; Replication line "Preprint, no published comment or replication found". The journal version is not mentioned anywhere in the note.

Why a judgement call: the preprint's own Crossref and OpenAlex records do not link to the journal article. By the letter of the brief that makes it an outside find. I fail it because the item is not another study: it is this paper, and "Not peer reviewed" misstates its standing a year after publication.

Correction: add "Published as Castro 2025, Mobilization 30(4), 387-408, doi 10.17813/1086-671x-30-4-387 (Crossref and OpenAlex opened 2026-12-26; closed access; abstract identical to the preprint). Findings and page numbers below are from the version 2 preprint; the journal text was not opened." Change "Not peer reviewed" to "This version is a preprint; the paper has since passed peer review." Twin: `frontier/hypothesis-police-force-next-week-turnout.md` line 39 says "Castro 2022 preprint".

Not re-opened: every full-text figure in the note (258, 750, 103, 1,191; 0.03 to 0.05; 18.8%; page locators). `https://osf.io/download/h9vrz/` answered 403 today and the cache holds no copy. 346 x 74 = 25,604 is arithmetically right.

### 29. fang-2025-chatbot-psychosocial-rct (fail, judgement; W50 and W48)

Evidence:
- `https://export.arxiv.org/api/query?id_list=2503.17473` (200, the note's `verified_via`): entry id is now `2503.17473v3`, updated 2026-12-23. Title: "How AI and Human Behaviors Shape Psychosocial Effects of Extended Chatbot Use" (the subtitle "A Longitudinal Randomized Controlled Study" is gone). Comment field: "revised version accepted at Nature Communications Psychology". The abstract is rewritten: conditions "did not differ significantly on any outcome"; equivalence tests; heavier users "reported slightly worse outcomes on all four measures".
- `https://arxiv.org/html/2503.17473v3` (200): n = 981, AsPredicted preregistration, the trust and social-attraction results are all still there. Heavier use: "slightly worse outcomes" with standardized coefficients of 0.04 to 0.12.
- Note line 39: "Preprint, first posted March 2025 and revised October 2025 ... No peer-reviewed version found." `last_checked: 2026-12-13`. Title field carries the old subtitle. Key findings say "consistently worse outcomes".

Why a judgement call: version 3 is dated ten days after the note's last check, and the paper is accepted, not yet published (no journal DOI at OpenAlex today). No reviewer could have seen it on 2026-12-13. It is a fail today because the note's own record page now contradicts the note's version line and absence line.

Correction: title to the version 3 title. Line 39: "Preprint, first posted March 2025; version 3 (23 December 2026) is the revised version accepted at Nature Communications Psychology (arXiv comment field, opened 2026-12-26). Not yet published in the journal." Key findings bullet 2: "Participants who used the chatbot more, whatever their condition, had slightly worse outcomes on all four measures (standardized coefficients 0.04 to 0.12, version 3)." Add the equivalence-test result for loneliness and socializing. No finding in the note is reversed by version 3.

Twins that say "preprint": `map/7-media-digital-crowds/ai/companion-bots.md` line 94, `frontier/review.md` line 816, `frontier/frontier-generative-ai-and-synthetic-crowds.md` line 364.

## Minor units

### 1. almaatouq-2022-initial-estimates (minor, judgement; W53)
- Evidence: PMC full text, `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9530231`: the four datasets are references 9, 10, 14 and 16: Lorenz 2011, Becker, Brackbill and Centola 2017, Gürçay, Mellers and Baron 2015, Becker, Porter and Centola 2019; 99 groups, 54 tasks. Note line 26: "The abstract does not name the four datasets, so overlap with other notes in this library is not verified."
- Correction: replace that sentence with "The four datasets are those of [[lorenz-2011-social-influence-wisdom]], [[becker-2017-network-dynamics-wisdom]], [[gurcay-2015-social-influence-estimation]] and [[becker-2019-wisdom-partisan-crowds]] (full text, references 9, 10, 14, 16; 99 groups, 54 tasks), so it is not independent of those four notes." Only becker-2019 links back to this note.
- Judgement: the note's statement is an honest gap, not a wrong fact. The fix matters for independence counting.

### 9. benjamin-2023-hybrid-forecasting (minor; cards line)
- Evidence: note line 67 names `[[wisdom-of-crowds]]` and `[[forecasting-and-calibration]]`. Grep of both cards: neither cites the note. Files that cite it: `frontier/frontier-collective-intelligence-and-forecasting.md`, `frontier/review.md`.
- Correction: drop the two cards or mark them "candidate, does not cite yet"; add `frontier/review.md`.

### 14. brady-2026-redesigning-algorithms-norms (minor; cards line, stale count)
- Evidence: note line 74 names `[[engagement-ranking]]`, `[[moral-outrage]]`, `[[affective-polarization]]`, `[[pluralistic-ignorance]]`, `[[descriptive-and-injunctive-norms]]`. None cites the note. Citers are six frontier files and two ledger claims. Note line 60: "OpenAlex lists 16 citing works"; `https://api.openalex.org/works/doi:10.1038/s41586-026-10536-1` gives 32 today; 32 titles screened, none a comment or reply.
- Correction: list the files that do cite it; mark the five cards as candidates; update the count and date.

### 18. chenoweth-2023-role-of-violence (minor, judgement; W44)
- Evidence: `https://api.openalex.org/works/doi:10.1146/annurev-polisci-051421-124128` abstract speaks of unarmed violence and does not name rioting. Note lines 29 and 43: "Unarmed violence, such as rioting", "rioting is an open question".
- Correction: "Unarmed collective violence has unclear effects" and "the effect of unarmed violence is an open question"; or cite [[kadivar-2018-unarmed-collective-violence]] for the riot example.
- Judgement: riots are the standard example of unarmed violence (the Kadivar note). The word was removed from the Anisin note for the same reason.

### 19. choi-2024-itaewon-victim-blaming (minor; wrong small detail)
- Evidence: `https://api.openalex.org/works/doi:10.1111/ajsp.12657`: "a two-wave survey over the first 10 days". Note line 43: "two waves 10 days apart do not show cause". Note line 32 has it right.
- Correction: "two waves within the first 10 days do not show cause".

### 21. costello-2026-unfolding-conspiracies (minor, judgement; W44)
- Evidence: `https://api.openalex.org/works/doi:10.1073/pnas.2628011123` abstract: experiments "in the days following" each event; the treatment is called "information-focused". It says nothing about fact-checks not yet existing, and draws no conclusion from the fact-sheet control beyond the comparison. Note Thesis: "when settled fact-checks do not yet exist". Key findings bullet 3: "Beating a static fact sheet indicates the tailored exchange adds something beyond the facts alone." The held same-lab note `library/frontier-2020s/costello-2025-just-the-facts.md` says facts and argument carry the effect and a single tailored message also works; this note does not link to it.
- Correction: Thesis ends at "in the first days after a shock event". Mark bullet 3 as the note's reading and add "see [[costello-2025-just-the-facts]] on what carries the effect".
- Full text not opened: PMC13825059 states the publisher does not allow XML download. Abstract level only.

### 25. desmet-2022-psychology-totalitarianism (minor; missing locator)
- Evidence: the Method says the outline comes from the AP account "and from a short 2022 profile indexed at OpenAlex". No title, DOI or URL. I could not identify it. Pages that do match: Open Library search (the `verified_via` URL): work OL27299886W, Mattias Desmet, 2022, Chelsea Green among publishers. `https://www.vrt.be/vrtnws/en/2023/02/07/ghent-uni-bans-prof-from-using-his-own-book.consumer/`: ban of the Dutch edition, two university bodies, sloppiness and antiquated science, chapters allowed if corrected, author rejects it. `https://www.wptv.com/coronavirus/fact-focus-unfounded-theory-used-to-dismiss-covid-measures`: the relayed account and the Nazi Germany line are the podcast guest's words, as the note's "as relayed" signals. Schippers, Ioannidis and Joffe 2022 record matches.
- Correction: name the profile with its URL or delete the clause. In Key findings bullet 1, say who relayed it: "as relayed by the podcast guest quoted in the AP account".
- Absence line tried: OpenAlex search for "mass formation" Desmet found no empirical test. Holds.
- Wording: no cached text for this note. Compared by eye with the AP text: longest shared run is four words.

### 28. eady-2023-ira-exposure-2016 (minor; W49)
- Evidence: `library/frontier-2020s/dutta-2021-ira-contact-behavior.md` line 85 cites this note; `library/frontier-2020s/bail-2020-ira-twitter-attitudes.md` was updated to cite Dutta. This note does not mention Dutta. Note line 67: "The sample size is not in the abstract and is not given here." Open full text (PMC9829855): 1,496 respondents, a three-wave YouGov panel.
- Correction: add "N = 1,496 US respondents (full text, PMC9829855)". Add to Replication and critique: "[[dutta-2021-ira-contact-behavior]] measures posting behaviour, not attitudes or votes, among contacted users; it does not touch the null here."

### 30. go-2026-coordinated-llm-comments (minor; cards line)
- Evidence: note lines 76-77 name `[[ai-persuasion]]` and `[[social-proof]]`. Neither cites the note. `synthetic-consensus` does. `status: draft` is the known open item, not counted.
- Correction: name `[[synthetic-consensus]]`; mark the other two as candidates.
- Absence line tried: arXiv API title search `ti:"Forewarned Is Not Forearmed"`: 0 results. Holds.

## Wording

- Own-source check, offline, 30 notes: 0 prose hits, 0 quote-rule hits. 29 notes had a cached abstract and 10 had cached full text. **No cached text: desmet-2022** (book); checked by eye against the AP page.
- By eye, Thesis and Key findings against the abstracts fetched today: no run of 7 or more words in any of the 30.
- Cross-source check: 4 hits, each exactly 7 common words, none counted (judgement):
  - ballot-2026: "that they were talking to a human" (de-freitas-2025 full text).
  - barr-2023: "not know what was happening at the" (london-assembly-2006).
  - boulianne-2020: "the link between digital media use and" (lorenz-spreen-2022 abstract).
  - fang-2025: "participants were assigned to one of three" (ballot-2026).

## Not re-opened

- castro-2022: all full-text figures and page locators. OSF answered 403.
- dahlke-2026: page locators of the 131-page OSF PDF. OSF answered 403. Figures were confirmed in the cached journal article-in-press PDF.
- da-silva-2023: OSF answered 403 today; figures confirmed in the wording cache's copy of the same preprint.
- brady-2026: Supplementary Information and Peer Review File figures. `www.nature.com` and `static-content.springer.com` answered 503 (two tries for the page, one for each file).
- boyer-2020: the Crossref record and the line "Crossref indexes it under the English title". Crossref answered 429 three times. OpenAlex opened.
- becker-2021: "last updated 4 March 2021". The arXiv PDF I opened was created 22 April 2021.
- costello-2026: full text (publisher blocks XML at PMC).
- almaatouq-2022: the PsyArXiv copy. The SSRN record (doi 10.2139/ssrn.3633309, July 2020, different title) and arXiv 2006.12471 were seen.
- anisin-2020: the Onken reply's abstract was not re-fetched; the held note was read. Anisin's 2021 response was opened.
- desmet-2022: the book itself was not read, as the note says.
- Abstract level only, no full text opened: anisin, baribi-bartov, bos, boulianne, boyer, brady-2022, braghieri, budak, chenoweth, choi, coles, da, drury-2020. Their notes claim nothing beyond the abstract.
- OpenAlex cursor paging asked for an API key obtained by sending an email address. I did not do that and used page-number paging.

## Outside finds (W40, no library note)

- anisin-2020: "The Success-Failure Dichotomy", 2022 book chapter, doi 10.1093/oso/9780197638354.003.0005 (title seen in citing works).
- asimovic-2021: 2025 meta-analysis of social media restriction studies, doi 10.1016/j.ssmmh.2025.100459 (cites the paper; abstract not read).
- boulianne-2020: Oser and Boulianne 2020, panel-data meta-analysis, Public Opinion Quarterly, doi 10.1093/poq/nfaa017; a 2026 youth meta-analysis, doi 10.1016/j.ijer.2026.102950.
- budak-2024: Ecker and colleagues 2025, American Psychologist, and "Misinformation is a symptom: Commentary on Ecker et al. (2025)", doi 10.1037/amp0001550.
- coles-2022: 2026 Registered Report "Smiling your way to happiness or misery?", doi 10.1016/j.jesp.2026.105011; 2025 Collabra meta-analysis on demand characteristics, doi 10.1525/collabra.143005.
- desmet-2022: Schippers, Ioannidis and Luijks 2024, Frontiers in Sociology, doi 10.3389/fsoc.2024.1194597, a second review by the same first two authors that uses the frame without testing it.
- brady-2026: "Reducing negative sentiment on social media increases well-being", arXiv 2612.17392 (citing preprint; title only).
- castro-2022: the Mobilization article itself has no note (see the fail block).
