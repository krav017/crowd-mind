---
id: kishi-2020-acled-summer-demonstrations
type: source-note
title: "Demonstrations and Political Violence in America: New Data for Summer 2020"
authors: ["Kishi, Roudabeh", "Jones, Sam"]
year: 2020
venue: "Armed Conflict Location and Event Data Project (ACLED), US Crisis Monitor report"
doi_or_url: https://acleddata.com/report/demonstrations-and-political-violence-america-new-data-summer-2020
verified: true
verified_via: https://acleddata.com/report/demonstrations-and-political-violence-america-new-data-summer-2020
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: report
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-20
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "page re-fetched at acleddata.com: authors, 3 September 2020 date, the Princeton partnership and every figure found (25 May, 26 May to 22 August, over 7,750, more than 2,440, 50 states and DC, more than 93%, fewer than 220, more than 10,600, about 5%, more than 9% against 3%, over 360, 43)"
    - "reworded one sentence: the note said the 93% share agrees with Pressman 2022, but the Pressman abstract gives no share; it agrees in direction only"
librarian_fix_l4:
  date: 2026-12-20
  agent: librarian
  answers: "Sweep g3 finding F4-2 (work/gate5/sweep-r6-g3.md, file 4): add the 54%, 5% and 65-event force figures and the Oregon and Portland figures as printed, with locations."
  opened:
    - "https://acleddata.com/2020/09/03/demonstrations-political-violence-in-america-new-data-for-summer-2020/ (HTTP 200 after redirect to the URL below)."
    - "https://acleddata.com/report/demonstrations-and-political-violence-america-new-data-summer-2020 (HTTP 200). Read in full: byline and date (3 September 2020, Roudabeh Kishi and Sam Jones), the editor's note dating first publication to September 2020, all sections, and footnotes 1 to 10. HTML page with no page numbers; locations are section headings and footnote numbers."
  changes:
    - "doi_or_url and verified_via now give the URL the old address redirects to."
    - "Key findings: added the intervention counts for July 2019 and July 2020, the force share among interventions, the force share by movement, the July force counts, and the Oregon and Portland before-and-after shares, each with its section."
    - "Replication and critique: added footnote 7's definition of a violent demonstration, which counts events where police may have started the violence, and the limits of the Portland comparison."
  not_confirmed:
    - "The graphs on the page were not read; the page notes its visuals were updated after publication. All figures here are from the text."
    - "The underlying US Crisis Monitor event files were not opened."
  wording_check: "Script check against the extracted page text: no run of 7 or more words shared outside names and titles. No quote."
review_r6sign:
  date: 2026-12-20
  agent: skeptic
  verdict: minor
  opened:
    - "https://acleddata.com/2020/09/03/demonstrations-political-violence-in-america-new-data-for-summer-2020/ (200 after redirect to https://acleddata.com/report/demonstrations-and-political-violence-america-new-data-summer-2020; read in full with footnotes 1 to 11)"
  checked:
    - "Record: byline Roudabeh Kishi and Sam Jones, 3 September 2020, editor's note on first publication in September 2020; the ACLED and Bridging Divides Initiative at Princeton partnership is on the page. doi_or_url and verified_via give the address the old URL redirects to."
    - "Key findings: 25 May; over 7,750 movement events, more than 2,440 places, 50 states and DC; more than 93%; fewer than 220 locations; over 10,600 events and about 5% (Nationwide Demonstrations box); more than 9% against 3%; under 2% (fewer than 30) in July 2019 against 9% (over 170) in July 2020; over 54% where engaged, with tear gas, rubber bullets, pepper spray and batons as examples; over 5% against under 1%; 3 and at least 65 (A Violent Government Response); about 8% before July and nearly 28% after, under 24% and 40% in Portland, over 83% non-violent, under 17% to over 42%, 53% to nearly 62% (Portland, Oregon); over 360 and 43 (counter-protest section). All match."
    - "Footnote 7 definition (including events possibly started by police), footnote 8 data window (24 May to 22 August 2020) and the updated-visuals note match."
    - "Own words: 7-word matches are section headings only (script). No quote. evidence_type report, access open, independence_group empty: right."
  fixes:
    - "Key findings, Scale and violence locator: the 10,600 and about 5% figures sit in the boxed item 'Nationwide Demonstrations' inside the first section, not in the two sections the heading named. Added the box to the locator."
