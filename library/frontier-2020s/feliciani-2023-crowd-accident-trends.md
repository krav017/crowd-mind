---
id: feliciani-2023-crowd-accident-trends
type: source-note
title: "Trends in Crowd Accidents Based on an Analysis of Press Reports"
authors: ["Feliciani, Claudio", "Corbetta, Alessandro", "Haghani, Milad", "Nishinari, Katsuhiro"]
year: 2023
venue: "Safety Science, 164, 106174"
doi_or_url: 10.1016/j.ssci.2023.106174
verified: true
verified_via: https://api.openalex.org/works/doi:10.1016/j.ssci.2023.106174
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: dataset
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-20
librarian_fix_r6s:
  date: 2026-12-19
  agent: librarian
  answers: "work/gate5/sweep-r6-g2.md, finding 2.1 (inclusion rule, size, fields, public data and the injury-only footnote were missing)"
  opened:
    - "https://pure.tue.nl/ws/files/297287670/1_s2.0_S0925753523001169_main.pdf (HTTP 200, 6,159,965 bytes, 17 pages): open repository copy; sections 2.1 and 3.1 and footnote 2 read."
    - "https://zenodo.org/api/records/7523480 (HTTP 200, 5,703 bytes): dataset record; title, date, creator, licence and file list read."
    - "https://zenodo.org/api/records/7523480/files/accident_data_numeric.csv/content (HTTP 200, 27,334 bytes): counted."
    - "https://zenodo.org/api/records/7523480/files/accident_data_raw.csv/content (HTTP 200, 28,359 bytes) and .../number_conversion.csv/content (HTTP 200, 128 bytes): read for row 139 and the conversion of unknown values."
  changes:
    - "Method: inclusion and exclusion rule, 281 events, more than 800 sources, extracted fields, the Zenodo record with licence and columns. The sentence that the number of accidents is not stated is removed."
    - "Key findings: definition of the fatality ratio, the 71.6% share and where footnote 2 sits, and a block of counts made from the public CSV, marked as this note's own."
    - "Replication and critique: four limits for use as a base rate."
    - "What it changes in the map: what the list can and cannot give."
  note_arithmetic: "All row counts from the CSV (281, 257, 24, 184, 193, 15, 73) are this note's own. Counted with Python's csv module and cross-checked with awk."
  not_confirmed:
    - "references.zip not opened. Appendices A to C of the paper not read closely."
    - "How injury-only events enter the fatality-ratio analysis is not stated in the text read."
  sweep_figures: "The sweep's count of 257 fatal and 24 non-fatal rows is confirmed. Not reproduced as worded: the sweep ties footnote 2 to the fatality ratio; in the PDF it is attached to the sentence on the share of accidents with more injured than killed."
  wording_check: "No run of 7 or more tokens shared with the PDF text, the abstract or the Zenodo description (script check on the body, quoted title removed, and on this block). The CSV column names are data."
review_r6sign:
  date: 2026-12-20
  verdict: pass
  opened:
    - "https://pure.tue.nl/ws/files/297287670/1_s2.0_S0925753523001169_main.pdf (HTTP 200, 6,159,703 bytes this fetch; the note records 6,159,965; 17 pages, article page = PDF page + 1)"
    - "https://zenodo.org/api/records/7523480 (HTTP 200): List of crowd accidents from 1900 to 2019, 2023-01-11, CC BY 4.0, four files"
    - "https://zenodo.org/api/records/7523480/files/accident_data_numeric.csv/content (HTTP 200, 27,334 bytes); accident_data_raw.csv (HTTP 200, 28,359 bytes); number_conversion.csv (HTTP 200, 128 bytes)"
    - "https://api.openalex.org/works/doi:10.1016/j.ssci.2023.106174 (HTTP 200): Safety Science 164, 106174, not retracted"
  checked:
    - "Inclusion rule, exclusions, 281 events, more than 800 sources, fields, highest value used and the English-coverage caveat read at article p. 3. Section 3.1 (article p. 5): ratio definitions, the authors' refusal to conclude events got safer, 71.6% with footnote 2 limiting it to fatal events; the librarian's correction of the sweep is right."
    - "CSV recount: 281 rows, years 1902 to 2019, 257 fatal and 24 non-fatal, 184 of 257 = 71.6%, crowd size given for 193 fatal and 15 non-fatal, 73 missing; row for Hungary 2006-08-20 has 0 injured, raw Unknown mapped to 0 by number_conversion.csv; 13 columns."
    - "Own words: no 7-word run shared outside titles. evidence_type dataset, access open (accepted manuscript at TU/e, data CC BY 4.0): right."
