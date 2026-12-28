---
id: hsieh-2009-human-stampedes-epidemiology
type: source-note
title: "Epidemiological Characteristics of Human Stampedes"
authors: ["Hsieh, Yu-Hsiang", "Ngai, Ka Ming", "Burkle, Frederick M.", "Hsu, Edbert B."]
year: 2009
venue: "Disaster Medicine and Public Health Preparedness, 3(4), 217-223"
doi_or_url: 10.1097/dmp.0b013e3181c5b4ba
verified: true
verified_via: https://api.openalex.org/works/doi:10.1097/dmp.0b013e3181c5b4ba
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: bench
evidence_type: dataset
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-20
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Record and abstract re-fetched on OpenAlex: title, authors, year, volume and pages match; no retraction flag. 215 events, 7,069 deaths in 213 events and at least 14,078 injuries in 179 events are in the abstract."
    - "Companion review doi 10.1097/dmp.0b013e3181c5b494 exists on OpenAlex with no abstract, as the note says."
    - "OpenAlex citing-works search for comment, reply, replication, critique, correction and retraction run on 2026-12-13. Nothing found."
librarian_wording_r6:
  date: 2026-12-19
  agent: librarian
  changed:
    - before: "(old wording removed 2026-12-20; see git history)"
      after: "- Higher median deaths outdoors, in developing countries, in the Middle East"
review_wording_r6:
  date: 2026-12-19
  agent: skeptic
  verdict: pass
  checked: "Rewording only; meaning, numbers and links unchanged against the diff."
  run_check: "OpenAlex abstract re-fetched by DOI; no run of 7 or more tokens in the body is shared with it."
librarian_fix_r6y:
  date: 2026-12-20
  agent: librarian
  answers: "Coordinator brief r6y: Yang 2024 wrongly called press-based"
  basis: "Source split read in yang-2024-crowd-disaster-database, Method, Sources paragraph (paper section 4.1, pp. 5 to 6). This note's own Method (LexisNexis and English-language news sites) is unchanged."
  changes:
    - old_gist: "One of three press-based databases from different teams (counting Yang 2024)."
      new_gist: "One of three databases that rest wholly or mainly on news; Yang 2024 is mainly news (246 of 293 incidents), with 47 from Wikipedia and a crowd-safety website."
      location: "What it changes in the map, last sentence (body line 58 before this fix)"
  wording_check: "New text written in own words; numbers only from the Yang note's Sources paragraph."
review_r6sign3:
  date: 2026-12-20
  reviewer: skeptic
  verdict: fail
  scope: "Sign of librarian_fix_r6y (What it changes in the map, last sentences)."
  opened:
    - "https://api.openalex.org/works/doi:10.1097/dmp.0b013e3181c5b4ba (HTTP 200): abstract rebuilt; is_retracted false. Hsieh's own source description: a LexisNexis search followed by sequential searches of several Internet-based English-language news agencies (Methods); the Objective says news reports and the Internet are the needed sources. The note's Method (LexisNexis, then English-language news sites) matches. Full text paywalled, not opened."
    - "https://publikationen.bibliothek.kit.edu/1000172908/154187255 (HTTP 200, 5,574,416 bytes, 15 pages; characters counted per page, none near-empty except the blank last page): p. 5 (inclusion rule II, every incident reported by a well-known news publisher in Chinese or English; Factiva chosen as the main data source) and p. 6 (sections 4.1 and 4.2) read with line breaks removed."
    - "https://api.openalex.org/works/doi:10.1016/j.ijdrr.2024.104653 (HTTP 200): abstract rebuilt; Factiva named as the main data source, with supplemental Internet sources; is_retracted false."
    - "https://pure.tue.nl/ws/files/297287670/1_s2.0_S0925753523001169_main.pdf (HTTP 200, 6,159,703 bytes): section 2.1, article p. 2 (PDF p. 3): the list started from existing lists of crowd accidents, a Wikipedia page among them, plus books and reviews; details were then sought from more than 800 sources, many of them internet pages (article p. 3)."
  checked:
    - "What the paper says (p. 6): incidents found through Wikipedia and the crowd-safety website were filtered by the same inclusion rules, which require news reporting (rule II, p. 5); each disaster then had up to three news articles downloaded, and these articles are what was coded; 246 incidents were identified through the Factiva keyword search (47 of them solely from Chinese news) and 47 more were identified through the supplemental Internet sources; section 4.2 codes what those articles report. So the 246/47 split is about how incidents were found, not what they were coded from. All 293 are coded from news articles."
    - "'Rest wholly or mainly on news' is true of all three. Hsieh described as news-based: matches its abstract."
    - "7-word check of the body and the r6y block against the Hsieh and Yang abstracts and the Yang PDF: no shared run."
  reasons:
    - "What it changes in the map, last two sentences: 'This one and [[feliciani-2023-crowd-accident-trends]] are drawn from news reports; [[yang-2024-crowd-disaster-database]] took 246 of its 293 incidents from a news archive and 47 from Wikipedia and a crowd-safety website.' The contrast is not in the sources. Yang coded all 293 from news articles and found 47 through the websites (Yang p. 6); Feliciani also started from existing lists including a Wikipedia page (Feliciani article p. 2). Fix: describe all three as built from news reports, or, if the split is kept, say Yang found 47 incidents through Wikipedia and a crowd-safety website and coded every incident from news articles. Coordinate with the twins listed in the Yang note's review_r6sign3."