redteam_r7:
  date: '2026-12-20'
  auditor: skeptic
  part: gate 5 red-team round 7, part C
  verdict: minor
  opened:
  - ACLED report page re-fetched (HTTP 200) and every figure in Key findings found in its text.
  - 'Citing files read: the BLM case, the frontier theme, frontier/review.md and the police-force hypothesis. Each uses the figures as the report gives them.'
  - 'The editor''s note links a later companion report; opened at acleddata.com (HTTP 200): Kishi, Stall, Wolfson and Jones, 25 May 2021, with figures in its introduction and Key Findings.'
  - '7-word shingle check: hits on section headings and report titles only.'
  fixes:
  - Added a Replication and critique bullet recording the 25 May 2021 companion report (more than 11,000 events, nearly 3,000 locations, about 94% peaceful, force in 52% of interventions against 26%). Marked as not a library note and not support; each figure must be cited to its own report.
second_key_r7:
  agent: librarian
  date: '2026-12-20'
  scope: 'Second key on the redteam_r7 addition (Replication and critique, last bullet: the 25 May 2021 companion report).'
  opened:
  - 'https://acleddata.com/report/year-racial-justice-protests-key-trends-demonstrations-supporting-blm-movement (HTTP 200, 203,797 bytes): text extracted and read.'
  items:
  - 'Title, date and authors: A Year of Racial Justice Protests: Key Trends in Demonstrations Supporting the BLM Movement; 25 May 2021; Roudabeh Kishi, Hampton Stall, Aaron Wolfson, Sam Jones. Match.'
  - 'More than 11,000 BLM-linked demonstrations in nearly 3,000 distinct locations: in the Executive Summary and the introduction. Match.'
  - 'About 94% peaceful (6% with reported violence or destruction): Key Findings and the section on demonstrations and disinformation. Match.'
  - 'Force in 52% of interventions on pro-BLM events against 26% for all other demonstrations: Key Findings and the government-response section. Match.'
  - 'Data updated from the start of 2020: introduction; footnote 1 gives the window as January 2020 through April 2021. The bullet''s caution that windows differ from the 2020 report is right.'
  - 'Marked as not a library note and not support: right. Wording: no run of 7 or more words shared with the 2021 page text outside an organization name in Method (not part of the addition).'
  verdict: pass
  corrected: none
---
## Thesis
The Black Lives Matter demonstrations of summer 2020 were very large, spread across the whole country, and mostly free of violence by demonstrators. The public picture of widespread rioting did not match the event data. When authorities did step in, they used force in most cases, and in Portland the arrival of federal agents went with more force and a larger share of violent events.

## Method
Event dataset built by ACLED with the Bridging Divides Initiative at Princeton. Coders log each demonstration from media and partner reports. The report, dated 3 September 2020 and now served at a new address on acleddata.com, was read in full on 2026-12-20. All figures below are from its text. Locations are section headings, since the page has no page numbers. Data run from 24 May to 22 August 2020 (footnote 8).

## Key findings
Scale and violence (sections "Black Lives Matter: Racism and Police Violence", with its box "Nationwide Demonstrations", and "An Overwhelmingly Peaceful Movement"):
- George Floyd was killed in Minneapolis on 25 May 2020.
- From 26 May to 22 August, ACLED logged over 7,750 demonstrations tied to the movement, in more than 2,440 places, across all 50 states and Washington, DC.
- In more than 93% of these, demonstrators did no violence or property destruction. Violent events were confined to fewer than 220 locations.
- Across all demonstrations from 24 May to 22 August (over 10,600), about 5% involved demonstrator violence.