librarian_fix_r6y:
  date: 2026-12-20
  agent: librarian
  answers: "Coordinator brief r6y: Yang 2024 wrongly called press-based"
  basis: "Source split read in yang-2024-crowd-disaster-database, Method, Sources paragraph (paper section 4.1, pp. 5 to 6). The claim about the public event file is unchanged."
  changes:
    - old_gist: "The only one of the three press-based lists with a public, openly licensed event file."
      new_gist: "The only one of three wholly or mainly news-based lists with a public, openly licensed event file; Yang's list is mainly news, with 47 of 293 incidents from Wikipedia and a crowd-safety website."
      location: "What it changes in the map, third sentence (body line 89 before this fix)"
  wording_check: "New text written in own words; numbers only from the Yang note's Sources paragraph."
review_r6sign3:
  date: 2026-12-20
  reviewer: skeptic
  verdict: fail
  scope: "Sign of librarian_fix_r6y (What it changes in the map, third sentence). Public-file claim checked as unchanged."
  opened:
    - "https://pure.tue.nl/ws/files/297287670/1_s2.0_S0925753523001169_main.pdf (HTTP 200, 6,159,703 bytes, 17 pages; characters counted per page, last page blank): section 2.1, article pp. 2 to 3 (PDF pp. 3 to 4), read with line breaks removed."
    - "https://api.openalex.org/works/doi:10.1016/j.ssci.2023.106174 (HTTP 200): abstract rebuilt (press and media reports, 1900 to 2019); is_retracted false."
    - "https://publikationen.bibliothek.kit.edu/1000172908/154187255 (HTTP 200, 5,574,416 bytes, 15 pages; characters counted per page, none near-empty except the blank last page): p. 5 (inclusion rule II, every incident reported by a well-known news publisher in Chinese or English; Factiva chosen as the main data source) and p. 6 (sections 4.1 and 4.2) read with line breaks removed."
    - "https://api.openalex.org/works/doi:10.1016/j.ijdrr.2024.104653 (HTTP 200): abstract rebuilt; Factiva named as the main data source, with supplemental Internet sources; is_retracted false."
  checked:
    - "What the paper says (p. 6): incidents found through Wikipedia and the crowd-safety website were filtered by the same inclusion rules, which require news reporting (rule II, p. 5); each disaster then had up to three news articles downloaded, and these articles are what was coded; 246 incidents were identified through the Factiva keyword search (47 of them solely from Chinese news) and 47 more were identified through the supplemental Internet sources; section 4.2 codes what those articles report. So the 246/47 split is about how incidents were found, not what they were coded from. All 293 are coded from news articles."
    - "Feliciani's own process (article p. 2): the starting point was existing lists of crowd accidents, a Wikipedia page among them, plus books and reviews of soccer and Indian religious events; each accident was then checked and documented from sources, more than 800 in all, many of them internet pages (article p. 3). The note's Method gives press and media reports only (abstract level) and does not record the Wikipedia starting point."
    - "Public-file claim unchanged and still true: Feliciani's Zenodo file is CC BY 4.0 (checked in review_r6sign); Yang's data are on request (Yang p. 14); the Hsieh note records no public file."
    - "7-word check of the body and the r6y block against the abstract and the PDF: two runs, both inside the quoted Zenodo dataset title; allowed."
  reasons:
    - "What it changes in the map, third sentence: '(with [[hsieh-2009-human-stampedes-epidemiology]] and [[yang-2024-crowd-disaster-database]], whose 293 incidents include 47 from Wikipedia and a crowd-safety website)'. Misattributes Yang's data source: the 47 were found through those sites and coded from news articles (Yang p. 6). It also sets Yang apart for using Wikipedia when this list itself started from a Wikipedia page (article p. 2). Fix: drop the parenthesis on Yang's 47, or say Yang found 47 incidents through Wikipedia and a crowd-safety website and coded all from news; add to Method that the list started from existing lists, a Wikipedia page among them (section 2.1, article p. 2). Coordinate with the twins listed in the Yang note's review_r6sign3."
