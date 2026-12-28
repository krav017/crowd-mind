---
id: yang-2024-crowd-disaster-database
type: source-note
title: "Characteristics of crowd disaster: Database construction and pattern identification"
authors: ["Yang, Xiangmin", "Liu, Yuelin", "Majumdar, Arnab", "Grass, Emilia", "Ochieng, Washington"]
year: 2024
venue: "International Journal of Disaster Risk Reduction, 111, 104653"
doi_or_url: 10.1016/j.ijdrr.2024.104653
verified: true
verified_via: https://api.openalex.org/works/doi:10.1016/j.ijdrr.2024.104653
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
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Record and abstract re-fetched on OpenAlex: title, authors, year, volume and pages match; no retraction flag. 293 disasters, 1989 to 2021 and nine clusters are in the abstract."
    - "Frontiers in Public Health doi 10.3389/fpubh.2025.1555735 opened on OpenAlex: 209 cases, clustering by organisational pattern."
    - "OpenAlex citing-works search for comment, reply, replication, critique, correction and retraction run on 2026-12-13. Nothing found."
librarian_wording_r6b:
  date: 2026-12-19
  agent: librarian
  check: "Each pair rewords one sentence that shared a run of 7 or more tokens with the OpenAlex abstract. No number, name, scope or meaning was changed. Abstract re-fetched from OpenAlex on 2026-12-19 and the run check re-run."
  changed:
    - before: "(old wording removed 2026-12-20; see git history)"
      after: "- 293 crowd disasters, dated 1989 to 2021."
librarian_fix_r6s:
  date: 2026-12-19
  agent: librarian
  answers: "work/gate5/sweep-r6-g2.md, finding 2.1 (note written from the abstract; the full text holds the definition, the coded fields and the reliability figures)"
  opened:
    - "https://publikationen.bibliothek.kit.edu/1000172908/154187255 (HTTP 200, 5,574,416 bytes, 15 pages): open repository copy of the published article. All pages have extractable text; sections 4, 5 and 6, Tables 3 and 4 and the data-availability statement read."
  changes:
    - "Method: definition of crowd disaster and the three inclusion rules, the source split (246 and 47), the six coded characteristics with their subcategories, what the time field is, and the absence of an attendance field."
    - "Key findings: cluster sizes, data-quality scores, coder agreement, the 21% identification rate for time, casualty shares, the cluster with the highest non-fatal share, data availability. The bullet about what the abstract omits is removed."
    - "Replication and critique: affiliations corrected (one author is at Karlsruhe); the sentence that the full text should be read is replaced by what it holds."
    - "What it changes in the map: three limits for use as a base-rate source."
  note_arithmetic: "The sum of cluster sizes (293) and the figure of about 30 re-coded incidents (15 per coder, two coders) are this note's own."
  not_confirmed:
    - "Appendix A (codebook) and the supplementary file at the article DOI were not opened; the exact definition of the casualty field is therefore unconfirmed."
    - "The completeness score is read as 99% from section 6.1.2; the event list itself was not available to check any count."
  sweep_figures: "All figures the sweep gives for this paper were found at the stated sections."
  wording_check: "No run of 7 or more tokens shared with the PDF text or the abstract (script check on the body and on this block)."
