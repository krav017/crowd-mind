---
id: demirel-pegg-2018-gezi-escalation
type: source-note
title: "The Gezi Park Protests and the Escalation and De-Escalation of Political Contention"
authors: ["Demirel-Pegg, Tijen"]
year: 2018
venue: "Journal of Balkan and Near Eastern Studies, 22(1), 138-155"
doi_or_url: 10.1080/19448953.2018.1506298
verified: true
verified_via: https://api.openalex.org/works/doi:10.1080/19448953.2018.1506298
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: primary-study
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-20
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "OpenAlex record and abstract re-fetched: single author, 2018, Journal of Balkan and Near Eastern Studies, open repository copy listed, not retracted. Every finding is in the abstract; no numbers claimed."
    - "The opposition-leaning label for Cumhuriyet is the librarian's caveat, not the abstract's; it is stated as a caveat. Wording is not close to the abstract."
librarian_fix_l4:
  date: 2026-12-20
  agent: librarian
  answers: "Sweep g3 finding F4-1 (work/gate5/sweep-r6-g3.md, file 4): rewrite from the author manuscript; event count, the two phases, the 211 and 75 figures with pages and the unit as printed, the single-newspaper limit, backlash under policing tools and decline under targeted arrests as the paper states them."
  opened:
    - "https://scholarworks.indianapolis.iu.edu/bitstreams/bec3376f-8d83-4174-a21b-499f6d6d9802/download (HTTP 200 on the second try; the first request hung and was stopped). Author's manuscript, 28-page PDF (the sweep report's 29 counted an empty trailing break). Text read on pp. 1 to 19 and 24 to 28 (endnotes and references); pp. 20 to 23 (Figures 1 to 4) viewed as images. Printed page numbers equal PDF page numbers."
    - "https://api.crossref.org/works/10.1080/19448953.2018.1506298 (HTTP 200): volume 22, issue 1, pages 138-155; online 2 September 2018, print 2 January 2020."
    - "https://api.openalex.org/works/doi:10.1080/19448953.2018.1506298 (HTTP 200; W2888939455, is_retracted false, cited 14 times)."
  changes:
    - "venue gains volume, issue and pages from Crossref. year stays 2018, the online date; the manuscript cover cites it as 2019."
    - "Method rewritten: 1,416 hand-coded events from one daily paper, coding fields, daily aggregation, the five state strategies as defined, descriptive analysis with no model."
    - "Key findings rewritten: the two phases, backlash under policing in weeks one to three, decline from 18 June under targeted arrests, the 211 and 75 figures and the 64% fall with page, the four dated arrest waves, the shift to standing-man protests and park forums."
    - "Replication and critique: the single-newspaper limit now states what the author did about it (endnote 48); added that arrests at protest sites count as policing, not as targeted arrests."
  not_confirmed:
    - "The version of record (Taylor & Francis) was not opened; the manuscript may differ from it."
    - "The 211 and 75 figures: the sentence on p. 14 does not name the averaging unit. The daily counts in Figure 1 (p. 20, read by eye) top out near 75 events a day, so the figures are not daily means; a per-week reading fits but is my inference."
    - "Figure values were read by eye only, at low resolution; no number in this note is taken from a figure."
  wording_check: "Script check against the extracted manuscript text: no run of 7 or more words shared outside the title, tactic names and proper names. No quote."
review_r6sign:
  date: 2026-12-20
  agent: skeptic
  verdict: pass
  opened:
    - "https://scholarworks.indianapolis.iu.edu/bitstreams/bec3376f-8d83-4174-a21b-499f6d6d9802/download (500 'service unavailable' twice, then 200; 28-page author manuscript; pp. 1, 6, 7 and 10 to 18 read in full, pp. 20 to 23 captions, endnote 48 on p. 27)"
    - "https://api.crossref.org/works/10.1080/19448953.2018.1506298 (200)"
    - "https://api.openalex.org/works/doi:10.1080/19448953.2018.1506298 (200; W2888939455)"
  checked:
    - "Record: Crossref gives volume 22, issue 1, pages 138-155, online 2 September 2018, print 2 January 2020; OpenAlex single author, is_retracted false, cited 14 times, repository copy listed. The manuscript cover cites the paper as 2019 and gives the same DOI."
    - "Method: Cumhuriyet, violent and nonviolent events and government responses, coding fields, 1,416 events, two typologies, daily aggregation (pp. 11 to 12); five strategies with the policing and targeted-arrest definitions, including on-site arrests under policing and dismissals under targeted arrests (pp. 6 to 7); figure titles on pp. 20 to 23 match the four plots named. Descriptive only, no model."
    - "Key findings: 10 weeks, 79 cities, 2.5 to 3.5 million, 7 deaths, 8,000 injuries, about 5,000 arrests (p. 10); tear gas, water cannon, pepper spray, plastic bullets; little or no counter-mobilisation, crackdown or concession (p. 12); phase one co-movement and backlash (pp. 12 to 13, 15); from 18 June, 211 average over weeks one to three, 75 in week four, 64%, unit not named (p. 14); arrest waves 18 June, 5 July, 8 to 15 July with 48 Taksim Solidarity members, 22 July with 20 in Ankara, lawyers and medics, 81 journalists (p. 14); no escalation from policing after the switch (p. 15); standing man and park forums, 18 to 25 June (pp. 16 to 17); organisational weakness (pp. 13, 17 to 18). All match."
    - "Replication and critique: endnote 48 (p. 27) says under-reporting is not a serious problem and secondary sources were used to check reporting; no inter-coder or reliability figure in the text (search for reliab, intercoder, kappa). Park clearance is mentioned on p. 16."
    - "Own words: no 7-word run shared with the manuscript text (script); one 6-token run is a number string. No quote. evidence_type primary-study, access open (repository copy), independence_group empty: right."
  fixes: []