librarian_fix_r6z:
  date: 2026-12-20
  agent: librarian
  answers: "review_r6sign3 (skeptic, fail on librarian_fix_r6y)"
  reverses: "librarian_fix_r6y said Yang's incidents include 47 from Wikipedia and a crowd-safety website. Yang found those 47 through the websites and coded them from news. The r6y block is kept above as history."
  opened:
    - "https://pure.tue.nl/ws/files/297287670/1_s2.0_S0925753523001169_main.pdf (HTTP 200, 6,159,703 bytes, 17 pages). Characters counted per page; none near-empty. Section 2.1 read with line breaks removed (PDF pp. 3 to 4, article pp. 2 to 3); searched again with spaces and hyphens removed."
    - "https://publikationen.bibliothek.kit.edu/1000172908/154187255 (HTTP 200, 5,574,416 bytes, 15 pages): Yang pp. 5 to 7; every incident coded from up to three downloaded news articles."
  changes:
    - old_gist: "Three wholly or mainly news-based lists; Yang's 293 include 47 from Wikipedia and a crowd-safety website."
      new_gist: "Three lists built from news and press reports; parenthesis on Yang's 47 dropped."
      location: "What it changes in the map, third sentence"
    - old_gist: "(none)"
      new_gist: "Method, new Starting point paragraph: the list began from existing accident lists, a Wikipedia page among them, plus topic reviews; merged, then each accident checked; many of the 800-plus sources are internet pages (section 2.1, article pp. 2 to 3)."
      location: "Method, before the Inclusion rule paragraph"
  wording_check: "Script check: no run of 7 or more tokens in the body or this block shared with the Feliciani PDF text, the Yang PDF text or the OpenAlex abstract, outside titles."
review_r6sign4:
  date: 2026-12-20
  reviewer: skeptic
  verdict: minor
  scope: "Sign of librarian_fix_r6z (Method, new Starting point paragraph; What it changes in the map, third sentence), answering review_r6sign3."
  opened:
    - "https://pure.tue.nl/ws/files/297287670/1_s2.0_S0925753523001169_main.pdf (HTTP 200, 6,159,703 bytes, 17 pages by pdfinfo; article page = PDF page minus 1). Characters counted per page; lowest are p. 1 (2,259, cover sheet), p. 9 (2,493) and p. 17 (1,222); none bears on section 2.1. Section 2.1 (PDF pp. 3 to 4) read with line breaks removed, then searched with spaces and hyphens removed; the two-column layout splits 'a Wikipedia page' across columns, so p. 3 was read by eye in reading order."
    - "https://publikationen.bibliothek.kit.edu/1000172908/154187255 (HTTP 200, 5,574,416 bytes, 15 pages by pdfinfo). Characters counted per page: 4,710; 6,718; 6,540; 6,536; 3,841; 3,979; 1,977; 3,701; 4,044; 4,158; 3,051; 5,064; 3,601; 6,108; 6,091. P. 7 (1,977 characters, mostly Fig. 3) rendered at 110 dpi and read by eye. Pp. 5 to 7 read with line breaks removed, then searched with spaces and hyphens removed."
    - "https://api.openalex.org/works/doi:10.1016/j.ijdrr.2024.104653, doi:10.1016/j.ssci.2023.106174 and doi:10.1097/dmp.0b013e3181c5b4ba (all HTTP 200): abstracts rebuilt; is_retracted false for all three."
  checked:
    - "Starting point, against section 2.1: the starting point is lists that already exist; a Wikipedia page is one, and topic lists exist (article p. 2); works reviewing soccer tragedies and accidents at religious events in India; the lists were compared to make an initial set of unique accidents (article p. 3); then each accident was looked up to test it against the inclusion criteria (article p. 3); 281 events, more than 800 sources, many of them internet pages (article p. 3). Every clause matches."
    - "'Of the three lists built from news and press reports': fits the title (an analysis of press reports) and the abstract (press and media reports); the Starting point paragraph states the Wikipedia start, so the label is not wider than the note."
    - "Parenthesis on Yang's 47 dropped, as review_r6sign3 asked. Public-file claim unchanged and true (Zenodo CC BY 4.0, checked in review_r6sign; Yang data on request, Yang p. 14)."
    - "Wording agrees with the other six r6z files."
    - "7-word check of the body and the r6z block against the Feliciani and Yang full texts and the three abstracts: two runs, both inside the quoted Zenodo dataset title; allowed."
  fixes:
    - "Locator: Starting point cited article p. 2, but the soccer and religious-event reviews and the merge into unique accidents sit on article p. 3 (PDF p. 4). Now 'article pp. 2 to 3'."