review_r6sign:
  date: 2026-12-20
  verdict: minor
  opened:
    - "https://publikationen.bibliothek.kit.edu/1000172908/154187255 (HTTP 200, 5,574,416 bytes, 15 pages)"
    - "https://api.openalex.org/works/doi:10.1016/j.ijdrr.2024.104653 (HTTP 200): IJDRR 111, 104653, not retracted"
  checked:
    - "Checked at location: definition and inclusion rules I to III (p. 5); 246, 47 and 47 sources and at most three news articles (p. 6); category lists, 17 subcategories, Time meaning ingress or egress with long waiting, casualty bands 0, 1 to 10, 11 to 50, over 50 (pp. 6 to 8); 1,758 fields, 112 other, 94.90%, completeness 99% (p. 9); Table 3 (p. 10); Table 4 cluster sizes 25, 24, 24, 24, 50, 43, 25, 19, 59; sections 6.2.1 to 6.2.6 figures 7%, 70.83%, 21%, 70%, 80%, 73.68%, 14%, 58.13%, 50%; data on request (p. 14)."
    - "Fixed in place 1 (wrong definition): Key findings said consistency was the share of fields not coded other. Section 5.1.1 (p. 8) weights other fields at 0.2; the plain share would be 1,646 of 1,758, about 93.6%. Sentence now gives the 112 other fields and points to the formula. Arithmetic check: (0.2 x 112 + 1,646) / 1,758 = 94.9%."
    - "Fixed in place 2 (locator): the re-coding procedure is in section 5.1.3, p. 9, not section 6.1.3, p. 10; locator now names both. About 10% of the database cut to about 10% in the paper's words, since the paper does not say 10% of what; drawn at random added from p. 9."
    - "Fixed in place 3 (narrowing): Each field can also take other, no or unknown now reads Fields can also take; the paper adds No to causal-factor fields and Unknown to scenario fields only (p. 6)."
    - "Own words: no 7-word run shared outside the title, venue and a quoted before-string. evidence_type dataset (database paper), access open via the KIT repository: right."
    - "Not opened: the codebook in Appendix A beyond the pages cited."
librarian_fix_r6y:
  date: 2026-12-20
  agent: librarian
  answers: "Coordinator brief r6y: Yang 2024 wrongly called press-based"
  basis: "The note's own Method, Sources paragraph (section 4.1, pp. 5 to 6), which the skeptic checked at p. 6 on 2026-12-20, gives the 246 and 47 split; the old label contradicted it."
  changes:
    - old_gist: "Third independent press-based database, after Hsieh 2009 and Feliciani 2023."
      new_gist: "Third independent database resting mainly on news; 246 of 293 incidents from the Factiva search, 47 from Wikipedia and a crowd-safety website."
      location: "What it changes in the map, first sentence (body line 103 before this fix)"
  wording_check: "New text written in own words; numbers only from the Yang note's Sources paragraph."
review_r6sign3:
  date: 2026-12-20
  reviewer: skeptic
  verdict: fail
  scope: "Sign of librarian_fix_r6y (What it changes in the map, first sentences)."
  opened:
    - "https://publikationen.bibliothek.kit.edu/1000172908/154187255 (HTTP 200, 5,574,416 bytes, 15 pages; characters counted per page, none near-empty except the blank last page): p. 5 (inclusion rule II, every incident reported by a well-known news publisher in Chinese or English; Factiva chosen as the main data source) and p. 6 (sections 4.1 and 4.2) read with line breaks removed."
    - "https://api.openalex.org/works/doi:10.1016/j.ijdrr.2024.104653 (HTTP 200): abstract rebuilt; Factiva named as the main data source, with supplemental Internet sources; is_retracted false."
  checked:
    - "What the paper says (p. 6): incidents found through Wikipedia and the crowd-safety website were filtered by the same inclusion rules, which require news reporting (rule II, p. 5); each disaster then had up to three news articles downloaded, and these articles are what was coded; 246 incidents were identified through the Factiva keyword search (47 of them solely from Chinese news) and 47 more were identified through the supplemental Internet sources; section 4.2 codes what those articles report. So the 246/47 split is about how incidents were found, not what they were coded from. All 293 are coded from news articles."
    - "7-word check of the body and the r6y block against the abstract and the full PDF text: no shared run."
  reasons:
    - "What it changes in the map, first two sentences: 'It is not wholly news-based: 246 of its 293 incidents came from the Factiva news search, and the other 47 from Wikipedia and a crowd-safety website (section 4.1, pp. 5 to 6).' False at the cited location. P. 6 says the 47 were identified through the supplemental sources, and every incident was then coded from up to three news articles; rule II (p. 5) requires news reporting. The old label, press-based, was right about the coded data. Fix: say the database is built from news articles; 246 incidents were found by the Factiva search and 47 through Wikipedia and a crowd-safety website, all of them coded from news (pp. 5 to 6). Drop 'It is not wholly news-based' and 'resting mainly on news'."
    - "Method, Sources paragraph: 'the other 47 came from the supplementary sources' reads as data source. Paper verb is identified. Fix: 'were found through'."
    - "The brief r6y premise (Yang wrongly called press-based) does not hold at pp. 5 to 6. Coordinate one wording with the twins: hsieh-2009 What it changes in the map, feliciani-2023 What it changes in the map, frontier/hypothesis-warning-to-stop-interval.md (What is already tested, Yang bullet; Why the claim is still open; Current grade), frontier/frontier-crowd-safety-and-dynamics.md (Shown 4), methods/forecasting.md (section 2, crowd-accident bullet), methods/fieldwork.md (section 6, database paragraph), ledger/claims/crowd-crushes-come-from-density-not-panic.md (the after-string of its Yang edit)."
