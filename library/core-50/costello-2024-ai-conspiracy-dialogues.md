---
id: costello-2024-ai-conspiracy-dialogues
type: source-note
title: "Durably reducing conspiracy beliefs through dialogues with AI"
authors: ["Costello, Thomas H.", "Pennycook, Gordon", "Rand, David G."]
year: 2024
venue: "Science, 385(6714), eadq1814"
doi_or_url: 10.1126/science.adq1814
verified: true
verified_via: https://api.crossref.org/works/10.1126/science.adq1814
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: G
evidence_type: primary-study
independence_group: pennycook-rand-ai-dialogues
shares_authors_with: [hackenburg-2025-levers-political-persuasion]
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
librarian_fix_2026_12_19:
  date: 2026-12-19
  agent: librarian
  reason: "The independence_group field was empty, so a count of groups treated this paper as separate from the same lab's later notes. Seven other notes from this lab carry the group pennycook-rand-ai-dialogues (lin-2025-ai-voter-persuasion, costello-2025-just-the-facts, costello-2026-unfolding-conspiracies, costello-2026-llm-bunking-conspiracies, boissin-2025-ai-perceived-human, white-2025-ai-effective-giving, white-2026-ai-moral-persuasion), and the template gives one value to papers from one lab."
  opened: "Crossref author list, https://api.crossref.org/works/10.1126/science.adq1814 (HTTP 200): Costello, Pennycook, Rand. The same three are authors of costello-2025-just-the-facts and of lin-2025-ai-voter-persuasion (Crossref lists opened the same day)."
  changes:
    - "independence_group set to pennycook-rand-ai-dialogues."
    - "Replication and critique: one paragraph on independence added."
  effect_on_grades: "None found. The files that cite this note, map conspiracy-belief and ledger ai-dialogue-reduces-conspiracy-belief, are both graded contested. validate.py still reports 0 errors."
  status_note: "Status set to draft and reviewer cleared for a skeptic re-check. No finding or bibliographic field changed."
review_2026_12_19d:
  verdict: pass
  date: 2026-12-19
  reviewer: skeptic
  scope: "Re-check after librarian_fix_2026_12_19: the independence_group value and the Independence paragraph, against author lists. The rest of the note re-checked against Crossref, PubMed and the Retraction Watch page."
  opened:
    - "Crossref API, all HTTP 200 on 2026-12-19: 10.1126/science.adq1814 (Costello, Pennycook, Rand; Science 385(6714); abstract with 2044; updated-by an expression of concern of 11 June 2026 and a correction of 22 October 2026), 10.1126/science.aej2383 (title begins RESCINDED), 10.1126/science.aem1178 (erratum), 10.31234/osf.io/h7n8u_v4 (3 authors), 10.1038/s41586-025-09771-9 (8), 10.1073/pnas.2628011123 (5), 10.1093/pnasnexus/pgaf325 (5; abstract, N = 955), 10.31234/osf.io/6cyn4 (5), 10.31234/osf.io/6qf9p_v4 (4), 10.1126/science.aea3884 (10)."
    - "arXiv API for 2601.05050 (9 authors). PubMed efetch for PMID 39264999 (abstract with 2190; expression of concern and erratum both linked). OpenAlex record of the paper (is_retracted false) and of 10.17605/osf.io/5kpd4 (a preregistration for a replication in Japan)."
    - "Retraction Watch page of 11 June 2026 (URL in the body, HTTP 200), full article text read."
  confirmed:
    - "Costello, Pennycook and Rand are the three authors of this paper and of costello-2025-just-the-facts, and are among the eight authors of lin-2025-ai-voter-persuasion."
    - "Each of the lab's other notes lists at least one of the three: boissin-2025, costello-2026-unfolding-conspiracies and costello-2026-llm-bunking-conspiracies list all three; white-2025 lists Costello and Rand; white-2026 lists Rand. Checked on the Crossref and arXiv author lists, not only the notes' author fields. All eight notes carry independence_group pennycook-rand-ai-dialogues."
    - "Rand is one of the ten authors of the levers paper; Costello and Pennycook are not."
    - "Sample figures, the expression of concern, the erratum, the RESCINDED title, the Nyhan remark and the Boissin result match the records opened."
    - "OpenAlex, works citing this paper with replication, comment, critique, reanalysis or fail in the title: no replication by another lab and no critique found."
  fixes_in_place:
    - "Replication and critique: the note said Retraction Watch reports stray rows in the public dataset from a code-merging error. The page opened today does not say that. It says the authors learned of problems with the public dataset that made some reported values hard to reproduce. The clause now says only that. The notice at science.org could not be opened (HTTP 403), so the code-merging detail is unconfirmed and was removed."
    - "Independence paragraph: a stray comma before the bracket removed."
  citing_files:
    - "map conspiracy-belief (contested): cites this note and costello-2025-just-the-facts and calls the second a same-lab preprint. Its review note says the belief-change evidence is one lab. It does not count the two as independent."
    - "ledger ai-dialogue-reduces-conspiracy-belief (contested): says the four same-lab notes share one lab and count as one line of evidence. meyer-2024, its outside source, shares no author with this group."
  copying: "Script check for 7-word runs between the note body and the Crossref abstract, the PubMed abstract and the Retraction Watch text: none."
