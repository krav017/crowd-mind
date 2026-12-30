---
id: lucchini-2022-reddit-committed-minorities
type: source-note
title: "From Reddit to Wall Street: the role of committed minorities in financial collective action"
authors: ["Lucchini, Lorenzo", "Aiello, Luca Maria", "Alessandretti, Laura", "De Francisci Morales, Gianmarco", "Starnini, Michele", "Baronchelli, Andrea"]
year: 2022
venue: "Royal Society Open Science, 9(4), 211488"
doi_or_url: 10.1098/rsos.211488
verified: true
verified_via: https://api.openalex.org/works/doi:10.1098/rsos.211488
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: reddit-gamestop-shared-authors
shares_authors_with: [ashery-2025-llm-conventions, passaro-2026-network-llm-tipping, iacopini-2022-critical-mass-groups, centola-2018-tipping-points]
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-30
previous_review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Record and abstract re-fetched by the skeptic on OpenAlex; title, authors, year, venue, volume and pages match; is_retracted false; every statement and number in the note is in the abstract; wording is the note's own."
librarian_change: "2026-12-13: independence_group set to reddit-gamestop-shared-authors because of shared authors with desiderio-2025; status lowered from verified to reviewed until the skeptic re-checks the change."
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Re-check of the independence_group change. Crossref record re-opened: six authors including Aiello and Alessandretti, RSOS 9(4), 211488. Abstract re-read at OpenAlex; findings match; is_retracted false. Shared authors with desiderio-2025 confirmed; group label justified."
librarian_fix:
  - date: 2026-12-14
    reason: "Independence check against the baronchelli-naming-game group (ashery-2025-llm-conventions, iacopini-2022-critical-mass-groups, passaro-2026-network-llm-tipping). OpenAlex record re-opened on 2026-12-14: authors include Aiello and Baronchelli; is_retracted false; the abstract frames the events with prior findings on committed minorities triggering cascades."
    decision: "Different research line, so the group stays reddit-gamestop-shared-authors. This paper is an observational study of one Reddit and GameStop episode with market data; the group's papers are naming-game experiments, LLM agent populations and simulations of committed minorities. The shared authors and the shared committed-minority frame are recorded in Replication and critique so the paper is never counted as independent of those notes."
    checked:
      - "No ledger claim or model card lists this note together with any baronchelli-naming-game note in sources, supporting or opposing (grep of map/ and ledger/, 2026-12-14). Only frontier/review.md cites both, in different bullets (section 4 forum timing; section 6 bot minorities)."
    changes:
      - "Replication and critique: one sentence on shared authors with the naming-game group added."
      - "Status set to draft and reviewer_agent cleared for skeptic re-check."
    resolved: "2026-12-14, skeptic: pass after one mechanical fix; verified. OpenAlex W3182283965 re-opened (RSOS, 2022-04-01, is_retracted false): Aiello A5034406723 and Baronchelli A5068182184 are authors. The same IDs appear on ashery-2025 (OpenAlex, Flint, Aiello, Baronchelli) and passaro-2026 (OpenAlex record for arXiv 2610.31165, also re-opened at the arXiv API: Passaro, Flint, Pastor-Satorras, Baronchelli, Aiello), and Baronchelli's on iacopini-2022. The abstract does frame the episode with earlier findings that a small committed fraction can trigger cascades. Keeping reddit-gamestop-shared-authors is justified: different design and data, with the overlap stated by hand. Fixed in place: Baronchelli is also an author of centola-2018-tipping-points (same OpenAlex ID), which the sentence left out; added, and 'those three notes' became 'those four'. Grep of map/, ledger/, cases/ and frontier/ re-run: only frontier/review.md cites this note together with any of the four, in different bullets."
librarian_independence_p8:
  date: '2026-12-20'
  agent: librarian
  scope: frontmatter only; body unchanged
  set: 'shares_authors_with: [ashery-2025-llm-conventions, passaro-2026-network-llm-tipping, iacopini-2022-critical-mass-groups, centola-2018-tipping-points]'
  why: 'Luca Maria Aiello and Andrea Baronchelli are on this author list and on those of ashery-2025 and passaro-2026; Baronchelli is also on iacopini-2022 and centola-2018. HANDOFF.md W25 and W36: these pairs must not count as independent sources.'
  opened:
  - 'https://api.crossref.org/works/10.1098/rsos.211488 (200): author list read'
  - 'https://api.crossref.org/works/10.1126/sciadv.adu9368 (200): author list read'
  - 'https://export.arxiv.org/api/query?id_list=2610.31165 (200): author list read'
  - 'https://api.crossref.org/works/10.1038/s42005-022-00845-y (200): author list read'
  - 'https://api.crossref.org/works/10.1126/science.aas8827 (200): author list read'
  status_change: 'verified to draft, reviewer_agent cleared (was skeptic); the skeptic re-signs.'
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'fix-theorist-2-handoffs (Cards line)'
  opened: []
  changed:
  - 'Cards that depend on it: the files that cite the note now are named (checked by grep on 2026-12-20). No fact changed.'
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line: frontmatter and the Cards line. shares_authors_with checked today at Crossref and arXiv: Aiello and Baronchelli on doi 10.1098/rsos.211488, doi 10.1126/sciadv.adu9368 and arXiv 2610.31165; Baronchelli on doi 10.1038/s42005-022-00845-y and doi 10.1126/science.aas8827. Cards line: citing files re-listed by grep today and compared with the names given. The three cards and the case named do cite it; two frontier files also cite it and are not cards. wording_check offline: 0 prose hits, 0 quote-rule hits", verdict: pass}
librarian_twin_r7: {date: 2026-12-27, changed: "full text read (Europe PMC PMC8984357): daily counts of commitment against price, sample, definition of commitment and the authors' limits added; Thesis and first finding corrected, since the jump in commitment fell on the day of the first spike; deps line lists the citing files"}
skeptic_twin_r7: {date: 2026-12-27, checked: "Full text PMC8984357 opened: 36,128 events by 30,133 users, the tenfold rise on 14 January, the same day as the first jump in price, 11 days, the second surge, core and edge, and no hypothesis validated all match. Fixed in place: one playbook added to the dependents list. wording_check offline: 0 prose hits", verdict: minor}
redteam_fix_r2: {date: 2026-12-30, changed: "Replication and critique: the Hasso 2022 brokerage study is summarised from its abstract at IDEAS/RePEc, with its bearing on the note's reading"}
skeptic_redteam_r2: {date: 2026-12-30, checked: "IDEAS/RePEc page of Hasso 2022 opened: record of speculative and lottery-type trading, more likely to close before the peak, many retail investors short at the onset, speculation and not purely a protest; all match, and the bearing on this note is marked as a reading. The edit to skeptic_twin_r7 rewords one clause; date, figures and verdict unchanged", verdict: pass}
---
## Thesis
The authors read the GameStop squeeze of January 2021 as a cascade started by a small committed group. They say commitment on Reddit came before the surge in price. Their daily counts show less than that for the first price spike: commitment jumped on the same day (see Key findings).

