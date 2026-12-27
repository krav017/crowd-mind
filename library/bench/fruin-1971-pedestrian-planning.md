---
id: fruin-1971-pedestrian-planning
type: source-note
title: "Pedestrian Planning and Design"
authors: ["Fruin, John J."]
year: 1971
venue: "Metropolitan Association of Urban Designers and Environmental Planners, New York"
doi_or_url: https://openlibrary.org/books/OL5706190M
verified: true
verified_via: https://openlibrary.org/books/OL5706190M.json
verified_on: 2026-12-13
unverified_reason:
access: book
tier: bench
evidence_type: book
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched by the skeptic; metadata, numbers and wording compared with the opened record (Open Library edition OL5706190M: 206 pages, LCCN 70159312, bibliography pages 199 to 203)"
    - "catalogue record only: the note supports the book's existence and subject, no threshold or level-of-service figure"
redteam_fix_r1: {date: 2026-12-26, changed: "Method: the thesis is no longer called doctoral (the catalogue record does not say so); Key findings: the standard-reference sentence marked not verified; deps line lists citing files"}
skeptic_redteam_fix_r1: {date: 2026-12-27, checked: "git diff 81371a7 read line by line. Open Library record OL5706190M opened today (HTTP 200): the notes field says the book is based on the author's thesis and does not say doctoral; 206 pages, bibliography pp. 199-203, both subject headings: as stated. The not-verified line is true as scoped: the OpenAlex abstracts of Seyfried 2005, Chattaraj 2009 and Vanumu 2017, opened today, do not name the book, and the two linked notes do not say those papers cite it. For the librarian, a source that can settle the line: the open copy of Chattaraj 2009 (arXiv 0903.0149, p. 2) calls this an often cited book, and Seyfried 2005 (arXiv physics/0506170) lists it as reference 5. Deps line checked by grep.", verdict: pass}
---
## Thesis
Walking space can be engineered like road space. Measure how many people pass a point, how fast they walk and how much room each has, then size walkways, stairs and queues to match. This is the founding handbook of pedestrian capacity design. The thesis line is the librarian's summary of the book's catalogued subject; the text itself was not opened.

## Method
Book of 206 pages with a bibliography on pages 199 to 203. The catalogue record says it grew out of the author's thesis at the Polytechnic Institute of Brooklyn, titled "Designing for pedestrians". Library of Congress subject headings: pedestrians, and pedestrian facilities design. Only the Open Library and Library of Congress catalogue data were read.

## Key findings
- Not verified from the text. No density thresholds, flow rates or level-of-service bands are given here, because none were read on an opened page.
- Whether later papers treat the book as a standard reference for the speed and density relation is not verified: no opened abstract records one of them citing it, and the notes [[seyfried-2005-fundamental-diagram]] and [[chattaraj-2009-fundamental-diagram-cultures]] link to this note without saying that those papers do. [[seyfried-2005-fundamental-diagram]] compares its own experiment with literature data in general.

## Replication and critique
No retraction applies to a 1971 book. Its design values are challenged by later measurement. [[chattaraj-2009-fundamental-diagram-cultures]] reports that textbook specifications and experimental measurements of the speed and density relation differ significantly, and that culture changes the curve. A 2017 review (Vanumu, Rao and Tiwari, DOI 10.1007/s12544-017-0264-6, abstract read on OpenAlex) surveys the many diagrams that followed and lists open gaps.

## What it changes in the map
It marks the start of crowd safety as an engineering field: capacity is a number that can be planned. Any threshold attributed to Fruin must be checked against a copy of the book before it enters a card.

## Cards that depend on it
As of 2026-12-26 these files cite the note: card [[crowd-density-and-flow]]; methods guide [[fieldwork]].
