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
status: draft
author_agent: librarian
reviewer_agent:
last_checked: 2026-12-19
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
Correction history matters. Science published an editorial expression of concern on 11 June 2026 (10.1126/science.aej2383). Retraction Watch (https://retractionwatch.com/2026/06/11/science-ai-chatbots-debunk-conspiracy-theories-expression-of-concern/, opened) reports that the authors themselves flagged inconsistent screening criteria between manuscript and code, and stray rows in the public dataset from a code-merging error. An erratum followed on 22 October 2026 (10.1126/science.aem1178). Crossref now titles the expression of concern "RESCINDED", and PubMed lists both the expression of concern and the erratum on the article record (opened 2026-12-13). The authors said direction, significance and size of results were unchanged; I could not open the erratum text to confirm numbers. Not retracted. Retraction Watch also quotes Brendan Nyhan saying his lab reproduced the result in two experiments; I found no published record of that. A follow-up preprint by the same authors, "Just the facts" (10.31234/osf.io/h7n8u), tests the mechanism. It shares a lab, so it is not independent. The same holds for a preregistered experiment in PNAS Nexus by Boissin, Costello, Spinoza-Martín, Rand and Pennycook (10.1093/pnasnexus/pgaf325, abstract opened via Crossref, N = 955): belief fell whether the model was presented as an AI or as a human expert. As of 2026-12-13 I found no published replication by a different lab; OpenAlex lists only a preregistration for a replication in Japan (10.17605/osf.io/5kpd4). The abstract does not say whether the roughly 20% drop is relative or in scale points, and gives no confidence interval. Outcomes are self-reported belief, not behavior.

Independence. This is the first paper in one lab's line of AI-dialogue studies. Its three authors, Costello, Pennycook and Rand, are all authors of [[costello-2025-just-the-facts]] and of [[lin-2025-ai-voter-persuasion]], (author lists at Crossref, opened 2026-12-19). The lab's other notes in the library each list one or more of the three in their author fields. These notes carry one `independence_group`, pennycook-rand-ai-dialogues, and count as one source for a grade. Rand is also an author of [[hackenburg-2025-levers-political-persuasion]], which is filed with another group; agreement with that paper is between overlapping teams.

## What it changes in the map
It challenges the view that conspiracy belief is immune to facts. It also shows scalable, personalized persuasion by AI works in at least one direction, which is the same capability that [[schroeder-2026-ai-swarms]] warns about.

## Cards that depend on it
Conspiracy belief correction; personalized AI persuasion; backfire effect (weak); debunking versus prebunking; frontier hypothesis on AI dialogue at crowd scale. Grade any claim resting on this study alone as contested.
