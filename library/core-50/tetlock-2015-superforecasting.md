---
id: tetlock-2015-superforecasting
type: source-note
title: "Superforecasting: The Art and Science of Prediction"
authors: ["Tetlock, Philip E.", "Gardner, Dan"]
year: 2015
venue: "Crown (Penguin Random House)"
doi_or_url: https://openlibrary.org/works/OL18233878W
verified: true
verified_via: https://openlibrary.org/search.json?q=superforecasting+tetlock&limit=3&fields=key,title,subtitle,author_name,first_publish_year,publisher,isbn
verified_on: 2026-12-13
unverified_reason:
access: book
tier: E
evidence_type: book
independence_group: tetlock-forecasting
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-20
review:
  verdict: pass
  date: 2026-12-13
  signoff:
    - verdict: pass
      date: 2026-12-13
      scope: "library sign-off, phase 5"
      checks:
        - "Edit checked: independence_group tetlock-forecasting. Open Library search re-fetched: Tetlock and Gardner, first published 2015, work OL18233878W. Shared author with the tournament papers confirmed."
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the abstract of another library source; no fact changed"}
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'absence-triage-T1 X0082, X0225 (L-B); Appendix A'
  opened:
  - 'https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A%2210.1016%2Fj.ejor.2020.06.042%22&format=json&resultType=core (200): Katsagounos and colleagues, abstract read; 314 experts, 9 months.'
  - 'https://api.openalex.org/works/doi:10.1177/09567976241266481 (200): Hauenstein and colleagues, abstract read.'
  - 'library notes katsagounos-2021-superforecasting-reality-check (training result, full-text reading recorded there), mandel-2014-strategic-intelligence-forecasts (1,514 forecasts), mellers-2014-forecasting-tournament and mellers-2015-superforecasters (DOIs match).'
  - 'https://api.openalex.org/works/doi:10.1073/pnas.1406138111 (200): Mandel and Barnes, abstract read; 1,514 forecasts.'
  changed:
  - 'Replication and critique: the sentence that no outside replication or critique had been opened is replaced by three linked notes (a conceptual replication, an item response reanalysis, an archival study of analysts), with the limit that none is a direct replication.'
  - 'Method: the two tournament papers named by DOI are now links to their notes.'
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. Links that replace name-and-DOI citations: each target note exists, is verified: true and carries the same DOI; the kept sentence agrees with that note. New sentences checked against the notes katsagounos-2021 (314 experts, 9 months, section 4.3 reading of the training arms), hauenstein-2024 (abstract re-fetched at OpenAlex, doi 10.1177/09567976241266481: first 2 years, effects eliminated, reduced or reversed; four authors, none from the original project) and mandel-2014 (1,514 forecasts). Fixed in place: the word later was cut from Three later papers, because the 2014 archival study predates this 2015 book.", verdict: minor}
---
## Thesis
Most people, experts included, forecast poorly. A small set of ordinary volunteers forecast world events with consistent accuracy, and their habits can be described and partly taught. Good forecasting is a skill built on method, not on status or secret data.

## Method
A trade book reporting the Good Judgment Project, one research group's entry in forecasting tournaments that the US intelligence community sponsored. Volunteers gave probability estimates on geopolitical questions and were scored against outcomes. The book description was read at https://openlibrary.org/works/OL18233878W.json. The underlying peer-reviewed reports were checked through OpenAlex: [[mellers-2014-forecasting-tournament]] and [[mellers-2015-superforecasters]].

## Key findings
- Habits the book links to accuracy, per its publisher description: gather evidence from many sources, think in probabilities, work in teams, keep score, admit error and update.
- In the tournament papers, probability training, teaming and tracking each improved both calibration and resolution.
- Tracking meant placing the top 2% of year-one forecasters into elite teams.
- These top performers kept their accuracy for two further years, against the expected regression toward the mean.
- The 2015 paper attributes their performance to cognitive ability and style, task skills, motivation and an enriched environment.

## Replication and critique
No retraction was flagged in the OpenAlex records for the two tournament papers. The main limit is independence: the book and the supporting papers come from the same research group and the same tournament, so they count as one source for grading. The 2014 paper describes five university groups competing, but the superforecaster results come from one of them. The scored questions were geopolitical events; transfer to long horizons, rare events or markets is not shown on the pages opened. The publisher description also says the volunteers beat prediction markets and intelligence analysts with classified access; that is marketing copy, was not traced to a peer-reviewed page here, and must not be cited as a finding. An OpenAlex search by the reviewer on 2026-12-13 for critiques and replications returned only further papers from the same project. That search result is out of date. Three papers by outside authors are in the library. [[katsagounos-2021-superforecasting-reality-check]] is a conceptual replication with a small pool of 314 experts and a 9-month stage for picking out top forecasters; it again found a small top group. Its abstract counts its training arm as preliminary support for training, but that note's full-text reading (section 4.3) found the same number of superforecasters in each arm and no significant gap in top forecasters. [[hauenstein-2024-teams-training]] reanalysed the tournament's first 2 years with an item response model: once extraneous variables were controlled, the teaming and training effects shrank, vanished or in some cases reversed. [[mandel-2014-strategic-intelligence-forecasts]] is an independent archival study of 1,514 forecasts by intelligence analysts; it bears on expert accuracy in general, not on the tournament. No direct replication of the tournament itself is in the library, and any claim resting on this source alone is contested at best.

## What it changes in the map
It sets the working standard for the repository's own forecasts: dated, probabilistic, scored. It also suggests that selected forecasters working in teams can outperform unselected ones; a direct comparison with a simple average of a large crowd was not read on an opened page.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[forecasting-and-calibration]]`; claims: `[[forecasting-skill-is-real-and-trainable]]`; other notes: `[[mellers-2015-superforecasters]]`, `[[tetlock-2005-expert-political-judgment]]`.

Planned cards on calibration, base rates and reference classes, forecast aggregation, team forecasting and expert overconfidence. Contrast with [[surowiecki-2004-wisdom-of-crowds]].
