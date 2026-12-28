---
id: asimovic-2023-deactivation-replication-cyprus
type: source-note
title: "Replicating the effects of Facebook deactivation in an ethnically polarized setting"
authors: ["Asimovic, Nejla", "Nagler, Jonathan", "Tucker, Joshua A."]
year: 2023
venue: "Research & Politics, 10(4), 20531680231205157"
doi_or_url: 10.1177/20531680231205157
verified: true
verified_via: https://api.crossref.org/works/10.1177/20531680231205157
verified_on: 2026-12-14
unverified_reason:
access: open
tier: frontier
evidence_type: replication
independence_group: nyu-csmap-deactivation-ethnic
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-19
review:
  verdict: minor
  date: 2026-12-14
  checked:
    - "Crossref record re-opened (https://api.crossref.org/works/10.1177/20531680231205157): title, three authors in order, Research & Politics 10(4) 20531680231205157, online 2023-10-18, CC BY-NC; no updated-by. OpenAlex W4387746386: is_retracted false, 16 citing works, any_repository_has_fulltext false (one DOAJ index entry, no full text). Abstract read at Crossref, OpenAlex and the CSMaP page (all three identical)."
    - "Every Key findings bullet traced to the abstract: null main effect; significant offline-heterogeneity interaction in the 2021 subsample, same direction as Bosnia; lower anxiety; suggestive lower news knowledge in the 2021 subsample only."
    - "Statement that the full text was not read is honest: journals.sagepub.com full and PDF pages returned HTTP 403 with a Cloudflare 'Just a moment' challenge to a plain request on 2026-12-14 (not bypassed, no user-agent change); Semantic Scholar lists only the publisher PDF; OpenAlex lists no repository copy. The not-verified list (sample size, dates, deactivation length, index, effect sizes, intervals) is correct and nothing in the note goes beyond the abstract."
    - "Critique search: all 16 OpenAlex citing works listed and scanned; none is a comment, reply or reanalysis. FORRT entry re-opened (a replication attempt; outcome for the original recorded as mixed, read from the abstract)."
    - "evidence_type replication and the shared independence_group with the Bosnian study are right. No 7-word run shared with the abstract or the Bosnian full text (script check)."
  fixes:
    - "Removed quotation marks from 'cannot reject zero', a paraphrase that read as a quote; the abstract's wording differs."
librarian_fix_2: {date: 2026-12-19, agent: librarian, scope: "link-only edit", change: "Cards that depend on it: the ledger claim algorithms-drive-polarization no longer cites the DOI with no note; it lists this note in opposing. The list of files that should cite the note became the list of files that do. No bibliographic field, finding or critique line changed; verified status kept."}
librarian_fix_3:
  date: 2026-12-19
  agent: librarian
  scope: "content edit; status verified to draft for skeptic re-check"
  opened:
    - "https://dataverse.harvard.edu/api/datasets/:persistentId/?persistentId=doi:10.7910/DVN/EEYIXI (dataset record: title, three authors, description, dates, version 2.0, CC0 1.0, five files, none restricted)"
    - "https://api.datacite.org/dois/10.7910/DVN/EEYIXI (same title and creators; submitted 2023-08-16, available 2023-08-17, updated 2023-09-15)"
    - "https://dataverse.harvard.edu/api/access/datafile/7306334 (codebook, PDF, 14 pages, read in full as text)"
    - "https://dataverse.harvard.edu/api/access/datafile/7306345/metadata/ddi and .../7306338/metadata/ddi (variable metadata: 543 cases and 122 variables; 108 cases and 21 variables)"
    - "https://dataverse.harvard.edu/api/access/datafile/7306345 (public CC0 data file; rows counted by year and treatment indicator only)"
  change: "Method: added the authors' Harvard Dataverse deposit, what its codebook and file metadata show (two years of data, 2020 and 2021; endline items worded around seven days, this week and the past week; the outcome items; file row counts), and what they do not show. The not-verified list was narrowed to match. Replication and critique: one line that data and code are public. No bibliographic field and no finding from the abstract changed."
  not_read: "The two R scripts in the deposit and the article full text. Index construction, estimates and intervals stay unverified."
