---
id: goetzmann-2015-bubble-investing
type: source-note
title: "Bubble Investing: Learning from History"
authors: ["Goetzmann, William N."]
year: 2015
venue: "NBER Working Paper 21693"
doi_or_url: 10.3386/w21693
verified: true
verified_via: https://api.openalex.org/works/doi:10.3386/w21693
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: primary-study
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched at OpenAlex (and EconPapers or the author copy where OpenAlex has no abstract); metadata, numbers and wording compared with the opened abstract"
    - "reworded phrases that ran close to the abstract; meaning unchanged"
    - "about 10% confirmed in the OpenAlex abstract"
    - "added to Replication and critique: Goetzmann, Manninen and Tyler 2026 follow-up (abstract opened)"
librarian_twin_r2: {date: 2026-12-27, changed: "Replication and critique: the 2026 working paper by the same first author now gets both halves of its abstract, opened today at OpenAlex and NBER (greenwood-2019 findings repeated out of sample; booms not a reliable predictor of crashes); deps line lists citing files"}
skeptic_twin_r2: {date: 2026-12-27, checked: "git diff HEAD read, each changed sentence against the OpenAlex abstract of 10.3386/w34903 opened today: 1792 to 2024, bubbles extremely rare, the 2019 industry findings replicated out of sample on 1871 to 1938 data, booms not a reliable predictor of crashes; the abstract does not say which findings or reconcile the two. Same first author (Crossref). The NBER page returned 403 to this check; nothing rests on it alone. No published version in the record's relations. Deps line matches a grep.", verdict: pass}
o3_p8: {date: 2026-12-27, added: [goetzmann-2026-bubbles-booms-crashes], changed: "Replication and critique: the 2026 working paper by the same first author is now a link to its own note, which names the pages that opened; the inline record and address are gone; both halves of the abstract kept; added from the note the two levels of data, the definition of a bubble, the volatility finding, that no number was read and that the two notes are one unit"}
skeptic_o3_p8: {date: 2026-12-27, checked: "git diff HEAD read; each sentence of the changed bullet against the goetzmann-2026 note and the abstract of 10.3386/w34903 opened today at api.openalex.org/works/doi:10.3386/w34903 (report, 2026, three authors, is_retracted false, 0 citing works) and the record at api.crossref.org/works/10.3386/w34903 (report, NBER, issued 2026-02, relation empty; title search gives only the NBER report and the SSRN copy): United States, 1792 to 2024, whole market and industry portfolios, the definition of a bubble, extremely rare, booms no reliable predictor of crashes, higher volatility both ways, 2019 industry findings repeated on 1871 to 1938 data, which findings not stated. The word again checked against this paper's own abstract at api.openalex.org/works/doi:10.3386/w21693 (bubbles extremely rare; crash chance after a boom only slightly higher; about 10%). One unit agrees with shares_authors_with on the 2026 note. Impact bullet L49 cured. The no-reconciling-paper line holds: the 2026 abstract does not reconcile the two. Shared word runs with the 2026 abstract: longest 6 words. wording_check --offline --cross: 0 hits. Advisory, not changed: the Method line that a journal version was not looked up; a Crossref title search today shows only the NBER report and an SSRN copy. The Cards that depend on it list lacks collective-euphoria (cited at HEAD); navigation, reported to the orchestrator.", verdict: pass}
---
## Thesis
Bubbles look common because we remember the booms that ended badly. Count all booms, and most did not crash. A boom raises crash risk only slightly.

## Method
The author uses a broad panel of world equity markets from the start of the 20th century. He counts large, sudden rises in market value, then counts how often a crash followed. He compares the chance of a crash after a boom with the chance of a crash at any time. Record note: this is the working paper. A journal version may exist; it was not looked up. Only the abstract was read.

## Key findings
- A boom raises the chance of a crash only a little above the chance in any period.
- After a market doubled in value, the chance that it gave back its gains was about 10%.
- Bubbles are rare, so the historical sample for inference is small.
- Looking only at crashes that followed a large rise makes bad outcomes look typical.

## Replication and critique
- No retraction (OpenAlex record).
- It supports the caution in [[fama-2014-two-pillars]] with data from many countries.
- [[greenwood-2019-bubbles-for-fama]] finds a substantially higher crash probability after sharp industry run-ups. The gap may come from the unit of analysis, the size of rise required and the definition of a crash. No paper that reconciles the two was opened.
- It also bears on the case histories in [[aliber-2023-manias-panics-crashes]] and [[mackay-1841-delusions]], which sample on the crashes.
- Skeptic addition: the author returns to the question with two co-authors in [[goetzmann-2026-bubbles-booms-crashes]], a working paper whose note was written from the abstract only. It counts booms, crashes and bubbles in United States shares from 1792 to 2024, for the whole market and for industry portfolios. A bubble there needs two things: a large boom, and then a crash that takes back what the boom added. Bubbles so defined are again extremely rare, and booms do not reliably predict crashes. What a boom does predict is higher volatility afterwards: large rises and large falls both become more likely. The same abstract also says that they repeated the industry findings of [[greenwood-2019-bubbles-for-fama]] out of sample, on data from 1871 to 1938. It does not say which findings, or how that sits with the statement on crashes, so it does not close the gap described above. No count or probability was read. Same first author, so it is not independent of this note: the two count as one unit.

## What it changes in the map
It supplies the base rate that case-based bubble lore lacks. A boom alone is weak evidence of a coming crash. Any bubble call should state the base rate first.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[collective-euphoria]]`, `[[crypto-cycles]]`, `[[minsky-kindleberger-anatomy]]`; claims: `[[bubbles-are-identifiable-in-advance]]`; cases: `[[wall-street-crash-1929]]`; mind: `[[07-failure-modes]]`, `[[detect-a-late-stage-mania]]`; applications: `[[crowd-patterns-in-markets]]`; synthesis: `[[unified-model]]`; other notes: `[[aliber-2023-manias-panics-crashes]]`, `[[fama-2014-two-pillars]]`, `[[goetzmann-2026-bubbles-booms-crashes]]`, `[[greenwood-2019-bubbles-for-fama]]`, `[[mackay-1841-delusions]]`.
