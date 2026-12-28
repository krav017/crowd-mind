---
id: lin-2025-ai-voter-persuasion
type: source-note
title: "Persuading voters using human–artificial intelligence dialogues"
authors: ["Lin, Hause", "Czarnek, Gabriela", "Lewis, Benjamin", "White, Joshua P.", "Berinsky, Adam J.", "Costello, Thomas", "Pennycook, Gordon", "Rand, David G."]
year: 2025
venue: "Nature, 648(8093), 394-401"
doi_or_url: 10.1038/s41586-025-09771-9
verified: true
verified_via: https://api.crossref.org/works/10.1038/s41586-025-09771-9
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: frontier
evidence_type: primary-study
independence_group: pennycook-rand-ai-dialogues
shares_authors_with: [hackenburg-2025-levers-political-persuasion]
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-20
review:
  verdict: pass
  date: 2026-12-14
  notes:
    - "Re-opened 2026-12-14: Crossref (Nature 648(8093) 394-401, eight authors, 4 December 2025, no abstract, no update relation), OpenAlex (is_retracted false, 146 citing works), publisher page (abstract: preregistered, random assignment to an AI backing one of the top two candidates in the 2024 US, 2025 Canadian and 2025 Polish elections, effects larger than typical video ads, Massachusetts psychedelics measure, right-leaning advocates less accurate; Fig. 2, 3 and 5 titles; received 17 January 2025, accepted 16 October 2025; Dataverse dual-use statement). Every statement in the note matches. Sizes correctly left not verified. Critique search (OpenAlex citing works with replication, comment, critique, reply in the title): none. No 7-word run shared with the abstract beyond the title and election names."
librarian_fix_2026_12_19:
  date: 2026-12-19
  agent: librarian
  reason: "Replication and critique called the levers paper a set of studies from another team. The author lists show two shared authors."
  opened:
    - "Crossref author lists, all HTTP 200: https://api.crossref.org/works/10.1038/s41586-025-09771-9 (this paper, 8 authors); https://api.crossref.org/works/10.1126/science.aea3884 (levers paper, 10 authors); 10.1126/science.adq1814; 10.31234/osf.io/6cyn4; 10.31234/osf.io/6qf9p_v4; 10.31234/osf.io/h7n8u_v4; 10.1073/pnas.2413443122; 10.1073/pnas.2403116121."
    - "arXiv API, https://export.arxiv.org/api/query?id_list=2505.09662,2606.16475 (HTTP 200): author lists of the Liu preprint (40 authors) and the expert preprint (8 authors)."
  found: "Lin and Rand are authors of this paper and of the levers paper. No other author is shared between the two. This paper shares no author with the 2024, 2025 scaling or 2026 Hackenburg papers. Names were matched on surname and first initial."
  changes:
    - "Replication and critique: the line on related work split in four. Shared authors named for each same-lab paper; the levers paper described as an overlapping team, with the earlier wording marked as wrong; a bullet on what the overlap means for counting sources; a bullet on the other Hackenburg notes."
  independence_group: "Left at pennycook-rand-ai-dialogues. The levers note stays at hackenburg-oxford-aisi. The field holds one value and each paper is filed with its lead group, so the overlap is recorded in the text of both notes. white-2025 and white-2026 already carry this note's group. costello-2024-ai-conspiracy-dialogues had the field empty and now carries the same group; see that note's fix block."
  status_note: "Status set to draft and reviewer cleared for a skeptic re-check."