librarian_independence_p8:
  date: '2026-12-20'
  agent: librarian
  scope: frontmatter only; body unchanged
  set: 'shares_authors_with: [hackenburg-2025-levers-political-persuasion]'
  why: 'David G. Rand is on this author list and on that of the linked note. HANDOFF.md W25 and W36: these pairs must not count as independent sources.'
  opened:
  - 'https://api.crossref.org/works/10.1126/science.adq1814 (200): author list read'
  - 'https://api.crossref.org/works/10.1126/science.aea3884 (200): author list read'
  status_change: 'verified to draft, reviewer_agent cleared (was skeptic); the skeptic re-signs.'
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'absence-triage-T1 X0079, X0078 (L-B); Appendix A'
  opened:
  - 'https://api.openalex.org/works/doi:10.1038/s41598-026-66242-5 (200): Ballot and colleagues, abstract read; 554 participants, 7.88 and 13.76 points, d = 0.63 and 0.87.'
  - 'https://api.openalex.org/works/doi:10.37016/mr-2020-164 (200): Meyer and colleagues, abstract read.'
  - 'https://api.openalex.org/works/doi:10.1093/pnasnexus/pgaf325 (200): Boissin and colleagues, abstract read; N = 955.'
  changed:
  - 'Replication and critique: the sentence that no replication by a different lab exists is narrowed to direct replication; the Ballot 2026 conceptual replication and the Meyer 2024 reflection study are added with their abstract figures.'
  - 'Replication and critique: the Boissin 2025 same-lab study is now linked to its note.'
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. shares_authors_with: David G. Rand confirmed on the Crossref author lists for 10.1126/science.adq1814 and 10.1126/science.aea3884, opened 2026-12-26. Added items checked against OpenAlex abstracts fetched 2026-12-26: Ballot 2026 (10.1038/s41598-026-66242-5: 554 participants, 7.88 points and d = 0.63 for the AI label, 13.76 points and d = 0.87 for the human label, both against control); Meyer 2024 (10.37016/mr-2020-164: weaker conviction after the reflection chatbot and after reflection with no chatbot); Boissin 2025 (10.1093/pnasnexus/pgaf325: preregistered, N = 955, Costello, Rand and Pennycook among the authors). The narrowing to 'direct replication' is consistent with the two added studies.", verdict: pass}
redteam_fix_r1: {date: 2026-12-26, changed: "The same lab's later study with a mixed 1 to 2 month follow-up is carried into Replication and critique from its held note, as a limit on the durability finding (superseded by redteam_refix_r1); dependents line regenerated."}
redteam_refix_r1: {date: 2026-12-27, changed: "Replication and critique: the statement that the 2-month persistence did not fully repeat in the lab's next study was wrong and is removed; that study's follow-ups asked about other conspiracy beliefs and do not test durability (its full text opened today)"}
skeptic_redteam_refix_r1: {date: 2026-12-27, checked: "Whole diff against 81371a7. The changed sentences describe the lab's 2026 paper; its full text (arXiv 2608.06151 version 2) was opened today: the follow-ups asked about other conspiracy beliefs, the treated belief was not measured again, and the authors call the carry-over suggestive. So the removed line on durability was wrong and the new wording is right. No run of 7 words shared with that text. No other part of the body changed.", verdict: pass}
---
## Thesis
Conspiracy beliefs are often said to resist evidence because they meet psychological needs. The authors propose a simpler reason for past failures: the counterevidence was weak and generic. Tailored, strong evidence may work.

## Method
Experiments with people who endorsed a conspiracy theory. Each participant described a belief and their reasons, then held a personalized, evidence-based dialogue with GPT-4 Turbo. Belief was measured before and after, and again at follow-up. The abstract does not describe the control condition, so it is not described here.