librarian_fix_r6z:
  date: 2026-12-20
  agent: librarian
  answers: "review_r6sign3 (skeptic, fail on librarian_fix_r6y)"
  reverses: "librarian_fix_r6y misread the 246 and 47 split as a split in data source. It is a split in how incidents were found. The r6y block is kept above as history."
  opened:
    - "https://publikationen.bibliothek.kit.edu/1000172908/154187255 (HTTP 200, 5,574,416 bytes, 15 pages). Characters counted per page; no page near-empty; p. 7 (1,977 characters, mostly a figure) rendered and read by eye. Pp. 5 to 7 read with line breaks removed; searched again with spaces and hyphens removed."
  reading: "Section 4.1 (p. 5) names Factiva as the main source and sets rule II: a well-known news publisher reported the incident in Chinese or English. P. 6: Wikipedia and a crowd-safety website were supplementary; incidents from all sources were filtered by the same rules; up to three news articles per disaster were downloaded as the data source; 246 incidents were identified through Factiva and 47 through the supplementary sources. Section 4.2 (p. 6) codes the content of the news articles. Fig. 3 (p. 7) runs from both search routes to downloading articles and coding them. So all 293 are coded from news."
  changes:
    - old_gist: "Third database resting mainly on news; not wholly news-based; 246 came from Factiva and 47 from Wikipedia and a crowd-safety website."
      new_gist: "Third database built from news; all 293 coded from news articles; 246 found by Factiva and 47 found through Wikipedia and a crowd-safety website, each still needing well-known news coverage (pp. 5 to 6)."
      location: "What it changes in the map, first sentences"
    - old_gist: "246 came from the Factiva search; the other 47 came from the supplementary sources."
      new_gist: "246 were found by the Factiva search; the other 47 were found through the supplementary sources; all passed the same rules and were coded from up to three news articles (p. 6; Fig. 3, p. 7)."
      location: "Method, Sources paragraph"
  wording_check: "Script check: no run of 7 or more tokens in the body or this block shared with the PDF text or the OpenAlex abstract, outside the title and venue."