review_librarian_fix_3:
  verdict: minor
  date: 2026-12-19
  reviewer: skeptic
  scope: "Skeptic check of everything librarian_fix_3 added from the Harvard Dataverse deposit. The abstract-based text was covered by the 2026-12-14 review and was re-checked against the abstract here."
  checks:
    - "Opened 2026-12-19 with a plain request: the Dataverse record (https://dataverse.harvard.edu/api/datasets/:persistentId/?persistentId=doi:10.7910/DVN/EEYIXI), DataCite (https://api.datacite.org/dois/10.7910/DVN/EEYIXI), the codebook (datafile 7306334, 14 pages, read in full as text), the variable metadata for both data files (datafile 7306345 and 7306338, metadata/ddi) and the public analysis file (datafile 7306345, tab-separated, 147,926 bytes)."
    - "Record: title equals the article's; authors Asimovic, Nagler, Tucker; deposited 2023-08-16; published 2023-08-17; version 2.0 released 2023-09-15; licence CC0 1.0; five files, none restricted (analysis data, attrition data, codebook PDF, two R scripts). DataCite agrees (submitted 2023-08-16, available 2023-08-17, updated 2023-09-15, version 2.0). All match the note."
    - "Variable metadata: 543 cases and 122 variables for the analysis file; 108 cases and 21 variables for the attrition file. Match."
    - "Codebook facts checked one by one: year coded 21 and 20; survey language TR, GR, ENG; ethnic group TR, GR; eight well-being items worded over the seven days on a 7-point agreement scale; five activity items worded this week against what was typical before the study; four exposure items worded during the past week; feeling thermometer 0 to 100; nine trait items per group; five social-distance items; two cooperation items; three victimization items; eight headline items recoded -1, 0, 1 with separate 2020 and 2021 headlines on items 1, 5, 6 and 7; offline_network in five bands and two offline-interaction items; the in-group thermometer entry repeats the out-group wording and names BiH. All match. The codebook states no deactivation length and no fieldwork date."
    - "Row-count sentence, ruling: kept. Re-counted from the public CC0 file: 543 data rows, 122 columns, no ragged rows, 543 distinct participant codes; year 20 in 319 rows and 21 in 224; treat 1 in 270 and 0 in 273. The numbers are confirmed from the deposit, and the sentence says they are file rows and not the paper's N. The label was tightened; see fixes."
    - "Abstract re-read at Crossref (https://api.crossref.org/works/10.1177/20531680231205157): the four Key findings still match; no update-to or updated-by. OpenAlex W4387746386: is_retracted false; 16 citing works listed again, none a comment or reanalysis."
    - "Honesty of what was not read: the article full text and the two R scripts are stated as not read. The skeptic did not read them either. Sample size as reported, fieldwork dates, deactivation length, index construction, effect sizes and intervals stay unverified, as the note says."
    - "Copying: script check for 7-word runs against the codebook text, the Dataverse and DataCite records and the abstract; the only shared run is the article title (frontmatter and the centre-page URL). Quotes: one from the abstract (2021 subsample), one word from FORRT (mixed); none from the deposit."
  fixes:
    - "Row-count sentence: now says who counted, names the file URL, adds that all 543 rows carry the survey-completion flag, and lists each number that must not be cited as the paper's N."
    - "Added one bullet: the codebook lists nine trait items per group but the file has eight columns per group (no intelligent item), and the file has columns the codebook does not describe. Found by comparing the codebook's variable names with the 122 names in the variable metadata."
    - "'Outcome items listed' reworded: the codebook does not label any item as an outcome."
    - "Ethnic group coding stated as the codes the codebook prints (GR, TR)."
    - "Noted that the deposit's description gives the paper a slightly different title."
---
## Thesis
The same team reran its Bosnian Facebook-deactivation experiment in Cyprus, another society split along ethnic lines. The headline result, that a week off Facebook lowers regard for the other group, did not come back. The pattern behind it, that the effect depends on how mixed a person's offline surroundings are, partly did.

## Method
Preregistered replication that applies the design of [[asimovic-2021-facebook-deactivation-bosnia]] in Cyprus. Record opened at Crossref (title, three authors, Research & Politics 10(4), published online 18 October 2023, CC BY-NC licence). Abstract read at Crossref, at OpenAlex (W4387746386) and on the authors' centre page (https://csmapnyu.org/research/academic-research/replicating-the-effects-of-facebook-deactivation-in-an-ethnically-polarized-setting).

Full text not read. The publisher's open-access PDF and HTML pages (journals.sagepub.com) returned a browser challenge on 2026-12-14; Unpaywall and Semantic Scholar list only that publisher copy, and OpenAlex reports no repository copy. So the following are not verified from the article: the reported sample size, the fieldwork dates within each year, the stated length of deactivation in Cyprus, how the outcome index is built, effect sizes and confidence intervals. The abstract refers to a "2021 subsample", which implies data from more than one round, but the rounds are not described there. The authors' deposit, below, supplies the years and the item wording, and nothing else on that list.

