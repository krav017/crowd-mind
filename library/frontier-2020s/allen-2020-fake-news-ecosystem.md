---
id: allen-2020-fake-news-ecosystem
type: source-note
title: "Evaluating the fake news problem at the scale of the information ecosystem"
authors: ["Allen, Jennifer", "Howland, Baird", "Möbius, Markus", "Rothschild, David M.", "Watts, Duncan J."]
year: 2020
venue: "Science Advances, 6(14), eaay3539"
doi_or_url: 10.1126/sciadv.aay3539
verified: true
verified_via: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&rettype=abstract&retmode=text&id=32284969
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: penn-css-nielsen-panel
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-19
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched; metadata, numbers and wording compared with the opened abstract"
librarian_fix_r6:
  date: 2026-12-19
  answers: redteam_r6 advisory on the hosseinmardi-2021 note (empty independence_group here)
  opened:
    - "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7124954 (HTTP 200): full text, PMC7124954; PMC id found at https://pmc.ncbi.nlm.nih.gov/tools/idconv/api/v1/articles/?ids=32284969&format=json (HTTP 200)."
    - "https://api.crossref.org/works/10.1126/sciadv.aay3539 (HTTP 200): five authors, Science Advances 6(14), 3 April 2020, no update notice."
    - "https://arxiv.org/pdf/2011.12843v1 (HTTP 200): Hosseinmardi preprint, pp. 2, 8, 9 and 12."
    - "https://api.openalex.org/works/doi:10.1073/pnas.2101967118 and https://api.openalex.org/works/doi:10.1093/pnasnexus/pgad035 (both HTTP 200): author lists of the two companion papers."
  changes:
    - "independence_group set to penn-css-nielsen-panel. Basis: three shared authors with hosseinmardi-2021, the same Nielsen desktop web panel from January 2016, and that preprint citing this paper for the panel weights. horta-ribeiro-2023 shares Watts and uses later Nielsen panels."
    - "Method: panel sizes, the 98-site definition and the January 2016 to December 2018 window added from the full text."
    - "Replication and critique: an independence paragraph added."
  caveat: "The overlap with horta-ribeiro-2023 is authors and data supplier, not the same months of data. The grouping is the conservative choice; a reviewer may prefer to split it."
  not_confirmed:
    - "Supplementary Materials not opened."
    - "The published PNAS text of hosseinmardi-2021 was not opened; the panel statements come from the preprint's first version."
  wording_check: "No run of 7 or more tokens shared with the full text or the preprint in the added text (script check, body and this block)."
review_r6_fix:
  date: 2026-12-19
  reviewer: skeptic
  verdict: minor
  answers: "librarian_fix_r6"
  opened:
    - "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7124954 (HTTP 200): full text, PMC7124954, read whole."
    - "https://api.crossref.org/works/10.1126/sciadv.aay3539 and https://api.openalex.org/works/doi:10.1126/sciadv.aay3539 (both HTTP 200): five authors, Science Advances 6(14), 3 April 2020, no update-to, not retracted."
    - "https://arxiv.org/pdf/2011.12843v1 (HTTP 200, 29 pages): pp. 2, 8, 9 and 12."
    - "https://api.crossref.org/works/10.1093/pnasnexus/pgad035 and https://api.openalex.org/works/doi:10.1093/pnasnexus/pgad035 (both HTTP 200): four authors of the Parler paper."
    - "OpenAlex cites filter for W3014767596 (HTTP 200): 677 works, titles screened."
  checked:
    - "Method additions (Materials and Methods): television panel of about 100,000; Comscore desktop and mobile panel; desktop-only Nielsen web panel, 90,000 in 2016 falling to 60,000 in 2018; 98 websites named by researchers, fact checkers and journalists. Window January 2016 to December 2018: Results, first paragraph, and Fig. 1 caption. All match."
    - "Key findings against the abstract: at most 14.2%; television roughly five times online; 0.15%; the authors reading. All match. The reworded bullet shares no 7-token run with the abstract."
    - "Independence paragraph: Mobius, Rothschild and Watts are on both author lists; preprint p. 2 gives the Nielsen desktop web panel from January 2016; preprint p. 12 points to reference 25 for the weights, and reference 25 (p. 9) is this paper; both acknowledgments thank Harmony Labs and Nielsen (this paper; preprint p. 8). The Parler note records Nielsen desktop and mobile panels, August 2020 to June 2021, and Crossref lists Horta Ribeiro, Hosseinmardi, West and Watts. All match."
    - "Wording: no run of 7 tokens shared with the full text or the preprint. No quote."
    - "Critique check: Crossref update-to empty; OpenAlex not retracted; 677 citing titles screened, no comment, reply, correction or replication of this paper."
  grouping: "Justified. With hosseinmardi-2021 the case is strong: three shared authors, the same Nielsen desktop web panel with three overlapping years (2016 to 2018), and the later paper takes its panel weights from this one. With horta-ribeiro-2023 the case is weaker: this paper shares only Watts with it, and the Parler panels are later Nielsen panels (2020 to 2021), so the link is the group and the data supplier, as the note says. Keeping all three in one group is the conservative reading and costs little: the three papers bear on three different claims. One caution for readers of the label: on this paper only Watts lists the University of Pennsylvania; the others list MIT, Harmony Labs and Microsoft Research."
  fixes:
    - "Replication and critique: the note called the definition narrow and said content inside closed apps is not counted. The full text calls the definitions extremely broad, because the list includes hyperpartisan sites, and says stricter definitions change nothing (Results); it concedes that misleading content from generally reliable outlets and social media content not tied to a URL is missed (Discussion). Both sides now stated, with locators. The closed-apps clause is kept as an inference from the list-based definition."
  not_checked:
    - "Supplementary Materials."