redteam_r7:
  date: '2026-12-20'
  auditor: skeptic
  part: gate 5 red-team round 7, part C
  verdict: minor
  opened:
  - 'OpenAlex re-fetched: is_retracted false. Crossref: no corrigendum. Same-author companion (doi 10.1016/j.ssci.2024.106423) and an SSRN preprint version (doi 10.2139/ssrn.4367162) seen.'
  - 'TU/e repository PDF (CC BY, version of record, 6,159,703 bytes) read: 281 events, more than 800 sources, 71.6% and footnote 2 confirmed. Table 3 (PDF p. 15) and the section on regional trends read for the bias caveats.'
  - '7-word shingle check: hits only on the quoted dataset title.'
  fixes:
  - 'Added the authors'' own language-bias caveat from Table 3 to Replication and critique: places where English is widely used, India and the UK named, may be over-represented. Linked it to the India hot-spot finding.'
second_key_r7:
  agent: librarian
  date: '2026-12-20'
  scope: 'Second key on the redteam_r7 addition (Replication and critique: the Table 3 language-bias caveat and its link to the India finding).'
  opened:
  - 'https://pure.tue.nl/ws/files/297287670/1_s2.0_S0925753523001169_main.pdf (HTTP 200, 6,159,703 bytes, 17 pages by pdfinfo): PDF p. 15 (printed article p. 14) read, Table 3, last row.'
  items:
  - 'Table 3 is on PDF p. 15, as the note says. Its last row: English was the main working language, so accidents in English-speaking areas are possibly over-reported, with India and the UK given as places where English is commonly used. Match.'
  - 'The authors'' countermeasure in the same row: searches also in Chinese and partly in other languages, plus English-language state press agencies; they judge that language should play a limited role for recent reports. The note''s limited-for-recent-reports clause matches.'
  - 'The link to the India hot-spot finding is marked as a possibility (may), which fits: the authors themselves name India in this row.'
  - 'Wording: no run of 7 or more words shared with the PDF text.'
  verdict: pass
  corrected: none
---
## Thesis
Crowd accidents are frequent worldwide and can be counted. A press-based database for 1900 to 2019 shows where, when and at what kind of gathering they happen.

## Method
The authors built a database of crowd accidents from press and media reports over 120 years. They analyse frequency over time, casualties per accident, geography and purpose of gathering.

Starting point (section 2.1, article pp. 2 to 3). The authors first gathered accident lists that already existed, a Wikipedia page among them, plus topic lists such as reviews of soccer disasters and of accidents at religious events in India. They merged these into one set of distinct accidents, then looked up details on each one to test it against the inclusion rule. Many of the more than 800 sources used are internet pages (article p. 3).

Inclusion rule (section 2.1, article p. 3). An event counts when the deaths or injuries were in the end caused by the crowd itself, whoever was to blame. Excluded: events with no link to crowd movement; events where people were hurt by weapons; events where the evidence shows every victim died from fire or smoke; and events with no deaths and fewer than ten injured. So an injury-only event is included when at least ten people were hurt. Overcrowding with a structural failure stays in. Where sources disagree the highest reported figure is used for deaths, injuries and crowd size, and injuries count whether treated in hospital or on site.

Size (same page): 281 events from 1900 to 2019, drawn from more than 800 individual sources.

Fields extracted per event (same page): deaths, injured, estimated crowd size, date, country, location as latitude and longitude, purpose of gathering, and the World Bank income level of the country.