review_2026_12_19d:
  verdict: pass
  date: 2026-12-19
  reviewer: skeptic
  scope: "Re-check after librarian_fix_2026_12_19. The four related-work bullets in Replication and critique checked against author lists; the rest of the note re-checked against the Crossref record and the publisher abstract."
  opened:
    - "Crossref API, all HTTP 200 on 2026-12-19: 10.1038/s41586-025-09771-9 (8 authors; Nature 648(8093), 394-401; 4 December 2025; no update or relation entry), 10.1126/science.aea3884 (10 authors), 10.1126/science.adq1814 (3), 10.31234/osf.io/6cyn4 (5), 10.31234/osf.io/6qf9p_v4 (4), 10.1073/pnas.2413443122 (6), 10.1073/pnas.2403116121 (2)."
    - "arXiv API, https://export.arxiv.org/api/query?id_list=2505.09662,2606.16475 (HTTP 200): 40 and 8 authors."
    - "Publisher page, https://www.nature.com/articles/s41586-025-09771-9 (HTTP 200): abstract and author list read; no correction, retraction or Matters Arising label on the page."
  confirmed:
    - "Shared authors with this paper: Costello, Pennycook and Rand (costello-2024); White, Costello and Rand (white-2025); White and Rand (white-2026); Lin and Rand (levers paper). No other author is shared with the levers paper."
    - "No author shared with hackenburg-2024, hackenburg-2025-scaling or hackenburg-2026. Compared on surname and first initial, then on surname alone."
    - "The levers bullet no longer calls that paper a study from another team. The note says a grader should not count this note and the levers note as two independent sources. That is right."
    - "independence_group pennycook-rand-ai-dialogues is carried by this note and by costello-2024, white-2025 and white-2026, as the note says."
    - "Method and Key findings match the abstract: preregistered; random assignment to an AI backing one of the top two candidates; three elections; effects larger than typical video ads; Massachusetts psychedelics measure; facts and evidence, not elaborate tactics; more inaccurate claims from models backing right-leaning candidates. Sizes still correctly marked not verified."
  fixes_in_place:
    - "Method, Settings: the list of three elections shared a run of more than 7 words with the abstract. Reworded; same three elections and years."
    - "Record paragraph: the two publisher dates sat in the page's own order and wording. Reworded; dates unchanged."
    - "Replication and critique, what the overlap means: 'accuracy suffers' replaced by 'not all of those claims are accurate'. The abstract of this paper says only that; the trade-off between persuasiveness and accuracy is the levers paper's finding."
  copying: "Script check for 7-word runs between the note body and the publisher page after the fixes: none."
  advisory:
    - "The same-lab bullet names three of the seven other notes in the group. The other four also share authors with this paper: Costello, Pennycook and Rand on costello-2025-just-the-facts, costello-2026-unfolding-conspiracies, costello-2026-llm-bunking-conspiracies and boissin-2025-ai-perceived-human (Crossref and arXiv author lists opened 2026-12-19). The librarian may add them; nothing in the bullet is wrong without them."
librarian_independence_p8:
  date: '2026-12-20'
  agent: librarian
  scope: frontmatter only; body unchanged
  set: 'shares_authors_with: [hackenburg-2025-levers-political-persuasion]'
  why: 'Hause Lin and David G. Rand are on this author list and on that of the linked note. HANDOFF.md W25 and W36: these pairs must not count as independent sources.'
  opened:
  - 'https://api.crossref.org/works/10.1038/s41586-025-09771-9 (200): author list read'
  - 'https://api.crossref.org/works/10.1126/science.aea3884 (200): author list read'
  status_change: 'verified to draft, reviewer_agent cleared (was skeptic); the skeptic re-signs.'
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line: frontmatter only, body unchanged. shares_authors_with checked at Crossref today: Lin and Rand are on the author lists of doi 10.1038/s41586-025-09771-9 and doi 10.1126/science.aea3884. wording_check offline: 0 prose hits, 0 quote-rule hits", verdict: pass}
---
## Thesis
Chatting with an AI that backs one of the two front-runners shifts stated candidate preference in real national elections, by more than video ads usually do. The models mostly persuade with facts and evidence, but not all of those facts are true, and models arguing for right-leaning candidates made more false claims.