librarian_fix_r6z:
  date: 2026-12-20
  agent: librarian
  answers: "review_r6sign3 (skeptic, fail on librarian_fix_r6y)"
  reverses: "librarian_fix_r6y set Yang apart as only mainly news-based. That misread how Yang found incidents as what Yang coded them from. The r6y block is kept above as history."
  opened:
    - "https://publikationen.bibliothek.kit.edu/1000172908/154187255 (HTTP 200, 5,574,416 bytes, 15 pages): pp. 5 to 7 read; rule II (p. 5) requires news coverage; p. 6 and Fig. 3 (p. 7) show every incident coded from up to three downloaded news articles, with 246 identified through Factiva and 47 through Wikipedia and a crowd-safety website."
  changes:
    - old_gist: "Three databases that rest wholly or mainly on news; Hsieh and Feliciani drawn from news; Yang took 246 from a news archive and 47 from Wikipedia and a crowd-safety website."
      new_gist: "Three databases built from news and press reports; Yang found 47 incidents through Wikipedia and a crowd-safety website but coded every incident from news articles."
      location: "What it changes in the map, last sentences"
  wording_check: "Script check: no run of 7 or more tokens in the body or this block shared with the Yang PDF text or the Hsieh abstract, outside titles."
review_r6sign4:
  date: 2026-12-20
  reviewer: skeptic
  verdict: pass
  scope: "Sign of librarian_fix_r6z (What it changes in the map, last sentences), answering review_r6sign3."
  opened:
    - "https://api.openalex.org/works/doi:10.1097/dmp.0b013e3181c5b4ba (HTTP 200): abstract rebuilt; is_retracted false. Objective: news reports and the Internet are the needed sources; Methods: a LexisNexis search, then searches of Internet-based English-language news agencies. 215 events, 7,069 deaths in 213 events, at least 14,078 injuries in 179 events, as the note says."
    - "https://publikationen.bibliothek.kit.edu/1000172908/154187255 (HTTP 200, 5,574,416 bytes, 15 pages by pdfinfo). Characters counted per page: 4,710; 6,718; 6,540; 6,536; 3,841; 3,979; 1,977; 3,701; 4,044; 4,158; 3,051; 5,064; 3,601; 6,108; 6,091. P. 7 (1,977 characters, mostly Fig. 3) rendered at 110 dpi and read by eye. Pp. 5 to 7 read with line breaks removed, then searched with spaces and hyphens removed."
    - "https://pure.tue.nl/ws/files/297287670/1_s2.0_S0925753523001169_main.pdf (HTTP 200, 6,159,703 bytes, 17 pages by pdfinfo; article page = PDF page minus 1). Characters counted per page; lowest are p. 1 (2,259, cover sheet), p. 9 (2,493) and p. 17 (1,222); none bears on section 2.1. Section 2.1 (PDF pp. 3 to 4) read with line breaks removed, then searched with spaces and hyphens removed; the two-column layout splits 'a Wikipedia page' across columns, so p. 3 was read by eye in reading order."
  checked:
    - "'Three databases from different teams that are built from news and press reports': true of Hsieh (abstract), Feliciani (title and abstract, press and media reports) and Yang (rule II, p. 5; news articles coded, p. 6)."
    - "'Yang found 47 of its 293 incidents through Wikipedia and a crowd-safety website, but coded every incident from news articles': Yang p. 6 and Fig. 3, p. 7. Match."
    - "Wording agrees with the other six r6z files."
    - "7-word check of the body and the r6z block against the Hsieh abstract and the Yang and Feliciani full texts: no shared run."
  fixes: []
---
## Thesis
Deadly crowd incidents can be studied like a disease: counted from news sources and regressed on setting. Place and setting predict the death toll.

## Method
LexisNexis search followed by searches of English-language news sites for events from 1980 to 2007. Recorded: date, country, region, time, event type, location, mechanism, crowd size, injuries, deaths. Rank tests and multivariate regression on the number of deaths. Abstract read on OpenAlex.

## Key findings
- 215 events from 1980 to 2007.
- 7,069 deaths across 213 events with death data; at least 14,078 injuries across 179 events.
- Higher median deaths outdoors, in developing countries, in the Middle East and at religious events.
- In the multivariate model, developing-country setting and outdoor location went with more deaths.
- Sport, religious, music and political events, and one-directional crowd movement, also went with more deaths.

## Replication and critique
No retraction on the record. A companion systematic review by the same team (doi 10.1097/dmp.0b013e3181c5b494) is on Crossref and OpenAlex without an abstract and was not read. News-based counts miss small and remote events, and English-only sources add bias. The study predicts how many die, not why a crush starts, and it did not code crowd emotion or panic. So it cannot test panic against density. What it does show is that setting variables carry signal, which fits a design and management account. [[feliciani-2023-crowd-accident-trends]] and [[yang-2024-crowd-disaster-database]] are later databases by other teams with similar patterns.

## What it changes in the map
An early, independent, counted dataset. Structural setting predicts severity. Useful for base rates and as one of three databases from different teams that are built from news and press reports, with [[feliciani-2023-crowd-accident-trends]] and [[yang-2024-crowd-disaster-database]]. Yang found 47 of its 293 incidents through Wikipedia and a crowd-safety website, but coded every incident from news articles.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): claims: `[[crowd-crushes-come-from-density-not-panic]]`; cases: `[[mina-hajj-crush-2015]]`; frontier: `[[frontier-crowd-safety-and-dynamics]]`, `[[hypothesis-warning-to-stop-interval]]`, `[[review]]`; methods: `[[fieldwork]]`, `[[forecasting]]`; other notes: `[[feliciani-2023-crowd-accident-trends]]`, `[[vanumu-2020-human-stampedes-overview]]`, `[[yang-2024-crowd-disaster-database]]`.

Crowd crushes from density. Base rates of crowd disasters.