review_r6sign4:
  date: 2026-12-20
  reviewer: skeptic
  verdict: minor
  scope: "Sign of librarian_fix_r6z (Method, Sources paragraph; What it changes in the map, first sentences), answering review_r6sign3."
  opened:
    - "https://publikationen.bibliothek.kit.edu/1000172908/154187255 (HTTP 200, 5,574,416 bytes, 15 pages by pdfinfo). Characters counted per page: 4,710; 6,718; 6,540; 6,536; 3,841; 3,979; 1,977; 3,701; 4,044; 4,158; 3,051; 5,064; 3,601; 6,108; 6,091. P. 7 (1,977 characters, mostly Fig. 3) rendered at 110 dpi and read by eye. Pp. 5 to 7 read with line breaks removed, then searched with spaces and hyphens removed."
    - "https://api.openalex.org/works/doi:10.1016/j.ijdrr.2024.104653, doi:10.1016/j.ssci.2023.106174 and doi:10.1097/dmp.0b013e3181c5b4ba (all HTTP 200): abstracts rebuilt; is_retracted false for all three."
  checked:
    - "Rule II, p. 5: a well-known news publisher reported the incident in Chinese or English. Factiva named the main data source, p. 5. P. 6: Wikipedia and the 'working with crowds' site are the two supplemental sources; incidents from all sources filtered by the same rules; at most three news articles per disaster downloaded, depending on availability, as the data source; 293 collected; 246 identified through Factiva, 47 of those solely from Chinese news; 47 more identified through the supplemental sources. Section 4.2, p. 6: the content of the news articles is what was coded. Fig. 3, p. 7, read by eye: both search routes feed the list, then article download, then coding of the articles. Every number and verb in the two changed places matches."
    - "Third database built from news, after Hsieh and Feliciani: matches the Hsieh abstract (news reports, LexisNexis then English-language news agencies) and the Feliciani title and abstract (press and media reports)."
    - "Wording agrees with the other six r6z files: all three databases built from news or press reports; Yang found 246 by Factiva and 47 through Wikipedia and a crowd-safety website, and coded every incident from news articles."
    - "7-word check of the body and the r6z block against the full Yang and Feliciani PDF text and the three abstracts: no shared run."
  fixes:
    - "Locator typo: 'Sources (sections 4.1, ...)' now 'Sources (section 4.1, ...)'."
    - "Narrowed: 'No official inquiry reports were used.' The paper does not say this in those words; p. 5 calls an official report the ideal source and says news articles were used in its place. Sentence now says that, located at p. 5."
    - "Locator: What it changes in the map cited section 4.1 only for a sentence that also rests on coding (section 4.2) and the flowchart; now 'sections 4.1 and 4.2, pp. 5 to 6; Fig. 3, p. 7'."
  not_checked: "Appendix A codebook and the supplementary file, as the note already says."
second_key_r6:
  agent: librarian
  date: 2026-12-20
  opened: "https://publikationen.bibliothek.kit.edu/1000172908/154187255 (HTTP 200, 5,574,416 bytes), p. 5 extracted, section 4.1 read."
  checked: "P. 5: the published official report with its video footage is named the ideal primary source; because organisations' data are hard to get, news articles and online sources are commonly used instead, so Factiva was chosen. The new sentence matches."
  fairness: "Fair. It drops the video footage and the access reason, but neither changes the meaning; the old 'No official inquiry reports were used' was not stated on p. 5."
  wording: "Own words; no run of 7 or more words shared with p. 5."
  verdict: "Agree with the skeptic's edit; no change; status stays verified."
redteam_r7:
  verdict: pass
  date: '2026-12-20'
  reviewer: skeptic
  opened:
  - 'https://api.openalex.org/works/doi:10.1016/j.ijdrr.2024.104653 (200): five authors, IJDRR 111, 104653, 2024, is_retracted false, 14 citing works; abstract rebuilt.'
  - 'https://api.crossref.org/works/10.1016/j.ijdrr.2024.104653 (200): no update-to or relation; updates filter empty.'
  - https://publikationen.bibliothek.kit.edu/1000172908/154187255 (200, 5,574,416 bytes, 15 pages; characters per page 1,196 to 6,325, p. 7 the lowest, mostly Fig. 3); text searched with line breaks removed.
  - 'Titles of the 13 works citing it on OpenAlex: two stampede risk models, no reply, comment or correction.'
  checked:
  - 'At location in the PDF: 293 collected, 246 through Factiva with 47 solely from Chinese news, 47 more through supplemental Internet sources, at most three news articles per disaster as the data source (p. 6); 1,758 fields, 112 other, 94.90%, completeness 99% (section 6.1); Cohen kappa re-coding of about 10%; 21% for time, 70%, 80%, 73.68% (6.2.5); below 10 casualties for most, 14% over 50, 58.13% in cluster 6 with fire deaths (6.2.6); 70.83% schools in cluster 4, 7% school overall; cluster 4 non-fatal 50% with the body-mass conjecture; panic only in the literature review; data on request. No attendance or crowd-size field found by search.'
  - 'Citing files agree with the note on how the database was built: hsieh-2009, feliciani-2023, hypothesis-warning-to-stop-interval, frontier-crowd-safety-and-dynamics Shown 4, methods/forecasting.md, methods/fieldwork.md, review.md line 680.'
  - No 7-word run shared with the abstract or the PDF text.
  fixes: None.
