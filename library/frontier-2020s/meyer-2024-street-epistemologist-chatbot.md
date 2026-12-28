---
id: meyer-2024-street-epistemologist-chatbot
type: source-note
title: "Using an AI-powered \"street epistemologist\" chatbot and reflection tasks to diminish conspiracy theory beliefs"
authors: ["Meyer, Marco", "Enders, Adam", "Klofstad, Casey", "Stoler, Justin", "Uscinski, Joseph"]
year: 2024
venue: "Harvard Kennedy School Misinformation Review"
doi_or_url: 10.37016/mr-2020-164
verified: true
verified_via: https://api.crossref.org/works/10.37016/mr-2020-164
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-20
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched at Crossref, OpenAlex, PubMed or arXiv; metadata, numbers and wording compared with the opened abstract"
    - "added to Replication and critique: Ballot and colleagues 2026 as a second independent test (abstract opened at OpenAlex)"
librarian_fix_r6l:
  date: 2026-12-20
  agent: librarian
  answers: "Coordinator request: Replication and critique cited Ballot 2026 as abstract read at OpenAlex, with no link, though the library holds a verified note for it."
  opened:
    - "https://api.crossref.org/works/10.1038/s41598-026-66242-5 (HTTP 200): title, four authors Ballot, van de Sande, Schraffenberger, Schmid; no update notice."
    - "https://api.openalex.org/works/doi:10.1038/s41598-026-66242-5 (HTTP 200): W7160496334, not retracted."
    - "https://api.crossref.org/works/10.37016/mr-2020-164 (HTTP 200): this note's record, five authors, no update notice."
    - "ballot-2026-chatbots-conspiracy-ai-label note (status verified): Method, Key findings, Replication and critique."
  changes:
    - "Replication and critique, last sentence: the bare citation with DOI and OpenAlex wording replaced by a link to [[ballot-2026-chatbots-conspiracy-ai-label]] and three sentences aligned with that note: no shared authors with this team or the Costello group (author lists compared); preregistered, final sample 554, vaccine-sceptical, US and UK (Method); larger fall than control under both labels (Key findings); measured right after the chat, no follow-up recorded (Replication and critique)."
    - "status set to draft and reviewer_agent cleared for a skeptic signature."
  not_changed: "Thesis, Method and Key findings untouched. The 2026-12-13 review entry that mentions the OpenAlex abstract is left as the record of that date."
  wording_check: "The new sentences share no 7-token run with the Ballot abstract at OpenAlex or the Ballot full text PMC13482579 (script check)."
review_r6sign:
  date: 2026-12-20
  agent: skeptic
  verdict: pass
  opened:
    - "https://api.crossref.org/works/10.37016/mr-2020-164 (HTTP 200): title, five authors Meyer, Enders, Klofstad, Stoler, Uscinski; HKS Misinformation Review; 2024-12-12; no update notice."
    - "https://api.openalex.org/works/doi:10.37016/mr-2020-164 (HTTP 200): W4405232690, not retracted; abstract matches Thesis and Key findings."
    - "https://api.crossref.org/works/10.1038/s41598-026-66242-5 (HTTP 200): Ballot, van de Sande, Schraffenberger, Schmid; Scientific Reports; 2026-08-17; no update notice."
    - "https://api.openalex.org/works/doi:10.1038/s41598-026-66242-5 (HTTP 200): W7160496334, not retracted."
    - "ballot-2026-chatbots-conspiracy-ai-label note (status verified): Method, Key findings, Replication and critique."
  checked:
    - "librarian_fix_r6l change only: the link resolves to a verified note. No shared authors between Ballot, this team and Costello, Pennycook, Rand (author lists compared). Preregistered (OSF), final sample 554, negative COVID-19 vaccine attitude, US and UK: ballot Method. Larger fall than control under both labels: ballot Key findings (7.88 and 13.76 points). Outcome measured right after the chat, no follow-up recorded: ballot Replication and critique."
    - "Own words: no 7-token run shared with the Meyer or Ballot OpenAlex abstracts (script check). No quote added; the one existing quote is two words."
    - "evidence_type primary-study, access open, independence_group empty: right."
    - "Citing sentences (frontier, map, ledger): map conspiracy-belief.md:55 and ledger ai-dialogue-reduces-conspiracy-belief.md:46,50 cite the reflection result and missing durability; the change leaves them true. None stale."
---
## Thesis
Prompting believers to reflect on how uncertain their belief is can weaken it. A chatbot can deliver that prompt, but so can a plain reflection task.

## Method
An experiment by a team with no authors in common with the Costello group. Conspiracy believers either talked with a chatbot built to ask prompts that make them reflect on the uncertainties in their belief, or completed a reflection exercise with no chatbot. Abstract read at OpenAlex; record confirmed at Crossref. The full text was not opened, so sample size, effect size and follow-up are not given here.

## Key findings
- Believers who talked with the chatbot later showed weaker conviction.
- Believers who only reflected, with no AI, also showed weaker conviction.
- The authors say the AI route helps "some believers", a limited claim.

## Replication and critique
No correction listed (checked 2026-12-13). This is the nearest thing to an independent test found for [[costello-2024-ai-conspiracy-dialogues]], but it is not a direct replication. The chatbot asked questions; it did not supply tailored counterevidence, which [[costello-2025-just-the-facts]] identifies as the active ingredient. The matching effect of reflection alone raises a rival explanation for any AI dialogue result: being asked to restate and examine a belief may lower stated confidence by itself. The abstract does not report durability. A second team with no authors in common with this one or with the Costello group later tested a debate with a language model on COVID-19 conspiracy beliefs: [[ballot-2026-chatbots-conspiracy-ai-label]]. It was a preregistered experiment with a final sample of 554 vaccine-sceptical people in the US and the UK. Against a control chat, confidence fell more under both an AI label and a human label (ballot note, Method and Key findings). Belief was measured right after the chat, and that note records no follow-up (ballot note, Replication and critique), so it does not test durability either.

## What it changes in the map
It adds a second lab showing belief reduction after an AI conversation, and at the same time weakens the case that the AI is what matters.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[conspiracy-belief]]`; claims: `[[ai-dialogue-reduces-conspiracy-belief]]`; frontier: `[[frontier-generative-ai-and-synthetic-crowds]]`, `[[frontier-misinformation-and-correction]]`; other notes: `[[costello-2024-ai-conspiracy-dialogues]]`.

AI dialogue and belief correction. Reflection and belief confidence. Rival explanations for chatbot effects.
