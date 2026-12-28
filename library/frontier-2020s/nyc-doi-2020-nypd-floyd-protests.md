---
id: nyc-doi-2020-nypd-floyd-protests
type: source-note
title: "Investigation into NYPD Response to the George Floyd Protests"
authors: ["New York City Department of Investigation"]
year: 2020
venue: "New York City Department of Investigation report, December 2020"
doi_or_url: https://www.nyc.gov/assets/doi/reports/pdf/2020/DOIRpt.NYPD%20Reponse.%20GeorgeFloyd%20Protests.12.18.2020.pdf
verified: true
verified_via: https://www.nyc.gov/assets/doi/reports/pdf/2020/DOIRpt.NYPD%20Reponse.%20GeorgeFloyd%20Protests.12.18.2020.pdf
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: report
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "PDF re-fetched from nyc.gov (115 pages): 31 May directive, Executive Order 58, 28 May to 20 June scope, the five findings, Mott Haven and the missing Corporation Counsel analysis all found in the executive summary"
    - "added 'often': the report says tactics often failed to tell lawful protesters from unlawful actors, not always"
redteam_fix_r1: {date: 2026-12-26, changed: "Thesis now carries the report's balancing statement that most officers acted appropriately; the map section says tactics made confrontations worse and no longer says they were a cause of disorder; report PDF re-opened today; dependents line regenerated."}
redteam_refix_r1: {date: 2026-12-27, changed: "Map section and Key findings: the report's finding that the size and look of the force provoked more violence (printed p. 40) added, with its account of assaults and looting (p. 39); the bare line that the police did not cause the disorder replaced by what the report says about start and growth; pages read are listed"}
skeptic_redteam_refix_r1: {date: 2026-12-27, checked: "Whole diff against 81371a7. nyc.gov answered 403 to this check today, so the PDF was not re-opened; the text read was the repo tool's saved copy, fetched from the same address with status 200 on 2026-12-20 (115 pages, 5 of them without readable text: PDF pages 28, 31, 33, 92, 93). Printed pp. 30 and 34 to 41 read; pp. 30, 39 and 40 say what the note says. Looting is put down on p. 39 to opportunists with no clear tie to the protests, as the librarian wrote. Keyword search repeated on the readable pages: no statement that police began the disorder. One fix in place: the hedged line on p. 36, that tactics may have provoked confrontations, is now named beside that absence line. No run of 7 words.", verdict: minor}
---
## Thesis
New York's 2020 protests were largely peaceful and most police officers acted appropriately, the report says, yet the department's strategy, tactics and shows of force made confrontations worse (Executive Summary; report PDF re-opened 2026-12-26). The department had no strategy built for mass protest against policing itself and fell back on disorder-control tactics.

## Method
Official inquiry ordered by the Mayor on 31 May 2020 and later set out in Executive Order 58. It covers protests in New York City from 28 May to 20 June 2020. It examines planning, tactics, intelligence use, training and community relations, not individual misconduct cases. The 115-page PDF was opened on nyc.gov; findings below come from its executive summary unless a page is given. Printed pages 30 and 34 to 41 were also read on 2026-12-27.

## Key findings
- Police leaders said the size, number and intensity of protests surprised them. Early deployments were too small.
- Encirclement ("kettling"), mass arrests, batons and pepper spray were often applied without separating lawful protesters from lawbreakers.
- Shows of force raised tension instead of lowering it. The body of the report goes further: the size and look of the force made the response intimidating, added to tension with the crowds and set off more violence (p. 40).
- Officers were assaulted and some were badly hurt, police property was damaged and shops were looted. The report puts the looting down to opportunists who had no clear link with the protests, and says the groups that led the protests did not seem to be behind any violence (p. 39).
- The curfew was enforced unevenly.
- At Mott Haven, mass arrests for curfew breach, with no evidence of actual violence, were disproportionate.
- Most officers sent to the protests lacked recent protest training.
- Arrest and injury counts were not read on the pages opened: not verified.

## Replication and critique
An executive-branch body reviewing another city agency: independent of the police, not of the city. One city only. It leaves out the Corporation Counsel's separate analysis that the same order required. Its account of escalation fits the national pattern of intervention in [[kishi-2020-acled-summer-demonstrations]].

## What it changes in the map
It documents, from inside government, that police tactics made confrontations worse and raised tension, and were not only a response to disorder. It separates how violence grew from how it began. On growth it is direct: the department's own errors probably raised tension (p. 30), and the force on show set off further violence (p. 40). On the beginning it does not blame the police: a keyword search of the full text on 2026-12-27 (cause, start, escalate, provoke) found no statement that police began the disorder. The nearest line is hedged: the tactics may have provoked confrontations without need (p. 36). That supports interaction models of crowd conflict over "violent crowd" accounts.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[riot-escalation]]`; claims: `[[indiscriminate-policing-escalates-crowd-conflict]]`; cases: `[[black-lives-matter-2020]]`; frontier: `[[frontier-crowd-safety-and-dynamics]]`, `[[frontier-movements-and-mobilization]]`, `[[hypothesis-police-force-next-week-turnout]]`, `[[review]]`.