---
## Thesis
Crowd disasters fall into a small number of recurring types, each a combination of setting and crowd-movement features. Knowing the type tells an organiser which causes to target.

## Method
The authors built a database with written inclusion rules and a codebook, drawing on earlier reviews and on their own study of the Shanghai crush of 2014. A data-quality procedure was applied. K-Modes cluster analysis grouped the events.

Definition (section 4.1, p. 5). A crowd disaster is an incident where people are hurt or killed because of the high density of the people around them. Injury-only events are therefore inside the definition. Three inclusion rules follow: the incident happened between 1 January 1989 and 31 December 2021; a well-known news publisher reported it in Chinese or English; and people were injured or died from crowd force.

Sources (section 4.1, pp. 5 to 6). A keyword search of the Factiva news archive in English and Chinese, then Wikipedia and a crowd-safety website as supplements. Of the 293 incidents, 246 were found by the Factiva search, 47 of those only in Chinese-language news; the other 47 were found through the supplementary sources. However it was found, each incident had to pass the same three rules, and up to three news articles per incident were then downloaded and coded (p. 6; flowchart in Fig. 3, p. 7). The authors call an official report the ideal source but used news articles in its place (p. 5).

Coding (section 4.2, pp. 6 to 8). Six characteristics per incident:
- Social scenario: seven types (sports event, performance, religion, jostle, organised event, nightclub, school).
- Physical environment: four types (stadium, building, open area, restricted area).
- Information: six types, each a reason for people to want to move faster, such as fire, imminent danger, an unexpected incident or a scarce desirable.
- Physical space: three types (staircase and escalators, entrance and exit, bridge and tunnel), each split by low or high desired velocity and by flow direction, 17 subcategories in all.
- Time: two values, ingress and egress, both standing for long waiting. This field does not record a clock time, a date or a duration.
- Casualty: four levels (0; 1 to 10; 11 to 50; over 50).
Fields can also take "other", "no" or "unknown". There is no field for attendance or crowd size (searched the PDF for: attendance, crowd size).