Replication deposit, opened 2026-12-19: Harvard Dataverse, doi:10.7910/DVN/EEYIXI (record: https://dataverse.harvard.edu/api/datasets/:persistentId/?persistentId=doi:10.7910/DVN/EEYIXI; codebook, a 14-page PDF: https://dataverse.harvard.edu/api/access/datafile/7306334). It has the article's title and the same three authors, and its description says it holds the replication material for the paper, then forthcoming in Research & Politics. The description gives the paper a slightly different title (social media usage where the article has Facebook deactivation). Deposited 16 August 2023, published 17 August 2023, version 2.0 released 15 September 2023, licence CC0 1.0. It holds five files: the analysis data, a file on participants who left the study, the codebook and two R scripts. The scripts were not read.

What the deposit shows:
- Two years of data. The codebook's `year` variable is the year of data collection, coded 20 and 21. That explains the abstract's 2021 subsample: data were collected in 2020 and again in 2021.
- File sizes. Dataverse's variable metadata lists 543 cases and 122 variables for the analysis file, and 108 cases and 21 variables for the file on leavers. Counted in the public analysis file (https://dataverse.harvard.edu/api/access/datafile/7306345) by the librarian and re-counted by the skeptic on 2026-12-19: 319 rows are coded 2020 and 224 are coded 2021; the treatment indicator is 1 in 270 rows and 0 in 273; all 543 rows have the survey-completion flag set to 1. These are this note's own counts of rows in the deposited file. They are not the paper's analysis sample. The sample size the article reports was not read, and its models may drop rows, so do not cite 543, 319, 224, 270 or 273 as the paper's N.
- Two communities, three survey languages. The codebook codes ethnic group as GR or TR and the survey language as Greek, Turkish or English.
- Endline wording. Eight well-being items (satisfied, joyous, depressed, fulfilled, isolated, nervous, bored, lonely) each ask how the respondent felt over the seven days, on a 7-point agreement scale. Five activity items compare free time this week with what was usual before the study. Four items ask about content seen in the past week. This wording fits a deactivation of one week, as in Bosnia. The codebook does not state the length of deactivation or any fieldwork date.
- Attitude and knowledge items listed (the codebook does not label any item as an outcome): a 0 to 100 feeling thermometer for the other ethnic group; nine trait ratings each for the out-group and the in-group; five social-distance items; two cooperation items; three items on group victimhood; eight news-knowledge headlines scored -1, 0 or 1, with different headlines for 2020 and 2021 on some items. The codebook does not say how the paper combines these into an index.
- Codebook and file differ. The codebook lists nine trait ratings per group, but the file's variable list has eight per group: there is no column for the intelligent item. The file also has columns the codebook does not describe, among them `policy`, `violence`, `refugee`, `crossing_border` and `offline_active`. So the codebook is not a full guide to the data.
- Offline contact. The codebook has an item on the share of out-group friends in a person's offline network, in five bands, and two items on offline interaction with the other community. It does not say which one the paper uses as its measure of offline-network diversity.
- One slip in the codebook: the entry for the in-group thermometer repeats the out-group question and names BiH, not Cyprus.

## Key findings
From the abstract only:
- Main effect on attitudes toward the ethnic outgroup: the authors cannot reject a null of no effect. The Bosnian result is not replicated.
- Within the 2021 subsample, the interaction between offline-network diversity and deactivation is significant and has the same direction as in Bosnia.
- Deactivation lowered anxiety, in line with [[allcott-2020-welfare-effects-social-media]] and the Bosnian study.
- There is suggestive evidence of lower news knowledge, again only in the 2021 subsample.

## Replication and critique
- This note is itself the replication of [[asimovic-2021-facebook-deactivation-bosnia]]. The FORRT replication atlas (https://forrt.org/flora-replication-atlas/doi/10.1177/20531680231205157/, opened 2026-12-14) files it as a replication attempt; its entry for the 2021 paper records the outcome as "mixed", read from the abstract.
- Same lead author and lab as the original, so it does not add an independent line of evidence. A failed same-lab replication still counts against the original main effect.
- Failing to reject a zero effect is not proof of a zero effect. Without the full text, the width of the interval, and so whether the Cyprus study could have detected a 0.24 SD effect, is unknown.
- The moderator support comes from one subsample. In the original, that moderator was not preregistered. Here the abstract does not say whether it was.
- The abstract describes the Bosnian effect as driven by people with more ethnically uniform offline networks. In the 2021 paper that was an exploratory analysis, so the summary states it more firmly than the original did.
- Data and code are public under CC0 at Harvard Dataverse (doi:10.7910/DVN/EEYIXI, opened 2026-12-19), so others can re-run the analysis. No independent re-analysis was found among the citing works listed below.
- No retraction or correction (searched 2026-12-14: OpenAlex `is_retracted` false; Crossref record carries no `updated-by`). OpenAlex lists 16 citing works; none is a comment or reanalysis.

## What it changes in the map
It downgrades the Bosnian finding from "deactivation worsens outgroup attitudes" to "may worsen them where offline contact is scarce; the average effect did not travel". Read together, the two studies show that the sign of a platform's effect on intergroup feeling is not fixed. A claim built on them stays `contested` until an independent team tests the offline-contact moderator with a preregistered design.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[affective-polarization]]`; claims: `[[algorithms-drive-polarization]]`, `[[social-media-harms-teen-mental-health]]`; cases: `[[meta-election-studies-2020]]`; frontier: `[[frontier-feeds-and-polarization]]`, `[[hypothesis-network-level-feed-effects]]`, `[[review]]`; other notes: `[[allcott-2020-welfare-effects-social-media]]`, `[[asimovic-2021-facebook-deactivation-bosnia]]`.

Cited by, as of 2026-12-19: ledger/claims/algorithms-drive-polarization lists this note in `opposing` and discusses it under Why this grade (Deactivation outside the United States); [[allcott-2020-welfare-effects-social-media]] (Replication and critique); frontier/frontier-feeds-and-polarization.md and frontier/review.md, both draft and under edit on that date. Relevant cards: [[affective-polarization]]; intergroup contact; deactivation experiments.