## Key findings
From the abstract opened on PubMed (PMID 39264999) and Crossref:
- Sample: the PubMed and OpenAlex abstracts say 2190 believers; the current Crossref abstract says 2044. The Crossref record carries the 2026 correction link, so the lower figure is probably the corrected one; I could not open the erratum to confirm that. Use "about 2,000".
- Belief in the chosen conspiracy fell by roughly 20%.
- The drop was still present 2 months later.
- It held across many conspiracy theories and among people with entrenched beliefs.
- Belief in unrelated conspiracies also fell, and stated behavioral intentions shifted.

## Replication and critique
Correction history matters. Science published an editorial expression of concern on 11 June 2026 (10.1126/science.aej2383). Retraction Watch (https://retractionwatch.com/2026/06/11/science-ai-chatbots-debunk-conspiracy-theories-expression-of-concern/, opened) reports that the authors themselves flagged inconsistent screening criteria between manuscript and code, and problems in the public dataset that made some reported values hard to reproduce. An erratum followed on 22 October 2026 (10.1126/science.aem1178). Crossref now titles the expression of concern "RESCINDED", and PubMed lists both the expression of concern and the erratum on the article record (opened 2026-12-13). The authors said direction, significance and size of results were unchanged; I could not open the erratum text to confirm numbers. Not retracted. Retraction Watch also quotes Brendan Nyhan saying his lab reproduced the result in two experiments; I found no published record of that. A follow-up preprint by the same authors, "Just the facts" (10.31234/osf.io/h7n8u), tests the mechanism. It shares a lab, so it is not independent. The same holds for [[boissin-2025-ai-perceived-human]], a preregistered experiment in PNAS Nexus (N = 955): belief fell whether the model was presented as an AI or as a human expert. The lab's own later study of conspiracy theories about breaking events, [[costello-2026-unfolding-conspiracies]], does not test durability. Its follow-ups 1 to 2 months later asked about other conspiracy beliefs, not the one that had been treated. Those were lower in some analyses and not in others, and the authors call that suggestive carry-over. So the 2-month persistence reported in this paper has been neither repeated nor put in doubt by that study. As of 2026-12-13 I found no published direct replication by a different lab; OpenAlex lists a preregistration for one in Japan (10.17605/osf.io/5kpd4). Two outside teams have run related tests. [[ballot-2026-chatbots-conspiracy-ai-label]] is a conceptual replication on COVID-19 conspiracy claims with 554 participants. Against a control group, confidence in the claim fell 7.88 percentage points more when the model was labelled as an AI (d = 0.63) and 13.76 points more when it was labelled as a human (d = 0.87). [[meyer-2024-street-epistemologist-chatbot]] found that a chatbot prompting believers to reflect on their doubts weakened conviction, and that reflection with no chatbot did too. It is not a test of counter-argument by the model. The abstract does not say whether the roughly 20% drop is relative or in scale points, and gives no confidence interval. Outcomes are self-reported belief, not behavior.

Independence. This is the first paper in one lab's line of AI-dialogue studies. Its three authors, Costello, Pennycook and Rand, are all authors of [[costello-2025-just-the-facts]] and of [[lin-2025-ai-voter-persuasion]] (author lists at Crossref, opened 2026-12-19). The lab's other notes in the library each list one or more of the three in their author fields. These notes carry one `independence_group`, pennycook-rand-ai-dialogues, and count as one source for a grade. Rand is also an author of [[hackenburg-2025-levers-political-persuasion]], which is filed with another group; agreement with that paper is between overlapping teams.

## What it changes in the map
It challenges the view that conspiracy belief is immune to facts. It also shows scalable, personalized persuasion by AI works in at least one direction, which is the same capability that [[schroeder-2026-ai-swarms]] warns about.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[ai-persuasion]]`, `[[conspiracy-belief]]`; claims: `[[ai-dialogue-reduces-conspiracy-belief]]`; frontier: `[[frontier-generative-ai-and-synthetic-crowds]]`, `[[frontier-misinformation-and-correction]]`, `[[review]]`; other notes: `[[ballot-2026-chatbots-conspiracy-ai-label]]`, `[[boissin-2025-ai-perceived-human]]`, `[[bowes-2023-conspiratorial-mind-meta]]`, `[[costello-2025-just-the-facts]]`, `[[costello-2026-llm-bunking-conspiracies]]`, `[[costello-2026-unfolding-conspiracies]]`, `[[douglas-2017-psychology-conspiracy-theories]]`, `[[lin-2025-ai-voter-persuasion]]`, `[[meyer-2024-street-epistemologist-chatbot]]`, `[[schroeder-2026-ai-swarms]]`, `[[white-2025-ai-effective-giving]]`.
