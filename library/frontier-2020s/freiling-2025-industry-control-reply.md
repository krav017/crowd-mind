---
id: freiling-2025-industry-control-reply
type: source-note
title: "Reply to González-Bailón and Lazer: Industry control and conflicts of interest in social media research"
authors: ["Freiling, Isabelle", "Scheufele, Dietram A."]
year: 2025
venue: "Proceedings of the National Academy of Sciences, 122(47), e2522924122"
doi_or_url: 10.1073/pnas.2522924122
verified: true
verified_via: https://api.openalex.org/works/doi:10.1073/pnas.2522924122
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: critique
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
redteam_round5:
  date: 2026-12-14
  verdict: pass
  auditor: skeptic
  checked:
    - "Gate 5 red-team round 5, part B (seed 20261221), from scratch. Crossref (https://api.crossref.org/works/10.1073/pnas.2522924122): title, two authors, PNAS 122(47), e2522924122, 2025-11-17, no update-to or updated-by; relation has-preprint 10.31235/osf.io/j74k3_v2 (a preprint, not a later revision). OpenAlex (verified_via): type letter, is_retracted false, 1 citing work (a 2026 Annals of the ICA essay, not a reply)."
    - "Letter text served by OpenAlex re-read: every Thesis and Key findings line matches (Meta's internal classifiers for political views and misinformation; no outside inspection, so review and replication suffer; break-glass measures during fieldwork; not referenced in the Science or Nature papers; the team's response concedes results might have differed). Crossref reference list: ref 8 is the Bagchi eLetter, so 'originates with bagchi-2024' holds; ref 9 is the team's eLetter response; the letter answered is Gonzalez-Bailon and Lazer, PNAS 122, e2522011122, whose Crossref record was opened (no abstract). evidence_type critique is right."
    - "No 7-word run shared with the letter text. Citing files checked: cases/digital/meta-election-studies-2020, frontier-misinformation-and-correction, frontier-feeds-and-polarization, frontier/review.md, bagchi-2024 and thorp-2024 notes; all match. Observation, not a defect: the letter's quoted phrase on the live algorithm giving less polarizing news is attributed to its ref 7, which is Thorp's Science editorial (10.1126/science.adt2983, the thorp-2024 note's DOI); that note says the passage read does not name the eLetter, which stays true."
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "Record re-fetched at Crossref and OpenAlex: PNAS 122(47), e2522924122, 2025-11-17, two authors, type letter, not retracted. Each Key findings line is in the text served by OpenAlex."
    - "One-sided by the note's own statement. The opposing letter and the team's response are still unread."
librarian_twin_r7: {date: 2026-12-27, changed: "Key findings: the line that no project paper mentioned the emergency measures is limited to papers out before the letter, since a project paper of 2026 mentions them (its full text opened); deps line lists the citing files"}
skeptic_twin_r7: {date: 2026-12-27, checked: "Abstract page opened and the 2026 paper read (PMC13418747): it mentions the temporary changes, so the limit to papers out before the letter is right. That the 2023 papers are silent is the letter speaking; they were not searched for this. wording_check offline: 0 prose hits", verdict: pass}
---
## Thesis
The Meta 2020 election papers depended on the company for how key variables were defined and measured. That dependence weakens peer review and replication, and it raises a conflict of interest that the academic authors understate.

## Method
A published letter, dated 17 November 2025, answering a letter by González-Bailón and Lazer. It is argument, not new data. Crossref confirmed the record. The text was read at OpenAlex. The letter it answers was not opened.

## Key findings
- The research team used Meta's internal classifiers and categories to estimate users' political views and to label content, including misinformation.
- Outside researchers cannot inspect those classifiers, so reviewers could not check the measures and others cannot replicate them.
- Meta deployed "break glass" measures while the studies were in the field. These shifted the live algorithm towards less polarising and more reliable news.
- By the letter's account, none of the Science or Nature papers mentioned those measures, and other researchers reported them later. This holds for papers out before the letter. A project paper of July 2026, [[bergeron-boutin-2026-untrustworthy-sources-meta]], does mention temporary changes by Meta and says the academic authors had not known of them (its full text, opened 2026-12-27).
- The letter says the team's own response to that criticism accepts that different ranking choices by Facebook might have produced different results.

## Replication and critique
No retraction (OpenAlex flag is false). This is one side of an exchange. The opposing letter and the team's response were not read here, so their defence is not represented. The break-glass point originates with [[bagchi-2024-algorithms-curb-misinformation]]. The papers under criticism are [[guess-2023-feed-algorithms]], [[guess-2023-reshares]], [[nyhan-2023-like-minded-sources]] and [[gonzalez-bailon-2023-ideological-segregation]].

## What it changes in the map
It adds a measurement caveat to the timing caveat. Even a clean randomised design inherits the platform's own definitions of ideology and misinformation.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[affective-polarization]]`, `[[echo-chambers]]`, `[[engagement-ranking]]`, `[[homophily]]`; claims: `[[algorithms-drive-polarization]]`, `[[echo-chambers-enclose-most-users]]`, `[[identity-first-sorting-by-feeds]]`, `[[time-ordered-feed-leaves-affective-polarization-unchanged]]`, `[[us-elite-outparty-posts-draw-more-engagement]]`; cases: `[[meta-election-studies-2020]]`; frontier: `[[frontier-feeds-and-polarization]]`, `[[frontier-misinformation-and-correction]]`, `[[hypothesis-hostile-content-dose]]`, `[[hypothesis-hostility-edge-from-ranking]]`, `[[review]]`; methods: `[[computational-social-science]]`; other notes: `[[bagchi-2024-algorithms-curb-misinformation]]`, `[[gonzalez-bailon-2023-ideological-segregation]]`, `[[guess-2023-feed-algorithms]]`, `[[guess-2023-reshares]]`, `[[nyhan-2023-like-minded-sources]]`, `[[thorp-2024-context-matters]]`.