Government response (section "A Violent Government Response"):
- Authorities intervened in more than 9% of movement events, against 3% of other demonstrations.
- Across all demonstrations, intervention rose from under 2% in July 2019 (fewer than 30 events) to 9% in July 2020 (over 170 events).
- Where authorities engaged, they used force in over 54% of events; the report's examples are less-lethal rounds, chemical agents and baton strikes.
- Over 5% of movement events met force, against under 1% of other demonstrations.
- Force was used in 3 recorded demonstrations in July 2019 and in at least 65 in July 2020.

Portland and Oregon (section "Militarized Federal Reaction", subsection "Portland, Oregon"):
- Before federal teams deployed at the start of July, about 8% of Oregon demonstrations met intervention and force was rare. From July, nearly 28% met intervention and force.
- In Portland, under 24% of demonstrations met force before July and 40% after.
- Before deployment over 83% of Oregon demonstrations were non-violent. After it, the violent share rose from under 17% to over 42%. In Portland the violent share went from 53% of events to nearly 62%.
- The authors read this as the federal response making unrest worse.

Counter-protests (section "A Rising Number of Counter-Protests Turning Violent"):
- Over 360 counter-protests were logged; 43 turned violent.

## Replication and critique
- Not peer reviewed. Coding depends on press reports, and "violent" is a per-event label that ignores scale: one severe riot counts the same as one scuffle. So 93% peaceful events can coexist with heavy damage in a few cities.
- Footnote 7 defines a violent demonstration broadly: besides clashes and property damage it covers looting, barricades and burning tyres, and it includes events where police or others may have started the violence. So a rise in the violent share after more police force partly measures the force itself. The Oregon and Portland comparison is a before-and-after on shares, in one state, with no comparison area; the counts behind the shares are not given.
- An independent project, [[pressman-2022-protests-under-trump]], reports the same direction for 2017 to 2021 (most protests without arrests or injuries); its abstract gives no percentage to compare.
- The page notes that its visuals were updated after first publication.
- Later companion report, found by the skeptic on 2026-12-20 through the link in this page's editor's note: Kishi, Stall, Wolfson and Jones, "A Year of Racial Justice Protests: Key Trends in Demonstrations Supporting the BLM Movement", ACLED, 25 May 2021 (opened at https://acleddata.com/report/year-racial-justice-protests-key-trends-demonstrations-supporting-blm-movement, HTTP 200). It uses data the authors say were updated from the start of 2020. Its introduction and Key Findings put the movement at more than 11,000 demonstrations in nearly 3,000 locations, about 94% of them peaceful, and say authorities used force in 52% of the pro-BLM events where they intervened, against 26% for other demonstrations. Same direction as this report; the counts and windows differ, so cite each figure to its own report. Not a library note; recorded here, not cited as support.

## What it changes in the map
- It is the numeric base for the autopsy and the main source contesting the "summer of riots" account.
- It shows police intervention, and force, aimed at this movement more often than at others.
- It gives the size of the pool of force events: over 5% of more than 7,750 movement events met force. That bounds any design that needs many separate force events.
- Portland is a descriptive case of force and violent share rising together after a federal deployment. It is not a test of which came first.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[riot-escalation]]`; claims: `[[indiscriminate-policing-escalates-crowd-conflict]]`; cases: `[[black-lives-matter-2020]]`; frontier: `[[frontier-crowd-safety-and-dynamics]]`, `[[frontier-movements-and-mobilization]]`, `[[hypothesis-police-force-next-week-turnout]]`, `[[hypothesis-protest-news-not-calls]]`, `[[review]]`; other notes: `[[nyc-doi-2020-nypd-floyd-protests]]`, `[[pressman-2022-protests-under-trump]]`.

Protest diffusion; media distortion of crowd violence; police escalation; the black-lives-matter-2020 case autopsy.
