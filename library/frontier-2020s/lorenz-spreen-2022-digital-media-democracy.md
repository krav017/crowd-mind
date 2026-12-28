---
id: lorenz-spreen-2022-digital-media-democracy
type: source-note
title: "A systematic review of worldwide causal and correlational evidence on digital media and democracy"
authors: ["Lorenz-Spreen, Philipp", "Oswald, Lisa", "Lewandowsky, Stephan", "Hertwig, Ralph"]
year: 2022
venue: "Nature Human Behaviour, 7(1), 74-101"
doi_or_url: 10.1038/s41562-022-01460-1
verified: true
verified_via: https://api.crossref.org/works/10.1038/s41562-022-01460-1
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: review
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-14
critscan_fix:
  date: 2026-12-14
  found: "Institute for Replication report: Xia, Ye and Debnath, 'A Comment on A Systematic Review of Worldwide Causal and Correlational Evidence on Digital Media and Democracy by Lorenz-Spreen et al. (2023)', I4R Discussion Paper No. 206, February 2025, Zenodo doi 10.5281/zenodo.24892321 (record at https://zenodo.org/api/records/24892321; report and author-response PDFs read in full). Computational reproduction succeeded from raw data with two one-count discrepancies; an update to 23 March 2024 (2,567 screened, 110 included) confirmed the main pattern; one side observation, that large probability samples report fewer beneficial associations, did not hold in the updated set. The lead author replied that he had no formal response."
  changed: "Replication and critique records the reproduction, the update and the one observation that did not hold; absence claims carry a searched list. Findings unchanged. Status lowered to draft for skeptic re-check."
  resolved: "2026-12-14, skeptic, verdict minor. Zenodo API record re-opened: 24892321 is the concept record and redirects to version 24892322 (Xia, Ye, Debnath, February 2025, relation reviews 10.1038/s41562-022-01460-1). Report PDF (17 pages) and author response PDF re-read. Confirmed: done for I4R with Nature Human Behaviour; all main figures reproduced from raw data; missing preprocessing script with no effect; 40 against 39 and 301 against 302 (section 2); preregistered update to 23 March 2024, 2,567 screened, 110 included; direction pattern held; the page 7 remark on large probabilistic samples no longer held (section 3, Fig. 4 discussion); bibliometric network and QCA plans not carried out; no relationship with the original authors declared; lead author had no formal response. Fixed in place: concept and version DOIs distinguished; 'commissioned' replaced by the report's own description; the first retraction line points to the searched list."
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "removed two method details (vote-style counting, most studies correlational) that are not in the abstract opened"
---
## Thesis
Digital media has mixed links with democracy. Some are helpful, some harmful, and the pattern differs between established democracies and other political systems.

## Method
A systematic review of 496 articles with causal or correlational evidence on digital media use and political variables. The abstract reports directions of association by outcome and by type of political system. It reports no pooled effect size, so the paper is filed as a review, not a meta-analysis. The full text was not read. Record and abstract read at Crossref and OpenAlex. Crossref dates it 7 November 2022, in volume 7, issue 1.

## Key findings
- Digital media use goes with more political participation and more information consumption. These links were often seen in autocracies and emerging democracies.
- It goes with lower political trust, more populism and more polarization. These links were stronger in established democracies.
- Effects depend on the outcome and the political system, but several outcomes show a clear direction.
- The abstract gives no pooled effect size. Not verified.

## Replication and critique
No retraction (see the searched list at the end of this section). The review mixes causal and correlational studies; the share of each is not in the abstract. Summaries by direction of association can overweight small or biased studies. The review covers digital media in general, not ranking algorithms. It predates the large platform experiments that found near-zero attitude effects: [[guess-2023-feed-algorithms]], [[nyhan-2023-like-minded-sources]] and [[allcott-2024-deactivation-2020-election]]. Trend evidence also cuts against a simple reading: [[boxell-2017-internet-use-polarization]] and [[boxell-2024-cross-country-affective-polarization]].

Reproduction and update. An outside team ran a check for the Institute for Replication, in partnership with the journal: Xia, Ye and Debnath, I4R Discussion Paper No. 206, February 2025, doi 10.5281/zenodo.24892321 (concept DOI; the version record is 10.5281/zenodo.24892322; record opened at the Zenodo API; report and author response read in full). The replicators state no tie to the original authors.
- Computational reproduction (section 2): all main figures were rebuilt from the raw data with the authors' code. One cleaning script was missing but did not matter. Two counts were off by one (40 against 39, 301 against 302). None of this changes the conclusions.
- Update (section 3): a preregistered extension to 23 March 2024 screened 2,567 papers and added 110 that met the original criteria. The direction pattern held: participation and knowledge mostly up, trust mostly down, polarization, populism and hate mostly up, with benefits more common in emerging democracies.
- One side observation did not survive. The original said large probability samples, if anything, reported fewer beneficial associations. With the added large probability-sample studies, positive associations on the positive outcomes were no longer outweighed (section 3, discussion of Fig. 4).
- The planned bibliometric and qualitative comparative analyses were dropped for lack of data, so the update adds no causal test. The report does not say whether the 2023 platform experiments named above were among the 110 added papers.
- The lead original author answered that he had no formal response and welcomed the result.
No retraction, correction or other published comment was found (searched: OpenAlex record and citing-work titles; OpenAlex search "Lorenz-Spreen digital media democracy systematic review" with comment, reply or critique; Zenodo record, 2026-12-14).

## What it changes in the map
It is the broadest supporting source for a link between digital media and polarization in established democracies. It supports association with some causal studies, not the specific claim that feed algorithms are the driver.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[affective-polarization]]`, `[[networked-protest]]`; claims: `[[algorithms-drive-polarization]]`, `[[social-media-lowers-protest-coordination-costs]]`; frontier: `[[frontier-feeds-and-polarization]]`, `[[review]]`; other notes: `[[boulianne-2020-twenty-years-digital-media]]`, `[[boxell-2024-cross-country-affective-polarization]]`, `[[zhuravskaya-2020-political-effects-internet]]`.

Echo chambers and polarization; algorithmic amplification; trust in institutions; digital media and participation.