Public dataset. The list and its sources are on Zenodo: "List of crowd accidents from 1900 to 2019", doi 10.5281/zenodo.7523480, published 11 January 2023, licence CC BY 4.0 (record at https://zenodo.org/api/records/7523480). Files: a raw CSV with numbers as worded in the sources, a numeric CSV, a short conversion table and a zip of source texts. The numeric CSV has 13 columns: Number, Full date, Day, Month, Year, Country, Latitude, Longitude, Purpose of gathering, Fatalities, Injured, Crowd size, References. It has a date but no time of day, and no income-level column.

Full text read on 2026-12-19 in the open copy at the Eindhoven repository (https://pure.tue.nl/ws/files/297287670/1_s2.0_S0925753523001169_main.pdf, 17 PDF pages; the first is a cover sheet, so article page N is PDF page N + 1). Sections 2.1 and 3.1 and footnote 2 were read closely; the appendices were not. Abstract also read on OpenAlex.

## Key findings
- Reported accidents rose across the 120 years.
- Larger crowds did not carry higher risk of death or injury per person. The data pointed the other way, without a causal claim. The measure is the fatality ratio, deaths divided by crowd size, with an injury ratio built the same way (section 3.1, article p. 5). The authors stress that only gatherings that ended in an accident are in the data, so nothing can be said about whether large events are safer.
- 71.6% of accidents had more people injured than killed (section 3.1, article p. 5). Footnote 2, attached to that sentence, says injury-only accidents were left out of this calculation. The footnote is not attached to the fatality ratio, and the text does not say how injury-only events were handled there.
- Sport events lost share over time; religious gatherings gained.
- Low- and middle-income countries are over-represented. India, and to a lesser degree West Africa, are hot spots.
- Part of the rise is better reporting. After the internet spread, the growth is no longer exponential.

Counts made for this note from the Zenodo file accident_data_numeric.csv (downloaded 2026-12-19, 27,334 bytes). They are this note's own counts, not figures printed in the paper. Method: read the file with a CSV parser, treat each row as one event, and split on the Fatalities column (0 against above 0).
- 281 rows. The Year column runs from 1902 to 2019.
- 257 rows have at least one death; 24 rows have none.
- 184 of the 257 fatal rows have Injured above Fatalities, which is 71.6% and matches the paper's figure and its footnote.
- Crowd size is above 0 in 193 of the fatal rows and 15 of the non-fatal rows. The conversion turns unknown values into 0, so 0 here means missing.
- One non-fatal row has 0 injured in the numeric file: row 139, Hungary, 20 August 2006. In the raw file its injured count is given as unknown, so it does not show a breach of the ten-injured rule.

## Replication and critique
No retraction on the record. Press reports under-count old and remote events, as the authors say. The paper describes patterns and does not test panic against density. Limits for use as a base rate: the list has a floor (a death, or ten injured), so small injury-only events are absent by design; 24 of 281 rows are non-fatal; figures are the highest reported, which pushes casualty and crowd-size numbers up; and crowd size is missing for about a quarter of rows (73 of 281 by this note's count). The authors judge the list fairly complete for events findable online with English as the main working language (section 2.1). Their own bias table (Table 3, PDF p. 15 of the TU/e copy, appendix) adds that places where English is widely used may be over-represented in the list, and names India and the UK as examples; they judge the effect limited for recent reports. This bears directly on the India hot-spot finding above: part of India's weight may come from the search language, not only from risk. A companion paper by the same authors (doi 10.1016/j.ssci.2024.106423, seen in Crossref search results only) studies the wording of news coverage. [[de-almeida-2019-human-stampedes]] reviews the causal literature.

## What it changes in the map
Supplies base rates. The link to income level and venue type fits a design and management explanation better than a crowd-psychology one, but that is inference. Of the three lists built from news and press reports (with [[hsieh-2009-human-stampedes-epidemiology]] and [[yang-2024-crowd-disaster-database]]), it is the only one with a public, openly licensed event file, so counts can be re-run. It can give deaths per accident and deaths per attendee for accidents that happened. It cannot give the chance that a gathering ends in an accident, and it has no clock times.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[crowd-safety-engineering]]`; claims: `[[crowd-crushes-come-from-density-not-panic]]`; cases: `[[astroworld-2021]]`, `[[itaewon-crush-2022]]`, `[[mina-hajj-crush-2015]]`; frontier: `[[frontier-crowd-safety-and-dynamics]]`, `[[hypothesis-warning-to-stop-interval]]`, `[[review]]`; methods: `[[fieldwork]]`, `[[forecasting]]`; other notes: `[[edelmann-2026-stadium-crushes]]`, `[[elliott-1993-football-stadia-disasters]]`, `[[haghani-2023-swiss-cheese-crowd-safety]]`, `[[hsieh-2009-human-stampedes-epidemiology]]`, `[[reasoning-2026-12]]`, `[[vanumu-2020-human-stampedes-overview]]`, `[[yang-2024-crowd-disaster-database]]`.

Crowd crushes from density. Base rates of crowd disasters. Forecasting crowd risk.