## Method
Observational study joining Reddit discussion data with market data for GameStop. The authors define a measure of individual commitment in financial posts, track it over time, map the network of conversations, and follow markers of group identity in the wider community. They interpret the results with earlier work on committed minorities and behavioural cascades. Record and abstract opened via OpenAlex. The full text was read on 2026-12-27 at Europe PMC (PMC8984357). The study window is 27 November 2020 to 3 February 2021. The whole collection holds 1,132,897 posts and 29,566,180 comments by 1,364,080 authors on r/wallstreetbets since January 2016, of which 129,731 posts mention GameStop (section 4.1). A commitment event is a post tagged as a big bet, a gain or a loss, or a post with a screenshot of a holding found by an image classifier (precision 0.85, recall 0.73; section 4.2). There were 36,128 such events by 30,133 users (section 2.1).

## Key findings
- Order of commitment and price (section 2.1). A few dozen commitment posts a day appeared until the company named a new board on 11 January 2021. On 14 January, when the price first spiked (up 57%), their number rose tenfold. It then kept rising for 11 days while the price gave no return, until the next spike on 25 and 26 January (up 92% on the 26th). So commitment clearly led the second surge. For the first spike the daily data show the two on the same day, although the abstract and the discussion speak of commitment coming first.
- Attention in general did not lead. All posting on the forum and tweets about the stock followed the price with a delay; posting peaked on 28 January (section 2.1).
- The early committed users held central positions in the conversation network. In the network of 19 to 26 December most commitment came from the core; in that of 27 January to 2 February most came from the edge (section 2.2).
- The shared social identity of the broader community strengthened as the action went on. The authors treat this as a result of the action, not its cause (section 3).

## Replication and critique
No retraction (OpenAlex). This is one event studied after the fact. The authors name that as a limit, say more events are needed, and state that they do not formally validate any hypothesis (section 3). Timing order does not prove cause: rising prices and rising commitment may both follow an outside trigger, such as public short-interest data. The commitment measure is the authors' own construction from post content. Forum posts are not trades, so the study cannot say who bought. Trades themselves were studied by Hasso, Müller, Pelster and Warkulat (2022, Finance Research Letters 45, 102140, DOI 10.1016/j.frl.2021.102140; abstract read at IDEAS/RePEc on 2026-12-30, https://ideas.repec.org/a/eee/finlet/v45y2022ics154461232100221x.html; no note, not cited as support). In their brokerage data, people who traded GameStop had a record of speculative trading, lottery-type stocks included, and more often than others got out before the peak. Many retail investors were short the stock when the frenzy began. The authors read the episode as speculation by one group of retail investors, not purely as a protest. On my reading, that sits badly with an account of the squeeze as committed collective action. [[bradley-2024-wallstreetbets-research]] shows the forum's content changed after the event. [[pedersen-2022-game-on]] gives the matching theory. Authorship overlap: Aiello and Alessandretti are also authors of [[desiderio-2025-gamestop-collective-action]], so the two are not independent. This paper shares no author with [[mancini-2022-gamestop-consensus]], but the group label is shared by all three because the overlap chains through Desiderio 2025; that is the cautious choice when counting independent sources. The paper also shares Aiello and Baronchelli with [[ashery-2025-llm-conventions]] and [[passaro-2026-network-llm-tipping]], and Baronchelli with [[iacopini-2022-critical-mass-groups]] and with [[centola-2018-tipping-points]] (group centola-lab), and its abstract frames the GameStop episode with prior findings on committed minorities, the topic of that group; it is a separate observational line, so it keeps its own group, but it must never be counted as independent of those four notes on any claim or card where they appear together.

## What it changes in the map
It links meme stocks to collective-action mechanisms: a committed core, network centrality and growing identity. That makes a meme stock closer to a movement than to a classic information cascade. One case; hold loosely.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[committed-minorities]]`, `[[meme-stocks]]`, `[[status-seeking]]`; claims: `[[committed-minorities-flip-conventions]]`; cases: `[[gamestop-2021]]`; frontier: `[[frontier-retail-investors-and-social-finance]]`, `[[hypothesis-forum-fame-dilutes-signal]]`, `[[review]]`; mind: `[[explain-a-market-move]]`; other notes: `[[desiderio-2025-gamestop-collective-action]]`, `[[mancini-2022-gamestop-consensus]]`, `[[pedersen-2022-game-on]]`, `[[sec-2021-gamestop-staff-report]]`.