Full text read on 2026-12-19 in the open copy at the KIT repository (https://publikationen.bibliothek.kit.edu/1000172908/154187255, 15 pages, page numbers here are PDF pages). The codebook (Appendix A, supplementary file) was not opened. Abstract also read on OpenAlex.

## Key findings
- 293 crowd disasters, dated 1989 to 2021.
- Nine clusters, each treated as a distinct type of disaster. Cluster sizes (Table 4, p. 10): cluster 1 has 25 incidents, clusters 2, 3 and 4 have 24 each, cluster 5 has 50, cluster 6 has 43, cluster 7 has 25, cluster 8 has 19 and cluster 9 has 59. They add up to 293 (this note's sum).
- Data quality (section 6.1, pp. 9 to 10). 1,758 data fields were tested. 112 fields were coded "other". Consistency is 94.90%, by a formula that gives "other" fields a weight of 0.2 (formula in section 5.1.1, p. 8). Completeness is given as 99%.
- Coder agreement (sections 5.1.3 and 6.1.3, Table 3; pp. 9 to 10). Each of two coders re-coded 15 incidents drawn at random from the other's set, about 10% in the paper's words. Agreement was 100% on social scenario and on casualty. Physical environment: 96.67%, kappa 0.951. Information: 90%, kappa 0.876. Physical space: 80%, kappa 0.758. Time: 96.67%, kappa 0.870.
- What Time codes and how often it was found (section 6.2.5, p. 12). Time means whether people had been waiting long at ingress or egress. It was identified in only 21% of the database. Ingress marks 70% of cluster 1 and 80% of cluster 7; egress marks 73.68% of cluster 8.
- Casualties (section 6.2.6, p. 12). Most disasters fall below 10 casualties. 14% exceed 50 deaths. In cluster 6, 58.13% exceed 50, and the authors note that many of those victims died from fire, which the news sources do not let them separate.
- The type with the highest non-fatal share is cluster 4, at 50% (section 6.2.6). Cluster 4 is the school type: schools are 70.83% of it (section 6.2.1, p. 10), and its typical physical space is a staircase or escalator at high desired velocity (section 6.2.3, p. 11). The authors suggest, without data, that children's lower body mass explains the lower death rate.
- School is the least common scenario overall, 7% of the database; religion is the most common, then performance (section 6.2.1).
- Section 6.2.6 speaks of the casualty levels as deaths and calls level 0 non-fatal. The codebook that defines the field was not opened, so whether the field counts deaths only is not confirmed here.
- Data availability (p. 14): the data are offered on request; a supplementary file sits at the article DOI. Neither was obtained. No public event list was found in the paper.

## Replication and critique
No retraction on the record. Four of the five authors are at Imperial College London and one is at the Karlsruhe Institute of Technology (p. 1), outside the groups already cited. This is the nearest match found to the systematic coding of many disasters that the grading note asks for. It does not close the gap, for reasons now checked in the full text: the source is news, at most three articles per event, not primary records; the output is a typology, not a rating of density against behaviour; no ranking of causes is reported; and density is built into the definition, so the database cannot test whether density caused harm. The word panic appears only in the literature review, where the authors say media use it for the high-desired-velocity case; it is not a coded field. The time field was identifiable in about one event in five. Coder agreement was checked on about 30 incidents, and it was lowest (80%) for physical space. A 2025 study in Frontiers in Public Health coded 209 overcrowding cases by organisational pattern (doi 10.3389/fpubh.2025.1555735, abstract read on OpenAlex); it also clusters and does not rank causes.

## What it changes in the map
Third independent database built from news, after [[hsieh-2009-human-stampedes-epidemiology]] and [[feliciani-2023-crowd-accident-trends]]. All 293 incidents were coded from news articles. The Factiva search found 246 of them and Wikipedia and a crowd-safety website found the other 47, but every one still needed coverage by a well-known news outlet (sections 4.1 and 4.2, pp. 5 to 6; Fig. 3, p. 7). Shows the field is converging on systematic coding. No pooled test of panic against density yet. Unlike the Feliciani list it admits injury-only events with no lower bound on injuries, and it has a casualty level of zero deaths. It has no crowd-size field and no clock times, so it cannot give a fatality rate per attendee or a warning interval. The event list is not public.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): claims: `[[crowd-crushes-come-from-density-not-panic]]`; cases: `[[itaewon-crush-2022]]`; frontier: `[[frontier-crowd-safety-and-dynamics]]`, `[[hypothesis-warning-to-stop-interval]]`, `[[review]]`; methods: `[[fieldwork]]`, `[[forecasting]]`; other notes: `[[feliciani-2023-crowd-accident-trends]]`, `[[hsieh-2009-human-stampedes-epidemiology]]`.

Crowd crushes from density. Base rates of crowd disasters. Forecasting crowd risk.
