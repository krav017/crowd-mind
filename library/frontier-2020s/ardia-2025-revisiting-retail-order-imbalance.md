---
id: ardia-2025-revisiting-retail-order-imbalance
type: source-note
title: "Revisiting Boehmer et al. (2021): recent period, alternative method, different conclusions"
authors: ["Ardia, David", "Aymard, Clément", "Cenesizoglu, Tolga"]
year: 2025
venue: "Financial Markets and Portfolio Management, 40(2), 273-306"
doi_or_url: 10.1007/s11408-025-00487-4
verified: true
verified_via: https://api.crossref.org/works/10.1007/s11408-025-00487-4
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: replication
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-26
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Crossref record re-opened (FMPM 40(2), 273-306, three authors, online 18 September 2025, print June 2026). arXiv abstract page 2403.17095 re-opened (submitted 25 March 2024, links SSRN 10.2139/ssrn.4703056): weaker predictive power in 2016-2021, no large-cap weekly prediction, long-short no longer profitable, QMP agrees in 2010-2015 and disagrees after. All match. evidence_type replication fits."
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'absence-triage-T1 X0230, second fix (L-B); fix-theorist-1-handoffs, For the librarian'
  opened:
  - 'https://api.semanticscholar.org/graph/v1/paper/DOI:10.1007/s11408-025-00487-4?fields=title,abstract (200): Ardia and colleagues, published abstract read. link.springer.com returned a bot-check page (200, 3,038 bytes) and was not read.'
  changed:
  - 'Key findings: the direction of the 2016-2021 disagreement is now stated from the published abstract (the quote-midpoint method is the more supportive one), and the bid-ask spread explanation is added.'
  - 'Method: the page that served the published abstract is recorded.'
  - 'Cards that depend on it: now names the two cards that cite the note.'
  - 'Key findings, first bullet: reworded to remove a 7-word run shared with the published abstract; no fact changed.'
  followup_2026_12_26:
    agent: librarian
    triage: 'work/resign-a-b-fails.md, For the librarian (published abstract bears on the three causes); phase 8 step 2, R1 follow-up item 5'
    opened:
    - 'https://api.semanticscholar.org/graph/v1/paper/DOI:10.1007/s11408-025-00487-4?fields=title,abstract (200), fetched 2026-12-26: published abstract read.'
    changed:
    - 'Replication and critique, last bullet: two sentences added. The published abstract traces most of the gap between the signing methods to bid-ask spreads, which bears on the first of the three causes; it is silent on the other two.'
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; wording_check offline before and after the fix: 0 prose hits, 0 quote-rule hits. Published abstract re-fetched today at the Semantic Scholar record named in Method, and the arXiv abstract at export.arxiv.org/abs/2403.17095: weaker signal in 2016-2021; quote-midpoint method leaves the 2010-2015 conclusions materially unchanged and gives stronger support for the original results in 2016-2021; gap between methods largely driven by bid-ask spreads, wider in the later period. Cards line: retail-herding and noise-traders cite the note (grep today). Minor, fixed in place: in Replication and critique, 'The abstract does not separate these' now reads 'The arXiv abstract does not separate these', because the note now reads two abstracts and the sentence was written about the arXiv one. Narrowing only; no fact added.", verdict: minor}
skeptic_resign_followup_p8: {date: 2026-12-26, agent: skeptic, checked: "git diff 385627e read line by line: two sentences added to the last bullet of Replication and critique; nothing else in the body changed. Published abstract fetched by the skeptic today at the Semantic Scholar record named in Method (200) and read in full. Its last sentence puts most of the gap between the two methods down to bid-ask spreads, and says the gap grows in 2016-2021, a period of wider average spreads. The first new sentence matches: most of the gap between the two signing methods traced to spreads, wider in the later period (the Key findings bullet carries 'on average'). 'That points at the measure' is the librarian's inference, worded as one; it fits the abstract's other statement that in 2016-2021 the quote-midpoint method backs the original results more strongly than the original algorithm does. 'It says nothing on the other two' holds: the abstract has no word on markets adapting or on retail order routing. OpenAlex record for the DOI opened today: three authors, volume 40, issue 2, pages 273-306, not retracted, no abstract held there. No run of six or more words shared with the published abstract (own n-gram check); wording_check offline: 0 prose hits, 0 quote-rule hits. Frontmatter parses; required fields kept.", verdict: pass}
---
## Thesis
The finding that retail order imbalance predicts next-week stock returns is fragile. It weakens in a later sample and depends on how retail trades are identified and signed.

## Method
A re-examination of [[boehmer-2021-tracking-retail]]. First, the authors rerun the original 2010-2015 analysis on 2016-2021 data. Second, they replace the original rule for flagging and signing retail trades with the quote-midpoint method and compare conclusions in both periods.

Sources opened: Crossref record above (title, three authors, volume 40, issue 2, pages 273-306; online 18 September 2025, print issue June 2026). Abstract read on the arXiv page of the preprint, https://arxiv.org/abs/2403.17095 (version 1, 25 March 2024; the arXiv page links SSRN doi 10.2139/ssrn.4703056). The arXiv API returned a rate-limit error; the abstract page itself loaded. The abstract of the published article was read on 2026-12-20 through the Semantic Scholar record (https://api.semanticscholar.org/graph/v1/paper/DOI:10.1007/s11408-025-00487-4?fields=title,abstract); the Springer page returned a bot check to scripts here. Full text not read.

## Key findings
From the arXiv abstract and, where marked, the published abstract:
- In 2016-2021 retail order imbalance predicts returns much less well than in 2010-2015.
- Past imbalance no longer predicts weekly returns of large-cap stocks.
- A long-short strategy sorted on past imbalance is no longer profitable in the later period.
- With the quote-midpoint method, the conclusions for 2010-2015 do not change materially. In 2016-2021 the two methods disagree, and the quote-midpoint method is the one that backs the original results more strongly (published abstract).
- The authors trace most of the gap between the methods to bid-ask spreads, which were wider on average in the later period (published abstract).
- Effect sizes and sample counts: not verified.

## Replication and critique
- This note is itself a replication and critique. No retraction; no citing works in OpenAlex as of 2026-12-13. No reply from the original authors was found.
- It agrees with the measurement concern in the Boehmer note: Barber and colleagues 2024 (Journal of Finance, doi 10.1111/jofi.13334, abstract recorded in [[boehmer-2021-tracking-retail]]) found the original flagging rule misses or mis-signs many known retail trades.
- A weaker signal after 2016 could come from the measure failing, from markets adapting, or from a change in retail order routing. The arXiv abstract does not separate these. The published abstract bears on the first: it traces most of the gap between the two signing methods to bid-ask spreads, which were wider in the later period, and that points at the measure. It says nothing on the other two.

## What it changes in the map
Any card that uses retail order imbalance as a measure of what the retail crowd is doing should state the sample period and the signing method, and treat post-2016 results as uncertain. Describes evidence; not advice.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[attention-driven-trading]]`, `[[noise-traders]]`, `[[retail-herding]]`, `[[trading-apps]]`; claims: `[[retail-attention-herds-predict-poor-returns]]`; frontier: `[[frontier-retail-investors-and-social-finance]]`, `[[review]]`; mind: `[[explain-a-market-move]]`; applications: `[[crowd-patterns-in-markets]]`; other notes: `[[boehmer-2021-tracking-retail]]`.

[[retail-herding]] and [[noise-traders]] cite it as of 2026-12-20. Measuring retail order flow.