---
## Thesis
Measured against everything Americans watch and read, fake news is a very small quantity. News of any kind is a minor share of media time, and most of it comes from television.

## Method
Observational study using a nationally representative multimode dataset that covers mobile, desktop and television consumption in the United States. Record opened on OpenAlex; full abstract read on PubMed (PMID 32284969). Sample sizes and dates are not in the abstract; they come from the full text, PMC7124954, read 2026-12-19 through https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7124954. Three data sources (Materials and Methods): Nielsen's national television panel of about 100,000 people; Comscore's desktop and mobile panel; and a Nielsen web panel that covers desktop computers only, about 90,000 people in 2016 and 60,000 in 2018. Fake news is time spent on any of 98 websites flagged by researchers, fact-checkers and journalists (same section). The figures cover January 2016 to December 2018 (Results; Fig. 1 caption). Supplementary Materials not opened.

## Key findings
- News of every kind took no more than 14.2% of the average American's daily media time.
- Television supplied roughly five times as much news consumption as online sources.
- Fake news made up 0.15% of the daily media diet.
- The authors argue that misinformedness and polarization more likely stem from ordinary news content or from avoiding news.

## Replication and critique
No retraction (OpenAlex). This is an average. It is compatible with heavy consumption by a few, which is what [[grinberg-2019-fake-news-twitter]] and [[guess-2020-untrustworthy-websites]] report. The definition is narrow in one sense: fake news is time on a list of 98 sources. Misleading content from mainstream outlets is not counted, and neither is content with no link to a listed site, closed apps included; the authors concede the first point and the unlinked social media case (Discussion). In another sense the list is broad: it includes hyperpartisan sites as well as fraudulent ones, and the authors report that stricter lists do not change the conclusions (Results). [[altay-2022-quantifying-infodemic]] finds similarly low shares in four countries. [[budak-2024-misinformation-harms]] builds on it.

Independence: group penn-css-nielsen-panel. This paper shares three authors (Mobius, Rothschild and Watts) with [[hosseinmardi-2021-radical-content-youtube]]. Both draw on Nielsen's desktop web panel starting in January 2016 (this paper, Materials and Methods; Hosseinmardi preprint, arXiv 2011.12843 version 1, p. 2). That preprint cites this paper for the panel weights (version 1, p. 12 and reference 25, p. 9), and both thank Harmony Labs and Nielsen for the panel data (this paper, Acknowledgments; preprint version 1, p. 8). [[horta-ribeiro-2023-parler-deplatforming]] shares Watts with this paper and Hosseinmardi with the 2021 paper, and uses later Nielsen desktop and mobile panels, August 2020 to June 2021 (that note, Method). With the Parler paper the overlap is the group and the data supplier, not the same months of data. Count the three as one group, not as separate confirmations. The television and Comscore data used here are not shared with the other two.

## What it changes in the map
It sets the base rate. Any card about misinformation effects must start from a share of attention well under 1% on this definition.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[misinformation-spread]]`; cases: `[[covid-infodemic-2020]]`; frontier: `[[frontier-misinformation-and-correction]]`, `[[frontier-pandemic-collective-behaviour]]`, `[[review]]`; other notes: `[[allen-2024-vaccine-skeptical-facebook]]`, `[[altay-2022-quantifying-infodemic]]`, `[[altay-2023-misinformation-on-misinformation]]`, `[[altay-2026-misinformation-prevalence-review]]`, `[[budak-2024-misinformation-harms]]`, `[[horta-ribeiro-2020-youtube-radicalization]]`, `[[horta-ribeiro-2023-parler-deplatforming]]`, `[[hosseinmardi-2021-radical-content-youtube]]`.

Exposure concentration. Base rates in media effects, see also [[mercier-2020-not-born-yesterday]].