Record: Crossref (verified_via) and OpenAlex (https://api.openalex.org/works/doi:10.1038/s41586-025-09771-9) agree on title, eight authors, Nature volume 648, issue 8093, pages 394-401, published 4 December 2025. Neither returns an abstract. The abstract, figure titles and data statement were read on the publisher page (https://www.nature.com/articles/s41586-025-09771-9); the full text is behind a paywall there, and no open full text was found (Europe PMC lists no PMC copy; the university repository link in OpenAlex gave no file). Publisher page dates: received on 17 January 2025 and accepted on 16 October 2025. Every finding below comes from the abstract, figure titles and data statement. Sample sizes and effect sizes: not verified.

## Method
- Preregistered randomized experiments (abstract).
- Settings: three national elections, the US presidential race of 2024, Canada's federal election of 2025 and Poland's presidential election of 2025, plus a Massachusetts ballot measure to legalize psychedelics (abstract).
- Participants were assigned at random to chat with an AI that backed one of the two front-runners (abstract).
- Strategy coding of the AI's messages and fact-checking of its claims (abstract; Fig. 3 and Fig. 5 titles).
- Raw transcripts and the custom model code are withheld for dual-use reasons and are available on request through Harvard Dataverse (data availability statement).

## Key findings
- Significant shifts in candidate preference in all three elections, larger than typical effects of traditional video ads (abstract). Magnitudes: not verified.
- Large persuasion effects on support for the psychedelics ballot measure (abstract; Fig. 2 title).
- The models leaned mostly on on-topic factual claims, not on elaborate psychological tactics (abstract; Fig. 3 title).
- In all three countries, models backing the more right-leaning candidate made more inaccurate claims (abstract; Fig. 5 title).

## Replication and critique
- Not retracted: OpenAlex `is_retracted` false; Crossref shows no correction or update relation (checked 2026-12-13). Cited about 146 times in OpenAlex; I found no published comment or failed replication.
- The outcome is stated preference in a survey, not turnout or vote choice. Exposure was assigned, not chosen.
- [[velez-2026-stealth-ai-persuasion]] found that a chatbot with a hidden lean, used in daily life over eight weeks, barely moved views, while a single forced persuasive chat moved them a lot. Lin's design is of the forced-chat type, so it estimates effect per conversation, not effect in use.
- The comparison to video ads draws on earlier ad-effect studies such as [[coppock-2020-political-advertising]]; the paper's exact benchmark could not be read.
- Same lab as [[costello-2024-ai-conspiracy-dialogues]], [[white-2025-ai-effective-giving]] and [[white-2026-ai-moral-persuasion]], with shared authors in each case: Costello, Pennycook and Rand with the 2024 paper; White, Costello and Rand with the 2025 giving preprint; White and Rand with the 2026 preprint (Crossref author lists for the four DOIs, opened 2026-12-19). All four notes carry the `independence_group` pennycook-rand-ai-dialogues. They are one lab's line and count as one source for a grade.
- [[hackenburg-2025-levers-political-persuasion]] is a parallel large set of AI political persuasion studies, led from another group (its note's group is hackenburg-oxford-aisi). It is not from a separate team. Two authors of this paper, Lin and Rand, are also authors of that one (Crossref author lists for 10.1038/s41586-025-09771-9 and 10.1126/science.aea3884, opened 2026-12-19). An earlier version of this note called it a study from another team; that was wrong.
- What the overlap means. The `independence_group` field holds one value, and each paper sits with its lead group, so a count of groups treats this note and the levers note as two. A grader should not treat them as two independent sources. Where the two papers agree, for example that models persuade mainly by supplying factual claims and that not all of those claims are accurate, the agreement is between overlapping teams.
- No author is shared between this paper and the other three Hackenburg papers in the library, [[hackenburg-2024-llm-microtargeting]], [[hackenburg-2025-scaling-diminishing-returns]] and [[hackenburg-2026-ai-out-persuades-experts]] (author lists at Crossref for the first two and at the arXiv API for 2606.16475, opened 2026-12-19). They share a lab group with the levers paper, so they are one step removed, not fully unrelated.
- Durability of the shifts: not verified from the abstract.

## What it changes in the map
- AI dialogue persuasion holds in salient, real elections in three countries, not only on low-salience issues.
- The accuracy gap by side is a measured property of model output, relevant to who gains from AI persuasion.
- It leaves open the reach question: how many voters would choose such a chat, and whether shifts last to election day.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[ai-persuasion]]`, `[[epistemic-vigilance]]`; claims: `[[mass-persuasion-is-easy]]`; frontier: `[[frontier-generative-ai-and-synthetic-crowds]]`, `[[hypothesis-ai-persuasion-attention-cap]]`; other notes: `[[costello-2024-ai-conspiracy-dialogues]]`, `[[hackenburg-2025-levers-political-persuasion]]`, `[[white-2025-ai-effective-giving]]`, `[[white-2026-ai-moral-persuasion]]`.

- [[ai-persuasion]]
- Ledger claim that may cite it after review: [[llms-persuade-as-well-as-humans]].
- Frontier files that may cite it after review: [[frontier-generative-ai-and-synthetic-crowds]], [[hypothesis-ai-persuasion-attention-cap]].