---
## Thesis
A protest campaign rises and falls through the exchange of moves between protesters and government. The timing and type of tactics on each side set the path. At Gezi, harsh crowd policing in the first weeks fed the protests, and a later switch to arresting organisers away from the protest sites went with their decline.

## Method
Source: the author's manuscript in the Indiana University repository, read in full; page numbers are the manuscript's.
- Data (pp. 11 to 12): an original event set coded by hand from the Turkish national daily Cumhuriyet. It covers protest events, violent and nonviolent, and government responses. Each event was coded for date, actor, place, target, crowd size, injuries and deaths. In total 1,416 events, coded against two existing event typologies and summed by day.
- Five state strategies are defined (pp. 6 to 7): concessions, counter-mobilisation, policing, targeted arrests and crackdowns. Policing means repression at the protest as it happens, including tear gas, rubber bullets, water cannon, curfews, and arrests or beatings on site. Targeted arrests mean raids on activists' homes and workplaces away from protest sites, plus dismissals of public employees.
- Analysis (pp. 12 to 18): daily counts plotted for protest and repression together (Figure 1, p. 20), for repression split by strategy (Figure 2, p. 21), for protest tactics (Figure 3, p. 22), and for new tactics against arrests (Figure 4, p. 23), read alongside a narrative from secondary sources. There is no statistical model and no comparison case.

## Key findings
- Scale (p. 10), citing other sources: ten weeks of protest in 79 cities, with between 2.5 and 3.5 million taking part; 7 deaths, 8,000 injuries and roughly 5,000 arrests reported by the end.
- Policing tools (p. 12): the government relied mainly on policing and targeted arrests. Its crowd tools were chiefly tear gas, water cannon, pepper spray and plastic bullets. There was little or no counter-mobilisation, crackdown or concession.
- Phase one, weeks one to three (pp. 12 to 13, 15): protest and repression counts moved together, with protest counts higher. The author reads policing in this phase as producing a backlash: images of police violence spread and more people joined.
- Phase two, from 18 June 2013 (pp. 13 to 14): the government added targeted arrests to policing. Protest counts fell and did not recover. Protest events averaged 211 over weeks one to three and fell to 75 in week four, a drop the author puts at 64%; later weeks declined further (p. 14). The unit of that average is not stated in the sentence.
- Arrest waves (p. 14): 18 June (Istanbul and Ankara), 5 July, the week of 8 to 15 July (including 48 members of the Taksim Solidarity coalition), and 22 July (20 arrests in Ankara). Lawyers and medics of activists were also targeted; 81 journalists were fired or pushed out.
- After the switch, policing at protest sites no longer went with escalation, though force stayed heavy (p. 15).
- Protesters turned to quieter tactics, mainly "standing man" protests and evening park forums. These rose from 18 to 25 June and then faded (pp. 16 to 17; Figure 4).
- The author also credits weak organisation among protesters for the decline, alongside the arrests (pp. 13, 17 to 18).

## Replication and critique
- No retraction (OpenAlex W2888939455, re-opened 2026-12-20).
- One newspaper. Cumhuriyet is an opposition-leaning daily, so coverage may be selective. The author argues under-reporting was not a serious problem given national attention, and says secondary sources were used to check reporting (endnote 48, p. 27); no inter-coder figures are given.
- Descriptive only: the link between arrests and decline is read from the timing of curves and the narrative. The decline also follows the forced clearing of the park, which the paper mentions (p. 16), and runs alongside the organisational weakness the author describes, so the design cannot separate these causes.
- The split by tool matters for readers: on-site arrests count as policing (phase one, backlash), while targeted arrests are raids away from protests (phase two, decline). A claim that "arrests" reduced protest at Gezi refers only to the second kind.
- The interactive account sits between two simpler stories: that repression alone ended the protests, and that the movement collapsed from its own lack of structure, as argued in [[tufekci-2017-twitter-tear-gas]].
- The official chronology and casualty figures are in [[echr-2019-kavala-v-turkey]].

## What it changes in the map
- Repression is not one variable. In one daily event series, crowd policing went with more protest and off-site arrests of organisers went with less.
- Escalation is a two-player process. To forecast a campaign, track each side's last move and likely reply, not only the size of the crowd.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[elaborated-social-identity-model]]`, `[[networked-protest]]`, `[[riot-escalation]]`; claims: `[[indiscriminate-policing-escalates-crowd-conflict]]`; cases: `[[gezi-park-2013]]`; frontier: `[[frontier-crowd-safety-and-dynamics]]`, `[[frontier-movements-and-mobilization]]`, `[[hypothesis-police-force-next-week-turnout]]`, `[[review]]`.

Repression and backfire; protest cycles; demobilisation; event-data methods.
